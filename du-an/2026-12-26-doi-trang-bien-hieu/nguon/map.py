import re,sys,numpy as np
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
from scipy.ndimage import gaussian_filter1d
N='/home/user/dc-design/du-an/2026-12-26-doi-trang-bien-hieu/thiet-ke/ban-cu-net-mong/chu-bakery-coffee-den-khong-vien-BAN-DUYET.svg'
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
def flat(d):
    p=RecordingPen(); parse_path(d,p); R=[];c=None
    for o,a in p.value:
        if o=='moveTo': R.append([a[0]])
        elif o=='lineTo': R[-1].append(a[0])
        elif o=='curveTo':
            b=np.array([R[-1][-1],*a]); u=np.linspace(0,1,25)[1:,None]; R[-1]+=list(map(tuple,(1-u)**3*b[0]+3*(1-u)**2*u*b[1]+3*(1-u)*u*u*b[2]+u**3*b[3]))
    return R
t=open(N).read(); G=None
for d in re.findall(r'<path [^>]*? d="([^"]*)"',t):
    P=None
    for r in flat(d): q=Polygon(r).buffer(0); P=q if P is None else P.symmetric_difference(q)
    G=P if G is None else G.union(P)
ps=list(G.geoms) if hasattr(G,'geoms') else [G]; print(len(ps),[len(p.interiors) for p in ps],G.bounds)
def fat(G,do,di,cl,op):
    out=[]
    for p in (G.geoms if hasattr(G,'geoms') else [G]):
        o=Polygon(p.exterior).buffer(do,quad_segs=24).buffer(cl,quad_segs=24).buffer(-cl,quad_segs=24)
        hs=[]
        for h in p.interiors:
            q=Polygon(h).buffer(-di,quad_segs=24); 
            if q.is_empty: print('mat lo',h.centroid if hasattr(h,'centroid') else '',Polygon(h).area); q=Polygon(h).buffer(-di/3)
            q=q.buffer(-op,quad_segs=24).buffer(op,quad_segs=24) if not q.buffer(-op).is_empty else q
            hs.append(q)
        out.append(o.difference(unary_union(hs)))
    return unary_union(out)
def smooth(ring,sig):
    c=np.array(ring.coords)[:-1]; from shapely.geometry import LinearRing
    L=LinearRing(c); n=max(40,int(L.length/1.0)); P=np.array([L.interpolate(i/n,normalized=True).coords[0] for i in range(n)])
    return gaussian_filter1d(P,sig,axis=0,mode='wrap')
if __name__=='__main__':
    V=[]
    for do,di,cl,op,sg in ((9,4,8,3,8),(14,5,12,3,12)):
        F=fat(G,do,di,cl,op); d=''; 
        for p in (F.geoms if hasattr(F,'geoms') else [F]):
            for r in [p.exterior,*p.interiors]: d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in smooth(r,sg if Polygon(r).area>3000 else 3))+'Z'
        V.append(d)
    x=f"<svg xmlns='http://www.w3.org/2000/svg' width='1900' viewBox='-20 -20 2740 1400'><rect x='-20' y='-20' width='2740' height='1400' fill='#fff'/>"+''.join(f"<g transform='translate(0 {i*690})'><path d='{d}' fill-rule='evenodd'/></g>" for i,d in enumerate(V))+'</svg>'
    open('map.svg','w').write(x)
