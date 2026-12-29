"""Opt-in metadata discovery. Nothing here writes to the student site."""
import argparse
from datetime import date
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import time
from urllib.parse import urljoin, urlsplit
from urllib.request import build_opener, Request, HTTPRedirectHandler
from urllib.robotparser import RobotFileParser

INDEX = {
    'ICAI': 'https://www.icai.org/category/examination-students/1',
    'ICMAI': 'https://www.icmai.in/ClntStudents/UpdateandAnnouncements',
}
HOSTS = {
    'ICAI': {'www.icai.org','icai.org','resource.cdn.icai.org'},
    'ICMAI': {'www.icmai.in','icmai.in','cdn.icmai.in'},
}
AGENT = 'PaperRushMetadata'
MATCH = re.compile(r'\b(question papers?|model (?:test |question )?papers?|mock test papers?|suggested answers?|revision test papers?|supplementary|rtp|mtp|mqp)\b', re.I)

NOTICE = re.compile(r'\b(schedule\w*|time\s*table|announcement|registration|notification)\b',re.I)
PAIR_FIELDS = ('institute','syllabus','level','attempt','paper','type','language','series','set')

def review_groups(records):
    """Group manually tagged metadata for private review, never publication."""
    pairs, aggregates = {}, []
    for record in records:
        if record.get('kind') == 'notice' or NOTICE.search(record.get('title','')):
            continue
        if record.get('kind') == 'aggregate':
            aggregates.append(record)
            continue
        if record.get('kind') != 'document' or record.get('role') not in ('question','answer'):
            raise ValueError('Unknown document role')
        key = tuple(str(record.get(field) or '').strip().casefold() for field in PAIR_FIELDS)
        if not all(key) or key[0].upper() not in INDEX:
            raise ValueError('Incomplete tags')
        if key[2]=='foundation' and key[4] not in ('1','2','3','4'):
            raise ValueError('Invalid Foundation paper')
        if key[0]=='icmai' and key[5]=='mqp' and key[-1]=='n/a':
            raise ValueError('Missing MQP set')
        pair = pairs.setdefault(key,{'question':None,'answer':None})
        role = record['role']
        if pair[role] is not None and pair[role]!=record:
            raise ValueError('Conflicting document tags')
        pair[role] = record
    return pairs, aggregates

class Links(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.source = source
        self.href = None
        self.items = {}

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.href = dict(attrs).get('href')
            self.label = []

    def handle_data(self, data):
        if self.href:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag != 'a' or not self.href:
            return
        href, self.href = self.href, None
        title = ' '.join(' '.join(self.label).split())
        if NOTICE.search(title) or not MATCH.search(title) or len(title)>220 or len(href)>500:
            return
        u = urlsplit(urljoin(INDEX[self.source],href))
        if u.scheme!='https' or u.netloc.lower() not in HOSTS[self.source]:
            return
        if u.query and not re.fullmatch(r'menuId=[0-9]+',u.query):
            return
        if re.search(r'login|session|password|token|private|auth|\\',u.path,re.I):
            return
        url = u._replace(netloc=u.netloc.lower(), fragment='').geturl()
        if url!=INDEX[self.source]:
            self.items.setdefault(url,title)

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        raise ValueError('Redirect refused')

def download(url, mime):
    allowed = set(INDEX.values()) | {urljoin(i,'/robots.txt') for i in INDEX.values()}
    if url not in allowed:
        raise ValueError('Outside index allowlist')
    req = Request(url,headers={'User-Agent':AGENT,'Accept':mime})
    with build_opener(NoRedirect()).open(req, timeout=12) as response:
        if response.status!=200 or response.headers.get_content_type()!=mime:
            raise ValueError('Unexpected response')
        body = response.read(1500001)
        if len(body)>1500000 or not body.strip() or body.startswith(b'%PDF'):
            raise ValueError('Invalid index')
        return body.decode('utf-8-sig')

def scan(source, get=download, wait=time.sleep):
    index = INDEX[source]
    rules = get(urljoin(index,'/robots.txt'),'text/plain')
    if not re.search(r'(?im)^\s*user-agent\s*:',rules):
        raise ValueError('Missing robots policy')
    robots = RobotFileParser()
    robots.parse(rules.splitlines())
    if not robots.can_fetch(AGENT,index):
        raise ValueError('Index unavailable')
    # Conservative fallback for ambiguous directives and long crawl intervals.
    for line in rules.splitlines():
        directive=line.split('#')[0].strip().lower()
        if directive.startswith('disallow:') and any(c in directive for c in '*$'):
            raise ValueError('Manual robots review required')
        if directive.startswith(('crawl-delay:', 'request-rate:')):
            if not re.fullmatch(r'crawl-delay:\s*\d+',directive) or int(directive.split(':')[1])>15:
                raise ValueError('Manual rate review required')
    wait(15)
    page = get(index,'text/html')
    if re.search('captcha|access denied|type=["\x27]password',page,re.I):
        raise ValueError('Access restricted')
    parser=Links(source)
    parser.feed(page)
    parser.close()
    if not parser.items:
        raise ValueError('No recognizable metadata')
    return parser.items

def merge(old, found, today):
    result={}
    for url,item in old.items():
        age=(today-date.fromisoformat(item['seen'])).days
        state='stale' if age>=30 else 'unverified' if found is None else 'missing'
        result[url]={**item,'state':state}
    for url,title in (found or {}).items():
        result[url]={'title':title,'seen':today.isoformat(),'state':'pending'}
    return result

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--authorized',choices=INDEX,nargs='+',required=True)
    cli.add_argument('--summary-only',action='store_true')
    args=cli.parse_args()
    os.umask(0o077)
    directory=Path('.review')
    failed=False
    for source in sorted(set(args.authorized)):
        path=directory/(source+'.json')
        old=json.loads(path.read_text()) if path.exists() else {}
        try:
            found=scan(source)
        except (ValueError,OSError,TimeoutError):
            found=None
            failed=True
        items=merge(old,found,date.today())
        print(source,'manual verification required' if found is None else 'index checked')
        if not args.summary_only:
            directory.mkdir(exist_ok=True)
            temp=path.with_suffix('.tmp')
            temp.write_text(json.dumps(items,sort_keys=True,indent=2))
            temp.replace(path)
    return int(failed)

if __name__=='__main__':
    raise SystemExit(main())
