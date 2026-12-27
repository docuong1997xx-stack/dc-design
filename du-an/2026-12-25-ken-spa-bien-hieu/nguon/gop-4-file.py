import pymupdf,numpy as np
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
from pypdf.generic import DecodedStreamObject,NameObject,ArrayObject
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
S='/tmp/claude-0/s/706593541384/scratchpad/'; mm=72/25.4
B='2026-12-25-ken-spa-bien-hieu/thiet-ke/'
fs=[B+'CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.pdf','2026-12-26-ken-spa-bang-gia-1000x1500/thiet-ke/CHOT-menu-doc-ken-spa/menu-doc-ken-spa-1000x1500.pdf','2026-12-26-ken-spa-menu-a3/thiet-ke/CHOT-menu-ngang-ken-spa/menu-ngang-ken-spa-A3.pdf','2026-12-26-ken-spa-card-visit/thiet-ke/CHOT-card-ken-spa/card-ken-spa-90x54mm-chua-xen-2mm.pdf']
# --- do that tung phan bien (khung bao dung cua duong cong)
def bez(a,b,c,e):
    out=[a,e]
    A=-a+3*b-3*c+e;Q=2*(a-2*b+c);C=b-a
    for t in (np.roots([A,Q,C]) if abs(A)>1e-9 else ([-C/Q] if abs(Q)>1e-9 else [])):
        if abs(np.imag(t))<1e-9 and 0<np.real(t)<1: t=np.real(t); out.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*e)
    return min(out),max(out)
def box(items):
    X=[];Y=[]
    for i in items:
        if i[0]=='c':
            p=i[1:5]; X+=bez(*[q.x for q in p]); Y+=bez(*[q.y for q in p])
        elif i[0]=='l': X+=[i[1].x,i[2].x];Y+=[i[1].y,i[2].y]
        elif i[0]=='re': r=i[1];X+=[r.x0,r.x1];Y+=[r.y0,r.y1]
    return [v/mm for v in (min(X),min(Y),max(X),max(Y))]
D=pymupdf.open(fs[0])[0].get_drawings(); bx=[box(g['items']) for g in D]
for b in bx: print([round(v,1) for v in b],round(b[2]-b[0],1),round(b[3]-b[1],1))
K,E,N,SS,P,A_=bx[2:8]; logo=bx[8]; hop=bx[11]
# hang chu trong hop dich vu
it=D[13]['items']; sub=[];cur=[];last=None
for i in it:
    st=i[1]; en=i[-1] if i[0]!='re' else None
    if last is not None and (abs(st.x-last.x)+abs(st.y-last.y))>.01: sub.append(cur);cur=[]
    cur.append(i); last=i[4] if i[0]=='c' else i[2]
sub.append(cur); sb=[box(s) for s in sub]; sb=[b for b in sb if b[2]-b[0]<1200]
r1=[b for b in sb if b[3]<300]; r2=[b for b in sb if b[1]>300]
print('cao tung chu',[round(b[3]-b[1],1) for b in r1+r2]);u=lambda L:[min(b[0] for b in L),min(b[1] for b in L),max(b[2] for b in L),max(b[3] for b in L)]
HS,NE=u(r1),u(r2); print('HAIR SALON',HS,'NAIL EYELASH',NE)
# --- trang
W,H=5080,2890; XB=10-bx[0][0]; YB=330
Y2=1340
pos=[(XB,YB),(150,Y2),(1500,Y2),(2280,Y2),(2280,Y2+190)]
pg=PageObject.create_blank_page(width=W*mm,height=H*mm)
for p,(x,y) in zip([p for f in fs for p in PdfReader(f).pages],pos):
    b=p.mediabox; pg.merge_transformed_page(p,Transformation().translate(-float(b.left)+x*mm,-float(b.bottom)+(H-y)*mm-float(b.height)),expand=False)
# --- ve kich thuoc
f0=TTFont(S+'fonts/montserrat.ttf'); ft=instantiateVariableFont(f0,{'wght':700}); gs=ft.getGlyphSet();cm=ft.getBestCmap();up=ft['head'].unitsPerEm;cap=ft['OS/2'].sCapHeight
ops=[]
class Pen(BasePen):
    def __init__(s,g,T): super().__init__(g); s.T=T
    def q(s,p): return '%.3f %.3f'%s.T(*p)
    def _moveTo(s,p): ops.append(s.q(p)+' m')
    def _lineTo(s,p): ops.append(s.q(p)+' l')
    def _curveToOne(s,a,b,c): ops.append(' '.join(map(s.q,(a,b,c)))+' c')
    def _closePath(s): ops.append('h')
def pt(x,y): return x*mm,(H-y)*mm
def rong(t,h): return sum(gs[cm[ord(c)]].width for c in t)*h/cap
def chu(t,x,y,h,an='m',rot=False,col='0 .35 .75'):   # y = chan chu, h = cao chu hoa
    k=h/cap; w=rong(t,h); ox={'m':-w/2,'l':0,'r':-w}[an]; ops.append(col+' rg'); 
    for c in t:
        g=gs[cm[ord(c)]]
        T=(lambda gx,gy,ox=ox:pt(x+ox+gx*k,y-gy*k)) if not rot else (lambda gx,gy,ox=ox:pt(x-gy*k,y-ox-gx*k))
        n=len(ops); g.draw(Pen(gs,T)); 
        if len(ops)>n: ops.append('f')
        ox+=g.width*k
def net(*L,t=1.5):
    ops.append('0 .35 .75 RG %.3f w'%(t*mm))
    for a,b,c,e in L: ops.append('%.3f %.3f m %.3f %.3f l S'%(*pt(a,b),*pt(c,e)))
def ngang(x0,x1,y,t,h,tren=True,tu=None,dv=1.5,ty=None):
    k=h*.3; L=[(x0,y,x1,y),(x0-k,y+k,x0+k,y-k),(x1-k,y+k,x1+k,y-k)]
    if tu is not None: L+=[(x0,tu,x0,y+(k*1.5 if y>tu else -k*1.5)),(x1,tu,x1,y+(k*1.5 if y>tu else -k*1.5))]
    net(*L,t=dv); chu(t,(x0+x1)/2,ty if ty else ((y-h*.45) if tren else (y+h*1.45)),h)
def doc(x,y0,y1,t,h,tu=None,dv=1.5,phai=True):
    k=h*.3; L=[(x,y0,x,y1),(x-k,y0+k,x+k,y0-k),(x-k,y1+k,x+k,y1-k)]
    if tu is not None: L+=[(tu,y0,x,y0),(tu,y1,x,y1)]
    net(*L,t=dv); chu(t,x+h*1.45 if phai else x-h*.45,(y0+y1)/2,h,rot=True)
R=lambda v:str(int(round(v)))
chu('1. BIỂN HIỆU KEN SPA: 5000 × 600 mm',10,75,42,'l')
chu('Hàng trên: ngang từng chữ và khoảng cách. Đơn vị mm.',1330,75,28,'l')
L=[('',bx[0][0],logo[0]),('LOGO',logo[0],logo[2]),('',logo[2],K[0]),('K',K[0],K[2]),('',K[2],E[0]),('E',E[0],E[2]),('',E[2],N[0]),('N',N[0],N[2]),('',N[2],SS[0]),('S',SS[0],SS[2]),('',SS[2],P[0]),('P',P[0],P[2]),('',P[2],A_[0]),('A',A_[0],A_[2]),('',A_[2],hop[0]),('HỘP DỊCH VỤ',hop[0],hop[2]),('',hop[2],bx[0][2])]
tong=0; ch=[]; DUYET=[127,490,125,434,52,345,54,401,194,309,74,369,25,407,125,1342,127]
for (n,a,b),v in zip(L,DUYET):
    assert abs(v-(b-a))<1.5,(n,v,b-a); v=str(v); ch.append((n,v)); tong+=int(v); hep=b-a<100
    ngang(a+XB,b+XB,YB-60,(n+' ' if n else '')+v,24 if hep else 32,tu=YB-6,ty=YB-(125 if hep else 78))
print('hang tren',ch,'cong',tong)
yb=YB+600
ngang(logo[0]+XB,logo[2]+XB,yb+75,'LOGO TRÒN '+R(logo[2]-logo[0]),30,tu=yb+6)
ngang(K[0]+XB,N[2]+XB,yb+75,'KEN 1286',32,tu=yb+6); ngang(SS[0]+XB,A_[2]+XB,yb+75,'SPA '+R(A_[2]-SS[0]),32,tu=yb+6)
ngang(hop[0]+XB,hop[2]+XB,yb+75,'HỘP DỊCH VỤ 1342 × 490',32,tu=yb+6)
ngang(K[0]+XB,A_[2]+XB,yb+140,'KEN SPA '+R(A_[2]-K[0]),32,tu=yb+80)
chu('HAIR SALON %s × %s'%('1220','127'),(hop[0]+hop[2])/2+XB,yb+125,26); chu('NAIL • EYELASH %s × %s'%('1220','99'),(hop[0]+hop[2])/2+XB,yb+165,26)
chu('Chữ cao %s, từ đáy lên %s'%(R(K[3]-K[1]),R(600-K[3])),logo[0]+XB,yb+125,24,'l'); 
doc(10+5000+14,YB,yb,'600',34,tu=10+5000+3)
def mon(i,ten,w,h,x0,cao,c1,c2):
    x,y=pos[i]; a=(w-cao[0])/2; b=(h-cao[1])/2; T=y-c1*4.4
    chu(ten,x,T,c1,'l'); chu('Chừa xén %g mm mỗi cạnh, cả xén %g × %g'%(a,w,h),x,T+c1*1.5,c1*.6,'l')
    ngang(x+a,x+w-a,y-c1*.7,'%g'%cao[0],c2,tu=y-c1*.1,dv=c1*.035,ty=y-c1*.95); doc(x-c1*.7,y+b,y+h-b,'%g'%cao[1],c2,tu=x-c1*.1,dv=c1*.035,phai=False)
mon(1,'2. MENU DỌC: 1000 × 1500 mm',1020,1520,0,(1000,1500),42,34)
mon(2,'3. MENU NGANG A3: 420 × 297 mm',426,303,0,(420,297),20,18)
mon(3,'4. CARD VISIT, MẶT TRƯỚC: 90 × 54 mm',94,58,0,(90,54),9,8)
mon(4,'CARD VISIT, MẶT SAU: 90 × 54 mm',94,58,0,(90,54),9,8)
w=PdfWriter(); p=w.add_page(pg)
o=PageObject.create_blank_page(width=W*mm,height=H*mm); st=DecodedStreamObject(); st.set_data(('q 0 J\n'+'\n'.join(ops)+'\nQ').encode()); o[NameObject('/Contents')]=st
p.merge_page(o); p.compress_content_streams()
import os,glob
for g in glob.glob(B+'GOP-4-file-ken-spa/*'): os.remove(g)
O=B+'GOP-4-file-ken-spa/ken-spa-gop-4-file-co-kich-thuoc.pdf'; w.write(O)
d=pymupdf.open(O);q=d[0]; print(os.path.getsize(O)//1024,'KB',[round(v/mm,1) for v in q.rect],'font',len(q.get_fonts()),'anh',len(q.get_images()))
q.get_pixmap(matrix=pymupdf.Matrix(.2,.2)).save(S+'guiken/g.png')
for n,c in (('g1',(1350,1000,2450,1500)),('g2',(0,0,2600,1120)),('g3',(2500,0,5080,1120))):
    c=pymupdf.Rect([v*mm for v in c]); z=1900/c.width; q.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=c).save(S+f'guiken/{n}.png')
from PIL import Image
for i,(f,k) in enumerate([(f,k) for f in fs for k in range(len(pymupdf.open(f)))]):
    s=pymupdf.open(f)[k]; X,Y=pos[i]; r=s.rect; z=2400/r.width; a=s.get_pixmap(matrix=pymupdf.Matrix(z,z)); b=q.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=pymupdf.Rect(X*mm,Y*mm,X*mm+r.width,Y*mm+r.height))
    A=np.frombuffer(a.samples,np.uint8).reshape(a.height,a.width,3).astype(int);C=np.frombuffer(b.samples,np.uint8).reshape(b.height,b.width,3).astype(int)
    best=9e9
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            m=min(A.shape[0],C.shape[0])-4;n=min(A.shape[1],C.shape[1])-4; best=min(best,np.abs(A[2:m,2:n]-C[2+dy:m+dy,2+dx:n+dx]).mean())
    print('so ban goc',f.split('/')[-1],k,round(best,2))
