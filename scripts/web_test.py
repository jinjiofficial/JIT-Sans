"""Local integration tests against a temporary HTTP server and a clean browser."""
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import threading,os
from playwright.sync_api import sync_playwright
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*params):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory='docs'))
threading.Thread(target=server.serve_forever,daemon=True).start()
out=Path('.build')
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(channel=os.getenv('CHANNEL','chrome'),headless=True)
    for width in (390,320,1440):
        page=browser.new_page(viewport=dict(width=width,height=940),color_scheme='light',reduced_motion='reduce')
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto('http://127.0.0.1:%d/'%server.server_port,wait_until='networkidle')
        fonts=page.evaluate("Array.from(document.fonts).filter(f=>f.status==='loaded').map(f=>f.weight)")
        assert sorted(fonts)==['300','400','500','600','700','900'],(errors,fonts)
        assert page.locator('#grid button').count()==225
        page.screenshot(path=out/f'Home-{width}.png')
        for j in range(6):
            page.click('#next')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,j)
        page.click('#theme')
        page.locator('#sample').fill('JIT FORGE 123')
        page.select_option('#weight','700')
        page.locator('#size').press('Home')
        page.locator('#track').press('End')
        page.locator('#tnum').check()
        page.locator('#mirror').check()
        assert page.locator('.sampleRow div').all_text_contents()==['JIT FORGE 123']*6
        assert page.locator('#sample').evaluate("e=>[e.style.fontWeight,e.style.fontSize,e.style.letterSpacing,e.style.fontVariantNumeric]")==['700','12px','0.24em','tabular-nums']
        page.click('#reset')
        page.fill('#find','U+00E9')
        assert page.inner_text('#char')=='é' and page.locator('#grid button').count()==1
        page.click('#insert')
        assert page.input_value('#sample')=='é'
        page.fill('#find','')
        if width==1440:
            page.locator('#about').screenshot(path=out/'About.png')
            for link in page.locator('a[download]').all():
                href=link.get_attribute('href')
                res=page.request.get(page.url.split('#')[0]+href)
                assert res.ok and res.body()==(Path('docs')/href).read_bytes(),href
                if href.endswith('.zip'):
                    with page.expect_download(timeout=5000) as evt:link.click()
                    assert evt.value.path().read_bytes()==res.body()
        print(width,fonts,'PASS')
        assert not errors,errors
        page.close()
    browser.close()
server.shutdown()
