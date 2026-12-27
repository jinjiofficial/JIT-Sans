"""Build the JIT Sans Variable weight axis from the six original static cuts."""
import itertools,math,sys
from pathlib import Path
import numpy as np
from build import STYLES,OUT,TTFont
from fontTools.pens.basePen import BasePen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.designspaceLib import DesignSpaceDocument
from fontTools import varLib
from fontTools.otlLib.builder import buildStatTable

STYLES_SORTED=sorted(STYLES,key=STYLES.get)
WEIGHTS=[STYLES[s][0] for s in STYLES_SORTED]
TARGET=Path('variable')
def inputs():
    return [TTFont(OUT/f'JITSans-{style}.ttf',recalcTimestamp=False) for style in STYLES_SORTED]

class Paths(BasePen):
    def __init__(self):
        super().__init__(None)
        self.contours=[]
    def _moveTo(self,p):
        self.p=self.first=p
        self.parts=[]
    def _lineTo(self,p):
        if p!=self.p:self.parts.append([self.p,p])
        self.p=p
    def _qCurveToOne(self,c,p):
        if self.p==c or p==c:self._lineTo(p)
        elif p!=self.p:
            self.parts.append([self.p,c,p])
            self.p=p
    def _closePath(self):
        self._lineTo(self.first)
        self.contours.append(Loop(self.parts))

class Loop:
    def __init__(self,parts):
        self.parts=parts
        # Sample each exact quadratic, using the curve's arc distance as parameter.
        t=np.linspace(0,1,41)[:,None]
        pts=[]
        for part in parts:
            if len(part)==2:pts.append([part[0]])
            else:
                a,b,c=part
                pts.append(((1-t)**2*a+2*t*(1-t)*b+t*t*c)[:-1])
        self.idx=np.r_[0,np.cumsum(list(map(len,pts)))[:-1]]
        self.xy=np.vstack(pts+[pts[0][:1]]).astype(float)
        diff=np.diff(self.xy,axis=0)
        self.dist=np.r_[0,np.cumsum(np.linalg.norm(diff,axis=1))]
        self.dist/=self.dist[-1]
        self.center=(self.xy.max(axis=0)+self.xy.min(axis=0))/2
        self.area=np.sum((self.xy[:-1,0]+self.xy[1:,0])*diff[:,1]/2)
        self.nodes=self.xy[self.idx]
        self.pos=self.dist[self.idx]
        prev=self.nodes-np.array([p[-2] for p in parts[-1:]+parts[:-1]])
        nxt=np.array([p[1] for p in parts])-self.nodes
        self.turn=np.arctan2(prev[:,0]*nxt[:,1]-prev[:,1]*nxt[:,0],(prev*nxt).sum(axis=1))

    def sample(self,x):
        return np.stack([np.interp(np.mod(x,1),self.dist,v) for v in self.xy.T],axis=-1)

def loops(f,k):
    pen=Paths()
    f['glyf'][k].draw(pen,f['glyf'])
    return pen.contours

def aligned(fs,k):
    shapes=[loops(f,k) for f in fs]
    ref=shapes[1]
    def cost(order):
        return sum(np.sum((a.center-b.center)**2)+4e4*abs(math.log(abs(a.area/b.area)))+
                   (1e8 if a.area*b.area<0 else 0) for a,b in zip(ref,order))
    for shape in shapes:
        assert len(shape)==len(ref)
        shape[:]=min(itertools.permutations(shape),key=cost)
    return zip(*shapes)




def polygon(nodes):
    return Loop([[tuple(a),tuple(b)] for a,b in zip(nodes,nodes[1:]+nodes[:1])])

def prepare(k,index,row):
    row=list(row)
    if k=="thorn" and index==0:
        # Restore the ascender lost at a coincident edge in three static cuts.
        for j,a in enumerate(row):
            if a.xy[:,1].max()<800:
                row[j]=Loop([[(x,876 if y==600 and x<240 else y) for x,y in part] for part in a.parts])
    if index==0 and k in ['K','AE']:
        nodes=list(row[0].nodes)
        # Light: join the diagonals directly, remove the overlapping spur.
        if k=='K':nodes[9:11]=[(262,443)]
        else:nodes[14:16]=[(250,222)]
        row[0]=polygon(nodes)
    if k=='currency' and index==1:
        # Keep a circular counter clear of the four external rays.
        ref=row[1]
        center=row[0].center
        row[0]=Loop([[tuple(center+(pt-ref.center)*(221/208)) for pt in part] for part in ref.parts])
    return row

def try_direct(row):
    # Match whole segments if the exact same sequence is available.
    ref=row[1]
    out=[]
    for a in row:
        if len(a.parts)!=len(ref.parts):return None
        costs=[]
        for offset in range(len(a.parts)):
            parts=a.parts[offset:]+a.parts[:offset]
            if list(map(len,parts))!=list(map(len,ref.parts)):continue
            angle=np.roll(a.turn,-offset)-ref.turn
            dist=np.roll(a.nodes,-offset,axis=0)-ref.nodes
            costs.append((np.mean(dist**2)+4000*np.mean(angle**2),offset))
        if not costs:return None
        _,offset=min(costs)
        if max(abs(np.roll(a.turn,-offset)-ref.turn))>1.3:return None
        out.append(a.parts[offset:]+a.parts[:offset])
    return out

def anchors(row,k,index):
    # Pick matching structural corners. Ignore rounding noise on tangent joins.
    for threshold in (.29,.4,.58,.7,.84,.96,1.08):
        sets=[np.where(abs(a.turn)>threshold)[0] for a in row]
        if k=='m':
            sets=[np.delete(s,[4,5]) if len(s)==13 and j<3 else s for j,s in enumerate(sets)]
        if k=='g':
            sets=[s[a.nodes[s,1]!=0] for a,s in zip(row,sets)]
        if k=='braceleft' and threshold<.7:sets[2]=np.delete(sets[2],3)
        if k=='at' and index==0 and threshold>.85:
            sets[0]=np.delete(sets[0],[6,7])
        if len(set(map(len,sets)))==1:break
    else:raise ValueError((k,index,list(map(len,sets))))
    ref=row[1]
    if not len(sets[0]):
        # Smooth loops start on corresponding axes.
        return np.array([[a.dist[np.argmax(a.xy[:,1])]] for a in row])
    result=[]
    for a,s in zip(row,sets):
        def cost(idx):
            return np.mean((a.nodes[idx]-ref.nodes[sets[1]])**2)+5000*np.mean((a.turn[idx]-ref.turn[sets[1]])**2)
        chosen=min((np.roll(s,i) for i in range(len(s))),key=cost)
        points=a.pos[chosen]
        result.append(points+(points<points[0]))
    return np.array(result)

def convert(row,k,index):
    exact=try_direct(row)
    if exact:return exact
    cuts=anchors(row,k,index)
    cuts=np.column_stack((cuts,cuts[:,0]+1))
    output=[[] for _ in row]
    # Fit each corresponding span with the same quadratic subdivision.
    # Interval endpoints are structural landmarks, not uniform samples of a glyph.
    ts=np.linspace(0,1,17)
    t=ts[None,:,None]
    b=2*t*(1-t)
    def fit(starts,ends,depth=0):
        pts=np.stack([a.sample(x+ts*(y-x)) for a,x,y in zip(row,starts,ends)])
        left=pts[:,:1];right=pts[:,-1:]
        delta=pts-left*(1-t)-right*t
        control=np.sum(delta*b,axis=1,keepdims=True)/np.sum(b*b)
        bend=np.max(np.linalg.norm(delta,axis=2))
        error=np.max(np.linalg.norm(delta-b*control,axis=2))
        if error>.65 and depth<10 and np.min(np.linalg.norm(left-right,axis=2))>5:
            mid=(starts+ends)/2
            fit(starts,mid,depth+1);fit(mid,ends,depth+1)
        else:
            for i,s in enumerate(output):
                part=[tuple(left[i,0]),tuple(right[i,0])]
                if bend>.53:part.insert(1,tuple(((left+right)*.5+control)[i,0]))
                s.append(part)
    for a,bound in zip(cuts.T,cuts.T[1:]):
        if len(cuts[0])==2:
            for j in range(4):fit(a+j*.25,a+(j+1)*.25)
        else:fit(a,bound)
    return output

def match(fs):
    for k in fs[0].getGlyphOrder():
        pens=[TTGlyphPen(None) for f in fs]
        for i,row in enumerate(aligned(fs,k)):
            for pen,parts in zip(pens,convert(prepare(k,i,row),k,i)):
                parts[-1][-1]=parts[0][0];pen.moveTo(parts[0][0])
                for p in parts:
                    if len(p)==2:pen.lineTo(p[-1])
                    else:pen.qCurveTo(p[1],p[2])
                pen.closePath()
        glyphs=[pen.glyph() for pen in pens]
        assert len(set(bytes(g.flags) for g in glyphs))==1,k
        for f,g in zip(fs,glyphs):
            g.recalcBounds(f['glyf'])
            f['glyf'][k]=g
            f['hmtx'][k]=(f['hmtx'][k][0],g.xMin)



def local_deltas(vf,masters):
    """One triangular support per non-default master avoids rounding drift
    from combining several overlapping, integer-quantized tuple deltas."""
    from fontTools.ttLib.tables.TupleVariation import TupleVariation
    from fontTools.varLib.builder import buildVarData,buildVarRegionList,buildVarStore
    axis=[-1,0,.25,.5,.75,1]
    supports=[dict(wght=(axis[max(i-1,0)],axis[i],axis[min(i+1,5)])) for i in (0,2,3,4,5)]
    widths=[]
    for k in vf.getGlyphOrder():
        coords=[m['glyf']._getCoordinatesAndControls(k,m['hmtx'].metrics)[0] for m in masters]
        variations=[]
        increments=[]
        for support,i in zip(supports,(0,2,3,4,5)):
            delta=coords[i]-coords[1]
            increments.append(delta[-3][0]-delta[-4][0])
            if any(dx or dy for dx,dy in delta):
                variations.append(TupleVariation(support,list(delta)))
        vf['gvar'].variations[k]=variations
        widths.append(increments)
    hv=vf['HVAR'].table
    hv.AdvWidthMap=None
    hv.VarStore=buildVarStore(buildVarRegionList(supports,['wght']),[buildVarData(range(5),widths)])

def variable():
    fs=inputs()
    match(fs)
    doc=DesignSpaceDocument()
    mapping=dict(zip(WEIGHTS,[300,400,525,650,775,900]))
    doc.addAxisDescriptor(name='Weight',tag='wght',minimum=300,default=400,maximum=900,map=list(mapping.items()))
    values=[]
    for f,s,w in zip(fs,STYLES_SORTED,WEIGHTS):
        loc={'Weight':mapping[w]}
        doc.addSourceDescriptor(name=s,familyName='JIT Sans Variable',styleName=s,font=f,location=loc)
        doc.addInstanceDescriptor(name=s,familyName='JIT Sans Variable',styleName=s,location=loc,
                                  postScriptFontName='JITSansVariable-'+s)
        value=dict(name=s,value=w,flags=2 if w==400 else 0)
        if w==400:value['linkedValue']=700
        values.append(value)
    vf,_,_=varLib.build(doc,optimize=False)
    local_deltas(vf,fs)
    vf.recalcTimestamp=False
    vf['head'].fontRevision=.2
    names=vf['name']
    for i,value in {1:'JIT Sans Variable',2:'Regular',3:'0.200;JITS;JITSansVariable-Regular',
                    4:'JIT Sans Variable Regular',5:'Version 0.200; JIT Sans Variable 0.2.0',
                    6:'JITSansVariable-Regular',16:'JIT Sans Variable',17:'Regular',25:'JITSansVariable'}.items():
        names.setName(value,i,3,1,1033)
    buildStatTable(vf,[dict(tag='wght',name='Weight',values=values)],macNames=False)
    TARGET.mkdir(exist_ok=True)
    for ext in ('ttf','woff2'):
        vf.flavor=None if ext=='ttf' else ext
        dest=TARGET/('JITSans-Variable.'+ext)
        vf.save(dest)
        print(dest,dest.stat().st_size)
if __name__=='__main__':variable()


