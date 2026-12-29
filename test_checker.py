from datetime import date
import unittest
from checker import INDEX, scan, merge, download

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

if __name__=='__main__':
    unittest.main()
