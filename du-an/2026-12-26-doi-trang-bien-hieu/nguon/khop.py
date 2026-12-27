import numpy as np,pickle,sys,warnings; warnings.filterwarnings('ignore')
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
import net2 as N2
from luoi import Q,K,OX,OY
import sua; sua.sua(N2.S); OFF=float(sys.argv[1]) if len(sys.argv)>1 else 4.5
im=np.asarray(Q).astype(float); R,Gg,B=im[...,0],im[...,1],im[...,2]
y=(R>185)&(Gg>140)&(R-B>85); y=nd.binary_closing(y,iterations=3)
l,n=nd.label(y); a=nd.sum(y,l,range(1,n+1)); y=np.isin(l,[i+1 for i in range(n) if a[i]>400])
h,n=nd.label(~y); a=nd.sum(~y,h,range(1,n+1)); y|=np.isin(h,[i+1 for i in range(n) if a[i]<45])
for hh in (N2.HO,N2.HO+[120,3]):
    import cv2; yy=y.astype(np.uint8); cv2.fillPoly(yy,[np.round(np.c_[(hh[:,0]-OX)/K,(hh[:,1]-OY)/K]).astype(np.int32)],0); y=yy>0
sd=(nd.distance_transform_edt(~y)-nd.distance_transform_edt(y)); sd=nd.gaussian_filter(sd,1.0)*K-OFF
gy,gx=np.gradient(sd,K)
def lay(A,p): return nd.map_coordinates(A,[(p[:,1]-OY)/K-.5,(p[:,0]-OX)/K-.5],order=1,mode='nearest')
import cv2
cs,_=cv2.findContours((sd<0).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
T=np.vstack([c[:,0,:][::3] for c in cs if len(c)>40]).astype(float); T=np.c_[(T[:,0]+.5)*K+OX,(T[:,1]+.5)*K+OY]
keys=[(k,i) for k,v in N2.S.items() for i in range(len(v))]
P=[N2.S[k][i].copy() for k,i in keys]; P0=[p.copy() for p in P]; BA=[N2.basis(p) for p in P]
def jac(p,b):
    c=N2.cur(p,b); J=np.zeros(c.shape+(p.size,)); m=len(p)
    J[:,0,0::3]=b[0]; J[:,1,1::3]=b[0]; J[:,2,2::3]=b[1]; return c,J
rob=lambda e,s:1/(1+(e/s)**2)**2
for it in range(14):
    CJ=[jac(p,b) for p,b in zip(P,BA)]
    off=np.r_[0,np.cumsum([p.size for p in P])]; N=off[-1]
    C=np.vstack([c for c,_ in CJ]); sid=np.concatenate([[i]*len(c) for i,(c,_) in enumerate(CJ)]); loc=np.concatenate([np.arange(len(c)) for c,_ in CJ])
    A=np.zeros((N,N)); g=np.zeros(N); s=max(5,24-2*it); er=[]
    def them(si,lo,nx,ny,sg,e,w):
        # e + n.dc + sg*dr/2
        for i in np.unique(si):
            m=si==i; J=CJ[i][1][lo[m]]; j=nx[m][:,None]*J[:,0]+ny[m][:,None]*J[:,1]+sg*.5*J[:,2]
            o=slice(off[i],off[i+1]); A[o,o]+=(j*w[m][:,None]).T@j; g[o]+=(j*w[m][:,None]).T@e[m]
    # diem bien goc -> net gan nhat
    D=np.hypot(T[:,0:1]-C[:,0],T[:,1:2]-C[:,1])-C[:,2]/2; m=D.argmin(1); e=D[np.arange(len(T)),m]; v=T-C[m,:2]; v/=np.hypot(*v.T)[:,None]+1e-9
    them(sid[m],loc[m],-v[:,0],-v[:,1],-1,e,rob(e,s)); er.append(np.median(abs(e))); er.append(np.percentile(abs(e),90))
    # bien net -> bien goc
    for i,(c,J) in enumerate(CJ):
        t=np.gradient(c[:,:2],axis=0); t/=np.hypot(*t.T)[:,None]+1e-9
        for z in(1,-1):
            nn=np.c_[-t[:,1],t[:,0]]*z; b=c[:,:2]+nn*c[:,2:]/2; D=np.hypot(b[:,0:1]-C[:,0],b[:,1:2]-C[:,1])-C[:,2]/2; D[:,sid==i]=9
            ok=(D.min(1)>-1.)&(np.arange(len(c))>2)&(np.arange(len(c))<len(c)-3); 
            if not ok.any(): continue
            e=lay(sd,b[ok]); ux,uy=lay(gx,b[ok]),lay(gy,b[ok]); jn=ux*nn[ok][:,0]+uy*nn[ok][:,1]
            jj=ux[:,None]*J[ok][:,0]+uy[:,None]*J[ok][:,1]+(jn*.5)[:,None]*J[ok][:,2]; w=rob(e,s)*.5; o=slice(off[i],off[i+1]); A[o,o]+=(jj*w[:,None]).T@jj; g[o]+=(jj*w[:,None]).T@e
    x=np.concatenate([p.ravel() for p in P]); x0=np.concatenate([p.ravel() for p in P0])
    lam=np.tile([.25,.25,.8],N//3); A[np.diag_indices(N)]+=lam+.5; g+=lam*(x-x0)
    dx=np.clip(-np.linalg.solve(A,g),-7,7)
    for i,p in enumerate(P):
        q=p+dx[off[i]:off[i+1]].reshape(-1,3); q[:,2]=np.clip(q[:,2],6,95)
        if len(p)>2 and np.allclose(p[0],p[-1]): q[-1]=q[0]
        P[i]=q
    if it in(3,7,11): BA=[N2.basis(p) for p in P]
print('lech giua %.1f mm, 90%% duoi %.1f mm'%tuple(er))
S2={}
for (k,i),p in zip(keys,P): S2.setdefault(k,[]).append([tuple(r) for r in p])
S2={k:[np.array(q) for q in v] for k,v in S2.items()}; pickle.dump(S2,open('khop.pkl','wb'))
