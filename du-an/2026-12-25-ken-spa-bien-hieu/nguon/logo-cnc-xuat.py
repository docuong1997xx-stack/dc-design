"""Logo tron va khung chu nhat dich vu cua bien Ken Spa 4500: file cat CNC (tim net, 1:1) va anh kich thuoc"""
import json,re,zlib
from shapely.geometry import Polygon
from net import flat,eo
import numpy as np
J=json.load(open('logo.json')); R1,R2=220.5,209.7; BW,BH=134.13*9,441; g=lambda v:('%.3f'%v).rstrip('0').rstrip('.') or '0'
s=open('/home/user/dc-design/du-an/2026-12-25-ken-spa-bien-hieu/thiet-ke/CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.svg').read()
dv=re.search(r'id="mat-alu-long-dich-vu"[^>]*? d="([^"]*)"',s).group(1); cx0,cy0=(353.142+487.272)/2,30
CH=[]
for x in dv.split('Z')[1:]:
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
LG=[(np.array(a),[tuple(np.array(v) for v in z) for z in b]) for a,b in J]
def tron(r):
    k=.5522848*r; A=np.array; return (A([r,0.]),[tuple(map(A,z)) for z in(((r,k),(k,r),(0,r)),((-k,r),(-r,k),(-r,0)),((-r,-k),(-k,-r),(0,-r)),((k,-r),(r,-k),(r,0)))])
def bo(w,h,r):
    A=np.array; x,y=w/2,h/2; k=r*(1-.5522848)
    return (A([-x+r,-y]),[(A([x-r,-y]),),(A([x-k,-y]),A([x,-y+k]),A([x,-y+r])),(A([x,y-r]),),(A([x,y-k]),A([x-k,y]),A([x-r,y])),(A([-x+r,y]),),(A([-x+k,y]),A([-x,y-k]),A([-x,y-r])),(A([-x,-y+r]),),(A([-x,-y+k]),A([-x+k,-y]),A([-x+r,-y]))])
V=[bo(BW,BH,54),bo(BW-21.6,BH-21.6,43.2)]
W,H=40+441+60+BW+40,521; K=72/25.4; o=['0 0 0 RG','0.28 w','1 j 1 J']; c1=(260.5,260.5); c2=(541+BW/2,260.5)
P=lambda c,p:g((c[0]+p[0])*K)+' '+g((H-c[1]-p[1])*K); n=0
for c,L in((c1,[tron(R1),tron(R2)]+LG),(c2,V+CH)):
    for a,b in L:
        assert np.abs(np.array(b[-1][-1])-a).max()<1e-4; n+=1
        o+=[P(c,a)+' m']+[P(c,z[0])+' l' if len(z)==1 else ' '.join(P(c,v) for v in z)+' c' for z in b]+['h','S']
st=zlib.compress('\n'.join(o).encode(),9)
ob=[b'<</Type/Catalog/Pages 2 0 R>>',b'<</Type/Pages/Kids[3 0 R]/Count 1>>',f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {g(W*K)} {g(H*K)}]/Resources<<>>/Contents 4 0 R>>'.encode(),b'<</Filter/FlateDecode/Length %d>>stream\n'%len(st)+st+b'\nendstream']
f=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
for i,b in enumerate(ob,1): off.append(len(f)); f+=b'%d 0 obj\n'%i+b+b'\nendobj\n'
x=len(f); f+=b'xref\n0 5\n0000000000 65535 f \n'+b''.join(b'%010d 00000 n \n'%v for v in off)+b'trailer\n<</Size 5/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%x; open('ken-spa-logo-tron-va-chu-nhat-cat-cnc.pdf','wb').write(f)
def fl(a,b):
    o=[a];c=a
    for z in b:
        if len(z)==1: o.append(z[0])
        else: o+=[(1-t)**3*c+3*t*(1-t)**2*z[0]+3*t*t*(1-t)*z[1]+t**3*z[2] for t in np.linspace(0,1,24)[1:]]
        c=z[-1]
    return np.array(o)
B=eo([fl(*c) for c in CH]); G=list(B.geoms); Y=sorted({(round(p.bounds[1]),round(p.bounds[3])) for p in G}); print('trang %.1f x %d'%(W,H),'duong kin',n,'chu',len(G),'loi',sum(len(p.interiors) for p in G),'khe hep %.1f'%min(G[i].distance(G[j]) for i in range(len(G)) for j in range(i)),Y)
def dong(k): q=[p for p in G if (p.centroid.y<0)==k]; b=[f(p.bounds[i] for p in q) for i,f in enumerate((min,min,max,max))]; return b
d1,d2=dong(True),dong(False); print(d1,d2)
D=lambda L:''.join('M%s %s'%(g(a[0]),g(a[1]))+''.join(('L' if len(z)==1 else 'C')+' '.join(g(v) for p in z for v in p) for z in b)+'Z' for a,b in L)
q='#C4121A'
def ng(a,b,y,t,f=30,e=None):
    r=''.join(f'<path d="M{x} {e}V{y}" stroke="#8a9099" stroke-width="1.5"/>' for x in(a,b)) if e else ''
    return r+f'<path d="M{a} {y}H{b}" stroke="{q}" stroke-width="3"/><path fill="{q}" d="M{a} {y}l14 -5v10zM{b} {y}l-14 -5v10z"/><rect x="{(a+b)/2-len(t)*f*.33}" y="{y-f*.6}" width="{len(t)*f*.66}" height="{f*1.2}" fill="#fff"/><text x="{(a+b)/2}" y="{y+f*.36}" font-size="{f}" text-anchor="middle">{t}</text>'
def do(a,b,x,t,f=30,e=None):
    r=''.join(f'<path d="M{e} {y}H{x}" stroke="#8a9099" stroke-width="1.5"/>' for y in(a,b)) if e else ''
    return r+f'<path d="M{x} {a}V{b}" stroke="{q}" stroke-width="3"/><path fill="{q}" d="M{x} {a}l-5 14h10zM{x} {b}l-5 -14h10z"/><g transform="translate({x} {(a+b)/2}) rotate(-90)"><rect x="{-len(t)*f*.33}" y="{-f*.6}" width="{len(t)*f*.66}" height="{f*1.2}" fill="#fff"/><text y="{f*.36}" font-size="{f}" text-anchor="middle">{t}</text></g>'
m=1.2; A,C2,y0=(100+R1*m),(100+441*m+110+BW*m/2),470; r=round
t=f'<g fill="none" stroke="#111" stroke-width="1.6"><g transform="translate({A} {y0}) scale({m})"><path d="{D([tron(R1),tron(R2)]+LG)}"/></g><g transform="translate({C2} {y0}) scale({m})"><path d="{D(V+CH)}"/></g></g>'
yt,yb=y0-R1*m,y0+R1*m
t+=ng(A-R1*m,A+R1*m,yt-36,'441 mm',30,yt+200)+ng(A-R2*m,A+R2*m,yb+45,'mặt trong 419',26)+ng(A-189.7*m,A+189.8*m,yb+95,'hình logo 380 × 225',26)
xr=C2+BW*m/2; t+=ng(C2-BW*m/2,xr,yt-36,f'{r(BW)} mm',30,yt+60)+do(yt,yb,xr+48,'441 mm',30,xr-60)+ng(C2-(BW-21.6)*m/2,C2+(BW-21.6)*m/2,yb+45,f'mặt trong {r(BW-21.6)} × 419',26)
t+=ng(C2+d1[0]*m,C2+d1[2]*m,yb+95,'2 dòng chữ 1098 · HAIR SALON cao 114 · NAIL, EYELASH cao 89',26)
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>@import url("/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro/800.css");body{{margin:0}}svg{{display:block}}text{{font-family:"Be Vietnam Pro";font-weight:800;fill:#111}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2300" height="880"><rect width="2300" height="880" fill="#fff"/><text x="100" y="80" font-size="42">KEN SPA: LOGO TRÒN VÀ LOGO CHỮ NHẬT, CẮT CNC</text>{t}</svg>')
