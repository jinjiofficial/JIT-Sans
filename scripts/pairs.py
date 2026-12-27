"""Check shaped Latin pair clearance on sampled TrueType geometry."""
from check import OUT,STYLES,TTFont,hb,Rings,shape
from shapely.affinity import translate
from functools import reduce
from itertools import product
from string import ascii_letters,digits
chars=ascii_letters+digits+'.,:;!?-'
for style in STYLES:
    path=OUT/f'JITSans-{style}.ttf'
    f=TTFont(path)
    font=hb.Font(hb.Face(path.read_bytes()))
    gs=f.getGlyphSet()
    paths={}
    for ch in chars:
        p=Rings()
        gs[f.getBestCmap()[ord(ch)]].draw(p)
        paths[ch]=reduce(lambda a,b:a.symmetric_difference(b),p.rings)
    for a,b in product(chars,chars):
        w=shape(font,a+b)[0]
        if paths[a].bounds[2]+9 < w+paths[b].bounds[0]:continue
        gap=paths[a].distance(translate(paths[b],xoff=w))
        assert gap>=9,(style,a+b,gap)
    print(style,len(chars)**2,'pairs PASS')
