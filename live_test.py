"""Serve exact build bytes to Chromium, optionally checking public HTTPS assets."""
from pathlib import Path
import mimetypes
import runpy
import subprocess
import sys
from playwright.sync_api import Browser

live = '--live' in sys.argv
url = 'https://paperrush.vercel.app/' if live else 'https://paperrush.test/'
orig = Browser.new_page
cache = {}
root = Path('dist').resolve()

def create(self, **kwargs):
    page = orig(self, **kwargs)
    def fetch(route):
        request = route.request
        assert request.method == 'GET' and request.url.startswith(url), 'Unexpected outbound request'
        path = request.url[len(url):] or 'index.html'
        file = (root / path).resolve()
        assert file.is_relative_to(root) and file.is_file(), path
        if path not in cache:
            data = file.read_bytes()
            if live:
                response = subprocess.check_output(['curl','-fsS','--max-time','45',request.url])
                assert response == data, path
            cache[path] = data
            print('Verified', path)
        mime = mimetypes.guess_type(path)[0] or 'application/octet-stream'
        if path.endswith(('.js','.mjs','.html','.css')):
            mime += '; charset=utf-8'
        route.fulfill(body=cache[path],content_type=mime)
    page.context.route('**/*', fetch)
    return page

Browser.new_page = create
sys.argv = ['test.py',url]
runpy.run_path('test.py')
