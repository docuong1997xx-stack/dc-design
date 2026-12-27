import pickle,numpy as np,net2 as N,luoi,sys
from shapely.geometry import Polygon
from shapely.ops import unary_union
np.set_printoptions(precision=0,suppress=True)
S=pickle.load(open('khop.pkl','rb'))
sys.argv+=[] 
def giong(ks,n):
    q=[S[k][0][:n] for k in ks]; o=[np.median(x-q[0],axis=0)*[1,1,0] for x in q]; tb=np.mean([x-y for x,y in zip(q,o)],axis=0)
    for k,y in zip(ks,o): S[k][0][:n]=tb+y
giong(['f1','f2'],16); giong(['e1','e2','e3'],12)
if '-in' in sys.argv:
    for k,v in S.items(): print(k,*[a.round().astype(int).tolist() for a in v])
import sua
import tron; tron.tron(S)
S['B'][0][1]=[143,427,58]
G={k:unary_union([N.quet(q) for q in v]) for k,v in S.items()}
import coffee
for k in('C','o','f1','f2','ngang','e2','e3'): G.pop(k)
G.update(coffee.coffee())
Y=G['y']; chu=N.don(unary_union([g for k,g in G.items() if k!='luon']),sua.LOM,3)
gach=G['luon'].difference(Y.buffer(HO)) if (HO:=16) else 0
gan=Y.buffer(70); xa=gach.difference(gan.buffer(-25)); gach=unary_union([gach.buffer(-13,quad_segs=48).buffer(13,quad_segs=48).intersection(gan),xa])
gach=unary_union([g for g in gach.geoms if g.area>3000]).buffer(.3).buffer(-.3)
for r,ar in((14,70),(24,90)):
    th=chu.buffer(r,quad_segs=48).buffer(-r,quad_segs=48).difference(chu); them=[g.buffer(.05) for g in getattr(th,'geoms',[th]) if .5<g.area<ar and g.boundary.intersection(chu.buffer(.15)).length>.6*g.length]; chu=unary_union([chu,*them]); print('bo goc',r,len(them))
chu=chu.buffer(1.5,quad_segs=24).buffer(-3,quad_segs=24).buffer(1.5,quad_segs=24)
from scipy.ndimage import gaussian_filter1d
def vuottron(G,sg):
    out=[]
    for p in getattr(G,'geoms',[G]):
        R=[]
        for r in [p.exterior,*p.interiors]:
            n=int(r.length); q=np.array([r.interpolate(i/n,normalized=True).coords[0] for i in range(n)]); a=gaussian_filter1d(q,sg,axis=0,mode='wrap'); b=gaussian_filter1d(a,sg,axis=0,mode='wrap'); R.append(a)
        out.append(Polygon(R[0],R[1:]))
    return unary_union(out)
chu=vuottron(chu,sua.TRON); gach=vuottron(gach,3)
F=unary_union([chu,gach]); pickle.dump((S,F,chu,gach),open('F.pkl','wb')); w,l=99,0
for i,A in enumerate(F.geoms):
    for B in list(F.geoms)[i+1:]: print('khe giua 2 khoi %.1f'%A.distance(B),end=' | ')
print([round(p.area) for p in F.geoms],'hop le',F.is_valid,'mong nhat >=',max(q for q in range(4,40) if len(getattr(chu.buffer(-q/2),'geoms',[1]))<=len(chu.geoms)))
print('lo:',sorted(round(2*(Polygon(h).area/Polygon(h).length),1) for p in F.geoms for h in p.interiors))
print(F.bounds,len(F.geoms),[len(p.interiors) for p in F.geoms],'ho gach-chu %.1f mm'%gach.distance(chu))
luoi.ve('M1.png',30,30,1330,640,F,(0,0,0)); luoi.ve('M2.png',1600,20,2700,640,F,(0,0,0))
d=''.join('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in r.coords)+'Z' for p in F.geoms for r in [p.exterior,*p.interiors])
open('net.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='1900' height='450' viewBox='0 0 2700 640'><rect width='2700' height='640' fill='#fff'/><path d='{d}' fill-rule='evenodd'/></svg>")
