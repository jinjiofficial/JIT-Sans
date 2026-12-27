"""Run the offline specimen with the actual WOFF2 through Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
out=Path('.build')
out.mkdir(exist_ok=True)
with sync_playwright() as api:
    browser=api.chromium.launch(channel=os.getenv('CHANNEL','chrome'))
    for width in (1440,390,320):
        page=browser.new_page(viewport={'width':width,'height':960},reduced_motion='no-preference')
        page.on('pageerror',lambda err: print(err))
        page.goto(os.getenv('JIT_SITE',Path('docs/index.html').resolve().as_uri()),wait_until='networkidle')
        page.get_by_role('link',name='Variable',exact=True).click()
        page.wait_for_load_state('networkidle')
        assert page.locator('nav [aria-current=page]').inner_text()=='Variable'
        assert page.inner_text('#play')=='Pause'
        start=int(page.input_value('#weight'))
        page.wait_for_function("v=>Math.abs(document.querySelector('#weight').value-v)>20",arg=start,timeout=5000)
        page.locator('#weight').press('Home')
        assert page.inner_text('#play')=='Animate' and page.input_value('#weight')=='300'
        page.click('#reset')
        assert page.evaluate('[...document.fonts].map(f=>[f.status,f.weight])')==[['loaded','300 900']]
        page.screenshot(path=out/f'variable-{width}.png',full_page=True)
        data=page.evaluate("""()=>{
          let a=[],el=document.querySelector('h1'),canvas=document.createElement('canvas');
          canvas.width=300; canvas.height=140;
          let c=canvas.getContext('2d',{willReadFrequently:true});
          for(let w of [300,350,400,500,600,625,647,675,700,800,900]){
            choose(w);
            if(getComputedStyle(el).fontWeight!=String(w)||document.documentElement.scrollWidth>innerWidth+1)throw new Error('layout '+w);
            c.clearRect(0,0,300,140);
            c.font=w+' 140px "JIT Sans Variable"';
            c.fillText('H6',6,112);
            let d=c.getImageData(0,0,300,140).data,sum=0;
            for(let i=3;i<d.length;i+=4)sum+=d[i];
            a.push(sum)
          }return a
        }""")
        assert all(a<b for a,b in zip(data,data[1:])),data
        page.click('#play')
        page.wait_for_function("document.querySelector('#weight').value<880")
        page.click('#play')
        page.fill('#sample','JIT FORGE 647')
        page.check('#tabular')
        page.click('#theme')
        page.click('#reset')
        assert page.input_value('#weight')=='647'
        print(width,'PASS',data)
        page.get_by_role('link',name='Weights',exact=True).click()
        page.wait_for_url('**/index.html#weights')
        page.close()
    page=browser.new_page(reduced_motion='reduce')
    page.goto(Path('variable/index.html').resolve().as_uri())
    assert page.inner_text('#play')=='Animate'
    page.click('#play')
    assert page.inner_text('#play')=='Pause'
    page.close()
    browser.close()


