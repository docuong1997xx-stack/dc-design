import json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
F=iv(TTFont('../fonts/montserrat.ttf'),{'wght':800}); gs=F.getGlyphSet(); cm=F.getBestCmap(); U=F['head'].unitsPerEm; CH=F['OS/2'].sCapHeight/U
def rings(n):
    p=DecomposingRecordingPen(gs); gs[n].draw(p); R=[]
    for op,a in p.value:
        if op=='moveTo': R.append([a[0]])
        elif op=='lineTo': R[-1].append(a[0])
        elif op=='curveTo':
            P=R[-1][-1]
            for k in range(1,9): t=k/8; R[-1].append(tuple((1-t)**3*P[i]+3*t*(1-t)**2*a[0][i]+3*t*t*(1-t)*a[1][i]+t**3*a[2][i] for i in(0,1)))
        elif op=='qCurveTo':
            P=R[-1][-1]; q=list(a)
            for i in range(len(q)-1):
                c=q[i]; z=q[-1] if i==len(q)-2 else ((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2)
                for k in range(1,9): t=k/8; R[-1].append(tuple((1-t)**2*P[j]+2*t*(1-t)*c[j]+t*t*z[j] for j in(0,1)))
                P=z
    return R
def area(r): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2
def line(s,cx,base,cap,ls=0,w=None):
    z=cap/CH/U
    adv=lambda ls:sum(gs[cm[ord(c)]].width*z+ls for c in s)-ls
    if w: ls+=(w-adv(ls))/(len(s)-1)
    x=cx-adv(ls)/2; o=[]
    for c in s:
        n=cm[ord(c)]; R=[[(x+u*z,base-v*z) for u,v in r] for r in rings(n)]
        if R:
            sg=[area(r) for r in R]; big=max(sg,key=abs); pos=unary_union([Polygon(r).buffer(0) for r,a in zip(R,sg) if a*big>0]); neg=unary_union([Polygon(r).buffer(0) for r,a in zip(R,sg) if a*big<0]); g=pos.difference(neg)
            for p in (g.geoms if hasattr(g,'geoms') else [g]): o.append(['c',[list(map(list,p.exterior.coords))]+[list(map(list,i.coords)) for i in p.interiors]])
        x+=gs[n].width*z+ls
    return o,adv(ls)

import math
from shapely.geometry import Point
def pl(P): return [[list(map(list,p.exterior.coords))]+[list(map(list,q.coords)) for q in p.interiors] for p in (P.geoms if hasattr(P,'geoms') else [P])]
def P_(items): return unary_union([Polygon(p[1][0],p[1][1:]).buffer(0) for p in items])
def rb(x0,y0,x1,y1,r): return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=16)
def out(f,nen,vien,A,hop=()):
    G={'nen-alu':{'color':'#0F2F57','items':[['n',pl(nen)[0]]]},'vien':{'color':vien,'items':[['v',p] for p in pl(nen.difference(nen.buffer(-45,join_style=2)))]},'mat-mica-vang':{'color':'#FFFFFF','items':A},'chu-dich-vu':{'color':'#FFFFFF','items':[]}}
    if hop: G['hd-vien']={'color':vien,'items':[['h',p] for h,_ in hop for p in pl(h.difference(h.buffer(-12)))]}; G['hd-mica']={'color':'#FFFFFF','items':[['h',pl(h.buffer(-13))[0]] for h,_ in hop]}; G['hd-mat']={'color':'#0F2F57','items':[['h',p] for h,c in hop for p in pl(h.buffer(-12).difference(c))]}
    json.dump({'2':{'meta':{'R':0},'groups':G}},open(f,'w'))
# bien nha hang 5000x600
A,a=line('HẢI SẢN',1980,500,330,14); fish=Point(0,0).buffer(1,quad_segs=48)
from shapely import affinity as af
cx,cy=375,300; th=af.translate(af.scale(fish,150,82),cx-22,cy); tail=Polygon([(cx+92,cy),(cx+188,cy-92),(cx+162,cy),(cx+188,cy+92)]); mat=Point(cx-112,cy-18).buffer(13); mang=Point(cx-190,cy).buffer(140).buffer(5).difference(Point(cx-190,cy).buffer(135)).intersection(th.buffer(-14)); vi=Polygon([(cx-40,cy-74),(cx+40,cy-128),(cx+48,cy-66)])
ca=unary_union([th,tail,vi]).difference(unary_union([mat,mang])); song=unary_union([Polygon([(x,cy+128+10*math.sin(x/16)) for x in range(cx-120,cx+121,4)]+[(x,cy+142+10*math.sin(x/16)) for x in range(cx+120,cx-121,-4)])])
B,b=line('NHÀ HÀNG',4080,268,118,8); C,c=line('NƯỚNG • LẨU • HẤP',4080,438,82,2); print('hai san',a,b,c)
out('geo_ey2.json',box(0,0,5000,600),'#C9A14A',A,[(Point(cx,cy).buffer(245,quad_segs=48),unary_union([ca,song])),(rb(4080-745,55,4080+745,545,60),unary_union([P_(B),P_(C)]))])
# bien xuong
X0,X1,Y0,Y1=1130,3870,-1080,600; D,_=line('XƯỞNG QUẢNG CÁO',2500,-700,150,4); E1,_=line('DC DESIGN',2500,-260,285,2); F1,_=line('XE CÀ PHÊ',2500,75,165,6); H1,_=line('BIỂN HIỆU',2500,400,165,6)
vach=[['c',[[[2100,-60],[2900,-60],[2900,-48],[2100,-48]]]]]
out('geo_dc2.json',rb(X0,Y0,X1,Y1,120),'#C8161F',D+E1+F1+H1)
X={}
for k,t,c_,s_ in(('B1','COFFEE',250,26),('B2','CÀ PHÊ',120,18),('C1','CÀ PHÊ',250,30),('C2','SỮA ĐÁ',120,16)):
    v,w=line(t,2500,0,c_,s_); X[k]=[p[1] for p in v]; print(t,w)
json.dump(X,open('geo_xe2.json','w'))
