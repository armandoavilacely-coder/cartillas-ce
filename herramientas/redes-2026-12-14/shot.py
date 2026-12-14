import sys,os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n in sys.argv[1:]:
        pg.goto('file://'+os.path.abspath(n+'.html')); pg.wait_for_timeout(700); pg.screenshot(path=n+'.png')
    b.close()
