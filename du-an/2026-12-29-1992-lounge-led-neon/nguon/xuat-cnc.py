"""Xuat 1 BAN vector (800 x 1250) tu ve2.py (mau moi). 1 trang: nen toi + net ong mau (tim ong), RGB roi doi CMYK sau. Net cong Bezier."""
import sys,zlib,numpy as np; sys.argv=['x','0.8']
import ve2 as v
K=v.KT; HD=v.HD
def fit(P,t1,t2,tol):
    n=len(P)
    if n==2: d=np.linalg.norm(P[1]-P[0])/3; return [(P[0]+t1*d,P[1]+t2*d,P[1])]
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u/=u[-1]
    for it in range(6):
        b=np.c_[(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3]; A1=b[:,1:2]*t1; A2=b[:,2:3]*t2; R=P-(b[:,:2].sum(1)[:,None]*P[0]+b[:,2:].sum(1)[:,None]*P[-1])
        C=np.array([[(A1*A1).sum(),(A1*A2).sum()],[(A1*A2).sum(),(A2*A2).sum()]]); X=np.array([(A1*R).sum(),(A2*R).sum()]); L=np.linalg.norm(P[-1]-P[0])
        a=np.linalg.solve(C,X) if abs(np.linalg.det(C))>1e-9 else np.array([L/3]*2)
        if min(a)<1e-3*L: a=np.array([L/3]*2)
        B=np.array([P[0],P[0]+t1*a[0],P[-1]+t2*a[1],P[-1]]); Q=b@B; e=np.linalg.norm(Q-P,axis=1); m=e.argmax()
        if e[m]<tol: return [(B[1],B[2],B[3])]
        d1=3*((1-u)**2)[:,None]*(B[1]-B[0])+6*(u*(1-u))[:,None]*(B[2]-B[1])+3*(u*u)[:,None]*(B[3]-B[2]); d2=6*(1-u)[:,None]*(B[2]-2*B[1]+B[0])+6*u[:,None]*(B[3]-2*B[2]+B[1])
        den=(d1*d1).sum(1)+((Q-P)*d2).sum(1); u=np.clip(u-np.where(abs(den)>1e-9,((Q-P)*d1).sum(1)/np.where(den==0,1,den),0),0,1)
        if (np.diff(u)<0).any(): break
    m=min(max(m,1),n-2); t=P[m-1]-P[m+1]; t=t/np.linalg.norm(t); return fit(P[:m+1],t1,t,tol)+fit(P[m:],-t,t2,tol)
un=lambda a:a/np.linalg.norm(a)
def net(t,tol=.06):
    P=[np.array(t[0])]
    for q in t[1:]:
        if np.linalg.norm(q-P[-1])>1e-3: P.append(np.array(q))
    P=np.array(P)*K; kin=np.linalg.norm(P[0]-P[-1])<.02
    if kin: P[-1]=P[0]
    D=np.diff(P,axis=0); l=np.linalg.norm(D,axis=1); goc=lambda a,b:np.degrees(np.arccos(np.clip(np.dot(un(a),un(b)),-1,1)))
    def nhon(i,j): return goc(D[i],D[j])>24 or (max(l[i],l[j])>6*min(l[i],l[j]) and max(l[i],l[j])>6)
    if kin:
        s=next((i for i in range(len(D)) if nhon(i-1,i)),0)
        if s: P=np.r_[P[s:-1],P[:s+1]]; D=np.diff(P,axis=0); l=np.linalg.norm(D,axis=1)
    c=[0]+[i for i in range(1,len(D)) if nhon(i-1,i)]+[len(D)]; o=[]
    for a,b in zip(c,c[1:]):
        q=P[a:b+1]
        if len(q)==2: o.append((q[1],)); continue
        h=un(q[1]-q[0]); f=un(q[-2]-q[-1])
        if a==0 and b==len(D) and kin: h=un(q[1]-q[-2]); f=-h
        else:
            if a>0 and goc(D[a-1],D[a])<15 and l[a-1]>6: h=un(D[a-1])
            if b<len(D) and goc(D[b-1],D[b])<15 and l[b]>6: f=-un(D[b])
        o+=fit(q,h,f,tol)
    return P[0],o,kin
TOL={'Happy':.9,'ong hut':.3,'ly vang':.2,'ly cocktail':.1,'ruou vang':.3}
G=[(n,c,d,[net(t,TOL.get(n,.05)) for t in L]) for n,c,d,L in v.N]
def hx(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
k=72/25.4; W,H=1000*K,HD*K
f=lambda x:('%.3f'%x).rstrip('0').rstrip('.') or '0'
z=lambda p:f(p[0]*k)+' '+f((H-p[1])*k)
def nen(r=11.2):
    c=r*.5523;P=lambda *a:' '.join(z(p) for p in a)
    return f'{z((r,0))} m {z((W-r,0))} l {P((W-r+c,0),(W,r-c),(W,r))} c {z((W,H-r))} l {P((W,H-r+c),(W-r+c,H),(W-r,H))} c {z((r,H))} l {P((r-c,H),(0,H-r+c),(0,H-r))} c {z((0,r))} l {P((0,r-c),(r-c,0),(r,0))} c h'
# NEN NET CAT CNC: nen trang, vien bang (board) net den, tim ong net manh theo mau ong
NET=1.1*k   # do day net ong 1.1mm (tim ong cho CNC)
# ong trang/kem chim tren nen trang -> doi sang mau dam de thay net (ban ky thuat bên phai)
CNC={'#FFFFFF':'#555555','#FFE2AE':'#A9852F','#FFE03A':'#C6981A'}
o=['1 1 1 rg',nen(),'f','1 J 1 j','0 0 0 RG %s w'%f(1.6*k),nen(),'S']
for n,c,d,L in G:
    r,g,bl=hx(CNC.get(c.upper(),c)); o.append(f'{f(r)} {f(g)} {f(bl)} RG {f(NET)} w')
    for a,S,kin in L:
        o+=[z(a)+' m']+[z(s[0])+' l' if len(s)==1 else ' '.join(map(z,s))+' c' for s in S]+(['h'] if kin else [])+['S']
t='\n'.join(o); s=zlib.compress(t.encode(),9)
ob=[b'<</Type/Catalog/Pages 2 0 R>>',b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
 f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {f(W*k)} {f(H*k)}]/Resources<<>>/Contents 4 0 R>>'.encode(),
 b'<</Filter/FlateDecode/Length %d>>stream\n'%len(s)+s+b'\nendstream']
b=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
for i,x in enumerate(ob,1): off.append(len(b)); b+=b'%d 0 obj\n'%i+x+b'\nendobj\n'
x=len(b); b+=b'xref\n0 %d\n0000000000 65535 f \n'%(len(ob)+1)+b''.join(b'%010d 00000 n \n'%q for q in off)+b'trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%(len(ob)+1,x)
open('bien-1992-lounge-mau-moi-CNC.pdf','wb').write(b)
print('xong, net',sum(len(L) for *_,L in G),'KB',len(b)//1024,'kho %gx%g mm'%(W,H))
