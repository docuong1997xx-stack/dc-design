"""Bang 1992 LOUNGE, LED neon. Ve theo kho 1000 x 1600, chay "ve125.py 0.8" ra kho 800 x 1250 (chu chot). Moi net la tim ong neon (mm)."""
import numpy as np, json, sys
KT=float(sys.argv[1]) if len(sys.argv)>1 else 1.0   # ti le so voi kho 1000 x 1600
from shapely.geometry import LineString
from shapely.ops import unary_union
def arc(cx,cy,rx,ry,a,b,n=40):
    n=max(n,int(abs(b-a)/1.5)+2)   # cung tron min
    t=np.radians(np.linspace(a,b,n)); return [(cx+rx*np.cos(v),cy+ry*np.sin(v)) for v in t]
def cat(P,n=14):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]; T=[0]
        for u,v in((a,b),(b,c),(c,d)): T.append(T[-1]+max(np.linalg.norm(v-u),1e-6)**.5)
        for t in np.linspace(T[1],T[2],n,endpoint=False):
            f=lambda p,q,s,e:(e-t)/(e-s)*p+(t-s)/(e-s)*q
            A1,A2,A3=f(a,b,T[0],T[1]),f(b,c,T[1],T[2]),f(c,d,T[2],T[3]); B1,B2=f(A1,A2,T[0],T[2]),f(A2,A3,T[1],T[3]); o.append(tuple(f(B1,B2,T[1],T[2])))
    return o+[tuple(P[-1])]
F={'A':(.84,[[(0,1),(.42,0),(.84,1)],[(.15,.65),(.69,.65)]]),
'B':(.6,[[(.3,.48),(0,.48),(0,0)]+arc(.3,.24,.24,.24,-90,90),[(0,.48),(0,1)]+arc(.33,.74,.27,.26,90,-90)]),
'C':(.84,[arc(.48,.5,.48,.5,-42,-318)]),'E':(.54,[[(.54,0),(0,0),(0,1),(.54,1)],[(0,.49),(.46,.49)]]),'F':(.54,[[(.54,0),(0,0),(0,1)],[(0,.5),(.45,.5)]]),
'G':(.94,[arc(.48,.5,.48,.5,-42,-352)+[(.94,.56),(.56,.56)]]),'H':(.7,[[(0,0),(0,1)],[(.7,0),(.7,1)],[(0,.5),(.7,.5)]]),'I':(0,[[(0,0),(0,1)]]),
'K':(.64,[[(0,0),(0,1)],[(.6,0),(0,.62)],[(.21,.41),(.64,1)]]),'L':(.5,[[(0,0),(0,1),(.5,1)]]),'N':(.72,[[(0,1),(0,0),(.72,1),(.72,0)]]),'O':(.98,[arc(.49,.5,.49,.5,-90,270,80)]),
'R':(.62,[[(0,1),(0,0)]+arc(.32,.27,.27,.27,-90,90)+[(0,.54)],[(.3,.54),(.62,1)]]),'S':(.58,[arc(.29,.25,.26,.25,-28,-270)+arc(.29,.75,.29,.25,-90,152)[1:]]),
'T':(.64,[[(0,0),(.64,0)],[(.32,0),(.32,1)]]),'U':(.7,[[(0,0)]+arc(.35,.65,.35,.35,180,0)+[(.7,0)]]),'W':(1.12,[[(0,0),(.28,1),(.56,.12),(.84,1),(1.12,0)]]),'Y':(.7,[[(0,0),(.35,.5),(.7,0)],[(.35,.5),(.35,1)]]),
'&':(.76,[cat([(.76,1),(.5,.71),(.24,.4),(.16,.2),(.3,.01),(.47,.12),(.42,.32),(.22,.48),(.03,.68),(.05,.9),(.25,1),(.48,.93),(.66,.74),(.73,.55)])]),
'0':(.6,[arc(.3,.5,.3,.5,-90,270,80)]),'1':(.27,[[(0,.2),(.27,0),(.27,1)]]),'2':(.58,[arc(.28,.28,.27,.28,-165,38)+[(0,1),(.58,1)]]),'7':(.58,[[(0,0),(.58,0),(.17,1)]]),'9':(.6,[arc(.3,.31,.3,.31,0,-360,60)+cat([(.6,.31),(.58,.55),(.46,.8),(.2,1)])[1:]]),
':':(0,[[(0,.28),(0,.3)],[(0,.78),(0,.8)]]),'–':(.5,[[(0,.52),(.5,.52)]]),' ':(.24,[]),
'¹':(.4,[[(.02,.17),(.2,0),(.2,1)],[(0,1),(.4,1)]])}   # so 1 co chan
def chu(s,h,gian,w=None,x0=0,y0=0,to={}):
    """day chu cao h; w: ep be ngang cho dung"""
    L=[];x=0
    for c in s:
        k=to.get(c,1); a,g=F[c]; L+=[[(x+p*k,1+(q-1)*k-(0 if k==1 else .0)) for p,q in t] for t in g]; x+=a*k+gian
    x-=gian; sx=(w/x if w else h); return [[(x0+p*sx,y0+q*h) for p,q in t] for t in L]
aff=lambda L,f:[[f(*p) for p in t] for t in L]
def vien(L,day,bo):
    g=unary_union([LineString(t).buffer(day/2,cap_style=2,join_style=2,mitre_limit=3,quad_segs=32) for t in L]).buffer(.4,quad_segs=32); g=g.buffer(-bo,quad_segs=32).buffer(2*bo,quad_segs=32).buffer(-bo,quad_segs=32)
    return [list(r.coords) for p in getattr(g,'geoms',[g]) for r in [p.exterior,*p.interiors]]
V,H_,T,D,X,KEM='#FFB52E','#FF2D8E','#FFFFFF','#FF2B2B','#9BE82E','#FFE2AE'
N=[] # (nhom, mau, day ong, net)
def add(nhom,mau,day,L):
    if KT<1: day=6/KT   # kho nho: tat ca ong 6 mm
    N.append((nhom,mau,day,[[(float(a),float(b)) for a,b in t] for t in L]))
def hcn(x,y,w,h,r): return arc(x+w-r,y+r,r,r,-90,0,16)+arc(x+w-r,y+h-r,r,r,0,90,16)+arc(x+r,y+h-r,r,r,90,180,16)+arc(x+r,y+r,r,r,180,270,16)+[(x+w-r,y)]
add('khung',V,8,[hcn(40,40,920,1520,75)])
add('1992',KEM,8,chu('¹992',100,.24,310,345,78)); add('LOUNGE',KEM,6,chu('LOUNGE',44,.5,330,335,205) if KT==1 else chu('LOUNGE',52,.48,366,317,199)); add('gach',V,6,[[(185,227),(300,227)],[(700,227),(815,227)]] if KT==1 else [[(180,226),(278,226)],[(722,226),(820,226)]])
g=lambda P:[(84+(x-58)*.5,272+(y-112)*.41) for x,y in P]
add('Happy',H_,8,[g(cat(P)) for P in [
 [(128,430),(95,440),(66,425),(68,385),(105,325),(175,260),(275,200),(390,155),(480,134),(528,139),(546,168),(533,215),(495,282),(440,365),(385,440),(320,540),(255,632),(212,692)],
 [(742,118),(690,196),(625,300),(570,412),(525,512)],
 [(182,526),(166,512),(185,484),(240,459),(320,433),(395,408),(500,377),(600,353),(690,336)],
 [(822,300),(795,280),(748,290),(700,328),(668,376),(666,408),(694,413),(742,383),(790,336),(826,290),(806,336),(796,368),(812,386),(842,368),(880,325),(925,280),(980,243),(1024,240),(1044,264),(1028,304),(986,338),(940,355),(912,350)],
 [(932,235),(900,320),(860,408),(812,518)],
 [(1040,300),(1068,280),(1110,243),(1160,213),(1200,210),(1215,236),(1198,278),(1158,314),(1118,329),(1088,325)],
 [(1108,203),(1072,295),(1032,390),(988,490)],
 [(1285,200),(1252,258),(1236,294),(1254,312),(1290,292),(1345,234),(1405,165),(1368,242),(1325,312),(1282,390),(1240,466),(1196,514),(1160,505),(1149,473),(1172,424),(1218,383),(1282,346),(1342,321),(1400,314),(1445,315)]]])
ti=lambda x,y0,ng,do:(lambda a,b:(a-(b-y0)*ng,b-(a-x)*do))
hr=aff(chu('HOUR',150,.46,570,262,485),ti(262,635,.2,.07)); add('HOUR',V,8,vien(hr,30,5))
add('tia phai',V,8,[[(822,280),(806,332)],[(896,268),(812,364)],[(926,330),(832,372)],[(922,392),(862,392)]])
add('tia trai',V,8,[[(112,604),(188,668)],[(174,602),(193,644)],[(84,660),(166,677)]])
r=lambda P:cat(P,10)
add('khung hong',H_,8,[LineString([(86,738),(330,694),(600,664),(918,640),(856,800),(906,925),(620,968),(340,990),(76,1000),(148,866),(86,738)]).buffer(0.01) and [tuple(p) for p in __import__('shapely').geometry.Polygon([(86,738)]+cat([(86,738),(330,692),(620,658),(918,638)])[1:]+[(858,800),(908,925)]+cat([(908,925),(620,968),(340,990),(76,1000)])[1:]+[(150,868)]).buffer(-10,quad_segs=32).buffer(20,quad_segs=32).buffer(-10,quad_segs=32).exterior.coords]])
by=aff(chu('BUY 1 GET 1',76,.24,610,190,744,{'1':1.2}),ti(190,820,.2,.09)); add('BUY 1 GET 1',T,10,by)
fr=aff(chu('FREE',108,.42,480,262,856),ti(262,964,.2,.08)); add('FREE',H_,8,vien(fr,27,4))
add('COCKTAILS & WINE',T,6,chu('COCKTAILS & WINE',50,.32,640,180,1030)); add('gach 2',V,6,[[(85,1055),(145,1055)],[(855,1055),(915,1055)]])
add('khung gio',V,8,[hcn(150,1108,700,112,56)]); add('dong ho',V,6,[arc(225,1164,36,36,-90,270,60),[(225,1142),(225,1166),(243,1166)]])
add('12:00 – 17:00',KEM,8,aff(chu('12:00 – 17:00',62,.24,500,300,1133),ti(300,1195,.1,0)))
k=lambda x,y:(527+(x-745)*.47,1238+(y-296)*.418); m=lambda P:[k(*p) for p in P]
c=m([(310,475)])[0]; R=62
def nho(L,bo): # bo phan net nam trong hinh che
    from shapely.geometry import Polygon
    o=[]
    for t in L:
        z=LineString(t).difference(bo); o+=[list(q.coords) for q in getattr(z,'geoms',[z]) if q.length>5]
    return o
from shapely.geometry import Polygon
ly=Polygon(m([(300,478),(460,440),(700,440),(790,478),(560,700),(530,700)])).buffer(7)
add('chanh','#FFE03A',6,nho([arc(*c,R,R,0,360,70),arc(*c,R-15,R-15,0,360,60)]+[[(c[0]+9*np.cos(a),c[1]+9*np.sin(a)),(c[0]+(R-15)*np.cos(a),c[1]+(R-15)*np.sin(a))] for a in np.radians(range(0,360,45))],ly))
e=lambda cx,cy,rx,ry,a,b:m(arc(cx,cy,rx,ry,a,b,60))
add('ly cocktail',T,8,[e(545,480,245,38,0,360),m([(302,486)]+arc(490,715,33,30,-40,0,8)+[(520,890)]+cat([(520,890),(505,915),(430,945),(362,968)])[1:]+[(362,988),(712,988),(712,968)]+cat([(712,968),(645,945),(575,915),(560,890)])[1:]+arc(593,715,33,30,180,220,8)+[(788,486)])])
add('ruou cocktail',H_,6,[m(cat([(428,574),(545,592),(664,574)])+[(545,682),(428,574)])]); add('ong hut',KEM,6,[m([(652,492),(755,358),(848,300)])])
mv=lambda P:m([(x+(y-364)*.16,y) for x,y in P])   # dung thang ly vang
add('ly vang',T,8,[mv(arc(1008,364,130,34,0,360,60)),mv(cat([(879,368),(840,440),(803,520),(790,572)])),mv(cat([(1137,372),(1150,440),(1160,520),(1158,572)])),mv([(912,752),(906,890)]+cat([(906,890),(885,925),(830,948),(780,968)])[1:]+cat([(780,968),(800,985),(910,992),(1015,985),(1040,972)])[1:]+cat([(1040,972),(990,950),(945,925),(938,890)])[1:]+[(962,752)])])
add('ruou vang',D,8,[mv(cat([(790,585),(796,640),(830,698),(885,732),(945,742),(1010,734),(1080,700),(1130,650),(1156,585)])),mv(cat([(822,560),(890,584),(1000,592),(1126,570)]))])
add('tia ly phai',V,8,[[(782,1272),(768,1316)],[(840,1268),(788,1332)],[(876,1306),(802,1344)],[(870,1360),(812,1356)]])
add('tia ly trai',V,8,[[(100,1382),(162,1408)],[(92,1444),(160,1436)],[(118,1496),(176,1462)]])
HD=1562.5   # 1250 / 0.8
def doi(n,L):   # don khoang trong cho vua kho 80 x 125, khong bop chu
    if n=='khung': return [hcn(40,40,920,HD-80,75)]
    if n in('chanh','ly cocktail','ruou cocktail','ong hut','ly vang','ruou vang','tia ly phai','tia ly trai'): return aff(L,lambda x,y:(500+(x-500)*.96,1216+(y-1240)*.96))
    d=-18 if n in('khung gio','dong ho','12:00 – 17:00') else -12 if n in('COCKTAILS & WINE','gach 2') else -6
    return aff(L,lambda x,y:(x,y+d))
N=[(n,c,d,doi(n,L)) for n,c,d,L in N]
LG=lambda L:sum(LineString(t).length for t in L)*KT
bb=lambda *ns:(lambda A:(A[:,0].min(),A[:,1].min(),A[:,0].max(),A[:,1].max()))(np.array([p for n,_,_,L in N if n in ns for t in L for p in t]))
if __name__=='__main__':
    RW,RH=round(1000*KT),round(HD*KT)
    ten={V:'vàng ấm',H_:'hồng',T:'trắng',KEM:'trắng ấm',D:'đỏ','#FFE03A':'vàng chanh'}; dai={}
    for n,mau,d,L in N: dai[ten[mau]]=dai.get(ten[mau],0)+LG(L)/1000
    print({a:round(b,1) for a,b in dai.items()},round(sum(dai.values()),1)); print({n:[round(v) for v in bb(n)] for n,*_ in N})
    P=lambda t:'M'+'L'.join('%.1f %.1f'%p for p in t)
    B={n:'' for n in 'abcd'}; net=''
    for n,mau,d,L in N:
        p=''.join(map(P,L)); s=f'fill="none" stroke-linecap="round" stroke-linejoin="round" d="{p}"'
        B['a']+=f'<path {s} stroke="{mau}" stroke-width="{d*3.2}"/>'; B['b']+=f'<path {s} stroke="{mau}" stroke-width="{d*1.5}"/>'; B['c']+=f'<path {s} stroke="{mau}" stroke-width="{d}"/>'
        tr={T:'#fff',KEM:'#FFF9EC',V:'#FFF0BE',H_:'#FFD3EA',D:'#FFC2B4',X:'#EEFFC2'}.get(mau,'#FFFBD0'); B['d']+=f'<path {s} stroke="{tr}" stroke-width="{d*.5}"/>'
        net+=f'<path {s} stroke="{ {T:"#222",KEM:"#8a6a2a",V:"#D48A00",H_:"#E0117A",X:"#4d9a00"}.get(mau,mau) if mau!="#FFE03A" else "#b79a00"}" stroke-width="4.5"/>'
    neon=f'<defs><filter id="f1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="20"/></filter><filter id="f2"><feGaussianBlur stdDeviation="6"/></filter></defs><rect width="1000" height="{HD}" rx="14" fill="#0b0a0c"/><rect x="2" y="2" width="996" height="{HD-4}" rx="13" fill="none" stroke="#3a3a3f" stroke-width="4"/><g filter="url(#f1)" opacity=".5">{B["a"]}</g><g filter="url(#f2)" opacity=".85">{B["b"]}</g>{B["c"]}{B["d"]}'
    do='#C4121A'
    def ng(a,b,y,t): w=len(t)*20+16; return f'<path d="M{a} {y}H{b}" stroke="{do}" stroke-width="4"/><path fill="{do}" d="M{a} {y}l20 -7v14zM{b} {y}l-20 -7v14z"/><path d="M{a} {y-18}V{y+60}M{b} {y-18}V{y+60}" stroke="#999" stroke-width="2"/><rect x="{(a+b)/2-w/2}" y="{y-24}" width="{w}" height="48" fill="#fff"/><text x="{(a+b)/2}" y="{y+13}" font-size="36" text-anchor="middle">{t}</text>'
    dd=f'<path d="M-60 0V{HD}" stroke="{do}" stroke-width="4"/><path fill="{do}" d="M-60 0l-7 20h14zM-60 {HD}l-7 -20h14z"/><path d="M-78 0H0M-78 {HD}H0" stroke="#999" stroke-width="2"/><g transform="translate(-60 800) rotate(-90)"><rect x="-90" y="-24" width="180" height="48" fill="#fff"/><text y="13" font-size="36" text-anchor="middle">{RH} mm</text></g>'
    rows=[('1992',('1992',)),('LOUNGE',('LOUNGE',)),('Happy',('Happy',)),('HOUR',('HOUR',)),('Khung hồng',('khung hong',)),('BUY 1 GET 1',('BUY 1 GET 1',)),('FREE',('FREE',)),('COCKTAILS & WINE',('COCKTAILS & WINE',)),('Khung giờ',('khung gio',)),('12:00 – 17:00',('12:00 – 17:00',))]
    yy=[104,219,329,539,659,764,884,1043,1117,1195]; call=''
    for (t,ns),y in zip(rows,yy):
        b=bb(*ns); my=min(max(y,b[1]+6),b[3]-6); x=max(p[0] for n,_,_,L in N if n in ns for u in L for q in [LineString(u).segmentize(4).coords] for p in q if abs(p[1]-my)<9)+4
        call+=f'<path d="M{x} {my}L1035 {y}" stroke="#777" stroke-width="2.2"/><circle cx="{x}" cy="{my}" r="6" fill="{do}"/><text x="1045" y="{y-3}" font-size="29">{t.replace("&","&amp;")}</text><text x="1045" y="{y+29}" font-size="29" fill="{do}">{round((b[2]-b[0])*KT)} × {round((b[3]-b[1])*KT)}</text>'
    lx,ly=500+199*.96,1216+22*.96; b=bb('ly cocktail','ruou cocktail'); c=bb('ly vang','ruou vang')
    call+=f'<g text-anchor="middle"><text x="280" y="1414" font-size="25">Ly cocktail</text><text x="280" y="1442" font-size="25" fill="{do}">{round((b[2]-b[0])*KT)} × {round((b[3]-b[1])*KT)}</text></g><path d="M{lx} {ly}L725 1221H960L1035 1272" fill="none" stroke="#777" stroke-width="2.2"/><circle cx="{lx}" cy="{ly}" r="6" fill="{do}"/><text x="1045" y="1279" font-size="29">Ly vang</text><text x="1045" y="1311" font-size="29" fill="{do}">{round((c[2]-c[0])*KT)} × {round((c[3]-c[1])*KT)}</text>'
    note='Ống LED neon: '+' · '.join(f'{a} {b:.1f} m'.replace('.',',') for a,b in dai.items())+f' · tổng {sum(dai.values()):.0f} m'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="2700" height="1920"><rect width="2700" height="1920" fill="#fff"/><text x="60" y="78" font-size="46">BẢNG 1992 LOUNGE · LED NEON · {RW} × {RH} mm</text><text x="2640" y="78" font-size="38" text-anchor="end" fill="{do}">KHỔ ĐÃ CHỐT</text><g transform="translate(60 190)">{neon}</g><g transform="translate(1290 190)">{ng(0,1000,-50,f"{RW} mm")}{dd}<rect width="1000" height="{HD}" rx="14" fill="#fff" stroke="#111" stroke-width="4"/>{net}{call}</g><text x="60" y="1822" font-size="32">{note}</text><text x="60" y="1874" font-size="32">{"Ống 8 mm, chữ nhỏ và chi tiết nhỏ ống 6 mm" if KT==1 else "Tất cả dùng ống 6 mm"}. Khung neon cách mép {round(40*KT)} mm. Kích thước chữ: ngang × cao (mm), tính theo tim ống.</text></svg>'
    open('x.html','w').write('<!doctype html><meta charset=utf8><style>@import url("'+__import__('os').path.abspath('../logotd/node_modules/@fontsource/be-vietnam-pro')+'/700.css");body{margin:0}svg{display:block}text{font-family:"Be Vietnam Pro";font-weight:700;fill:#111}</style>'+svg.replace('fill="#C4121A">','style="fill:#C4121A">'))

    # ong khac nhom co de nhau khong
    G=[(n,d,unary_union([LineString(t) for t in L])) for n,_,d,L in N]
    for a in range(len(G)):
        for b_ in range(a):
            z=(G[a][2].distance(G[b_][2])-(G[a][1]+G[b_][1])/2)*KT
            if z<6: print('sat nhau',G[a][0],'/',G[b_][0],round(z,1))
