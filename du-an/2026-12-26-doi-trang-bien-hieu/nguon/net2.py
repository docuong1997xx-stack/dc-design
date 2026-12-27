import numpy as np
from scipy.sparse import diags,csr_matrix
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter1d
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
import net
S={k:[np.array(q,float) for q in v] for k,v in net.S.items()}
for k,v in S.items():
    for q in v: q[:,2]+=net.ADD if k!='luon' else 8
f=np.array([(2160,318,22),(2200,272,22),(2244,212,24),(2280,145,26),(2288,100,26),(2266,82,24),(2230,110,30),(2195,175,36),(2165,250,40),(2140,330,42),(2122,405,42),(2108,470,40),(2115,508,38),(2140,495,34),(2164,446,30),(2179,392,28),(2186,345,28)],float); f[:,2]+=9.5
S['f1']=[f]; S['f2']=[f+[120,3,0]]
HO=np.array([(2188,264),(2200,215),(2218,168),(2243,120),(2262,102),(2269,116),(2259,152),(2234,205),(2202,254)],float)
SMD=55.
def basis(P,sm=None,h=2.5):
    """duong tam = B@P : tuyen tinh, it doi do cong nhat; be day cung la duong cong muot"""
    sm=sm or SMD; m=len(P)
    if m==2: t=np.linspace(0,1,max(20,int(np.hypot(*(P[1]-P[0])[:2])/h))); A=np.c_[1-t,t]; return A,A
    if np.allclose(P[0],P[-1]):
        k=m-1; ix=np.arange(-5,k+6)%k; B,W=basis(P[ix]+0,sm,h); c=B@P[ix][:,:2]; n=len(c)
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; D=np.hypot(*(c-P[0,:2]).T); i=np.argmin(np.where(np.arange(n)<n//2,D,9e9)); j=n//2+np.argmin(D[n//2:])
        def gap(M): R=np.zeros((j-i+1,m)); [R.__setitem__((slice(None),z),R[:,z]+M[i:j+1,q]) for q,z in enumerate(ix)]; return R
        return gap(B),gap(W)
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; s0=s.copy()
    for rep in range(3):
        n=int(s[-1]/h)+1; t=np.linspace(0,s[-1],n); h_=t[1]
        i0=np.clip(np.searchsorted(t,s)-1,0,n-2); u=(s-t[i0])/h_; a=np.arange(m)
        A=csr_matrix((np.r_[1-u,u],(np.r_[a,a],np.r_[i0,i0+1])),shape=(m,n))
        D3=diags([-1.,3.,-3.,1.],[0,1,2,3],shape=(n-3,n)); D2=diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))
        w=np.ones(m); w[[0,-1]]=5; Q=diags(w)
        B=splu((A.T@Q@A+(D3.T@D3)*(sm**6/h_**5/1200/60)+(D2.T@D2)*(sm**3/h_**3*2e-5)).tocsc()).solve((A.T@Q).toarray())
        W=splu((A.T@A+(D2.T@D2)*(20**4/h_**3/60)).tocsc()).solve(A.T.toarray())
        c=B@P[:,:2]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; s=np.interp(s,t,L)
    return B,W
def cur(P,b): return np.c_[b[0]@P[:,:2],b[1]@P[:,2]]
def quet(P,b=None):
    from scipy.interpolate import CubicSpline
    c=cur(P,b or basis(P)); u=np.arange(len(c)); uu=np.linspace(0,len(c)-1,len(c)*3); c=np.c_[tuple(CubicSpline(u,c[:,i])(uu) for i in range(3))]
    d=[Point(x,y).buffer(w/2,quad_segs=48) for x,y,w in c]; return unary_union([a.union(b).convex_hull for a,b in zip(d,d[1:])])
def don(F,lom=3.5,loi=2.5):
    F=F.buffer(lom,quad_segs=24).buffer(-lom-loi,quad_segs=24).buffer(loi,quad_segs=24)
    return unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>350]) for p in (F.geoms if hasattr(F,'geoms') else [F])])
