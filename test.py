from archive_cases import CASES, destination
"""Run with python test.py [URL]. CHROME may specify a local browser executable."""
import os
from pathlib import Path
import sys
import fitz
from playwright.sync_api import sync_playwright

expected = [
  [
    "Paper 1 · Accounting",
    "Paper 2 · Business Laws",
    "Paper 3 · Quantitative Aptitude",
    "Paper 4 · Business Economics"
  ],
  [
    "Paper 1 · Advanced Accounting",
    "Paper 2 · Corporate and Other Laws",
    "Paper 3 · Taxation",
    "Paper 4 · Cost and Management Accounting",
    "Paper 5 · Auditing and Ethics",
    "Paper 6 · Financial Management and Strategic Management"
  ],
  [
    "Paper 1 · Financial Reporting",
    "Paper 2 · Advanced Financial Management",
    "Paper 3 · Advanced Auditing, Assurance and Professional Ethics",
    "Paper 4 · Direct Tax Laws & International Taxation",
    "Paper 5 · Indirect Tax Laws",
    "Paper 6 · Integrated Business Solutions (Multidisciplinary Case Study with Strategic Management)"
  ],
  [
    "Paper 1 · Fundamentals of Business Laws and Business Communication",
    "Paper 2 · Fundamentals of Financial and Cost Accounting",
    "Paper 3 · Fundamentals of Business Mathematics and Statistics",
    "Paper 4 · Fundamentals of Business Economics and Management"
  ],
  [
    "Paper 5 · Business Laws and Ethics",
    "Paper 6 · Financial Accounting",
    "Paper 7 · Direct and Indirect Taxation",
    "Paper 8 · Cost Accounting",
    "Paper 9 · Operations Management and Strategic Management",
    "Paper 10 · Corporate Accounting and Auditing",
    "Paper 11 · Financial Management and Business Data Analytics",
    "Paper 12 · Management Accounting"
  ],
  [
    "Paper 13 · Corporate and Economic Laws",
    "Paper 14 · Strategic Financial Management",
    "Paper 15 · Direct Tax Laws and International Taxation",
    "Paper 16 · Strategic Cost Management",
    "Paper 17 · Cost and Management Audit",
    "Paper 18 · Corporate Financial Reporting",
    "Paper 19 · Indirect Tax Laws and Practice",
    "Paper 20A · Strategic Performance Management and Business Valuation",
    "Paper 20B · Risk Management in Banking and Insurance",
    "Paper 20C · Entrepreneurship and Start Up"
  ]
]
assert list(map(len,expected)) == [4,6,6,4,8,10]
url = sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8000/'

def check_device(p):
    with fitz.open() as pdf:
        for label in ('First original exercise', 'Second original exercise'):
            pdf.new_page().insert_text((40,70),label)
        data = pdf.tobytes()
    p.click('#openLocal')
    def choose(data):
        p.set_input_files('#device',dict(name='example.pdf',mimeType='application/pdf',buffer=data))
    choose(b'not a PDF')
    p.get_by_text('Could not open',exact=False).wait_for()
    choose(data)
    p.locator('#surface canvas').wait_for(timeout=90000)
    assert p.inner_text('#position')=='1 / 2'
    assert p.eval_on_selector('#surface canvas', 'c=>c.getContext("2d").getImageData(0,0,c.width,c.height).data.some(v=>v<100)')
    p.click('#forward')
    p.wait_for_function("document.querySelector('#position').textContent==='2 / 2'")
    p.click('#larger')
    p.wait_for_function("document.querySelector('#percent').textContent==='125%'")
    p.click('#dismiss')
    p.locator('#surface canvas').wait_for(state='detached')

def check_priority(p):
    import json
    bundle=json.loads(Path('priorities.json').read_text())
    body=p.locator('#priorityBody')
    for g in bundle['levels']:
        p.get_by_role('button',name=g['course'],exact=True).click()
        p.select_option('#level',index=g['levelIndex'])
        for j,s in enumerate(g['subjects']):
            p.select_option('#subject',index=j)
            assert p.input_value('#subject').split()[1]==s['subjectCode']
            assert not body.is_visible() and not body.text_content()
            p.click('#priorityOpen')
            p.wait_for_selector('#priorityBody[data-status]',timeout=60000)
            assert body.get_attribute('data-status')==s['status']
            assert body.locator('h2').text_content()==p.input_value('#subject')
            assert p.evaluate("priorityDialog.scrollWidth<=priorityDialog.clientWidth && priorityDialog.scrollTop===0 && document.activeElement.id==='priorityClose'")
            assert body.locator('.prSource a:first-child').evaluate_all('els=>els.map(a=>a.getAttribute("href"))')==[t['url'] for t in s['sources']]
            rows=body.locator('.prChapter').all_text_contents()
            chapters=[c for section in s['sections'] for c in sorted(section['chapters'],key=lambda c:(-c['mean'],-c['appearance']))]
            assert len(rows)==len(chapters)
            for row,c in zip(rows,chapters):
                assert row.startswith(c['name']) and str(c['appearance'])+'/3 papers' in row
            if not rows:
                assert s['reason'] in body.text_content() and not body.locator('h4').count()
            if j==0:
                p.keyboard.press('Escape')
            elif j==1:
                p.evaluate("()=>{priorityDialog.scrollTop=200;subject.selectedIndex=0;subject.dispatchEvent(new Event('change'))}")
            else:
                p.click('#priorityClose')
            assert not body.is_visible() and not body.text_content()
            if j!=1:
                assert p.evaluate("document.activeElement.id==='priorityOpen'")
    print('38 revision panels checked')

def check(p):
    import json
    documents = [d for name in ('ca','cma') for d in json.loads(Path(name+'.json').read_text())['docs']]
    errors=[]
    p.on('pageerror',lambda error: errors.append(str(error)))
    p.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
    p.goto(url)
    assert p.locator('#dashboard .card').count()==3
    assert not p.locator('iframe,object,embed,a[download],#admin,#source').count()
    assert not any(x in p.inner_text('body').lower() for x in ['sample','attempt shelf','paper index','admin demo'])
    check_device(p)
    seen=set()
    for i,subjects in enumerate(expected):
        p.get_by_role('button',name='CA' if i<3 else 'CMA',exact=True).click()
        p.select_option('#level',index=i%3)
        assert p.locator('#subject option').all_text_contents()==subjects
        assert p.locator('.tag').all_text_contents()==(['PYQ','RTP','MTP'] if i<3 else ['PYQ','PTP','MQP'])
        # Drive the real controls and check the DOM of every subject, term and series.
        states=p.evaluate("""()=>{
          const result=[];
          const sel=(id,i)=>{let field=document.getElementById(id);field.selectedIndex=i;field.dispatchEvent(new Event('change'))};
          const record=()=>result.push([document.getElementById('subject').value,document.getElementById('attempt').value,
            Array.from(document.querySelectorAll('.card a'),a=>{
              if(a.target!=='_blank'||!a.rel.includes('noopener')||!a.textContent.includes('Open / download original'))throw Error('link');
              return [a.closest('.card').querySelector('.tag').textContent,a.getAttribute('href'),a.closest('.card').querySelector('.sets [aria-pressed=true]')?.textContent]
            }),document.documentElement.scrollWidth>innerWidth]);
          for(let n=0;n<document.getElementById('attempt').length;n++){
            sel('attempt',n);
            for(let j=0;j<document.getElementById('subject').length;j++){
              sel('subject',j);
              record();
              for(let k=0;k<document.querySelectorAll('.sets button').length;k++){
                document.querySelectorAll('.sets button')[k].click();record()
              }
            }
          }
          return result
        }""")
        for subject,term,links,overflow in states:
            assert not overflow,(subject,term)
            paper=subject.split()[1]
            for kind,href,series in links:
                doc=next(d for d in documents if d['url']==href)
                assert doc['level']==i and doc['type']==kind
                if kind=='MTP' and doc['term']=='Course':
                    assert doc['paper'] in ('all',paper,'I' if int(paper)<=3 else 'II')
                else:
                    assert doc['paper']==paper
                    assert doc['term']==('Syllabus 2022' if kind=='PTP' else term)
                if series and doc['term']!='Course':
                    assert series==(doc['series'] or 'English')
                seen.add(href)
        if i==1:
            p.select_option('#attempt','January 2027')
            assert 'Upcoming exam' in p.locator('.card').first.inner_text()
            p.locator('.jump').first.click()
            assert p.input_value('#attempt')=='September 2026'
            p.select_option('#subject',index=0)
            assert p.locator('.card a').first.get_attribute('href')==destination('September 2026',1)
            p.select_option('#attempt','September 2025')
            p.get_by_role('button',name='Series II',exact=True).click()
            p.reload()
            card=p.locator('.card').last
            assert '4 August 2025' in card.inner_text()
            assert all('MTP_52_48_' in card.locator('a').nth(n).get_attribute('href') for n in [0,1])
            p.select_option('#subject',index=1)
            assert 'No verified mock series' in card.inner_text()
        if i==3:
            p.select_option('#attempt','December 2026')
            p.select_option('#subject',index=0)
            p.get_by_role('button',name='Set 2').click()
            links=p.locator('.card').last.locator('a')
            assert links.count()==2
            p.reload()
            assert p.input_value('#subject')==subjects[0] and p.input_value('#attempt')=='December 2026'
            assert p.locator('.sets [aria-pressed=true]').inner_text()=='Set 2'
    assert seen=={d['url'] for d in documents},len(seen)
    check_priority(p)
    assert not errors,errors
    print(len(seen),'unique links checked')

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    for width in (360,390,1280):
        page=browser.new_page(viewport=dict(width=width,height=820),is_mobile=width<500,has_touch=width<500)
        page.set_default_timeout(6000)
        page.set_default_navigation_timeout(60000)
        check(page)
        print(width,'passed')
        page.close()
