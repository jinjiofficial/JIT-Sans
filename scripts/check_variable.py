"""Check the actual exported font. Vectorized gvar validation at 601 positions."""
import sys
sys.path.insert(0,'.')
from variable import *
import shapely as geom
from check import shape, hb, ots
from fontTools.varLib.models import supportScalar
from fontTools.varLib.instancer import instantiateVariableFont
from io import BytesIO

weights=range(300,901)
def positions(f):
    from fontTools.varLib.models import normalizeValue,piecewiseLinearMap
    from fontTools.misc.fixedTools import floatToFixedToFloat
    def grid(v):return floatToFixedToFloat(v,14)
    table=f['avar'].segments['wght']
    return [{'wght':grid(piecewiseLinearMap(grid(normalizeValue(w,(300,400,900))),table))} for w in weights]
def path_samples(coords,flags):
    # TTGlyphPen output uses explicit on-curves; sample each Bezier 12 times.
    assert flags[0]&1
    segs=[]
    coords=np.concatenate([coords,coords[:,:1]],axis=1)
    t=np.arange(12)[None,:,None]/12
    for i,flag in enumerate(flags):
        if not flag&1:continue
        a=coords[:,i:i+1]
        if flags[(i+1)%len(flags)]&1:segs.append(a)
        else:
            assert flags[(i+2)%len(flags)]&1
            b=coords[:,i+1:i+2]
            c=coords[:,i+2:i+3]
            segs.append((1-t)**2*a+2*t*(1-t)*b+t*t*c)
    return np.concatenate(segs,axis=1)

def scan(f):
    axis=positions(f)
    errors=[]
    for k in f.getGlyphOrder():
        gl=f['glyf'][k]
        if not gl.numberOfContours:continue
        coords=np.broadcast_to(np.asarray(gl.coordinates,dtype=float),(len(axis),len(gl.coordinates),2)).copy()
        for delta in f['gvar'].variations[k]:
            scale=np.array([supportScalar(a,delta.axes) for a in axis])
            coords+=scale[:,None,None]*np.array(delta.coordinates[:-4])[None,:,:]
        assert np.max(np.abs(np.diff(coords,axis=0)))<1.5,k
        if k=='thorn':assert np.all(coords[:,:,1].max(axis=1)==876)
        rings=[]
        first=0
        for j,end in enumerate(gl.endPtsOfContours):
            points=path_samples(coords[:,first:end+1],gl.flags[first:end+1])
            first=end+1
            rings.append(geom.polygons(points))
        for i,p in enumerate(rings):
            valid=geom.is_valid(p)&(geom.area(p)>3)
            bounds=geom.boundary(p)
            depth=np.zeros(len(axis),dtype=int)
            for j,r in enumerate(rings):
                if i==j:continue
                depth+=geom.contains(r,p)
                valid &= ~geom.intersects(bounds,geom.boundary(r))
            valid &= geom.is_ccw(geom.get_exterior_ring(p))==(depth%2==1)
            if not valid.all():
                idx=np.where(~valid)[0]
                errors.append((k,i,len(idx),weights[idx[0]],geom.is_valid_reason(p[idx[0]])))
    assert not errors,errors[:25]
    print('PASS 601 positions, 236 glyph slots, contour validity, direction, clearance and point travel')

def run():
    original=inputs()
    binaries=[]
    for ext in ('ttf','woff2'):
        src=TARGET/('JITSans-Variable.'+ext)
        ots.sanitize(str(src),check=True,capture_output=True)
        f=TTFont(src)
        assert f.getBestCmap()==original[1].getBestCmap()
        assert len(f.getGlyphOrder())==236
        a,=f['fvar'].axes
        assert (a.axisTag,a.minValue,a.defaultValue,a.maxValue)==('wght',300,400,900)
        assert [int(i.coordinates['wght']) for i in f['fvar'].instances]==WEIGHTS
        assert all(t in f for t in ('STAT','HVAR','gvar','GPOS','GSUB','GDEF'))
        f.flavor=None
        b=BytesIO();f.save(b)
        h=hb.Font(hb.Face(b.getvalue()))
        for w in weights:
            h.set_variations({'wght':w})
            if w in WEIGHTS:
                metrics=original[WEIGHTS.index(w)]['hmtx']
                for gid,k in enumerate(f.getGlyphOrder()):
                    assert h.get_glyph_h_advance(gid)==metrics[k][0],(w,k)
            assert len(set(shape(h,'0123456789',tnum=True)))==1
            assert len(set(shape(h,'0123456789')))>1
            for s in 'AV VA AW WA To Ta Te Yo Ya LT LY FA PA'.split():
                assert sum(shape(h,s))<sum(shape(h,s,kern=False)),(w,s)
            for s in ['JIT STUDIO  JIT VAULT  JIT FORGE','The quick brown fox jumps over the lazy dog. Il1 O0 S5 B8 Z2']:
                shape(h,s)
        print('PASS',ext,'OTS, maps, axes, HarfBuzz at all 601 integer weights')
        binaries.append(f)
    for table in ['glyf','gvar','HVAR','GPOS','GSUB']:
        a,b=binaries
        if table=='glyf':
            for k in a.getGlyphOrder():
                assert a['glyf'][k].getCoordinates(a['glyf'])==b['glyf'][k].getCoordinates(b['glyf']),k
        else:assert a.getTableData(table)==b.getTableData(table),table
    print('PASS equivalent TTF and WOFF2 geometry and layout')
    f=binaries[0]
    for w,orig in zip(WEIGHTS,original):
        inst=instantiateVariableFont(f,{'wght':w})
        assert all(inst['hmtx'][k][0]==orig['hmtx'][k][0] for k in f.getGlyphOrder()),w
    print('PASS all six master advance widths')
    scan(f)
if __name__=='__main__':run()
