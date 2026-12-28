"""Package the variable build and an independent offline type tester."""
from pathlib import Path
import zipfile,base64,hashlib,shutil

src=Path('variable')
dest=Path('.build')
dest.mkdir(exist_ok=True)
shutil.copyfile('OFL.txt',src/'OFL.txt')
shutil.copyfile(dest/'intermediate.png',src/'Intermediate.png')
def data(name,mime):
    return 'data:'+mime+';base64,'+base64.b64encode((src/name).read_bytes()).decode('ascii')
html=(src/'index.html').read_text(encoding='utf8')
css=(src/'jit-variable.css').read_text(encoding='utf8')
woff=data('JITSans-Variable.woff2','font/woff2')
css=css.replace('./JITSans-Variable.woff2',woff)
html=html.replace('<link rel="stylesheet" href="jit-variable.css">','<style>'+css+'</style>')
for name,mime in [('JITSans-Variable.ttf','font/ttf'),('JITSans-Variable.woff2','font/woff2'),('OFL.txt','text/plain')]:
    html=html.replace(f'href="{name}" download',f'href="{data(name,mime)}" download="{name}"')
html=html.replace('href="OFL.txt"','href="'+data('OFL.txt','text/plain')+'" download="OFL.txt"')
(dest/'JIT-Sans-Variable-Tester.html').write_bytes(html.encode('utf8'))
files=sorted(p for p in src.iterdir() if p.name!='SHA256SUMS.txt' and p.is_file())
manifest=src/'SHA256SUMS.txt'
manifest.write_bytes(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files).encode())
archive=dest/'JIT-Sans-Variable-0.2.0.zip'
with zipfile.ZipFile(archive,'w') as z:
    for p in files+[manifest]:
        z.writestr(zipfile.ZipInfo(p.name,(2026,12,27,0,0,0)),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for p in files:assert z.read(p.name)==p.read_bytes()
print('PASS',archive,archive.stat().st_size)

# Use the same navigation on both Pages views, keeping the offline kit independent.
site=Path('docs/variable')
site.mkdir(exist_ok=True)
for p in [src/'jit-variable.css',src/'JITSans-Variable.woff2',src/'JITSans-Variable.ttf',
          src/'OFL.txt',archive]:
    shutil.copyfile(p,site/p.name)
home=Path('docs/index.html').read_text(encoding='utf8')
nav=home[home.index('<nav>'):home.index('</nav>')+6]
nav=nav.replace('href="#','href="../index.html#').replace('href="variable/index.html"','href="./index.html" aria-current="page"')
nav=nav.replace('href="ko/index.html"','href="../ko/variable/index.html"')
page=(src/'index.html').read_text(encoding='utf8').replace('<!-- site-nav -->',nav)
page=page.replace('<!-- site-zip -->',f'<a href="{archive.name}" download>ZIP</a>')
page=page.replace('<div class="logo">','<a href="../index.html" class="logo">').replace('JIT STUDIO</div>','JIT STUDIO</a>')
page=page.replace('href="JITSans-Variable.ttf" download>Get TTF',f'href="{archive.name}" download>Get ZIP')
page=page.replace(f'href="{archive.name}" download>ZIP','href="JITSans-Variable.ttf" download>TTF')
page=page.replace('</style>', '@media(max-width:420px){nav{font-size:clamp(12px,3.4vw,14px)}}nav .language{font-weight:700;white-space:nowrap}</style>')
(site/'index.html').write_bytes(page.encode('utf8'))
