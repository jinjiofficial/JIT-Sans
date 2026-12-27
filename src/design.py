"""JIT STUDIO • original outlines. Coordinates are y-up, 1200 UPM.
Points with six fields describe two handles and an endpoint.
"""
import pathops as sk
from math import hypot, sin, cos, pi
import unicodedata as ud

def path(*points):
    p=sk.Path()
    p.moveTo(*points[0])
    for xy in points[1:]:
        (p.lineTo if len(xy)==2 else p.cubicTo)(*xy)
    p.close()
    return p

def rect(x,y,X,Y):
    return path((x,y),(X,y),(X,Y),(x,Y))

def oval(x,y,X,Y,k=.557):
    a,b=(x+X)/2,(y+Y)/2
    i,j=(X-a)*k,(Y-b)*k
    return path((a,Y),(a+i,Y,X,b+j,X,b),(X,b-j,a+i,y,a,y),
                (a-i,y,x,b-j,x,b),(x,b+j,a-i,Y,a,Y))

def dot(x,y,d):
    r=d/2
    return oval(x-r,y-r,x+r,y+r)

def union(first,*more):
    for p in more:
        first=sk.op(first,p,sk.PathOp.UNION)
    return first

def cut(p,q):
    return sk.op(p,q,sk.PathOp.DIFFERENCE)

def move(p,x=0,y=0,s=1,t=None):
    return p.transform(s,0,0,s if t is None else t,x,y)

def line(x,y,X,Y,d):
    r=d*.5/hypot(X-x,Y-y)
    a,b=(Y-y)*r,(x-X)*r
    return path((x+a,y+b),(X+a,Y+b),(X-a,Y-b),(x-a,y-b))

def slant(x,y,X,Y,d):
    # Inclined stem with flat ends
    a=d*.5*hypot(X-x,Y-y)/abs(Y-y)
    return path((x-a,y),(x+a,y),(X+a,Y),(X-a,Y))

def outline(stem):
    v=stem
    u=(v-90)/90
    h=80+u*72
    d=91+u*85
    L=84-30*u
    R=54-21*u
    g={}
    def put(c,p,l=R,r=None):
        x,_,X,_=p.bounds
        g[c]=move(p,l-x),round(X-x+l+(l if r is None else r))
        return p
    def get(c): return g[c][0]
    def ring(w,H=840,b=0,k=.557,o=12):
        return cut(oval(0,b-o,w,H+o,k),oval(v,b+h-o,w-v,H-h+o,k-.007))
    def bowl(w,b,H,m=h):
        r=min((H-b)*.53,w*.56)
        def shell(x,y,X,Y,a):
            z=(y+Y)/2
            return path((x,y),(x,Y),(X-a,Y),(X-.36*a,Y,X,z+.59*(Y-z),X,z),
                        (X,z-.59*(z-y),X-.36*a,y,X-a,y))
        return cut(shell(0,b,w,H,r),shell(v,b+m,w-v,H-m,r-v*.91))
    def chevron(w,H,inv=False,t=d):
        a=t*hypot(w*.427,H)/H
        f=t*1.15
        p=path((0,0),(w/2-f/2,H),(w/2+f/2,H),(w,0),(w-a,0),
               (w/2,H-t*1.22),(a,0))
        return move(p,0,H,1,-1) if inv else p
    w=750+u*96
    put('A',union(chevron(w,840),rect(.22*w,240,.78*w,240+h)),23-9*u)
    put('B',union(bowl(564+u*84,382,840,h*.95),bowl(606+u*84,0,458,h*.95)),L,R)
    W=816+78*u
    O=put('O',ring(W),R)
    def open_round(w,H,low=False):
        p=ring(w,H)
        a=H*(.175 if low else .19)-u*12
        # Cut on a radial line
        return cut(p,path((w*.5,H/2),(w,H/2+a),(w+60,H/2+a),(w+60,H/2-a),(w,H/2-a)))
    put('C',open_round(W-18,840),R,R+6)
    put('D',bowl(714+84*u,0,840),L,R)
    w=528+u*66
    E=union(rect(0,0,v,840),rect(0,840-h,w,840),rect(0,390-h*.15,w-54,390+h*.85))
    put('E',union(E,rect(0,0,w+12,h)),L,60-16*u)
    put('F',E,L,39-18*u)
    put('G',union(cut(ring(W-6),path((W/2,420),(W,594),(W+60,594),(W+60,432),(W*.5,432))),
                  rect(.54*W,432-h,W-6,432)),R)
    w=654+96*u
    put('H',union(rect(0,0,v,840),rect(w-v,0,w,840),rect(0,426-h/2,w,426+h/2)),L)
    i=396+72*u
    put('I',union(rect(0,0,i,h),rect(0,840-h,i,840),rect((i-v)/2,0,(i+v)/2,840)),60-18*u)
    j=558+90*u
    put('J',path((66,840),(j,840),(j,270),(j,84,j-94,-12,j-270,-12),
        (246,-12),(86,-12,0,78,0,240),(v,240),(v,132,v+52,h-12,250,h-12),
        (j-270,h-12),(j-v-60,h-12,j-v,130,j-v,270),(j-v,840-h),(66,840-h)),42-12*u,L)
    w=642+u*84
    put('K',union(rect(0,0,v,840),path((v*.58,414),(w-d*1.46,840),(w,840),(v*.58,414-d*1.44)),
               path((w*.30,424),(w*.422,524),(w,0),(w-1.2*d,0))),L,27-12*u)
    put('L',union(rect(0,0,v,840),rect(0,0,516+u*72,h)),L,30-12*u)
    w=834+u*126
    put('M',path((0,0),(0,840),(v*1.24,840),(w/2,246+u*84),(w-v*1.24,840),(w,840),(w,0),
        (w-v,0),(w-v,840-1.83*v),(w/2+d*.37,108),(w/2-d*.37,108),(v,840-1.83*v),(v,0)),L)
    w=678+96*u
    put('N',path((0,0),(0,840),(v,840),(w-v,v*1.68),(w-v,840),(w,840),(w,0),(w-v,0),
                 (v,840-v*1.68),(v,0)),L)
    P=union(bowl(606+u*90,312,840),rect(0,0,v,348))
    put('P',P,L,42-15*u)
    put('Q',union(O,slant(W*.58,246,W*.87,-48,d*.9)),R)
    put('R',union(P,slant(339+u*30,360,568+u*87,0,d)),L,36-12*u)
    def ess(w,H,m):
        # horizontal landings, diagonal waist and continuous curvature
        z=H/2
        a=.46*w
        t=m*.55
        return path((w*.943,H),(a,H),(w*.19,H,.027*w,.9*H,.027*w,.733*H),
          (.027*w,z-t*.55,w*.38,z-t*.42,w*.53,z-t),
          (.73*w,z-1.7*t,w-v,H*.344,w-v,H*.274),
          (w-v,H*.148,w*.73,m,w*.55,m),(.015*w,m),(.015*w,0),(w*.545,0),
          (.824*w,0,w,H*.092,w,H*.274),
          (w,z+t*.42,w*.69,z+t*.36,.502*w,z+t),
          (.324*w,z+t*1.57,v+.027*w,H*.645,v+.027*w,H*.733),
          (v+.027*w,H*.822,.305*w,H-m,a,H-m),(w*.943,H-m))
    put('S',ess(630+u*78,840,h),60-18*u)
    w=666+u*84
    put('T',union(rect(0,840-h,w,840),rect((w-v)/2,0,(w+v)/2,840)),24-9*u)
    w=660+u*90
    put('U',path((0,840),(0,312),(0,107,.19*w,-12,w/2,-12),(.81*w,-12,w,107,w,312),
        (w,840),(w-v,840),(w-v,312),(w-v,164,.715*w,h-12,w/2,h-12),
        (.285*w,h-12,v,164,v,312),(v,840)),L-6)
    put('V',chevron(756+u*96,840,True),18-6*u)
    def double(w,H):
        a=d*1.027
        return path((0,H),(a,H),(.277*w,d*1.57),(.5*w-a*.52,H),(.5*w+a*.52,H),
                    (.723*w,d*1.57),(w-a,H),(w,H),(.723*w+a*.56,0),(.723*w-a*.56,0),
                    (.5*w,H-d*1.62),(.277*w+a*.56,0),(.277*w-a*.56,0))
    put('W',double(1092+156*u,840),24-6*u)
    def cross(w,H):
        a=d*hypot(.67*w,H)/H/2
        return union(slant(a,0,w-a,H,d),slant(w-a,0,a,H,d))
    put('X',cross(690+96*u,840),24-9*u)
    w=732+96*u
    put('Y',union(path((0,840),(d*1.17,840),(w/2,444+u*60),(w-d*1.17,840),(w,840),
                        (w/2+v/2,336),(w/2-v/2,336)),rect(w/2-v/2,0,w/2+v/2,342)),18-6*u)
    def zee(w,H):
        return path((0,H),(w,H),(w,H-h),(d*1.26,h),(w,h),(w,0),(0,0),(0,h),(w-d*1.26,H-h),(0,H-h))
    put('Z',zee(630+u*84,840),48-18*u)

    # Lowercase
    l=72-26*u
    r=45-17*u
    w=594+u*84
    o=put('o',ring(w,600),r)
    a=union(ring(w,600,k=.566),rect(w-v,0,w,600))
    put('a',a,r,l)
    put('d',union(a,rect(w-v,0,w,876)),r,l)
    put('b',move(get('d'),0,0,-1,1),l,r)
    put('p',move(get('d'),0,600,-1,-1),l,r)
    put('q',move(get('d'),0,600,1,-1),r,l)
    put('c',open_round(w-24,600,True),r,r)
    w=576+u*84
    m=h*.94
    e=cut(ring(w,600,k=.56),path((w*.56,222),(w+6,222-51),(w+6,300),(w*.56,300)))
    put('e',union(e,rect(v*.65,306-m*.5,w,306+m*.5)),r,r)
    w=594+u*84
    tail=path((w,84),(w,12),(w,-181,.795*w,-276,.481*w,-276),
        (.202*w,-276,.087*w,-181,24,-96),(24+v*.94,-87),
        (24+v*1.22,-156,.338*w,-276+h,.49*w,-276+h),
        (.715*w,-276+h,w-v,-132,w-v,12),(w-v,84))
    put('g',union(a,tail),r,l)
    def arch(w,H=600):
        return union(rect(0,0,v,H),
          path((v*.59,315),(v*.59,522,.36*w,612,.585*w,612),
            (.865*w,612,w,510,w,344),(w,0),(w-v,0),(w-v,333),
            (w-v,463,.774*w,612-h,.555*w,612-h),
            (.318*w,612-h,v,438,v,298),(v,0),(v*.59,0)))
    n=522+84*u
    put('n',arch(n),l,l-6)
    put('h',arch(n,876),l,l-6)
    put('u',move(get('n'),0,600,-1,-1),l-6,l)
    b=468+u*78
    put('m',union(arch(b),move(arch(b),b-v)),l,l-6)
    put('r',union(rect(0,0,v,600),path((v*.6,276),(v*.6,516,155,612,313+u*54,612),
       (354+u*54,612),(354+u*54,612-h-6),(318+u*54,612-h-6),
       (174+u*64,612-h-6,v,442,v,270))),l,24)
    ds=126+u*78
    title=dot(v/2,801+u*15,ds)
    put('i',union(rect(0,0,v,600),title),l-9)
    put('j',union(title,path((0,600),(v,600),(v,-78),(v,-210,v-63,-270,v-216,-270),
            (-174-u*36,-270),(-174-u*36,-270+h),(-120,-270+h),
            (-36,-270+h,0,-152,0,-66))),-39-u*39,l-9)
    foot=216+u*78
    put('l',path((0,876),(v,876),(v,195),(v,112,v+28,h,foot-24,h),
             (foot,h),(foot,0),(foot-42,0),(55,0,0,63,0,192)),l,30)
    def hook(H,top,bot):
        return union(rect(0,0,v,H),path((0,H),(0,H+126,60,H+210,top-66,H+210),
               (top,H+210),(top,H+210-h),(top-54,H+210-h),
               (v+29,H+210-h,v,H+82,v,H)),rect(-108,600-h,bot,600))
    put('f',hook(666,306+u*78,285+u*60),24,21)
    put('t',union(rect(-114,600-h,306+u*60,600),
        path((0,762),(v,762),(v,213),(v,123,v+36,h,270+u*60,h),
             (312+u*60,h),(312+u*60,0),(258+u*60,0),(71,0,0,60,0,213))),18,33)
    w=522+u*84
    put('k',union(rect(0,0,v,876),path((v*.48,282),(w-d*1.43,600),(w,600),(v*.48,282-d*1.34)),
             path((w*.27,316),(w*.414,389),(w,0),(w-1.16*d,0))),l,21-9*u)
    put('s',ess(490+u*102,600,m),44-14*u)
    put('v',chevron(576+u*96,600,True),14-4*u)
    put('w',double(846+u*174,600),18-4*u)
    put('x',cross(534+u*102,600),21-8*u)
    w=582+u*102
    yy=d*1.044
    put('y',path((0,600),(yy,600),(w*.513,yy*1.33),(w-yy,600),(w,600),
        (w*.365,-258),(w*.365-yy,-258),(w*.513-yy*.53,13)),14-4*u)
    put('z',zee(482+u*84,600),39-14*u)
    # Lining numerals
    w=618+u*90
    put('0',union(ring(w,k=.71),dot(w/2,420,104+u*39)),R+6)
    put('1',union(path((0,657),(210,840),(210+v,840),(210+v,0),(210,0),
                       (210,840-d*1.27),(d*.54,657-h*.82)),rect(51,0,462+u*66,h)),51-15*u,54-15*u)
    w=588+u*84
    put('2',path((0,0),(0,h),(w*.554,375),(w*.72,459,w-v,513,w-v,606),
       (w-v,713,.685*w,852-h,w*.5,852-h),(.308*w,852-h,v,705,v,582),(0,582),
       (0,749,.205*w,852,w*.5,852),(.813*w,852,w,763,w,606),
       (w,471,.865*w,390,w*.644,315),(d*1.55,h),(w+6,h),(w+6,0)),R)
    w=606+u*84
    three=path((0,234),(v,234),(v,134,.29*w,h-12,.498*w,h-12),
       (.719*w,h-12,w-v,128,w-v,246),(w-v,360,.69*w,411-h*.4,.483*w,411-h*.4),
       (w*.352,411-h*.4),(w*.352,411+h*.6),(w*.464,411+h*.6),
       (w*.68,411+h*.6,w-v-30,507,w-v-30,623),(w-v-30,719,.66*w,852-h,.482*w,852-h),
       (.309*w,852-h,v+18,707,v+18,605),(18,605),(18,754,.223*w,852,.493*w,852),
       (.78*w,852,w-30,772,w-30,628),(w-30,528,w*.838,463,w*.728,426),
       (.898*w,397,w,327,w,246),(w,84,.801*w,-12,.49*w,-12),(.195*w,-12,0,80,0,234))
    put('3',three,R)
    w=528+u*72
    put('4',cut(path((0,192),(0,192+h),(w-v,840),(w,840),(w,192+h),(w+117,192+h),
                   (w+117,192),(w,192),(w,0),(w-v,0),(w-v,192)),
                   path((d*1.14,192+h),(w-v,840-d*1.62),(w-v,192+h))),33,33)
    w=606+90*u
    put('5',path((w-33,840),(w-33,840-h),(42+v,840-h),(24+v,498+u*17),
      (.35*w,540,w*.434,552,w*.55,552),(.84*w,552,w,447,w,279),
      (w,104,.81*w,-12,.505*w,-12),(.216*w,-12,15,81,0,226),(v,226),
      (v+17,134,.322*w,h-12,w*.505,h-12),(.71*w,h-12,w-v,144,w-v,277),
      (w-v,391,.708*w,552-h,.517*w,552-h),(.37*w,552-h,.296*w,452,v,379-u*30),
      (16,393-u*30),(48,840)),R)
    w=612+u*90
    six=union(ring(w,534),path((0,259),(0,354,42,438,90,510),
        (318,840),(318+d*1.22,840),(v+66,465),(v,365),(v,259)))
    put('6',six,R)
    put('9',move(six,0,840,-1,-1),R)
    w=576+u*90
    put('7',path((0,840),(w,840),(w,840-h),(d*2.18,0),(d*1.07,0),(w-d*1.12,840-h),(0,840-h)),36)
    w=612+u*84
    put('8',cut(union(oval(0,-12,w,484),oval(27,368,w-27,852)),
        union(oval(v,h-12,w-v,426-h*.48),oval(27+v,426+h*.48,w-27-v,852-h))),R)
    put('.',dot(0,ds*.5,ds),60-12*u)
    g[' ']=(sk.Path(),306)
    return g


