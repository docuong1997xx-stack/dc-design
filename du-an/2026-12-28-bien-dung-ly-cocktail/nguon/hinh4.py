import json,math
from shapely.geometry import Polygon,Point,LineString,box,MultiPolygon
from shapely.ops import unary_union as U,substring
from shapely import affinity as A
def cr(p,n=14):
    q=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in range(n):
            t/=n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(-a[k]+3*b[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    return o+[p[-1]]
def prof(p,s=1): # p: (nua rong, cao) tu tren xuong
    r=cr(p) if s else p; return Polygon(r+[(-x,z) for x,z in r[::-1]]).buffer(0)
def wave(z,a,n,ph): return Polygon([(x,z+a*math.sin(x/760*2*math.pi*n+ph)) for x in range(-520,521,10)]+[(520,-50),(-520,-50)])
def lat(c,R,vo,cui,mui,n=8,t=0):
    out=Point(c).buffer(R,64); r2=Point(c).buffer(R-R*.13,64); M=[]
    for k in range(n):
        a=math.radians(k*360/n+t+2); b=math.radians((k+1)*360/n+t-2); w=Polygon([c]+[(c[0]+2*R*math.cos(a+(b-a)*q/8),c[1]+2*R*math.sin(a+(b-a)*q/8)) for q in range(9)]).buffer(-R*.035)
        g=w.intersection(Point(c).buffer(R*.8,64)); M.append(g.buffer(-6).buffer(6))
    return [('vo',out,vo),('cui',r2,cui),('mui',U(M),mui)]
def ong(p,w,c1,c2,st=46):
    l=LineString(p); g=l.buffer(w/2,cap_style=2,join_style=1); s=U([substring(l,i,min(i+st,l.length)).buffer(w/2,cap_style=2,join_style=1) for i in range(0,int(l.length),2*st)]).intersection(g); return [('ong',g,c1),('soc',s,c2)]
def la(x,z,L,w,r): 
    h=[(L*t/20,w*math.sin(math.pi*(t/20)**.8)) for t in range(21)]; return A.translate(A.rotate(Polygon(h+[(a,-b) for a,b in h[::-1]]).buffer(1),r,origin=(0,0)),x,z)
def da(x,z,r,s=56): return A.translate(A.rotate(box(-s,-s,s,s),r).buffer(9),x,z)
def cherry(x,z,R=52): return [('cuong',LineString(cr([(x,z+R*.7),(x+14,z+R+45),(x+60,z+R+95)])).buffer(7),'#2E7D32'),('cherry',Point(x,z).buffer(R,48),'#C4102A'),('bong',A.rotate(A.scale(Point(x-18,z+18).buffer(12),1.4,.7),45),'#FFFFFF')]
def du(cx,cz,R,g,cot):
    h=R*.75; o=[('can',LineString([(0,h),(0,-cot)]).buffer(9),'#8A5A2B')]; C=['#E91E63','#FFD23F']; X=[-R,-R*.72,-R*.27,R*.27,R*.72,R]
    m=lambda x:[(x*math.sqrt(1-(t/12)**2),h*t/12) for t in range(13)]
    for k in range(5):
        a,b=X[k],X[k+1]; arc=[(b+(a-b)*t/10,16*math.sin(math.pi*t/10)) for t in range(1,10)]
        o.append((f'du{k}',Polygon(m(a)+m(b)[::-1]+arc).buffer(0),C[k%2]))
    return [(n,A.translate(A.rotate(q,g,origin=(0,0)),cx,cz),c) for n,q,c in o]
XL='#7FCDE6'; IC='#D3ECF7'
def ly(outer,inn,lop): return [('kinh',outer.difference(inn),XL)]+lop
def liq(inn,ds): return [(f'n{i}',inn.intersection(wave(*w)),c) for i,(w,c) in enumerate(ds)]
foot=lambda w,z=52,t=0:Polygon([(-62,175+t),(62,175+t),(110,115),(w,86),(w,z),(-w,z),(-w,86),(-110,115)]).buffer(12)
M={}
# 2 hurricane
o=prof([(232,1150),(222,1060),(172,930),(168,800),(222,650),(215,480),(130,340),(64,270),(62,170)]); inn=prof([(206,1200),(206,1120),(196,1050),(146,925),(142,800),(196,650),(188,490),(115,372),(30,330)]).intersection(box(-500,300,500,1124))
o=U([o,foot(230)]).buffer(14).buffer(-14)
M[2]=ly(o,inn,liq(inn,[((1050,8,1.6,0),'#FFD23F'),((880,12,2,1),'#FF8A1F'),((690,12,2,2),'#F2386A'),((520,10,2,.5),'#C2185B')])+[('da1',da(-70,985,16,50),IC),('da2',da(62,960,-20,50),IC)]+du(-170,1235,205,20,330)+lat((215,1130),128,'#FF8A00','#FFF1C9','#FFA51E',8,8)+cherry(30,1175))
# 3 mojito
o=prof([(258,1130),(212,46)],0).buffer(14); inn=prof([(232,1200),(192,92)],0).intersection(box(-400,92,400,1108))
M[3]=ly(o,inn,liq(inn,[((1010,8,1.8,0),'#CBE86B'),((690,12,2,1.5),'#9CCF3A'),((370,12,2,.3),'#5FAE2E')])+[(f'da{i}',da(x,z,r,60),IC) for i,(x,z,r) in enumerate([(-95,905,14),(70,860,-18),(-60,690,-10),(100,640,22)])]+[(f'la{i}',la(x,z,L,w,r),c) for i,(x,z,L,w,r,c) in enumerate([(-110,455,190,46,35,'#1F7A33'),(20,300,180,44,150,'#2E9440'),(150,350,170,42,70,'#1F7A33')])]+ong([(20,900),(110,1420),(235,1455)],50,'#FFFFFF','#1F9D55')+[(f'lb{i}',la(-95,1120,L,w,r),c) for i,(L,w,r,c) in enumerate([(240,58,140,'#1F7A33'),(240,58,52,'#1F7A33'),(290,66,97,'#2E9440')])]+lat((235,1115),150,'#4C9A2A','#F3FAD8','#A6D645',8,5))
# 4 margarita
o=prof([(420,1160),(408,1060),(330,930),(215,860),(190,800),(170,700),(100,610),(64,560),(60,300),(64,170)]); inn=prof([(394,1260),(394,1140),(382,1066),(312,952),(196,884),(164,800),(146,716),(84,640),(24,612)]).intersection(box(-500,600,500,1134))
o=U([o,foot(255)]).buffer(16).buffer(-16)
M[4]=ly(o,inn,liq(inn,[((1062,9,1.6,0),'#37C6E8'),((930,10,1.6,1),'#1296D4'),((790,8,2.4,0),'#1456B8')])+[('da1',da(-120,1000,20,52),IC),('da2',da(40,1010,-14,52),IC)]+ong([(120,960),(255,1440),(365,1470)],46,'#FFFFFF','#F2386A')+lat((-330,1190),165,'#4C9A2A','#F3FAD8','#A6D645',8,12)+cherry(215,1025,50))
# 5 goblet
o=prof([(262,1160),(318,1040),(345,900),(318,750),(225,625),(100,560),(64,515),(60,300),(64,170)]); inn=prof([(235,1240),(238,1150),(292,1035),(318,900),(292,765),(208,650),(90,592),(20,584)]).intersection(box(-500,570,500,1134))
o=U([o,foot(255)]).buffer(16).buffer(-16)
M[5]=ly(o,inn,liq(inn,[((1050,9,1.8,0),'#FFB02E'),((900,12,1.8,1),'#FF7A1A'),((740,10,2,.4),'#EE4B2B')])+[('da1',da(-165,960,18),IC),('da2',da(165,985,-16),IC),('da3',da(-60,1015,-8,50),IC)]+lat((40,830),135,'#FF8A00','#FFF1C9','#FFA51E',8,12)+ong([(-60,960),(-165,1430),(-285,1462)],46,'#FFFFFF','#E0182D')+lat((262,1185),150,'#E8354F','#FFE3DD','#FF6F61',9,4)+[(f'lb{i}',la(60,1150,L,w,r),c) for i,(L,w,r,c) in enumerate([(210,52,125,'#1F7A33'),(230,56,82,'#2E9440')])])
def big(g,m=200): 
    gs=[q for q in ([g] if g.geom_type=='Polygon' else getattr(g,'geoms',[])) if q.geom_type=='Polygon' and q.area>m]; return gs
def P(g): return [[[(round(a,2),round(b,2)) for a,b in r.coords] for r in [q.exterior,*q.interiors]] for q in big(g.buffer(-1.2).buffer(1.2))]
for k,L in M.items():
    de=U([g for n,g,c in L]).buffer(60).buffer(-40); de=max(big(de),key=lambda q:q.area); de=Polygon(de.exterior)
    z0,z1=de.bounds[1],de.bounds[3]; s=1460/(z1-z0); w=(de.bounds[2]-de.bounds[0])*s; W=round(w/10)*10; fx=W/w
    out=[]
    for i,(n,g,c) in enumerate(L):
        up=[h.buffer(3 if not n in('cui','mui','soc','cherry','bong','vo','ong') and not n.startswith('du') else 1) for m,h,_ in L[i+1:]]
        q=g.difference(U(up)) if up else g
        if n=='kinh': pass
        out.append((n,P(A.scale(q,fx,1,origin=(0,0))),c,3))
    dd=A.scale(de,fx,1,origin=(0,0)); json.dump(dict(b=dd.bounds,de=P(dd),lop=[l for l in out if l[1]]),open(f'h{k}.json','w')); print(k,'ngang',W,'keo',round(fx,3),'lop',len(out))
