from src.design import outline, move
import pathops as sk
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.agl import UV2AGL
from fontTools.ttLib import TTFont
import sys, os, unicodedata as ud
os.environ['SOURCE_DATE_EPOCH']='1798329600'
OUT=Path('docs/fonts')
OUT.mkdir(parents=True,exist_ok=True)
STYLES={'Regular':(400,90),'Light':(300,60),'Medium':(500,111),
        'SemiBold':(600,132),'Bold':(700,150),'Black':(900,180)}
def gn(c):
    return UV2AGL.get(ord(c),'uni%04X'%ord(c)) if len(c)==1 else c
def features(g,stem):
    rules={}
    def group(a,b,k):
        for x in a:
            for y in b:
                if x in g and y in g: rules[x,y]=round(k*(1-(stem-90)*.0029))
    group('A','VWY',-70)
    group('VWY','A',-72)
    group('A','T',-62);group('T','A',-62)
    for ch in 'gjq':rules[ch,'j']=max(0,round((stem-90)*.84))
    group('A','OCGQU',-24);group('OCDG','A',-24)
    group('T','aegocqsuywzv',-78);group('T','mrnpij',-32)
    group('Y','aegocqs',-78);group('VW','aegocqs',-48)
    group('YVW','unrpm',-32)
    group('L','TYVW',-84);group('L','COGQ',-30)
    group('FP','A',-54);group('F','aeco',-30)
    group('PFTYWV','.,',-84);group('.,','TYVW',-72)
    group('KX','COGQeoac',-30);group('OCGD','VYWXT',-30)
    group('VYTW','OCGQ',-30);group('vwy','.,',-51)
    group('rvwy','aeogc',-15);group('k','oeac',-21)
    group('r','.,',-54);group('J','A',-18)
    group('T','J',-36);group('I','T',-12)
    group('1','1',-21);group('7','4',-48)
    f='languagesystem DFLT dflt; languagesystem latn dflt;\nfeature kern {\n'
    for (x,y),k in rules.items():
        if k:f+=f'pos {gn(x)} {gn(y)} {k};\n'
    f+='} kern;\nfeature tnum {\n'
    for c in '0123456789': f+=f'sub {gn(c)} by {gn(c)}.tf;\n'
    return f+'} tnum;'
def build(style,tt=True):
    weight,stem=STYLES[style]
    raw=outline(stem)
    g={gn(c):p for c,p in raw.items()}
    if '.notdef' not in g:g['.notdef']=raw['0']
    cmap={ord(c):gn(c) for c in raw if len(c)==1}
    order=['.notdef']+sorted(set(g)-{'.notdef'})
    tw=max(raw[c][1] for c in '0123456789')
    for c in '0123456789':
        n=gn(c)+'.tf';p,w=raw[c];g[n]=move(p,round((tw-w)/2)),tw;order.append(n)
    fb=FontBuilder(1200,isTTF=tt)
    fb.setupGlyphOrder(order);fb.setupCharacterMap(cmap)
    metrics={}; glyphs={}
    for key in order:
        p,w=g[key]
        p=sk.simplify(p,clockwise=tt)
        metrics[key]=(w,round(p.bounds[0]) if len(p) else 0)
        if tt:
            pen=TTGlyphPen(None)
            p.draw(Cu2QuPen(pen,0.65))
            glyph=pen.glyph()
            # Remove zero-length straight segments introduced by integer rounding.
            start=0
            for i,end in enumerate(glyph.endPtsOfContours):
                for j in range(end,start,-1):
                    if glyph.flags[j]&glyph.flags[j-1]&1 and glyph.coordinates[j]==glyph.coordinates[j-1]:
                        del glyph.coordinates[j]
                        del glyph.flags[j]
                        for n in range(i,len(glyph.endPtsOfContours)):glyph.endPtsOfContours[n]-=1
                start=glyph.endPtsOfContours[i]+1
            glyphs[key]=glyph
        else:
            pen=T2CharStringPen(w,None)
            p.draw(pen);glyphs[key]=pen.getCharString()
    fam='JIT Sans'
    ps='JITSans-'+style
    full=fam+' '+style
    bold=weight==700
    linked=weight in (400,700)
    notice='Copyright (c) 2026 JIT STUDIO'
    if tt:
        from fontTools.ttLib import newTable
        from fontTools.ttLib.tables.ttProgram import Program
        fb.setupGlyf(glyphs)
        prep=fb.font['prep']=newTable('prep')
        prep.program=Program()
        prep.program.fromBytecode(bytes.fromhex('B8 01 FF 85 B0 04 8D'))
        fb.font['maxp'].maxStackElements=1
    else:fb.setupCFF(ps,dict(FullName=full,FamilyName=fam,Weight=style,version='0.100',Notice=notice),glyphs,{})
    fb.setupHorizontalMetrics(metrics);fb.setupHorizontalHeader(ascent=1140,descent=-324,lineGap=0)
    fb.setupNameTable(dict(familyName=fam if linked else full,styleName=style if linked else 'Regular',
        typographicFamily=fam,typographicSubfamily=style,fullName=full,psName=ps,
        uniqueFontIdentifier='0.100;JITS;'+ps,version='Version 0.100; JIT Sans 0.1.0',manufacturer='JIT STUDIO',
        designer='JIT STUDIO',description='GEOMETRY. CLARITY. SIX.',copyright=notice,
        licenseDescription='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',
        licenseInfoURL='https://openfontlicense.org'),mac=False)
    fb.setupOS2(version=4,ulCodePageRange1=1,ulCodePageRange2=0,usWeightClass=weight,fsType=0,achVendID='JITS',fsSelection=128+(32 if bold else 64),
        sTypoAscender=1140,sTypoDescender=-324,sTypoLineGap=0,usWinAscent=1140,usWinDescent=324,sxHeight=600,sCapHeight=840)
    fb.setupPost(underlinePosition=-138,underlineThickness=72)
    fb.setupHead(unitsPerEm=1200,fontRevision=.1,macStyle=int(bold),created=3881174400,modified=3881174400)
    addOpenTypeFeaturesFromString(fb.font,features(raw,stem))
    dest=OUT/(ps+('.ttf' if tt else '.otf'))
    fb.save(dest)
    if tt:
        font=TTFont(dest,recalcTimestamp=False);font.flavor='woff2';font.save(dest.with_suffix('.woff2'))
    print(dest,len(cmap))
if __name__=='__main__':
    for name in sys.argv[1:] or STYLES:
        build(name);build(name,False)

