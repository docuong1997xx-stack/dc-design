"""Bang 1992 LOUNGE, LED neon, bo cuc moi theo anh chu gui 30/12. Ve theo kho 1000 x 1600, chay "ve2.py 0.8" ra kho 800 x 1250 (chu chot). Moi net la tim ong neon (mm)."""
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
V,H_,T,D,X,KEM,XA,C='#FFB52E','#FF2D8E','#FFFFFF','#FF2B3A','#1FA2FF','#FFE2AE','#1FA2FF','#FFE03A'
HD=1562.5   # 1250 / 0.8
ONG={'HOUR':12,'BUY 1 GET 1':8}   # con lai ong 6 mm
N=[] # (nhom, mau, day ong, net)
def add(nhom,mau,L): N.append((nhom,mau,ONG.get(nhom,6)/KT,[[(float(a),float(b)) for a,b in t] for t in L]))
def hcn(x,y,w,h,r): return arc(x+w-r,y+r,r,r,-90,0,16)+arc(x+w-r,y+h-r,r,r,0,90,16)+arc(x+r,y+h-r,r,r,90,180,16)+arc(x+r,y+r,r,r,180,270,16)+[(x+w-r,y)]
from shapely.geometry import Polygon
nghieng=lambda L,yb,k:aff(L,lambda x,y:(x-(y-yb)*k,y))
add('khung',V,[hcn(40,40,920,HD-80,62)])
add('1992',KEM,chu('¹992',92,.24,290,355,72)); add('LOUNGE',KEM,chu('LOUNGE',44,.5,310,345,184)); add('gach',KEM,[[(215,206),(315,206)],[(685,206),(785,206)]])
add('Happy',H_,[cat(P) for P in [
 [(128,433),(120,412),(135,380),(175,345),(225,312),(285,281),(325,272),(350,281),(353,306),(336,346),(300,398),(258,460),(215,521),(176,585)],
 [(455,262),(430,305),(401,351),(376,400),(362,432),(369,450)],
 [(136,512),(131,496),(146,474),(182,449),(235,421),(295,397),(360,377),(427,362)],
 [(508,335),(492,327),(465,339),(438,369),(430,391),(443,402),(468,387),(493,359),(514,330),(501,363),(490,385),(502,390),(525,369),(552,336),(581,312),(604,306),(615,318),(607,343),(585,364),(561,374),(549,368)],
 [(566,307),(545,350),(515,405),(497,436)],
 [(611,346),(645,317),(680,291),(704,285),(715,298),(707,323),(685,345),(661,356),(646,351)],
 [(662,287),(642,332),(615,380),(594,421)],
 [(765,270),(745,299),(730,322),(736,337),(756,331),(787,299),(824,256),(796,315),(770,364),(741,404),(711,421),(691,415),(692,398),(716,375),(760,354),(805,339),(838,322)]]])
q=np.radians(np.linspace(0,360,241)); g45=np.radians(-45)
O_=[(488+75*np.cos(t)*np.cos(g45)-56*np.sin(t)*np.sin(g45),525+75*np.cos(t)*np.sin(g45)+56*np.sin(t)*np.cos(g45)) for t in q]
add('HOUR',V,[[(305,475),(257,612)],[(405,467),(356,601)],[(266,542),(377,532)],O_,
 [(616,452),(596,510)]+cat([(596,510),(587,541),(592,565),(615,575),(650,567),(677,540),(694,496)])[1:]+[(712,445)],
 [(721,564),(767,438)]+cat([(767,438),(812,432),(843,443),(849,465),(833,487),(800,500),(744,507)])[1:],cat([(787,503),(808,538),(828,556),(847,561)])])
add('gach cong',V,[cat([(387,657),(450,637),(520,620),(610,607),(710,602),(780,607),(816,621)])])
# ly cocktail
lyx=[(282,730)]+cat([(282,730),(345,723),(410,721),(470,722),(532,729)])[1:]+[(437,828)]+cat([(437,828),(420,850),(416,875),(416,902),(427,929),(483,945)])[1:]+cat([(483,945),(455,953),(405,956),(355,953),(327,945)])[1:]+cat([(327,945),(383,929),(396,902),(396,875),(392,850),(375,828)])[1:]+[(282,730)]
lyx=[p for k,p in enumerate(lyx) if k==0 or p!=lyx[k-1]]
def cat_bo(L,bo):
    o=[]
    for t in L:
        z=LineString(t).difference(bo); o+=[list(q.coords) for q in getattr(z,'geoms',[z]) if q.length>6]
    return o
che=Polygon([(282,730),(532,729),(437,828),(375,828)]).buffer(12); cx,cy,R=278,731,62
add('chanh',C,cat_bo([arc(cx,cy,R,R,20,380)]+[[(cx+16*np.cos(t),cy+16*np.sin(t)),(cx+(R-13)*np.cos(t),cy+(R-13)*np.sin(t))] for t in np.radians(range(0,360,45))],che))
add('ly cocktail',XA,[lyx]); add('nuoc xanh',XA,[cat([(318,753),(360,749),(405,748),(450,749),(494,753)])])
# ly vang: tren muc ruou ong trang, duoi ong do
tr=cat([(583,666),(566,714),(557,752)]); ph=cat([(717,666),(724,712),(730,752)])
add('ly vang',T,[arc(650,664,67,13,0,360),tr,ph,cat([(604,692),(591,722),(586,742)])])
add('ruou vang',D,[cat([(557,756),(564,785),(590,815),(622,838),(628,868),(627,902),(616,929),(562,945)])+cat([(562,945),(590,954),(635,957),(680,954),(708,945)])[1:]+cat([(708,945),(657,929),(645,902),(644,868),(652,838),(700,813),(726,783),(731,756)])[1:],cat([(574,752),(610,757),(645,758),(680,757),(714,752)])])
add('tia trai',V,[[(192,813),(249,857)],[(167,865),(236,886)]]); add('tia phai',V,[[(814,810),(755,856)],[(834,863),(762,885)]])
pg=Polygon([(98,980),(921,976),(815,1234),(92,1234),(144,1110)]); pg=pg.buffer(-32,quad_segs=32).buffer(44,quad_segs=32).buffer(-12,quad_segs=32)
add('khung hong',H_,[list(pg.exterior.coords)])
add('BUY 1 GET 1',T,nghieng(chu('BUY 1 GET 1',66,.26,610,190,1007,{'1':1.2}),1073,.2))
add('FREE',H_,nghieng(vien(chu('FREE',88,.42,465,262,1110),24,3.5),1198,.24))
add('COCKTAILS & WINE',T,nghieng(chu('COCKTAILS & WINE',46,.32,640,177,1266),1312,.12))
add('khung gio',V,[hcn(150,1348,700,106,53)]); add('dong ho',V,[arc(232,1401,34,34,-90,270,60),[(232,1382),(232,1402),(246,1409)]])
add('12:00 – 17:00',KEM,nghieng(chu('12:00 – 17:00',56,.24,480,315,1373),1429,.14))
NUOC=[('#0A7BE8',[(300,755),(512,755),(437,828),(420,836),(392,836),(375,828)]),('#D4001C',tr[-1:]+cat([(557,756),(564,785),(590,815),(622,838)])+cat([(652,838),(700,813),(726,783),(731,756)]))]
LG=lambda L:sum(LineString(t).length for t in L)*KT
bb=lambda *ns:(lambda A:(A[:,0].min(),A[:,1].min(),A[:,0].max(),A[:,1].max()))(np.array([p for n,_,_,L in N if n in ns for t in L for p in t]))
if __name__=='__main__':
    RW,RH=round(1000*KT),round(HD*KT)
    ten={V:'vàng ấm',H_:'hồng',T:'trắng',KEM:'trắng ấm',D:'đỏ',C:'vàng chanh',XA:'xanh dương'}; dai={}
    for n,mau,d,L in N: dai[ten[mau]]=dai.get(ten[mau],0)+LG(L)/1000
    print({a:round(b,1) for a,b in dai.items()},round(sum(dai.values()),1)); print({n:[round(v) for v in bb(n)] for n,*_ in N})
    P=lambda t:'M'+'L'.join('%.1f %.1f'%p for p in t)
    B={n:'' for n in 'abcd'}; net=''
    for n,mau,d,L in N:
        p=''.join(map(P,L)); s=f'fill="none" stroke-linecap="round" stroke-linejoin="round" d="{p}"'
        B['a']+=f'<path {s} stroke="{mau}" stroke-width="{d*3.2}"/>'; B['b']+=f'<path {s} stroke="{mau}" stroke-width="{d*1.5}"/>'; B['c']+=f'<path {s} stroke="{mau}" stroke-width="{d}"/>'
        tr={T:'#fff',KEM:'#FFF9EC',V:'#FFF0BE',H_:'#FFD3EA',D:'#FFC2B4',XA:'#D6F0FF'}.get(mau,'#FFFBD0'); B['d']+=f'<path {s} stroke="{tr}" stroke-width="{d*.5}"/>'
        net+=f'<path {s} stroke="{ {T:"#222",KEM:"#8a6a2a",V:"#D48A00",H_:"#E0117A",XA:"#0072C9",D:"#D01020"}.get(mau,mau) if mau!="#FFE03A" else "#b79a00"}" stroke-width="4.5"/>'
    NN=''.join(f'<path fill="{c}" d="{P(q)}z"/>' for c,q in NUOC)
    neon=f'<defs><filter id="f1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="20"/></filter><filter id="f2"><feGaussianBlur stdDeviation="6"/></filter></defs><rect width="1000" height="{HD}" rx="14" fill="#0b0a0c"/><rect x="2" y="2" width="996" height="{HD-4}" rx="13" fill="none" stroke="#3a3a3f" stroke-width="4"/><g filter="url(#f1)" opacity=".5">{B["a"]}</g><g filter="url(#f2)" opacity=".55">{NN}</g><g filter="url(#f2)" opacity=".85">{B["b"]}</g>{B["c"]}{B["d"]}'
    do='#C4121A'
    def ng(a,b,y,t): w=len(t)*24+20; return f'<path d="M{a} {y}H{b}" stroke="{do}" stroke-width="4"/><path fill="{do}" d="M{a} {y}l20 -7v14zM{b} {y}l-20 -7v14z"/><path d="M{a} {y-18}V{y+60}M{b} {y-18}V{y+60}" stroke="#999" stroke-width="2"/><rect x="{(a+b)/2-w/2}" y="{y-24}" width="{w}" height="48" fill="#fff"/><text x="{(a+b)/2}" y="{y+13}" font-size="36" text-anchor="middle">{t}</text>'
    dd=f'<path d="M-60 0V{HD}" stroke="{do}" stroke-width="4"/><path fill="{do}" d="M-60 0l-7 20h14zM-60 {HD}l-7 -20h14z"/><path d="M-78 0H0M-78 {HD}H0" stroke="#999" stroke-width="2"/><g transform="translate(-60 800) rotate(-90)"><rect x="-90" y="-24" width="180" height="48" fill="#fff"/><text y="13" font-size="36" text-anchor="middle">{RH} mm</text></g>'
    rows=[('1992',('1992',)),('LOUNGE',('LOUNGE',)),('Happy',('Happy',)),('HOUR',('HOUR',)),('Ly vang',('ly vang','ruou vang')),('Khung hồng',('khung hong',)),('BUY 1 GET 1',('BUY 1 GET 1',)),('FREE',('FREE',)),('COCKTAILS & WINE',('COCKTAILS & WINE',)),('Khung giờ',('khung gio',)),('12:00 – 17:00',('12:00 – 17:00',))]
    yy=[100,206,330,520,720,935,1040,1150,1265,1370,1475]; call=''
    for (t,ns),y in zip(rows,yy):
        b=bb(*ns); my=min(max(y,b[1]+6),b[3]-6); my={'LOUNGE':226,'Khung hồng':1010,'Khung giờ':1385,'12:00 – 17:00':1420}.get(t,my); x=max(p[0] for n,_,_,L in N if n in ns for u in L for q in [LineString(u).segmentize(4).coords] for p in q if abs(p[1]-my)<9)+4
        call+=f'<path d="M{x} {my}L1035 {y}" stroke="#777" stroke-width="2.2"/><circle cx="{x}" cy="{my}" r="6" fill="{do}"/><text x="1045" y="{y-3}" font-size="29">{t.replace("&","&amp;")}</text><text x="1045" y="{y+29}" font-size="29" fill="{do}">{round((b[2]-b[0])*KT)} × {round((b[3]-b[1])*KT)}</text>'
    b=bb('ly cocktail'); call+=f'<g text-anchor="middle"><text x="180" y="926" font-size="25">Ly cocktail</text><text x="180" y="954" font-size="25" fill="{do}">{round((b[2]-b[0])*KT)} × {round((b[3]-b[1])*KT)}</text></g>'
    note='Ống LED neon: '+' · '.join(f'{a} {b:.1f} m'.replace('.',',') for a,b in dai.items())+f' · tổng {sum(dai.values()):.0f} m'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="2700" height="1920"><rect width="2700" height="1920" fill="#fff"/><text x="60" y="78" font-size="46">BẢNG 1992 LOUNGE · LED NEON · {RW} × {RH} mm</text><text x="2640" y="78" font-size="38" text-anchor="end" fill="{do}">MẪU MỚI · BẢN DUYỆT</text><g transform="translate(60 190)">{neon}</g><g transform="translate(1290 190)">{ng(0,1000,-50,f"{RW} mm")}{dd}<rect width="1000" height="{HD}" rx="14" fill="#fff" stroke="#111" stroke-width="4"/>{net}{call}</g><text x="60" y="1822" font-size="32">{note}</text><text x="60" y="1874" font-size="32">HOUR ống 12 mm, BUY 1 GET 1 ống 8 mm, còn lại 6 mm. Khung neon cách mép {round(40*KT)} mm. Kích thước chữ: ngang × cao (mm), tính theo tim ống.</text></svg>'
    open('x.html','w').write('<!doctype html><meta charset=utf8><style>@import url("'+__import__('os').path.abspath('../logotd/node_modules/@fontsource/be-vietnam-pro')+'/700.css");body{margin:0}svg{display:block}text{font-family:"Be Vietnam Pro";font-weight:700;fill:#111}</style>'+svg.replace('fill="#C4121A">','style="fill:#C4121A">'))

    # ong khac nhom co de nhau khong
    G=[(n,d,unary_union([LineString(t) for t in L])) for n,_,d,L in N]
    for a in range(len(G)):
        for b_ in range(a):
            z=(G[a][2].distance(G[b_][2])-(G[a][1]+G[b_][1])/2)*KT
            if z<6: print('sat nhau',G[a][0],'/',G[b_][0],round(z,1))
