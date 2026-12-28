import json,math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union as U
from shapely import affinity as A
def rnd(g,r): return g.buffer(-r).buffer(2*r).buffer(-r)
RIM,Z0=1150,560
bowl=Polygon([(-396.2,RIM),(396.2,RIM),(62,Z0),(-62,Z0)]).buffer(14)
stem=Polygon([(-62,600),(62,600),(60,300),(66,130),(-66,130),(-60,300)])
foot=Polygon([(-66,170),(66,170),(120,112),(240,84),(240,52),(-240,52),(-240,84),(-120,112)]).buffer(12)
glass=U([bowl,stem,foot]).buffer(18).buffer(-18)
inn=Polygon([(-396.2,RIM),(396.2,RIM),(62,Z0),(-62,Z0)]).buffer(-26)
def wave(z,a,n,ph): 
    p=[(x,z+a*math.sin(x/760*2*math.pi*n+ph)) for x in range(-420,421,10)]; return Polygon(p+[(420,300),(-420,300)])
L=1065
l1=inn.intersection(wave(L,9,1.5,0)); l2=inn.intersection(wave(890,14,1.6,1.2)); l3=inn.intersection(wave(745,11,2.2,.4))
y=l1.difference(l2.buffer(3)); o=l2.difference(l3.buffer(3)); r=l3
ice=[A.rotate(box(-62,-62,62,62),q).buffer(9) for q in(18,-14,30)]
ice=[A.translate(i,x,z) for i,(x,z) in zip(ice,[(-150,985),(25,1005),(175,960)])]
ice=[i.intersection(inn) for i in ice]
c=(-301.2,1205); R=158
cam=Point(c).buffer(R,64); ruot=Point(c).buffer(R-22,64); mui=[]
for k in range(8):
    a=math.radians(k*45+10); b=math.radians(k*45+55); w=Polygon([c]+[(c[0]+200*math.cos(a+(b-a)*t/8),c[1]+200*math.sin(a+(b-a)*t/8)) for t in range(9)])
    mui.append(rnd(w.buffer(-7).intersection(Point(c).buffer(R-34,64)),6))
ong=LineString([(95,900),(222,1420),(345,1452)]).buffer(24,cap_style=2,join_style=1)
soc=[]; ln=LineString([(95,900),(222,1420),(345,1452)])
for i in range(0,int(ln.length),92):
    from shapely.ops import substring
    soc.append(substring(ln,i,min(i+46,ln.length)).buffer(24,cap_style=2,join_style=1))
soc=U(soc).intersection(ong)
kinh=glass.difference(inn.buffer(2))
bong=Polygon([(262,1010),(296,1040),(150,775),(128,765)]).buffer(5)
# lop: ten, hinh, mau, cao hon mat (mm)
ongn=ong.difference(ice[1].buffer(3)).difference(ice[2].buffer(3))
ongn=max(ongn.geoms,key=lambda g:g.area) if hasattr(ongn,'geoms') else ongn
camn=cam
de=U([glass,cam,ong,inn]).buffer(20).buffer(12).buffer(-12)
de=Polygon(de.exterior)
kinhn=kinh.difference(cam.buffer(3)).difference(ong.buffer(3))
cut=lambda g:g.difference(cam.buffer(3))
Lop=[('kinh',kinhn,'#7FCDE6',3),('vang',cut(y).difference(ongn.buffer(3)).difference(U(ice).buffer(3)),'#FFC400',3),('cam',o.difference(U(ice).buffer(3)).difference(ongn.buffer(3)),'#FF7A00',3),('do',r,'#D9142B',3),
('da',U(ice).difference(cam.buffer(3)),'#D3ECF7',3),('ong',ongn.difference(soc),'#FFFFFF',3),('soc',soc.intersection(ongn),'#E0182D',3),('vo',cam.difference(ruot.buffer(1)),'#FF8A00',3),('cui',ruot.difference(U(mui).buffer(1)),'#FFF1C9',3),('mui',U(mui),'#FFA51E',3)]
def P(g):
    gs=[g] if g.geom_type=='Polygon' else [q for q in getattr(g,'geoms',[]) if q.geom_type=='Polygon']
    return [[[(round(a,2),round(b,2)) for a,b in rr.coords] for rr in [q.exterior,*q.interiors]] for q in gs if q.area>150]
x0,z0,x1,z1=de.bounds; print('vien',de.bounds,'rong',x1-x0,'cao',z1-z0)
json.dump(dict(b=de.bounds,de=P(de),lop=[(n,P(g),m,h) for n,g,m,h in Lop]),open('h.json','w'))
