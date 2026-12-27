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
                  sk.op(rect(.54*W,432-h,W-6,432),oval(0,-12,W-6,852),sk.PathOp.INTERSECTION)),R)
    w=654+96*u
    put('H',union(rect(0,0,v,840),rect(w-v,0,w,840),rect(0,426-h/2,w,426+h/2)),L)
    i=396+72*u
    put('I',union(rect(0,0,i,h),rect(0,840-h,i,840),rect((i-v)/2,0,(i+v)/2,840)),60-18*u)
    j=558+90*u
    put('J',path((66,840),(j,840),(j,270),(j,84,j-94,-12,j-270,-12),
        (246,-12),(86,-12,0,78,0,240),(v,240),(v,132+u*57,v+52,h-12,250,h-12),
        (j-270,h-12),(j-v-60,h-12,j-v,130+u*51,j-v,270),(j-v,840-h),(66,840-h)),42-12*u,L)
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
          (.73*w,z-1.56*t,w-v,H*.39,w-v,H*.274),
          (w-v,H*.181+u*H*.049,w*.73,m,w*.55,m),(.015*w,m),(.015*w,0),(w*.545,0),
          (.824*w,0,w,H*.092,w,H*.274),
          (w,z+t*.42,w*.69,z+t*.36,.502*w,z+t),
          (.324*w,z+t*1.57,v+.027*w,H*.645,v+.027*w,H*.733),
          (v+.027*w,H*.822-u*H*.05,.305*w,H-m,a,H-m),(w*.943,H-m))
    put('S',ess(630+u*78,840,h),60-18*u)
    w=666+u*84
    put('T',union(rect(0,840-h,w,840),rect((w-v)/2,0,(w+v)/2,840)),24-9*u)
    w=660+u*90
    put('U',path((0,840),(0,312),(0,107,.19*w,-12,w/2,-12),(.81*w,-12,w,107,w,312),
        (w,840),(w-v,840),(w-v,312),(w-v,164+u*42,.715*w,h-12,w/2,h-12),
        (.285*w,h-12,v,164+u*42,v,312),(v,840)),L-6)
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
    w=576+u*102
    m=h*.94-u*19
    e=cut(ring(w,600,k=.56),path((w*.56,222),(w+6,222-51),(w+6,300),(w*.56,300)))
    put('e',union(e,sk.op(rect(v*.65,306-m*.5,w,306+m*.5),oval(0,-12,w,612,.56),sk.PathOp.INTERSECTION)),r,r)
    w=594+u*84
    tail=path((w,84),(w,12),(w,-181,.795*w,-276,.481*w,-276),
        (.202*w,-276,.087*w,-181,24,-96),(24+v*.94,-87),
        (24+v*1.22,-156+u*33,.338*w,-276+h,.49*w,-276+h),
        (.715*w,-276+h,w-v,-132+u*66,w-v,12),(w-v,84))
    put('g',union(a,tail),r,l)
    def arch(w,H=600):
        return union(rect(0,0,v,H),
          path((v*.59,315),(v*.59,522,.36*w,612,.585*w,612),
            (.865*w,612,w,510,w,344),(w,0),(w-v,0),(w-v,333),
            (w-v,466-63*u,.774*w-u*21,612-h,.555*w,612-h),
            (.335*w+u*42,612-h,v,438-48*u,v,298),(v,0),(v*.59,0)))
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
    put('l',path((0,876),(v,876),(v,195),(v,112+u*60,v+28,h,foot-24,h),
             (foot,h),(foot,0),(foot-42,0),(55,0,0,63,0,192)),l,30)
    def hook(H,top,bot):
        return union(rect(0,0,v,H),path((0,H),(0,H+126,60,H+210,top-66,H+210),
               (top,H+210),(top,H+210-h),(top-54,H+210-h),
               (v+29,H+210-h,v,H+82,v,H)),rect(-108,600-h,bot,600))
    put('f',hook(666,306+u*78,285+u*60),24,21)
    put('t',union(rect(-114,600-h,306+u*60,600),
        path((0,762),(v,762),(v,213),(v,123+u*51,v+36,h,270+u*60,h),
             (312+u*60,h),(312+u*60,0),(258+u*60,0),(71,0,0,60,0,213))),18,33)
    w=522+u*84
    put('k',union(rect(0,0,v,876),path((v*.48,282),(w-d*1.43,600),(w,600),(v*.48,282-d*1.34)),
             path((w*.27,316),(w*.414,389),(w,0),(w-1.16*d,0))),l,21-9*u)
    put('s',ess(490+u*116,600,m-u*6),44-14*u)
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
    six=cut(path((0,267),(0,354,42,438,90,510),(318,840),(318+d*1.22,840),
        (.34*w+u*36,528-u*12),(.398*w,542,.465*w,546,.52*w,546),
        (.797*w,546,w,425,w,267),(w,112,.79*w,-12,.5*w,-12),
        (.21*w,-12,0,112,0,267)),oval(v,h-12,w-v,546-h,.55))
    put('6',six,R)
    put('9',move(six,0,840,-1,-1),R)
    w=576+u*90
    put('7',path((0,840),(w,840),(w,840-h),(d*2.18,0),(d*1.07,0),(w-d*1.12,840-h),(0,840-h)),36)
    w=612+u*84
    put('8',cut(union(oval(0,-12,w,484),oval(27,368,w-27,852)),
        union(oval(v,h-12,w-v,426-h*.48),oval(27+v,426+h*.48,w-27-v,852-h))),R)
    put('.',dot(0,ds*.5,ds),60-12*u)
    g[' ']=(sk.Path(),306)


    # Punctuation, symbols and marks
    def ink(width,*pts):
        p=sk.Path()
        p.moveTo(*pts[0])
        for pt in pts[1:]:
            (p.lineTo if len(pt)==2 else p.cubicTo)(*pt)
        p.stroke(width,sk.LineCap.BUTT_CAP,sk.LineJoin.ROUND_JOIN,4)
        p.convertConicsToQuads(.3)
        return sk.simplify(p)
    t=78+u*48
    q=62+u*39
    put('.notdef',cut(rect(0,0,576,840),rect(q,q,576-q,840-q)),66)
    g['\xa0']=g[' ']
    put('·',dot(0,330,ds),72)
    put('•',dot(0,360,258+u*54),80)
    put('…',union(*(dot(i*294,ds/2,ds) for i in range(3))),64)
    comma=path((0,ds),(ds,ds),(ds,12),(ds,-42,ds*.63,-101,ds*.363,-156),
               (-6,-156),(ds*.457,0),(0,0))
    put(',',comma,57,60)
    put(':',union(dot(0,600-ds/2,ds),dot(0,ds/2,ds)),72)
    put(';',union(dot(ds/2,600-ds/2,ds),comma),66)
    bang=union(dot(0,ds/2,ds),path((-v*.58,840),(v*.58,840),(v*.4,245+u*42),(-v*.4,245+u*42)))
    put('!',bang,93-18*u);put('¡',move(bang,0,600,1,-1),93-18*u)
    w=510+u*96
    quest=union(dot(w*.49,ds/2,ds),ink(v,(v/2,612),(v/2,742,w*.318,852-v/2,w/2,852-v/2),
        (w*.733,852-v/2,w-v/2,729,w-v/2,627),
        (w-v/2,448,.49*w,480,.49*w,303+u*36),(.49*w,246+u*36)))
    put('?',quest,R);put('¿',move(quest,0,600,1,-1),R)
    for c,p in [("'",rect(0,600,t+12,840)),('’',move(comma,0,840-ds)),
                ('‘',move(comma,0,664,-1,-1)),('‚',comma)]:
        put(c,p,60)
        put(dict(zip("'’‘‚",'"”“„'))[c],union(p,move(p,218+u*51)),57)
    for c,width in zip('-–—−',(360,600,1080,600)):
        mid=312 if c in '-–—' else 354
        put(c,rect(0,mid-t/2,width,mid+t/2),60)
    g['\xad']=g['-']
    put('_',rect(0,-168,624,-168+t),0)
    put('|',rect(0,-204,t,924),120)
    put('¦',union(rect(0,444,t,924),rect(0,-204,t,276)),120)
    slash=slant(0,-132,393,930,t)
    put('/',slash,24);put(chr(92),move(slash,0,0,-1,1),24)
    put('⁄',slant(0,-12,480,852,q),-24)
    par=ink(t,(276,-174),(140,-36,48,137,48,355),(48,568,140,756,276,894))
    square=path((300,-174),(0,-174),(0,894),(300,894),(300,894-t),(t,894-t),(t,-174+t),(300,-174+t))
    brace=ink(t,(350,858),(213,858,165,808,165,699),(165,516),(165,396,110,360,18,360),
              (110,360,165,324,165,204),(165,21),(165,-88,213,-138,350,-138))
    che=ink(t,(246,516),(54,306),(246,96))
    less=path((0,354+t*.5),(552,603),(552,603-t),(t*1.3,354),(552,105+t),(552,105),(0,354-t*.5))
    for a1,a2,p in [('(',')',par),('[',']',square),('{','}',brace),('‹','›',che),
                    ('«','»',union(che,move(che,259+u*60))),('<','>',less)]:
        put(a1,p,72,54);put(a2,move(p,0,0,-1,1),54,72)
    for c1,c2 in [('≤','<'),('≥','>')]:
        p=get(c2);put(c1,union(move(p,0,84),rect(p.bounds[0],6,p.bounds[2],6+t)),60)
    minus=rect(0,354-t/2,600,354+t/2)
    plus=union(minus,rect(300-t/2,54,300+t/2,654))
    put('+',plus,66)
    put('±',union(move(plus,0,78,.92),rect(0,-12,552,t-12)),66)
    put('÷',union(minus,dot(300,138,ds),dot(300,570,ds)),66)
    put('×',union(line(72,126,528,582,t),line(72,582,528,126,t)),78)
    eq=union(move(minus,0,117),move(minus,0,-117))
    put('=',eq,66);put('≠',union(eq,slant(147,0,453,708,q)),66)
    put('~',ink(q,(0,300),(205,568,352,147,568,414)),72)
    put('≈',union(move(get('~'),0,111),move(get('~'),0,-111)),72)
    put('¬',union(minus,rect(600-t,108,600,354)),72)
    put('^',chevron(570,426,False,t),48)
    g['^']=move(get('^'),0,414),g['^'][1]
    put('#',union(rect(60,510,732,510+t),rect(0,330-t,672,330),
                  slant(138,0,309,840,t),slant(423,0,594,840,t)),36)
    put('*',union(*(line(244+210*cos(b),630+210*sin(b),244-210*cos(b),630-210*sin(b),q)
                  for b in (pi/2,pi/6,-pi/6))),42)
    circ=cut(oval(0,486,354,852),oval(q,486+q,354-q,852-q))
    put('°',circ,54)
    put('%',union(circ,move(circ,522,-498),slant(154,0,722,840,q)),48)
    put('&',ink(v*.97-u*22,(687,0),(166,548),(29,694,148,852-h/2,294,852-h/2),
                (433,852-h/2,546,669,378,529),(260,438,60,375,60,214),
                (60,104,156,h/2-12,292,h/2-12),(489,h/2-12,606,246,675,453)),48)
    put('@',union(move(get('a'),190,86,.81),ink(q,(637,516),(637,211),
        (637,34,894,117,894,365),(894,639,721,831,471,831),
        (202,831,24,617,24,353),(24,76,208,-114,489,-114),(611,-114,714,-80,793,-24))),54)
    put('$',union(get('S'),rect(g['S'][1]/2-q/2,-123,g['S'][1]/2+q/2,963)),54)
    put('¢',union(get('c'),rect(g['c'][1]/2-q/2,-132,g['c'][1]/2+q/2,744)),54)
    put('€',union(move(get('C'),0,0,.9,1),*(rect(0,y,516,y+q) for y in (298,482))),42)
    put('£',union(ink(v,(558,606),(558,749,466,852-h/2,341,852-h/2),
           (215,852-h/2,123,726,123,594),(123,276),(123,156,111,90,96,h/2)),
           rect(0,0,606,h),rect(0,360,450,360+q)),48)
    put('¥',union(get('Y'),*(rect(102,y,g['Y'][1]-102,y+q) for y in (144,294))),24)
    def coin(D,y=420):
        return cut(dot(0,y,D),dot(0,y,D-2*q))
    put('¤',union(coin(540),*(line(i*148,420+j*148,i*280,420+j*280,t) for i in (-1,1) for j in (-1,1))),72)
    put('©',union(coin(864),move(get('C'),-239,192,.54)),60)
    put('®',union(coin(648,548),move(get('R'),-124,413,.32)),54)
    put('™',union(move(get('T'),0,450,.46),move(get('M'),354+u*48,450,.46)),48)
    sec=ink(t,(450,672),(450,864,69,858,69,674),(69,492,462,518,462,306),
            (462,240,420,192,360,156))
    put('§',union(sec,move(sec,531,690,-1,-1)),48)
    put('¶',union(oval(0,374,462,840),rect(225,374,583,840),rect(306,-132,306+t,840),
                  rect(583-t,-132,583,840)),51)
    put('µ',union(get('u'),rect(l-6,-234,l-6+v,336)),l)
    for c,num in zip('¹²³','123'): put(c,move(get(num),0,396,.53),33)
    for c,num,den in [('¼','1','4'),('½','1','2'),('¾','3','4')]:
        put(c,union(move(get(num),0,396,.53),move(get('⁄'),282,0),move(get(den),638,0,.53)),36)
    for c,base in zip('ªº','ao'):
        put(c,move(get(base),0,426,.69),42)
    put('ƒ',union(get('f'),
        ink(v,(132+v/2,153),(132+v/2,-51),(132+v/2,-170,99,-195,12,-195))).transform(1,0,.14,1),12)
    for c,base in [('Æ','E'),('æ','e')]:
        H=840 if c=='Æ' else 600
        offset=576 if H==840 else 531
        if c=='Æ':
            p=union(path((0,0),(offset-d*.53,H),(offset+12,H),(offset+12,H-d),(d*1.17,0)),
                rect(240,222,offset+60,222+h),move(get('E'),offset-L))
        else:
            p=union(move(a,0,0,.91,1),move(get('e'),(.91*(594+84*u))-v-r))
        put(c,p,30 if c=='Æ' else r,r)
    put('Ø',union(O,slant(75,-36,W-75,876,q)),R)
    put('ø',union(o,slant(48,-30,546+84*u,630,q)),r)
    put('Ð',union(get('D'),rect(-30,420-h/2,396,420+h/2)),36,R)
    put('Þ',union(rect(0,0,v,840),bowl(582+84*u,153,687)),L,R)
    put('þ',union(get('p'),rect(l,0,l+v,876)),l,r)
    put('ð',union(move(o,0,0,1,.94),ink(v,(132,861),(423,795,558+u*43,547,550+u*39,259)),
                 line(186,607,478,888,q)),r)
    put('ß',ink(v,(v/2,0),(v/2,616),(v/2,753,135,852-h/2,261,852-h/2),
                 (467+u*78,852-h/2,523+u*78,604,372+u*66,493),(306+u*66,442),
                 (461+u*78,416,549+u*78,339,549+u*78,229),
                 (549+u*78,90,440+u*78,h/2,295+u*78,h/2),(216+u*78,h/2)),l,r)
    # Accents
    acute=path((-106,0),(-12,0),(132,156),(0,156))
    roof=path((-192,0),(-66,156),(66,156),(192,0),(87,0),(0,87),(-87,0))
    wave=ink(54+u*21,(-177,24),(-114,225,54,-76,171,117))
    acc={'́':acute,'̀':move(acute,0,0,-1,1),'̂':roof,'̃':wave,
         '̈':union(dot(-123,69,108+u*42),dot(123,69,108+u*42)),
         '̊':cut(dot(0,88,192),dot(0,88,96-u*15)),
         '̧':ink(q,(-9,21),(-36,-69),(99,-57,108,-224,-54,-213),(-99,-213))}
    for c,k in zip('´`¨¸','̧́̀̈'):
        put(c,move(acc[k],0,687 if c!='¸' else 0),63)
    put('¯',rect(0,714,447,714+q),66)
    put('ı',rect(0,0,v,600),l+9)
    for c in map(chr, list(range(192,256))+[376,352,353,381,382]):
        pair=ud.normalize('NFD',c)
        if len(pair)!=2:continue
        base,k=pair
        if k=='̌':acc[k]=move(roof,0,156,1,-1)
        p,adv=g['ı' if base=='i' else base]
        dy=0 if k=='̧' else (921 if base.isupper() else 693)
        mark=move(acc[k],adv/2,dy)
        g[c]=union(p,mark),adv
    # Complete printable Windows Latin 1 repertoire
    for c,p in [('ˆ',roof),('˜',wave)]:put(c,move(p,0,690),48)
    dag=union(rect(-t/2,-132,t/2,840),rect(-252,558-t/2,252,558+t/2))
    put('†',dag,54);put('‡',union(dag,rect(-252,144-t/2,252,144+t/2)),54)
    put('‰',union(get('%'),move(circ,969,-498)),48)
    put('Œ',union(bowl(714+84*u,0,840).transform(-1,0,0,1,0,0),move(get('E'),-L-v)),R)
    put('œ',union(o,move(get('e'),594+u*84-r-v*.78)),r)
    for c in '+−÷×±=≠<>≤≥≈¬':
        p,w=g[c]
        g[c]=move(p,(732-w)/2),732
    return g
