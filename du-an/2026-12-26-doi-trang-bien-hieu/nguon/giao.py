import pickle
from shapely.affinity import affine_transform
from shapely.geometry import LineString
S,F,chu,gach=pickle.load(open('F.pkl','rb')); x0,y0,x1,y1=F.bounds; k=2620/(x1-x0); H=(y1-y0)*k; M=90
F=affine_transform(F,[k,0,0,k,M-x0*k,M-y0*k]); d=''.join('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in r.coords)+'Z' for p in F.geoms for r in [p.exterior,*p.interiors])
open('net.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='1900' height='{1900*(H+2*M)/(2620+2*M):.0f}' viewBox='0 0 {2620+2*M} {H+2*M:.1f}'><rect width='3000' height='1000' fill='#fff'/><path d='{d}' fill-rule='evenodd'/></svg>"); print('2620 x %.0f'%H, 1900*(H+2*M)/(2620+2*M))
import pickle as p; p.dump(F,open('F2620.pkl','wb'))
from map import G
for n,g in(('cu',G),('moi',pickle.load(open('F.pkl','rb'))[1])):
    c=LineString([(640,160),(800,232)]); print(n,'than k %.1f'%max(q.length for q in getattr(g.intersection(c),'geoms',[g.intersection(c)])),'gach x=1700: %.1f'%max(q.length for q in getattr(g.intersection(LineString([(1700,420),(1700,560)])),'geoms',[g.intersection(LineString([(1700,420),(1700,560)]))])),'dien tich %.0f'%g.area)
