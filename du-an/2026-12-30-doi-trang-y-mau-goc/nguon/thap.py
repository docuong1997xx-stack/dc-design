"""Tháp bia 90x180: do lai dung net chu, giot, gach chan, bong bong cua anh mau khach gui (don vi = mm)."""
import cv2,numpy as np,potrace
g=cv2.imread('../thap/g.jpg').astype(np.float32); Z=6; Q=900/936
def lop(x0,y0,x1,y1,ham,mo=1.0,xoa=()):
    c=cv2.resize(g[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); c=cv2.GaussianBlur(c,(0,0),mo*Z); m=ham(c[...,0],c[...,1],c[...,2])
    for a,b,p,q in xoa: m[(b-y0)*Z:(q-y0)*Z,(a-x0)*Z:(p-x0)*Z]=0
    return m.astype(np.uint8)
def khoi(m,nho=60):   # bo dom rac va lo li ti
    for v in(1,0):
        n,l,s,_=cv2.connectedComponentsWithStats((m==v).astype(np.uint8))
        for i in range(1,n):
            if s[i,4]<nho*Z*Z/4: m[l==i]=1-v
    return m
def do(m,x0,y0,dy,lat=None,mem=1.1):   # mat na -> duong cong muot
    m=(cv2.GaussianBlur(m.astype(np.float32),(0,0),mem*Z)>.5).astype(np.uint8)
    pl=potrace.Bitmap(m==0).trace(turdsize=20,alphamax=1.25,opttolerance=.9); d=''; n=0
    for c in pl:
        P=np.array([(c.start_point.x,c.start_point.y)]); f=lambda p:f'{(p.x/Z+x0)*Q:.2f} {(p.y/Z+y0)*Q+dy:.2f}'
        pts=[c.start_point]+[q for s in c.segments for q in((s.c,s.end_point) if s.is_corner else (s.c1,s.c2,s.end_point))]
        if lat:   # lat ngang rieng dau sac -> dau huyen
            X=[p.x/Z+x0 for p in pts]; Y=[p.y/Z+y0 for p in pts]
            if lat[0]<min(X) and max(X)<lat[2] and lat[1]<min(Y) and max(Y)<lat[3]:
                t=min(X)+max(X)+lat[4]*2; f=lambda p,t=t:f'{(t-(p.x/Z+x0))*Q:.2f} {(p.y/Z+y0+lat[5])*Q+dy:.2f}'; print('da lat dau',min(X),max(X),min(Y),max(Y))
        d+='M'+f(c.start_point); n+=1
        for s in c.segments: d+=('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point)
        d+='Z'
    print('net',n,len(d)); return d
K,V,N='#FFF0C9','#FFD21C','#5E3410'; DC,DB=184,118   # chu xuong 184 mm, bang ten xuong 118 mm (kho 90x180 cao hon anh mau)
sang=lambda B,G,R:G>118
A=(400,280,936,1015)
def tach(m,A,bo_mep=True):   # chia tung khoi theo mau that tren anh mau: kem hay vang; bo khoi cham mep vung cat
    c=cv2.resize(g[A[1]:A[3],A[0]:A[2]],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m); v=np.zeros_like(m)
    for i in range(1,n):
        x,y,w,h,_a=s[i]
        if bo_mep and (x==0 or y==0 or x+w>=m.shape[1] or y+h>=m.shape[0]): continue
        q=l[y:y+h,x:x+w]==i; b,gg,r=np.median(c[y:y+h,x:x+w][q],0); (k if b>125 else v)[y:y+h,x:x+w][q]=1
    return k,v
goc=()
kem,mat=tach(khoi(lop(*A,sang,1.0,goc)),A)
n,l,s_,ce=cv2.connectedComponentsWithStats(mat); chu=np.zeros_like(mat)   # bong nau: keo dai dung mat chu, dac mot khoi
for i in range(1,n):
    if ce[i][0]/Z+A[0]<850 and ce[i][1]/Z+A[1]<875: chu[l==i]=1
    print('khoi vang',[round(float(q)) for q in ce[i]/Z+np.array(A[:2])])
ca=np.zeros_like(mat); n=30
for i in range(n+1):
    dx,dy=round(5.2*Z*i/n),round(7.6*Z*i/n); ca[dy:,dx:]|=chu[:chu.shape[0]-dy,:chu.shape[1]-dx]
ca=cv2.dilate(ca,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
giot3=[]
o='''<defs><filter id="b" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="7" stdDeviation="8" flood-color="#000" flood-opacity=".55"/></filter><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#FBE9AE"/><stop offset="1" stop-color="#D9AC55"/></linearGradient><linearGradient id="g" x2="0" y2="1"><stop offset="0" stop-color="#083F20"/><stop offset="1" stop-color="#053218"/></linearGradient></defs><image href="nen-net.jpg" width="900" height="1800" preserveAspectRatio="none"/>'''
giot=lambda x,y,r,l,w,c=V:f'<path transform="translate({x:.1f} {y:.1f}) rotate({r})" d="M0 0Q{l*.45} {-w*.62} {l*.78} {-w*.5}A{w*.5} {w*.5} 0 0 1 {l*.78} {w*.5}Q{l*.45} {w*.42} 0 0Z" fill="{c}"/>'
# ---- bang ten
def khung(w,h,c):
    a,b=w/2,h/2; r=c*.45; return f'M{-a+c} {-b}H{a-c}Q{a-c+r*.5} {-b} {a-c+r*.6} {-b+r*.9}Q{a-c+r*.9} {-b+c*.8} {a-r*.6} {-b+c}Q{a} {-b+c*1.12} {a} {-b+c*1.5}V{b-c*1.5}Q{a} {b-c*1.12} {a-r*.6} {b-c}Q{a-c+r*.9} {b-c*.8} {a-c+r*.6} {b-r*.9}Q{a-c+r*.5} {b} {a-c} {b}H{-a+c}Q{-a+c-r*.5} {b} {-a+c-r*.6} {b-r*.9}Q{-a+c-r*.9} {b-c*.8} {-a+r*.6} {b-c}Q{-a} {b-c*1.12} {-a} {b-c*1.5}V{-b+c*1.5}Q{-a} {-b+c*1.12} {-a+r*.6} {-b+c}Q{-a+c-r*.9} {-b+c*.8} {-a+c-r*.6} {-b+r*.9}Q{-a+c-r*.5} {-b} {-a+c} {-b}Z'
P=lambda x,y:((200+x/2.4)*Q,(y/2.4)*Q+DB)
import sys; sys.path.insert(0,'../net4'); from lat import lat
def cm(d,a,b,y,h): return ''.join(f'<path d="{p}" fill="{c}" fill-rule="evenodd"/>' for p,c in lat(d,[(0,a),(1,b)],y,h))
vien=lambda x,y,w,h,r:f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x+r} {y}Z'
cx,cy=P(630,330); r1,r2=P(201,168),P(1064,104)
o+='<g filter="url(#b)">'+''.join(f'<path d="M{x:.1f} -5V{y:.1f}" stroke="#8A4F16" stroke-width="7.5"/><path d="M{x:.1f} -5V{y:.1f}" stroke="#D08F3C" stroke-width="3"/>' for x,y in(r1,r2))
o+=f'<g transform="translate({cx:.1f} {cy:.1f}) rotate(-3.7)">{cm(khung(482,176,40),'#FBE9AE','#D9AC55',-88,176)}{cm(khung(466,160,37),'#083F20','#053218',-80,160)}<path d="{khung(455,149,35)}" fill="none" stroke="#CDB15F" stroke-width="1.3"/></g>'
o+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#06341C" stroke="#C98A38" stroke-width="4.6"/>' for x,y in(r1,r2))
px,py=P(636,566); o+=f'<g transform="translate({px:.1f} {py:.1f}) rotate(-2.6)">{cm(vien(-168,-23.5,336,47,23.5),'#FBE9AE','#D9AC55',-23.5,47)}<rect x="-164" y="-19.5" width="328" height="39" rx="19.5" fill="none" stroke="#B98A3C" stroke-width="1"/></g>'
Bg=(222,52,708,206); kk,vv=tach(khoi(lop(*Bg,lambda B,G,R:G>125,.8),30),Bg)
for m,a,b in((kk,310,630),): m[:,:(a-Bg[0])*Z]=0; m[:,(b-Bg[0])*Z:]=0
vv[:,(300-Bg[0])*Z:(632-Bg[0])*Z]=0; vv[:,:(243-Bg[0])*Z]=0; vv[:,(690-Bg[0])*Z:]=0; vv[:(95-Bg[1])*Z]=0
o+=f'<path d="{do(kk,Bg[0],Bg[1],DB,(564,110,585,128,-1,-2.2),.6)}" fill="#FFF1D2"/><path d="{do(vv,Bg[0],Bg[1],DB,None,.6)}" fill="{V}"/>'
pi=khoi(lop(296,205,628,262,lambda B,G,R:(R<120),.7,((296,205,322,262),(606,205,628,262))),20); n,l,s,_=cv2.connectedComponentsWithStats(pi)
for i in range(1,n):   # bo nen ngoai vien thuoc
    if s[i,0]==0 or s[i,1]==0 or s[i,0]+s[i,2]>=pi.shape[1] or s[i,1]+s[i,3]>=pi.shape[0]: pi[l==i]=0
o+=f'<path d="{do(pi,296,205,DB,None,.5)}" fill="#06401F"/>'
for x in(258,1012): a,b=P(x,580 if x<600 else 549); o+=f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.6" fill="#06401F"/>'
o+='</g>'
# ---- cau chinh
o+=f'<g filter="url(#b)"><path d="{do(kem,A[0],A[1],DC)}" fill="{K}"/><path d="{do(ca,A[0],A[1],DC)}" fill="{N}"/>'
o+=f'<path d="{do(mat,A[0],A[1],DC)}" fill="#FFE95F"/>'
trong=cv2.erode(mat,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(Z*2.2)*2+1,)*2)); trong=np.roll(trong,(int(Z*.9),int(Z*.9)),(0,1)); o+=f'<path d="{do(trong,A[0],A[1],DC)}" fill="#FFD414"/>'
G3=lambda x,y,r,l,w:giot((330+x/2)*Q,(270+y/2)*Q+DC,r,l*Q/2,w*Q/2)
o+=G3(186,992,-126,128,42)+G3(170,1034,-162,150,44)+G3(162,1070,148,112,36)
U=(367,330,441,425); _,tr=tach(khoi(lop(*U,sang,.9)),U); o+=f'<path d="{do(tr,U[0],U[1],DC)}" fill="{V}"/>'
sao=lambda x,y,r:f'<path transform="translate({x} {y})" d="M0 {-r}Q{r*.13} {-r*.13} {r*.76} 0Q{r*.13} {r*.13} 0 {r}Q{-r*.13} {r*.13} {-r*.76} 0Q{-r*.13} {-r*.13} 0 {-r}Z" fill="{V}"/>'
o+=sao(157,465,32)+sao(127,510,20)+'</g>'
open('thap.html','w').write(f'<!doctype html><meta charset=utf8><style>body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="900" height="1800">{o}</svg>')
