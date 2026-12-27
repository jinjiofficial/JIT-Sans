"""Render the actual variable TTF using FreeType and HarfBuzz."""
from pathlib import Path
from PIL import Image,ImageDraw
import freetype,uharfbuzz as hb
import numpy as np
src=Path('variable/JITSans-Variable.ttf')
font=hb.Font(hb.Face(src.read_bytes()))
face=freetype.Face(str(src))
out=Path('.build');out.mkdir(exist_ok=True)
paper='#f7f7f4'
black='#151515'
def label(x,y,text,size,weight=400,color=black):
    face.set_var_design_coords([weight])
    face.set_pixel_sizes(0,size)
    font.set_variations({'wght':weight})
    buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties()
    hb.shape(font,buf)
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        assert info.codepoint
        face.load_glyph(info.codepoint,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING)
        slot=face.glyph
        b=slot.bitmap
        if b.width:
            mask=Image.frombytes('L',(b.width,b.rows),bytes(b.buffer))
            l=round(x)+slot.bitmap_left;t=y-slot.bitmap_top
            im.paste(color,(l,t,l+b.width,t+b.rows),mask)
        x+=pos.x_advance*size/1200
    assert x<im.width,(x,text)
im=Image.new('RGB',(1560,1140),paper)
draw=ImageDraw.Draw(im)
label(66,74,'JIT STUDIO',30,720)
label(1104,74,'VARIABLE     /     V0.2.0',28,540)
draw.line((66,108,1494,108),black,2)
label(54,392,'JIT SANS',309,647)
label(66,490,'GEOMETRY. CLARITY. SIX.',32,465)
label(1188,490,'WGHT    300–900',30,542)
draw.rectangle((0,552,1560,1140),black)
for i,w in enumerate([300,435,550,647,775,900]):
    y=635+90*i
    label(68,y,str(w),30,520,'#bdbdbb')
    label(252,y,'Studio Six',76,w,paper)
    label(972,y,'0123456789',70,w,paper)
im.save('variable/Specimen.png')
im=Image.new('RGB',(1680,1670),paper)
for i,w in enumerate([325,472,581,647,758,874]):
    y=84+i*270
    label(36,y,str(w),34,550)
    label(184,y,'ABCDEFGHIJKLMNOPQRSTUVWXYZ',62,w)
    label(184,y+78,'abcdefghijklmnopqrstuvwxyz   0123456789',58,w)
    label(184,y+146,'AV VA AW WA  To Ta Te  Yo Ya LT LY FA PA    Il1 O0 S5 B8 Z2    £ € $ ¥  & @ Þ þ Æ ß',31,w)
    label(184,y+196,'The quick brown fox jumps over the lazy dog.    JIT STUDIO    JIT VAULT    JIT FORGE',24,w)
im.save(out/'intermediate.png')
