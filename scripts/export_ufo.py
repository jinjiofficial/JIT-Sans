"""Export independent editable UFO3 snapshots with cubic paths and feature code."""
import sys,zipfile
from pathlib import Path
sys.path.insert(0,'.')
from ufoLib2 import Font
from build import STYLES,gn,outline,features,move,sk
from fontTools.ufoLib import UFOFileStructure

dest=Path('sources')
dest.mkdir(exist_ok=True)
tmp=Path('.build')
tmp.mkdir(exist_ok=True)
for style,(weight,stem) in STYLES.items():
    raw=outline(stem)
    ufo=Font()
    info=ufo.info
    info.familyName='JIT Sans'
    info.styleName=style
    info.unitsPerEm=1200
    info.descender=-324
    info.ascender=1140
    info.capHeight=840
    info.xHeight=600
    info.openTypeOS2WeightClass=weight
    info.openTypeNameManufacturer='JIT STUDIO'
    info.copyright='Copyright (c) 2026 JIT STUDIO'
    info.openTypeNameLicense='SIL Open Font License, Version 1.1'
    info.versionMajor,info.versionMinor=0,100
    ufo.features.text=features(raw,stem)
    tw=max(raw[c][1] for c in '0123456789')
    for c in '0123456789':
        p,w=raw[c]
        raw[gn(c)+'.tf']=move(p,round((tw-w)/2)),tw
    for c,(p,w) in raw.items():
        glyph=ufo.newGlyph(gn(c))
        glyph.width=w
        if len(c)==1:glyph.unicodes=[ord(c)]
        sk.simplify(p,clockwise=False).draw(glyph.getPen())
    ufo.glyphOrder=['.notdef']+sorted(set(ufo.keys())-{'.notdef'})
    filename='JITSans-'+style+'.ufoz'
    ufo.save(tmp/filename,structure=UFOFileStructure.ZIP,overwrite=True)
    with zipfile.ZipFile(tmp/filename) as src,zipfile.ZipFile(dest/filename,'w') as z:
        for name in sorted(src.namelist()):
            if name.endswith('/'):continue
            zi=zipfile.ZipInfo(name,(2026,12,27,0,0,0))
            z.writestr(zi,src.read(name),compress_type=zipfile.ZIP_DEFLATED)
    with Font.open(dest/filename,lazy=False) as check:
        assert len(check)==236 and check.info.unitsPerEm==1200
        assert sum(len(g.unicodes) for g in check)==225
    print(filename,'PASS')
