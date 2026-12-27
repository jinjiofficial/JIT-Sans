"""Generate offline site assets, specimen sheets, and the installable kit."""
import sys, json, zipfile, hashlib, shutil, unicodedata
from pathlib import Path
sys.path.insert(0,'.')
from build import OUT, STYLES, TTFont, outline
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image,ImageDraw
import uharfbuzz as hb
import freetype
from functools import lru_cache
@lru_cache(None)
def faces(style):
    path=OUT/f'JITSans-{style}.ttf'
    return hb.Font(hb.Face(path.read_bytes())),freetype.Face(str(path))

web=Path('docs')
proof=Path('specimens')
proof.mkdir(exist_ok=True)
styles=sorted(STYLES,key=STYLES.get)
codes=sorted(TTFont(OUT/'JITSans-Regular.ttf').getBestCmap())
data=[[i,unicodedata.name(chr(i),'')] for i in codes]
(web/'data.js').write_text('const codes='+json.dumps(data)+', cuts='+json.dumps({s:STYLES[s][0] for s in styles})+';\n',encoding='utf8')
(web/'jit-sans.css').write_text(''.join(
    "@font-face{font-family:'JIT Sans';font-style:normal;font-weight:%s;font-display:swap;src:url('fonts/JITSans-%s.woff2') format('woff2')}\n"%(STYLES[s][0],s)
    for s in styles),encoding='utf8')
shutil.copyfile('OFL.txt',web/'OFL.txt')
p=outline(90)['6'][0]
pen=SVGPathPen(None,ntos=lambda x:str(round(x,2)))
p.draw(pen)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-72 -72 864 984">',
     '<defs><pattern id="grid" width="72" height="72" patternUnits="userSpaceOnUse"><path d="M72 0H0V72" stroke="#494949" fill="none" stroke-width="2"/></pattern></defs>',
     '<rect x="-72" y="-72" width="864" height="984" fill="url(#grid)"/>',
     '<g transform="translate(0 840) scale(1 -1)" stroke="#fafafa" stroke-width="2.4">',
     '<path fill="#303030" d="'+pen.getCommands()+'"/>']
for op,pts in p.segments:
    if not pts:continue
    if op=='curveTo':
        for a,b in [(prev,pts[0]),(pts[2],pts[1])]:
            svg.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#aaa"/><circle cx="{b[0]}" cy="{b[1]}" r="6" fill="#111"/>')
    x,y=prev=pts[-1]
    svg.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" fill="#fff"/>')
(web/'six.svg').write_text(''.join(svg)+'</g></svg>',encoding='utf8')
def start(w,h):
    global im,d
    im=Image.new('RGB',(w,h),'#f5f5f2')
    d=ImageDraw.Draw(im)
def label(x,y,text,px,style='Regular',color='#151515',anchor='ls',width=0,tab=False):
    font,face=faces(style)
    buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties()
    hb.shape(font,buf,{'tnum':tab})
    units=sum(pos.x_advance for pos in buf.glyph_positions)
    if width and units:px=min(px,int(width*1200/units))
    face.set_pixel_sizes(0,px)
    x-={'ls':0,'rs':1,'ms':.5}[anchor]*units*px/1200
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        face.load_glyph(info.codepoint,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING)
        slot=face.glyph
        b=slot.bitmap
        if b.width:
            mask=Image.frombytes('L',(b.width,b.rows),bytes(b.buffer))
            im.paste(color,(round(x)+slot.bitmap_left,y-slot.bitmap_top,round(x)+slot.bitmap_left+b.width,y-slot.bitmap_top+b.rows),mask)
        x+=pos.x_advance*px/1200
start(1680,1344)
label(72,78,'JIT STUDIO',30,'Bold')
label(1608,78,'TYPE SPECIMEN     /     V0.1.0',24,'Medium',anchor='rs')
d.line((72,114,1608,114),'#111',2)
label(60,426,'JIT SANS',390,'Medium',width=1560)
label(72,519,'GEOMETRY. CLARITY. SIX.',40)
label(1608,519,'225 CHARACTERS     /     6 WEIGHTS',24,'Medium',anchor='rs')
d.rectangle((0,588,1680,1344),'#151515')
for i,s in enumerate(styles):
    y=690+i*114
    if i:d.line((72,y-80,1608,y-80),'#484848')
    label(72,y,str(STYLES[s][0]),24,'Medium','#bababa',tab=True)
    label(165,y,s,26,'Medium','#eee')
    label(420,y,'Studio Six',84,s,'#fafafa')
    label(1608,y,'0123456789',72,s,'#fafafa','rs')
im.save(proof/'JIT-Sans.png')
for style in styles:
    start(1920,2388)
    label(54,90,'JIT Sans   /   '+style,60,style)
    label(1866,90,'225 MAPPINGS    +    10 TABULAR FIGURES',24,'Medium',anchor='rs')
    for i,c in enumerate(codes):
        x=60+i%15*120
        y=144+i//15*138
        d.rectangle((x,y,x+120,y+138),outline='#c8c8c8')
        label(x+60,y+88,chr(c) if c not in (32,160,173) else {32:'SPACE',160:'NBSP',173:'SHY'}[c],
              74 if c not in (32,160,173) else 21,style,anchor='ms',width=110)
        label(x+60,y+122,'U+%04X'%c,15,'Medium','#555','ms')
    label(60,2322,'tnum',33,'Medium')
    label(330,2322,'0 1 2 3 4 5 6 7 8 9',66,style,tab=True)
    label(1860,2322,'JIT STUDIO     /     0.1.0',24,'Medium',anchor='rs')
    im.save(proof/f'Glyphs-{style}.png')
start(1680,1140)
for i,s in enumerate(styles):
    y=69+180*i
    label(60,y,s,24,'Medium')
    label(300,y,'AV VA AW WA To Ta Te Yo Ya LT LY FA PA',49,s,width=1300)
    label(300,y+60,'JIT STUDIO   JIT VAULT   JIT FORGE   Il1 O0 S5 B8 Z2',40,s,width=1300)
    label(300,y+110,'The quick brown fox jumps over the lazy dog. 0123456789',26,s)
    d.line((60,y+132,1620,y+132),'#999')
im.save(proof/'Proof.png')
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def pack(dest,pairs):
    with zipfile.ZipFile(dest,'w') as z:
        for name,p in pairs:
            entry=zipfile.ZipInfo(name,(2026,12,27,0,0,0))
            entry.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(entry,p.read_bytes())
files=sorted(OUT.glob('JITSans-*.*'))
(web/'SHA256SUMS.txt').write_text(''.join(f'{digest(p)}  fonts/{p.name}\n' for p in files),encoding='utf8',newline='\n')
pack(web/'JIT-Sans-0.1.0.zip',[(str(p.relative_to(web).as_posix()),p) for p in files+
    [web/'jit-sans.css',web/'SHA256SUMS.txt',web/'OFL.txt']]+[('INSTALL.md',Path('INSTALL.md'))])

