"""Ban ve gia cong khung chan chu A sat vuong 25 cho bang neon 800 x 1250."""
import math,sys
W,H,CH,T,XOE,MACH=800,1250,200,25,600,1   # ngang, cao bang, chan thua, canh sat, do xoe chan phu bi, luoi cat
L=H+CH; NG=W-2*T; HO=(H-3*T)/2
s=.2
for _ in range(50): s=(XOE/2-T*math.sqrt(1-s*s))/L
c=math.sqrt(1-s*s); GOC=math.degrees(math.asin(s)); CAO=L*c+T*s; XICH=2*(H/2)*s
vn=lambda v,d=0:f'{v:.{d}f}'.replace('.',',')
D,X='#C4121A','#0B4F8A'; o=[]
def t(x,y,q,f=34,k='#111',a='middle',r=None): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{f}" text-anchor="{a}" style="fill:{k}"'+(f' transform="rotate({r} {x:.1f} {y:.1f})"' if r else '')+f'>{q}</text>')
def l(x1,y1,x2,y2,k='#111',w=3,d=''): o.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{k}" stroke-width="{w}" {d}/>')
def do(x1,y1,x2,y2,q,f=38):   # duong kich thuoc, chu nam giua
    n=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/n,(y2-y1)/n; l(x1,y1,x2,y2,D,4); m=min(22,n*.3)
    for x,y,k in((x1,y1,1),(x2,y2,-1)): o.append(f'<path fill="{D}" d="M{x:.1f} {y:.1f}L{x+k*m*ux-9*uy:.1f} {y+k*m*uy+9*ux:.1f}L{x+k*m*ux+9*uy:.1f} {y+k*m*uy-9*ux:.1f}z"/>')
    mx,my=(x1+x2)/2,(y1+y2)/2; w=len(q)*f*.6+16; g=math.degrees(math.atan2(uy,ux)); g=g-180 if g>=89 else g
    o.append(f'<g transform="translate({mx:.1f} {my:.1f}) rotate({g:.2f})"><rect x="{-w/2}" y="{-f*.65}" width="{w}" height="{f*1.3}" fill="#fff"/><text y="{f*.35}" font-size="{f}" text-anchor="middle" style="fill:{D}">{q}</text></g>')
hop=lambda x,y,w,h,m='#cfd6dc':o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{m}" stroke="#111" stroke-width="3"/>')
t(60,86,'KHUNG CHÂN CHỮ A · SẮT VUÔNG 25 · BẢNG NEON 1992 LOUNGE 800 × 1250',50,'#111','start'); t(2640,86,'BẢN DUYỆT',42,D,'end')
t(60,142,'Đơn vị mm. Làm 2 khung giống hệt nhau, nối bản lề ở trên.',36,'#444','start')
# 1. nhin thang
k=.81; x0,y0=300,330; Y=lambda v:y0+v*k; Z=lambda v:x0+v*k
t(Z(W/2),225,'1. MỘT KHUNG, NHÌN THẲNG',38)
for x in(0,W-T): hop(Z(x),Y(0),T*k,L*k)
for y in(0,H/2-T/2,H-T): hop(Z(T),Y(y),NG*k,T*k)
for x in(0,W): l(Z(x),256,Z(x),Y(0)-6,'#999',2)
do(Z(0),284,Z(W),284,f'{W}')
for y in(0,L): l(140,Y(y),Z(0)-6,Y(y),'#999',2)
do(165,Y(0),165,Y(L),f'{L}'); l(210,Y(H),Z(0)-6,Y(H),'#999',2); do(235,Y(0),235,Y(H),f'{H}'); do(235,Y(H),235,Y(L),f'{CH}',34)
for a in(T,H/2+T/2): do(Z(W/2),Y(a),Z(W/2),Y(a+HO),vn(HO,1),36)
do(Z(T),Y(H)+48,Z(W-T),Y(H)+48,f'{NG}',36)
t(Z(200),Y(120)+0,'3 cây ngang',34,X); t(Z(200),Y(120)+42,'cắt thẳng, lọt lòng',27,X)
t(Z(600),Y(900),'2 cây đứng',34,X); t(Z(600),Y(900)+42,'suốt từ trên xuống',27,X)
# 2. nhin hong
cx,yt=1420,330+T*s*k; q=lambda e,a,b:(cx+e*(a*s+b*c)*k,yt+(a*c-b*s)*k)   # a: doc cay tu dinh, b: be day ra ngoai
t(cx,225,'2. NHÌN NGANG HÔNG',38)
for e in(-1,1):
    o.append('<path fill="#cfd6dc" stroke="#111" stroke-width="3" d="M'+'L'.join('%.1f %.1f'%q(e,*p) for p in((0,0),(L,0),(L,T),(0,T)))+'z"/>')
    o.append(f'<path stroke="{X}" stroke-width="7" d="M'+'L'.join('%.1f %.1f'%q(e,*p) for p in((0,T+4),(H,T+4)))+'"/>')
yd=q(1,L,0)[1]; l(cx-330,yd,cx+400,yd,'#111',4)
o.append(f'<circle cx="{cx}" cy="{yt}" r="11" fill="{D}"/>'); l(cx+10,yt-6,cx+90,yt+30,'#111',2); t(cx+98,yt+42,'Bản lề',32,'#111','start')
a,b=q(-1,H/2,0),q(1,H/2,0); l(*a,*b,'#111',5,'stroke-dasharray="4 9" stroke-linecap="round"'); t(cx,a[1]-22,'Dây xích',30); t(cx,a[1]+44,f'{XICH:.0f}',34,D)
p=q(1,430,T+8); l(p[0]+4,p[1],p[0]+60,p[1]-30,X,2); t(p[0]+66,p[1]-34,'Mặt bảng',32,X,'start'); t(p[0]+66,p[1]+4,'bắn vào khung',30,X,'start')
l(cx,yt+16,cx,yt+620*k*.0+250,'#999',2,'stroke-dasharray="10 8"'); t(cx-122,yt+215,'nghiêng',30,D,'end'); t(cx-122,yt+255,f'{vn(GOC,1)}°'.replace(',0',''),34,D,'end')
for e in(-1,1): l(q(e,L,T)[0],q(e,L,T)[1]+4,q(e,L,T)[0],yd+82,'#999',2)
do(q(-1,L,T)[0],yd+56,q(1,L,T)[0],yd+56,f'{XOE}')
xc=cx-345; l(xc-18,330,cx-22,330,'#999',2); l(xc-18,yd,cx-330,yd,'#999',2); do(xc,330,xc,yd,f'{CAO:.0f}')
# 3. hinh khoi
def ph(v):   # nhin cheo tu truoc ben phai
    x,y,z=v; g=math.radians(32); e=math.radians(12); u=x*math.cos(g)-y*math.sin(g); w=x*math.sin(g)+y*math.cos(g); return (2235+(u-340)*.69,1410-(z*math.cos(e)+w*math.sin(e))*.69,w*math.cos(e)-z*math.sin(e))
M=[]
def thanh(e,x1,x2,a1,a2,dau=1,cuoi=1,doc=0):   # hop trong he toa do cua khung nghieng e (-1 la mat truoc)
    G=[[(x,e*(a*s+b*c),CAO-T*s-(a*c-b*s)) for b in(0,T)] for x in(x1,x2) for a in(a1,a2)]
    A,B,C_,E=G[0],G[1],G[2],G[3]
    for f,m in(((A[0],B[0],E[0],C_[0]),.8),((A[1],B[1],E[1],C_[1]),.92),*([((A[0],A[1],B[1],B[0]),.62)] if doc or dau else []),*([((C_[0],C_[1],E[1],E[0]),.62)] if doc or cuoi else []),*([((A[0],A[1],C_[1],C_[0]),1)] if not doc or dau else []),*([((B[0],B[1],E[1],E[0]),.5)] if not doc or cuoi else [])): M.append((sum(ph(v)[2] for v in f)/4,f,m))
for e in(1,-1):
    for x in(0,W-T): 
        for i in range(12): thanh(e,x,x+T,L*i/12,L*(i+1)/12,i==0,i==11,1)
    for a in(0,H/2-T/2,H-T):
        for i in range(10): thanh(e,T+NG*i/10,T+NG*(i+1)/10,a,a+T,i==0,i==9)
for _,f,m in sorted(M,key=lambda v:-v[0]): g=int(205*m); o.append(f'<path fill="rgb({g},{g+5},{g+10})" stroke="rgb({g},{g+5},{g+10})" stroke-width="2" stroke-linejoin="round" d="M'+'L'.join('%.1f %.1f'%ph(v)[:2] for v in f)+'z"/>')
t(2235,225,'3. HÌNH KHỐI',38)
# 4. cat sat
y=1700; kk=1560/6000
t(60,y-62,'4. CẮT SẮT: 2 CÂY 6 MÉT LÀ ĐỦ',38,'#111','start')
for i,(n,d) in enumerate(((4,L),(6,NG))):
    yy=y-28+i*92; du=6000-n*(d+MACH); t(60,yy+42,f'Cây {i+1}',34,'#111','start')
    for j in range(n): x=190+j*(d+MACH)*kk; hop(x,yy,d*kk,60); t(x+d*kk/2,yy+42,f'{d}',36,D)
    x=190+n*(d+MACH)*kk; o.append(f'<rect x="{x:.1f}" y="{yy}" width="{du*kk:.1f}" height="60" fill="#fff" stroke="#999" stroke-width="2" stroke-dasharray="8 6"/>'); t(x+du*kk/2,yy+40,f'dư {du}' if du*kk>110 else f'{du}',28 if du*kk>110 else 22,'#777')
bx=1840; t(bx,y-62,'SỐ LƯỢNG CHO 1 BẢNG',38,'#111','start')
for i,(a,b) in enumerate((('4 cây',f'{L} (cây đứng)'),('6 cây',f'{NG} (cây ngang)'),('2 cái','bản lề, cách mép 100'),('2 sợi',f'xích {XICH:.0f}, hai bên hông'),('4 cái','nút cao su bịt chân'))): t(bx,y-14+i*42,a,34,D,'start'); t(bx+115,y-14+i*42,b,34,'#111','start')
t(60,1912,f'Theo chủ: bảng 800 × 1250, hở chân {CH}, sắt vuông 25. Em đề xuất, chờ duyệt: xòe chân {XOE}, sắt dày 1,2 ly, kiểu gấp chữ A.',33,D,'start')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/700.css");body{{margin:0}}svg{{display:block}}text{{font-family:"Be Vietnam Pro";font-weight:700}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2700" height="1940" fill="none"><rect width="2700" height="1940" fill="#fff"/>{"".join(o)}</svg>')
print('goc',GOC,'cao',CAO,'xich',XICH,'lot long',HO,'tong sat',4*L+6*NG)
