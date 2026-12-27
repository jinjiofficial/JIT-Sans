"""Inspect every shipped binary, including outlines after quantisation."""
from pathlib import Path
from io import BytesIO
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely.validation import explain_validity
import uharfbuzz as hb
import ots
import sys
sys.path.insert(0,'.')
from build import STYLES,OUT

class Rings(BasePen):
    def __init__(self):
        super().__init__(None)
        self.rings=[]
    def _moveTo(self,p):self.nodes=[p]
    def _lineTo(self,p):self.nodes.append(p)
    def _curveToOne(self,p,q,r):
        a=self.nodes[-1]
        for i in range(1,25):
            t=i/24
            b=1-t
            self.nodes.append(tuple(b**3*A+3*b*b*t*B+3*b*t*t*C+t**3*D for A,B,C,D in zip(a,p,q,r)))
    def _endPath(self):raise ValueError('open contour')
    def _closePath(self):self.rings.append(Polygon(self.nodes))

def shape(font,s,**features):
    buf=hb.Buffer();buf.add_str(s);buf.guess_segment_properties()
    hb.shape(font,buf,features)
    assert all(i.codepoint for i in buf.glyph_infos)
    return [p.x_advance for p in buf.glyph_positions]

def test():
    bad=[]
    seen=set()
    cmap=None
    for file in sorted(OUT.glob('JITSans-*.*')):
        ots.sanitize(str(file),check=True,capture_output=True)
        f=TTFont(file,checkChecksums=2)
        style=f['name'].getDebugName(17)
        weight=STYLES[style][0]
        assert f['OS/2'].usWeightClass==weight
        assert (f['head'].unitsPerEm,f['OS/2'].sCapHeight,f['OS/2'].sxHeight)==(1200,840,600)
        if 'CFF ' in f:assert abs(f['CFF '].cff.topDictIndex[0].FontMatrix[0]-1/1200)<1e-9
        assert bool(f['head'].macStyle&1)==(weight==700)
        assert bool(f['OS/2'].fsSelection&32)==(weight==700)
        key=file.suffix,f['name'].getDebugName(6)
        assert key not in seen
        seen.add(key)
        if not cmap:cmap=f.getBestCmap()
        assert cmap==f.getBestCmap()
        assert all(c in cmap for c in [*range(32,127),*range(160,256)])
        assert set(bytes(range(32,256)).decode('cp1252','ignore'))-set(map(chr,cmap))=={'\x7f'}
        assert f['head'].yMax<=1140 and f['head'].yMin>=-324
        f.flavor=None
        stream=BytesIO();f.save(stream)
        font=hb.Font(hb.Face(stream.getvalue()))
        for s in ('AV VA AW WA To Ta Te Yo Ya LT LY FA PA').split():
            assert sum(shape(font,s))<sum(shape(font,s,kern=False)),(file,s)
        for s in ['JIT STUDIO','JIT VAULT','JIT FORGE','The quick brown fox jumps over the lazy dog.','Il1 O0 S5 B8 Z2']:
            shape(font,s)
        assert len(set(shape(font,'0123456789')))>1
        assert len(set(shape(font,'0123456789',tnum=True)))==1
        gs=f.getGlyphSet()
        for k in gs.keys():
            pen=Rings()
            gs[k].draw(pen)
            if not pen.rings:assert k in [cmap[32],cmap[160]]
            for i,r in enumerate(pen.rings):
                issue=None
                if not r.is_valid:issue=explain_validity(r)
                elif r.area<3:issue='sliver'
                elif any(r.boundary.intersects(s.boundary) for s in pen.rings[:i]):issue='crossing'
                else:
                    depth=sum(s.contains(r) for j,s in enumerate(pen.rings) if i!=j)
                    if r.exterior.is_ccw != bool((depth+('CFF ' in f))%2):issue='winding'
                if issue:bad.append((file.name,k,i,issue))
        print(file.name,len(gs.keys()),'glyphs',len(cmap),'mappings')
    for item in bad:print(*item)
    assert len(seen)==18 and not bad,len(bad)
    print('PASS: OTS, metadata, coverage, HarfBuzz, sampled contours')
if __name__=='__main__':test()

