"""Process-private GDI installation and bitmap smoke test. No registry changes."""
import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import sys
from fontTools.ttLib import TTFont
from PIL import Image
g=c.windll.gdi32
H=c.c_void_p
def api(name,ret,*args):
    f=getattr(g,name)
    f.argtypes=args; f.restype=ret
    return f
dc=api('CreateCompatibleDC',H,H)(None)
select=api('SelectObject',H,H,H)
delete=api('DeleteObject',c.c_int,H)
create=api('CreateFontW',H,*([c.c_int]*13),w.LPCWSTR)
get=api('GetFontData',w.DWORD,H,w.DWORD,w.DWORD,H,w.DWORD)
out=api('TextOutW',c.c_int,H,c.c_int,c.c_int,w.LPCWSTR,c.c_int)
width,height=1560,756
class Info(c.Structure):
    _fields_=[('size',w.DWORD),('width',w.LONG),('height',w.LONG),('planes',w.WORD),
              ('bits',w.WORD),('rest',w.DWORD*6)]
info=Info(40,width,-height,1,32)
ptr=H()
bmp=api('CreateDIBSection',H,H,H,w.DWORD,H,H,w.DWORD)(dc,c.byref(info),0,c.byref(ptr),None,0)
old=select(dc,bmp)
folder=Path('.build');folder.mkdir(exist_ok=True)
variable='--variable' in sys.argv
for ext in (('ttf',) if variable else ('ttf','otf')):
    paths=sorted(Path('variable' if variable else 'docs/fonts').glob('*.'+ext),key=lambda f:TTFont(f)['OS/2'].usWeightClass)
    c.memset(ptr,255,width*height*4)
    added=[]
    try:
        for path in paths:
            src=str(path.resolve())
            assert g.AddFontResourceExW(src,16,None)>0,path
            added.append(src)
        for i,path in enumerate(paths):
            f=TTFont(path)
            family=f['name'].getDebugName(1)
            weight=f['OS/2'].usWeightClass
            for px,yy in [(44,4),(20,62),(16,91)]:
                hf=create(-px,0,0,0,weight,0,0,0,1,0,0,4,0,family)
                prev=select(dc,hf)
                tag=int.from_bytes(b'name','little')
                size=get(dc,tag,0,None,0)
                assert size==len(f.reader['name']),(family,size)
                buf=c.create_string_buffer(size)
                assert get(dc,tag,0,buf,size)==size and buf.raw==f.reader['name']
                s=(str(weight)+'   JIT STUDIO   JIT VAULT   JIT FORGE   Il1 O0' if px==44 else
                   'The quick brown fox jumps over the lazy dog.  0123456789   AV VA AW WA To Ta Te Yo Ya LT LY FA PA   S5 B8 Z2')
                assert out(dc,24,yy+i*126,s,len(s))
                select(dc,prev);delete(hf)
            print('GDI',path.name,'PASS')
        g.GdiFlush()
        im=Image.frombytes('RGB',(width,height),c.string_at(ptr,width*height*4),'raw','BGRX')
        assert im.getextrema()[0][0]<64
        im.save(folder/('GDI-'+('variable-' if variable else '')+ext+'.png'))
    finally:
        for src in added:assert g.RemoveFontResourceExW(src,16,None)
select(dc,old);delete(bmp);api('DeleteDC',c.c_int,H)(dc)

