"""Nguyen tam bien Ken Spa 4500 x 540, 1:1. Trang 1 ban mau, trang 2 duong cat CNC"""
import json,re,zlib
from shapely.geometry import Polygon
from net import flat,eo
import numpy as np
J=json.load(open('logo.json')); R1,R2=220.5,209.7; BW,BH=134.13*9,441; g=lambda v:('%.3f'%v).rstrip('0').rstrip('.') or '0'
s=open('/home/user/dc-design/du-an/2026-12-25-ken-spa-bien-hieu/thiet-ke/CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.svg').read()
dv=re.search(r'id="mat-alu-long-dich-vu"[^>]*? d="([^"]*)"',s).group(1); cx0,cy0=(353.142+487.272)/2,30
def doc(d,cx0,cy0):
    CH=[]
    for x in d.split('Z'):
        if not x.strip(): continue
        tk=re.findall(r'[A-Za-z]|-?\d*\.?\d+',x); i=0; c=None; segs=[]; q=lambda k:np.array([(float(tk[k])-cx0)*9,(float(tk[k+1])-cy0)*9])
        while i<len(tk):
            if tk[i].isalpha(): cmd=tk[i]; i+=1; assert cmd in 'MLCQHV',cmd
            if cmd=='M': c=a0=q(i); i+=2; cmd='L'; continue
            if cmd in 'HV':
                v=float(tk[i]); i+=1; e=np.array([(v-cx0)*9,c[1]]) if cmd=='H' else np.array([c[0],(v-cy0)*9]); segs.append((e,))
            elif cmd=='L': e=q(i); i+=2; segs.append((e,))
            elif cmd=='Q': m,e=q(i),q(i+2); i+=4; segs.append((c+2/3*(m-c),e+2/3*(m-e),e))
            else: a,b,e=q(i),q(i+2),q(i+4); i+=6; segs.append((a,b,e))
            c=segs[-1][-1]
        segs=[z for z in segs if len(z)==3 or True]
        if np.abs(c-a0).max()>1e-6: segs.append((a0,))
        CH.append((a0,segs))
    return CH
LG=[(np.array(a),[tuple(np.array(v) for v in z) for z in b]) for a,b in J]
def tron(r):
    k=.5522848*r; A=np.array; return (A([r,0.]),[tuple(map(A,z)) for z in(((r,k),(k,r),(0,r)),((-k,r),(-r,k),(-r,0)),((-r,-k),(-k,-r),(0,-r)),((k,-r),(r,-k),(r,0)))])
def bo(w,h,r):
    A=np.array; x,y=w/2,h/2; k=r*(1-.5522848)
    return (A([-x+r,-y]),[(A([x-r,-y]),),(A([x-k,-y]),A([x,-y+k]),A([x,-y+r])),(A([x,y-r]),),(A([x,y-k]),A([x-k,y]),A([x-r,y])),(A([-x+r,y]),),(A([-x+k,y]),A([-x,y-k]),A([-x,y-r])),(A([-x,-y+r]),),(A([-x,-y+k]),A([-x+k,-y]),A([-x+r,-y]))])
V=[bo(BW,BH,54),bo(BW-21.6,BH-21.6,43.2)]

A=np.array; DV=doc('Z'.join(dv.split('Z')[1:]),0,0); TEN=[doc(d,0,0) for d in re.findall(r'id="mat-mica-trang-0\d-\w" d="([^"]*)"',s)]
def rect(x,y,w,h): return [(A([x,y]),[(A([x+w,y]),),(A([x+w,y+h]),),(A([x,y+h]),),(A([x,y]),)])]
def doi(L,dx,dy): t=A([dx,dy]); return [(a+t,[tuple(v+t for v in z) for z in b]) for a,b in L]
c1=(37.228*9,270); c2=((353.142+487.272)/2*9,270)
VAT=[('G',rect(0,0,4500,540)),('R',rect(36,36,4428,468))]+[('W',x) for x in TEN]+[('G',doi([tron(R1)],*c1)),('R',doi([tron(R2)],*c1)),('W',doi(LG,*c1)),('G',doi([V[0]],*c2)),('R',doi([V[1]],*c2)),('W',DV)]
K=72/25.4; W,H=4500,540; M={'G':'#C39B4E','R':'#8F2C4A','W':'#F6F5F0'}
P=lambda p:g(p[0]*K)+' '+g((H-p[1])*K)
def net(L):
    o=[]
    for a,b in L:
        assert np.abs(b[-1][-1]-a).max()<1e-3; o+=[P(a)+' m']+[P(z[0])+' l' if len(z)==1 else ' '.join(map(P,z))+' c' for z in b]+['h']
    return o
rgb=lambda c:' '.join(g(int(c[i:i+2],16)/255) for i in(1,3,5))
p1=[]
for m,L in VAT: p1+=[rgb(M[m])+' rg']+net(L)+['f*']
p2=['0 0 0 RG','0.28 w','1 j 1 J']; n=0
for m,L in VAT:
    for x in L: p2+=net([x])+['S']; n+=1
st=[zlib.compress('\n'.join(p).encode(),9) for p in(p1,p2)]; pg=lambda c:f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {g(W*K)} {g(H*K)}]/Resources<<>>/Contents {c} 0 R>>'.encode(); sb=lambda s:b'<</Filter/FlateDecode/Length %d>>stream\n'%len(s)+s+b'\nendstream'
ob=[b'<</Type/Catalog/Pages 2 0 R>>',b'<</Type/Pages/Kids[3 0 R 5 0 R]/Count 2>>',pg(4),sb(st[0]),pg(6),sb(st[1])]
f=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
for i,b in enumerate(ob,1): off.append(len(f)); f+=b'%d 0 obj\n'%i+b+b'\nendobj\n'
x=len(f); f+=b'xref\n0 7\n0000000000 65535 f \n'+b''.join(b'%010d 00000 n \n'%v for v in off)+b'trailer\n<</Size 7/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%x; open('nguyen-bien.pdf','wb').write(f); print('duong cat',n,'vat mau',len(VAT),'nang',len(f))
