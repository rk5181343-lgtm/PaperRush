"""Use system TLS trust for the three public assets in a proxied test environment."""
import subprocess,sys,runpy
from playwright.sync_api import Browser
url='https://paperrush.vercel.app/'
orig=Browser.new_page
cache={}
def create(self,**kwargs):
 page=orig(self,**kwargs)
 def fetch(route):
  path=route.request.url[len(url):]
  if path not in ('','style.css','app.js'):
   return route.abort()
  if path not in cache: cache[path]=subprocess.check_output(['curl','-fsS',url+path])
  data=cache[path]
  assert data==open(path or 'index.html','rb').read(),path
  print('Verified',path or '/')
  route.fulfill(body=data,content_type={'':'text/html; charset=utf-8','app.js':'application/javascript; charset=utf-8','style.css':'text/css'}[path])
 page.route(url+'**',fetch)
 return page
Browser.new_page=create
sys.argv=['test.py',url]
runpy.run_path('test.py')
