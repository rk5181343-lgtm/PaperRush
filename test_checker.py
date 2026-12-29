from datetime import date
import unittest
from checker import INDEX, scan, merge, download, review_groups

class Discovery(unittest.TestCase):
    def test_both_sources(self):
        for source,index in INDEX.items():
            calls=[]
            def get(url,mime):
                calls.append(url)
                if mime=='text/plain':
                    return 'User-agent: *\nAllow: /'
                return """<a href="/test.pdf#one">Sample question papers</a>
                  <a href="/test.pdf#two">Question paper</a>
                  <a href="/login">Suggested answers</a>
                  <a href="https://example.org/">Model papers</a>
                  <a href="/x?token=abc">Revision test papers</a>
                  <a href="/notice">Mock Test Papers Schedule</a>
                  <a href="/other">News</a>"""
            found=scan(source,get,calls.append)
            self.assertEqual(len(found),1)
            self.assertEqual(calls,[index.split('/',3)[0]+'//'+index.split('/')[2]+'/robots.txt',15,index])
            with self.assertRaises(ValueError):
                download(next(iter(found)),'text/html')

    def test_fail_closed(self):
        for rules in ('','User-agent: *\nDisallow: /','User-agent: *\nCrawl-delay: 100'):
            with self.assertRaises(ValueError):
                scan('ICAI',lambda *_:rules,self.fail)
        for html in ('<html>changed</html>','captcha','<a href="/a">Unrelated</a>'):
            with self.assertRaises(ValueError):
                scan('ICMAI',lambda url,mime:'User-agent: *' if mime=='text/plain' else html,lambda _:None)

    def test_status(self):
        found={'sample':'Original sample'}
        old=merge({},found,date(2026,1,1))
        for day,data,state in [(2,None,'unverified'),(2,{},'missing'),(31,None,'stale'),(31,found,'pending')]:
            self.assertEqual(merge(old,data,date(2026,1,day))['sample']['state'],state)

class SyntheticReview(unittest.TestCase):
    base = dict(institute='ICMAI',syllabus='2022',level='Foundation',
                attempt='2026-12',type='MQP',language='English',series='N/A',kind='document')

    def test_eight_pairs(self):
        documents = [dict(self.base,paper=p,set=s,role=r)
                     for p in range(1,5) for s in (1,2) for r in ('question','answer')]
        pairs, aggregates = review_groups(documents+documents)
        self.assertEqual((len(pairs),len(aggregates)),(8,0))
        self.assertEqual(sum(bool(r) for pair in pairs.values() for r in pair.values()),16)
        for pair in pairs.values():
            self.assertEqual(pair['question']['set'],pair['answer']['set'])
        partial,_ = review_groups(documents[:-1])
        missing=[pair['question'] for pair in partial.values() if pair['answer'] is None]
        self.assertEqual(missing,[documents[-2]])

    def test_no_cross_match(self):
        question=dict(self.base,paper=1,set=1,role='question')
        for field,value in dict(institute='ICAI',syllabus='older',level='Final',
                                attempt='2026-06',paper=2,type='RTP',language='Hindi',
                                series='II',set=2).items():
            answer={**question,'role':'answer',field:value}
            pairs,_=review_groups([question,answer])
            self.assertEqual(len(pairs),2,field)
        with self.assertRaises(ValueError):
            review_groups([dict(question,set=None)])

    def test_aggregate_and_notice(self):
        base=dict(self.base,institute='ICAI',syllabus='New Scheme',type='RTP',
                  attempt='2027-01',set='N/A',role='question')
        bundle=dict(base,kind='aggregate',paper='all')
        notice=dict(base,type='MTP',title='Mock Test Papers Schedule',paper=1)
        pairs,aggregates=review_groups([dict(base,paper=p) for p in range(1,5)]+[bundle,notice])
        self.assertEqual(len(pairs),4)
        self.assertEqual(aggregates,[bundle])

class OfficialLinks(unittest.TestCase):
    def test_all_intermediate_destinations(self):
        import json
        from archive_cases import CASES, destination
        from pathlib import Path
        table={}
        for doc in json.loads(Path("ca.json").read_text())["docs"]:
            if doc["level"]==1 and doc["type"]=="PYQ" and doc["role"]=="Question":
                table.setdefault(doc["term"],{})[doc["paper"]]=doc["url"]
        self.assertEqual(list(table),list(CASES))
        self.assertEqual(len(table),8)
        links=set()
        for date,subjects in table.items():
            self.assertEqual(len(subjects),6)
            for number in range(1,7):
                url=subjects[str(number)]
                self.assertEqual(url,destination(date,number))
                links.add(url)
        self.assertEqual(len(links),48)

    def test_scope_and_hosts(self):
        import json
        from pathlib import Path
        from urllib.parse import urlsplit
        from collections import Counter
        seen=set()
        groups={}
        counts=Counter()
        for file,host in [('ca.json','resource.cdn.icai.org'),('cma.json','cdn.icmai.in')]:
            data=json.loads(Path(file).read_text())
            for d in data['docs']:
                self.assertIn(d['src'],data['sources'])
                url=urlsplit(d['url'])
                mock=d['type']=='MTP' and d['term']!='Course'
                self.assertEqual((url.scheme,url.netloc),('https','boslive.icai.org' if mock else host))
                self.assertTrue(url.path.lower().endswith('.pdf'))
                self.assertNotIn(' ',d['url'])
                self.assertNotIn(d['url'],seen)
                seen.add(d['url'])
                counts[d['level']]+=1
                if d['type']=='PTP':
                    self.assertEqual(d['term'],'Syllabus 2022')
                if mock:
                    self.assertEqual((d['level'],d['paper']),(1,'1'))
                    dates={('May 2025','Series I'):'8 March 2025',('September 2025','Series I'):'21 July 2025',('September 2025','Series II'):'4 August 2025'}
                    self.assertEqual(d['date'],dates[(d['term'],d['series'])])
                    self.assertIn('_'+d['role'].upper()+'S_',url.path)
                elif d['type']=='MTP':
                    self.assertEqual(d['term'],'Course')
                    self.assertIn('Model Test Paper',d['role'])
                if mock or d['type'] in ('MQP','PTP'):
                    key=tuple(d[k] for k in ('level','term','paper','type','series'))
                    groups.setdefault(key,[]).append(d['role'])
        self.assertEqual([counts[i] for i in range(6)],[42,88,63,48,112,120])
        self.assertEqual(len(groups),103)
        for pair in groups.values():
            self.assertIn(pair,[['Question','Answer'],['Question','Question & answer']])

class RevisionPriority(unittest.TestCase):
    def test_aggregate(self):
        import json
        from pathlib import Path
        from urllib.parse import unquote, urlparse
        bundle=json.loads(Path('priorities.json').read_text())
        docs=[d for name in ('ca','cma') for d in json.loads(Path(name+'.json').read_text())['docs']]
        available={(d['level'],d['paper'],d['term'],unquote(d['url'])) for d in docs if d['type']=='PYQ'}
        counts={}
        total=0
        for group in bundle['levels']:
            i=group['levelIndex']+(3 if group['course']=='CMA' else 0)
            subjects=group['subjects']
            counts[i]=(len(subjects),sum(s['status']=='verified' for s in subjects))
            for j,s in enumerate(subjects):
                self.assertEqual(j,s['subjectIndex'])
                code=s['subjectCode']
                for t in s['sources']:
                    for key,url in t.items():
                        if key.lower().endswith('url') and url:
                            self.assertEqual(urlparse(url).scheme,'https')
                            self.assertIn(urlparse(url).hostname,['resource.cdn.icai.org','www.icai.org','cdn.icmai.in','icmai.in','observers.icaiexam.icai.org'])
                    if i==0 and code in ('3','4'):
                        self.assertIn('mcq',t['url'])
                        self.assertTrue(t['url'].endswith('p'+code+'.pdf'))
                    else:
                        self.assertIn((i,code,t['attempt'],unquote(t['url'])),available)
                if s['status']=='pending':
                    self.assertTrue(s['reason'] and not s['sections'])
                    continue
                self.assertEqual(len({t['attempt'] for t in s['sources']}),3)
                self.assertEqual(len(s['sources']),3)
                sums=[0,0,0]
                for section in s['sections']:
                    rows=section['chapters']
                    total+=len(rows)
                    third=(len(rows)+2)//3
                    for k,c in enumerate(sorted(rows,key=lambda c:(-sum(c['marks']),-c['appearance']))):
                        self.assertEqual(c['grade'],'ABC'[k//third],(i,code,c['name']))
                        self.assertEqual(len(c['marks']),3)
                        self.assertEqual(c['appearance'],sum(v>0 for v in c['marks']))
                        self.assertAlmostEqual(c['mean'],sum(c['marks'])/3,delta=.0051)
                        sums=[a+b for a,b in zip(sums,c['marks'])]
                for value,t in zip(sums,s['sources']):
                    self.assertAlmostEqual(value,t['printedMarks'],delta=.02)
        self.assertEqual(counts,{0:(4,4),1:(6,6),2:(6,3),3:(4,0),4:(8,8),5:(10,6)})
        self.assertEqual(total,348)

if __name__=='__main__':
    unittest.main()
