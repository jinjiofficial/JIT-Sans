"""Language links, Korean character coverage, downloads and variable controls."""
import hashlib,os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path('docs/ko')
for line in (root/'SHA256SUMS.txt').read_text().splitlines():
    expected,name=line.split()
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected,name
with sync_playwright() as api:
    browser=api.chromium.launch(channel='chrome')
    for width in (320,390,820,1440):
        page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='no-preference')
        page.set_default_timeout(7000)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        def layout():
            page.evaluate('document.fonts.ready')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,page.url)
            assert page.evaluate("Array.from(document.fonts).some(f=>f.status==='loaded')")
        page.goto(os.getenv('JIT_SITE',Path('docs/index.html').resolve().as_uri()))
        layout()
        page.click('nav .language')
        page.wait_for_selector('#range')
        layout()
        page.screenshot(path=f'.build/ko-{width}.png')
        assert '11,529' in page.inner_text('#total')
        page.select_option('#range','hangul')
        assert '11,172' in page.inner_text('#total')
        page.fill('#find','힣')
        assert page.inner_text('#char')=='힣'
        page.fill('#sample','한글 JIT STUDIO')
        page.click('nav a[href="variable/index.html"]')
        page.wait_for_selector('#play')
        layout()
        assert page.inner_text('#play')=='일시 정지'
        page.click('#play')
        assert page.inner_text('#play')=='자동 재생'
        page.click('nav .language')
        page.wait_for_selector('html[lang="en"] #play')
        layout()
        page.click('nav .language')
        page.wait_for_selector('html[lang="ko"] #play')
        page.click('.logo')
        page.wait_for_selector('#range')
        page.click('nav .language')
        page.wait_for_selector('html[lang="en"] #try')
        assert not errors,errors
        print(width,'PASS')
        page.close()
    browser.close()
