"""Ve lai hinh logo Kelly Spa thanh net vector (don vi: luoi 104 x 94 cua hinh khach)"""
import numpy as np, sys
sys.path.insert(0,'../lounge')
from shapely.geometry import Point,MultiPoint,Polygon
from shapely.ops import unary_union
def cat(P,n=12):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]; T=[0]
        for u,v in((a,b),(b,c),(c,d)): T.append(T[-1]+max(np.linalg.norm((v-u)[:2]),1e-6)**.5)
        for t in np.linspace(T[1],T[2],n,endpoint=False):
            f=lambda p,q,s,e:(e-t)/(e-s)*p+(t-s)/(e-s)*q
            A1,A2,A3=f(a,b,T[0],T[1]),f(b,c,T[1],T[2]),f(c,d,T[2],T[3]); B1,B2=f(A1,A2,T[0],T[2]),f(A2,A3,T[1],T[3]); o.append(f(B1,B2,T[1],T[2]))
    return np.array(o+[P[-1]])
def net(P,n=12):
    Q=cat(P,n); C=[Point(x,y).buffer(max(w,.25)/2,quad_segs=10) for x,y,w in Q]
    return unary_union([unary_union([a,b]).convex_hull for a,b in zip(C,C[1:])])
def vong(a,b,w): t=np.radians(np.linspace(a,b,50)); return net([(48.5+38.5*np.cos(v),46.2+38.5*np.sin(v),w) for v in t],2)
N=[vong(-54,-232,1.9),vong(-46,-11,1.9),
net([(84,58.6,1.2),(84.8,61,1.5),(83.4,65,1.7),(80,69.8,1.8),(76,74,1.8),(71,79,1.8),(65,83,1.9),(58,85.5,2),(50,86,2.2),(42,85,1.9),(33.5,82.2,1.8),(26,79,1.6)]),
net([(58.3,12.4,.4),(53,12.9,1),(48,15.4,1.4),(44,19.7,1.5),(41.2,25,1.6),(40,29,1.7),(38,32.2,1.7),(34.5,34.4,1.8),(30.6,36,1.8),(28.7,37.8,1.8),(29.4,40,1.6),(31.6,42.4,1.5),(29.6,43.9,1.6),(29.2,45.4,1.6),(30.3,46.9,1.5),(28.6,48.6,1.7),(29.2,50.3,1.6),(30,52,1.6),(28.6,54.4,1.7),(27.7,57,1.8),(29.6,59.5,1.8),(34,60.5,1.8),(39,61.2,1.7),(43,63.6,1.4),(46,67,1),(47.9,70,.4)]),
net([(36.7,26.9,.3),(37.6,28.8,1),(39.4,30.2,1.4)]),net([(30.3,46.9,1.2),(32.5,48.7,.3)]),
net([(49.4,17.5,.3),(48.9,22,1.6),(49.9,26,2),(52.5,30,2),(56,33.7,2.1),(60,36.4,2.2),(65,38.1,2.3),(72,38.7,2.2),(80,38.3,2.2),(86,38.5,2),(90,39.9,1.4),(94,43,1),(96.7,46.6,.3)]),
net([(49.3,24,1.2),(50.2,30,1.4),(52.7,34.8,1.8),(57,39,2),(62,41.7,2.1),(68,43.6,2.2),(76,44.8,2.3),(84,46.3,2.3),(90,49.3,2.2),(93.2,54,2.2),(93.8,59,1.9),(92,64,1.6),(88.5,67.1,1.4),(85,68,1.5),(81.6,67.8,1.3)]),
net([(49.2,20,.8),(48.5,26,1.8),(49.2,33,2),(52,38.5,2),(57,43.2,2.1),(63,47.2,2.1),(69,50.2,2.2),(76,53.3,2.2),(82,56,2.1),(85.4,58.8,1.7),(86.7,62,1.3),(85.6,65.4,1.1),(82.6,67.9,1.1)]),
net([(54.2,43.8,.5),(56.5,48.5,1.6),(58.3,54,2),(59,60,2.2),(58.5,65.5,2.2),(56,70,2.2),(51.5,72.8,2.3),(46,73,2.1),(39,71.2,1.9),(32,69.6,1.9),(27,69.8,1.9),(24,71.8,1.9),(23,75,1.9),(24.2,78,1.9),(27,80,1.5)]),
net([(60.2,47.8,.5),(62.3,52,1.5),(64.5,58,1.8),(65.6,64,2),(65.2,70,2),(63,75,2.1),(59,77.9,2.2),(53,78.3,2.2),(46.5,76.8,2.1),(40,74.4,1.9),(33.5,72.3,1.5),(28.5,72,1.3),(25.7,73.7,1),(25.2,76,.8)]),
net([(65,49.8,.8),(67.5,54,1.5),(70,59,1.7),(71.8,65,1.8),(72.4,71,1.8),(72,77.5,1.7)]),
net([(49.5,85.4,2),(42.5,82,1.8),(36,78,1.7),(32,75.6,1.5),(29,75,1.3),(27,76.2,1),(26.8,78,1),(28,80,1)])]
c=np.array([69.3,22.4]); hoa=[]
for t in((74.6,12.4),(60.6,14.8),(57.6,28.9),(70.6,35.2),(79,27)):
    t=np.array(t,float); d=(t-c)/np.linalg.norm(t-c); L=np.linalg.norm(t-c); n=np.array([-d[1],d[0]]); s=lambda a,b:c+d*L*a+n*b
    Q=cat([s(.12,0),s(.35,2.1),s(.66,2.6),s(.9,1.2),t],8); R=cat([t,s(.9,-1.2),s(.66,-2.6),s(.35,-2.1),s(.12,0)],8); g=Polygon(np.vstack([Q,R])).buffer(.3)
    hoa.append((g.buffer(.35),g.buffer(-.95),net([(*s(.3,0),.7),(*s(.62,0),.3)])))
H=unary_union([h[0] for h in hoa]); lo=unary_union([h[1] for h in hoa]).difference(Point(c).buffer(2.4)); H=H.difference(lo).union(Point(c).buffer(1.7)).union(unary_union([h[2] for h in hoa]))
G=unary_union(N).difference(unary_union([h[0] for h in hoa]).buffer(.7)).union(H); G=G.buffer(.12).buffer(-.12).simplify(.012)
D=''.join('M'+'L'.join('%.3f %.3f'%p for p in r.coords[:-1])+'Z' for p in getattr(G,'geoms',[G]) for r in[p.exterior,*p.interiors])
if __name__=='__main__':
    f=''.join(f'@font-face{{font-family:{n[:3]};src:url(npm/node_modules/@fontsource/{n}/files/{n}-latin-400-normal.woff2)}}' for n in('great-vibes','alex-brush','allura','italianno'))
    open('l.html','w').write(f'<style>{f}body{{margin:0;background:#4b342a;color:#fff}}div{{font-size:230px;line-height:270px}}</style><img src=a.png width=832 style="position:absolute;left:0;top:0"><svg viewBox="0 0 104 94" width=832 style="position:absolute;left:840px;top:0"><path d="{D}" fill="#fff"/></svg><img src=b.png width=900 style="position:absolute;top:770px"><div style="position:absolute;top:1040px;left:0;white-space:nowrap"><span style="font-family:gre">Kelly Spa</span> <span style="font-family:ale">Kelly Spa</span><br><span style="font-family:all">Kelly Spa</span> <span style="font-family:ita">Kelly Spa</span></div>')
