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
available = [[0,2],[0,3],[],[1,2],[1,3],[]]
dates = [
    ['May 2027','January 2027','September 2026','May 2026','January 2026'],
    ['May 2027','November 2026','May 2026','January 2026'],
    ['December 2026','June 2026','December 2025','June 2025'],
]
url = sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8000/'

def check_reader(p):
    assert 'ORIGINAL SAMPLE' in p.inner_text('#paper')
    p.click('#next')
    p.click('#plus')
    p.click('#pair button:last-child')
    assert 'Suggested answer 2' in p.inner_text('#paper')
    assert p.inner_text('#scale')=='125%'
    with p.expect_download() as d:
        p.click('#download')
    with fitz.open(stream=Path(d.value.path()).read_bytes(),filetype='pdf') as doc:
        assert len(doc)==2 and 'Suggested answer 2' in doc[1].get_text()
        assert all('ORIGINAL SAMPLE' in page.get_text() for page in doc)
    p.click('#pair button:first-child')
    assert 'Question 2' in p.inner_text('#paper')
    p.click('#prev')
    p.click('#minus')
    assert p.inner_text('#scale')=='100%' and p.is_disabled('#prev')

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
    assert p.inner_text('#scale')=='100%'

def check_review(p):
    for action,state in [('yes','Approved'),('no','Rejected'),('reset','Pending review')]:
        p.click('#admin')
        p.click('#'+action)
        assert p.inner_text('#decision')==state
        p.click('#closeDialog')
        p.locator('article button').last.click()
        assert p.locator('#pair button').last.is_enabled()==(action=='yes')

def check(p):
    errors=[]
    p.on('pageerror',lambda error: errors.append(str(error)))
    p.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
    p.goto(url)
    assert p.is_visible('#original')
    assert 'opens outside PaperRush' in p.inner_text('#official')
    assert "Latest held" in p.inner_text("#attempt option:checked")
    check_reader(p)
    check_device(p)
    for i,subjects in enumerate(expected):
        course='CA' if i<3 else 'CMA'
        p.get_by_role('button',name=course,exact=True).click()
        p.select_option('#level',index=i%3)
        assert p.locator('#subject option').all_text_contents()==subjects
        schedule=0 if i<2 else 1 if i==2 else 2
        latest=[2,1,0][schedule]
        terms=dates[schedule] if i!=1 else ['May 2027','January 2027',*CASES]
        assert p.locator('#attempt option').count()==len(terms)
        assert p.is_visible('#official')==(i==1)
        for n,date in enumerate(terms):
            p.select_option('#attempt',index=n)
            assert p.input_value('#attempt')==date
            status='Upcoming' if n<latest else 'Latest held' if n==latest else 'Earlier'
            assert status in p.inner_text('#attempt option:checked')
            assert bool(p.inner_text('#warning'))==(n>latest)
            if i==1:
                for paper in range(1,7):
                    p.select_option('#subject',index=paper-1)
                    assert subjects[paper-1] in p.inner_text('#originalTitle')
                    assert date in p.inner_text('#originalTitle')
                    assert 'PYQ' not in p.inner_text('#list')
                    assert 'Official answer unavailable' in p.inner_text('#official')
                    assert p.get_attribute('#source','href')=='https://www.icai.org/post/question-papers-intermediate-course'
                    if n<2:
                        assert not p.get_attribute('#original','href')
                        assert 'Upcoming' in p.inner_text('#originalStatus')
                    else:
                        assert p.is_visible('#original')
                        assert p.get_attribute('#original','href')==destination(date,paper)
                        assert p.get_attribute('#original','target')=='_blank'
                        assert 'noopener' in p.get_attribute('#original','rel')
                        assert not p.locator('iframe,embed,object').count()
            else:
                assert not p.get_attribute('#original','href')
        if i==1:
            p.reload()
            assert p.get_attribute('#original','href')==destination('May 2024',6)
        for j,label in enumerate(subjects):
            p.select_option('#subject',index=j)
            assert label in p.inner_text('#summary')
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if j in available[i]:
                assert p.is_visible('#reader')
                assert p.locator('article i').all_text_contents()==(['Drill','RTP','MTP'] if i<3 else ['Drill','MQP','SET'])
                assert 'ORIGINAL SAMPLE' in p.inner_text('#paper')
                assert 'Answer missing' in p.inner_text('#list')
            else:
                assert p.is_hidden('#reader') and p.is_hidden('#admin')
                assert not p.get_attribute('#download','href')
                assert 'No sample' in p.inner_text('#list')
    p.reload()
    assert expected[-1][-1] in p.inner_text('#summary')
    assert 'June 2025' in p.inner_text('#summary')
    p.click('#trySample')
    assert "Earlier" in p.inner_text("#attempt option:checked")
    check_reader(p)
    check_review(p)
    for _ in range(2):
        p.click('#courses button:first-child')
        assert expected[2][-1] in p.inner_text('#summary')
        p.click('#courses button:last-child')
        assert expected[3][1] in p.inner_text('#summary')
    assert not errors,errors

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    for width in (360,390,1280):
        page=browser.new_page(viewport=dict(width=width,height=820),is_mobile=width<500,has_touch=width<500)
        page.set_default_timeout(6000)
        page.set_default_navigation_timeout(60000)
        check(page)
        print(width,'passed')
        page.close()
