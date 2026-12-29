"""Logo Ken Spa: chuyen net vun thanh duong cong muot de cat CNC, don vi mm, bien 4500"""
import re,json,math,numpy as np
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
s=open('/home/user/dc-design/du-an/2026-12-25-ken-spa-bien-hieu/thiet-ke/CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.svg').read()
d=re.search(r'id="mat-alu-long-logo"[^>]*? d="([^"]*)"',s).group(1); subs=[x for x in d.split('Z') if x.strip()]
T=[]
for x in subs[1:]:
    tk=re.findall(r'[MLCQHV]|-?\d*\.?\d+(?:e-?\d+)?',x); i=0; P=[]; c=None; cmd=None; n=lambda k:[np.array([float(tk[i+2*j]),float(tk[i+2*j+1])]) for j in range(k)]
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i]; i+=1
        k={'M':1,'L':1,'C':3,'Q':2}[cmd]; q=n(k); i+=2*k
        if k==1: P.append(q[0])
        else:
            for t in np.linspace(0,1,13)[1:]:
                if k==3: P.append((1-t)**3*c+3*t*(1-t)**2*q[0]+3*t*t*(1-t)*q[1]+t**3*q[2])
                else: P.append((1-t)**2*c+2*t*(1-t)*q[0]+t*t*q[1])
        c=q[-1]; cmd='L' if cmd=='M' else cmd
    P=(np.array(P)-[37.228,30])*9; T.append(P)
def fit(P,t1,t2,tol):
    n=len(P)
    if n==2: h=np.linalg.norm(P[1]-P[0])/3; return [(P[0]+t1*h,P[1]+t2*h,P[1])]
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=u[-1]; u=u/L
    for it in range(12):
        b=np.array([(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3]); A1=b[1][:,None]*t1; A2=b[2][:,None]*t2
        C=np.array([[np.sum(A1*A1),np.sum(A1*A2)],[np.sum(A1*A2),np.sum(A2*A2)]]); R=P-(b[0]+b[1])[:,None]*P[0]-(b[2]+b[3])[:,None]*P[-1]; X=np.array([np.sum(A1*R),np.sum(A2*R)])
        dt=np.linalg.det(C); al=np.linalg.solve(C,X) if abs(dt)>1e-9 else np.array([L/3,L/3])
        if al.min()<L*.05 or al.max()>L*1.2: al=np.array([L/3,L/3])
        B=[P[0],P[0]+t1*al[0],P[-1]+t2*al[1],P[-1]]; Q=b.T@np.array(B); e=np.linalg.norm(Q-P,axis=1); k=int(e.argmax())
        if e[k]<tol: return [tuple(B[1:])]
        d1=3*((1-u)**2)[:,None]*(B[1]-B[0])+6*((1-u)*u)[:,None]*(B[2]-B[1])+3*(u*u)[:,None]*(B[3]-B[2]); d2=6*(1-u)[:,None]*(B[2]-2*B[1]+B[0])+6*u[:,None]*(B[3]-2*B[2]+B[1])
        den=np.sum(d1*d1,1)+np.sum((Q-P)*d2,1); u=np.clip(u-np.sum((Q-P)*d1,1)/np.where(np.abs(den)>1e-9,den,1),0,1); u[0]=0;u[-1]=1; u=np.maximum.accumulate(u)
    k=min(max(k,1),n-2); a,z=max(k-3,0),min(k+3,n-1); t=P[a]-P[z]; m=np.linalg.norm(t); t=t/m if m else -t1
    return fit(P[:k+1],t1,t,tol)+fit(P[k:],-t,t2,tol)
def muot(P,tol=.12,w=1.6,goc=48,st=.35):
    if np.linalg.norm(P[0]-P[-1])<1e-6: P=P[:-1]
    c=np.r_[0,np.cumsum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))]; per=c[-1]; n=int(per/st); at=lambda s:np.stack([np.interp(np.asarray(s)%per,c,np.r_[P[:,k],P[0,k]]) for k in(0,1)],-1)
    s=np.arange(n)*per/n; X=at(s); a=at(s+w)-X; b=X-at(s-w); g=np.abs(np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],(a*b).sum(1))); r=int(w/st)
    co=[i for i in range(n) if g[i]>math.radians(goc) and g[i]>=max(g[(i+j)%n] for j in range(-r,r+1))]
    co=[i for k,i in enumerate(co) if k==0 or i-co[k-1]>r//2]
    kin=not co
    if kin: co=[0]
    un=lambda v:v/(np.linalg.norm(v) or 1); start=X[co[0]]; segs=[]
    for i,j in zip(co,co[1:]+[co[0]+n]):
        Q=np.array([X[k%n] for k in range(i,j+1)])
        if kin: t1=un(X[2]-X[-2]); t2=-t1
        else: t1=un(Q[min(2,len(Q)-1)]-Q[0]); t2=un(Q[max(-3,-len(Q))]-Q[-1])
        segs+=fit(Q,t1,t2,tol)
    return start,segs,len(co)
def flat(st,sg,m=24):
    o=[st];c=st
    for a,b,e in sg:
        for t in np.linspace(0,1,m)[1:]: o.append((1-t)**3*c+3*t*(1-t)**2*a+3*t*t*(1-t)*b+t**3*e)
        c=e
    return np.array(o)
def eo(Ps):
    r=Polygon()
    for p in sorted((Polygon(p).buffer(0) for p in Ps),key=lambda q:-q.area): r=r.symmetric_difference(p)
    return r
if __name__=='__main__':
    R=[muot(P) for P in T]; F=[flat(a,b) for a,b,_ in R]; A,B=eo(T),eo(F)
    print('duong',len(T),'diem cu',sum(map(len,T)),'net moi',sum(len(b) for _,b,_ in R),'goc',[c for *_,c in R])
    print('lech toi da mm %.3f'%max(Polygon(p).exterior.hausdorff_distance(Polygon(q).exterior) for p,q in zip(T,F)),'dien tich lech %.3f%%'%(A.symmetric_difference(B).area/A.area*100),'hop le',all(Polygon(q).is_valid for q in F))
    G=list(B.geoms) if B.geom_type=='MultiPolygon' else [B]; print('khung hinh',[round(v,1) for v in B.bounds],'mieng',len(G),'dao trong',[(round(Polygon(h).area),[round(v) for v in Polygon(h).bounds]) for g in G for h in g.interiors])
    print('khe alu hep nhat %.2f'%min(G[i].distance(G[j]) for i in range(len(G)) for j in range(i)))
    lo=0;hi=5
    for w in(1,1.5,2,2.5,3,3.175,4): print('dao',w,'mat % dien tich lo cat',round(100*(1-B.buffer(-w/2).buffer(w/2).area/B.area),2))
    json.dump([[a.tolist(),[[v.tolist() for v in z] for z in b]] for a,b,_ in R],open('logo.json','w'))
