"""Ban ve 2D khung sat hop bo goc theo tam mica: cat V bang luoi 1 ly, chua mat ngoai.  So nhat 1 goc = 1,571 x (canh hop - thanh sat) / luoi cat"""
import math,os
W,H,R,T,E,LUOI=1220,1200,200,20,1.2,1.0   # W,H,R uoc theo anh, cho chu do lai
so=lambda t:round(math.pi/2*(t-E)/LUOI)
N=so(T); CUNG=math.pi/2*R; B=CUNG/N
vn=lambda v,d=0:f'{v:.{d}f}'.replace('.',',')
D,X='#C4121A','#0B4F8A'; o=[]
def t(x,y,s,f=34,c='#111',a='middle',r=None): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{f}" text-anchor="{a}" style="fill:{c}"'+(f' transform="rotate({r[0]} {r[1]} {r[2]})"' if r else '')+f'>{s}</text>')
def l(x1,y1,x2,y2,c='#111',w=3,d=''): o.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}" {d}/>')
def do(x1,y1,x2,y2,s,f=38,lech=0):   # duong kich thuoc
    g=math.atan2(y2-y1,x2-x1); l(x1,y1,x2,y2,D,4)
    for x,y,k in((x1,y1,1),(x2,y2,-1)):
        a=[(x+k*24*math.cos(g+q*k*0)+q*9*math.sin(g),y+k*24*math.sin(g)-q*9*math.cos(g)) for q in(-1,1)]; o.append(f'<path fill="{D}" d="M{x:.1f} {y:.1f}L{a[0][0]:.1f} {a[0][1]:.1f}L{a[1][0]:.1f} {a[1][1]:.1f}z"/>')
    mx,my=(x1+x2)/2,(y1+y2)/2; w=len(s)*f*.62+16
    if abs(x1-x2)<1: o.append(f'<rect x="{mx-f*.65}" y="{my-w/2}" width="{f*1.3}" height="{w}" fill="#fff"/>'); t(mx,my+f*.35,s,f,D,'middle',(-90,mx,my))
    else: o.append(f'<rect x="{mx-w/2}" y="{my-f*.65}" width="{w}" height="{f*1.3}" fill="#fff"/>'); t(mx,my+f*.35,s,f,D)
t(60,82,'KHUNG SẮT BO GÓC THEO TẤM MICA · CẮT LƯỠI 1 LY',52,'#111','start')
t(60,142,'Ngang, cao, bán kính bo là số ƯỚC THEO ẢNH, sắt hộp 20 là TẠM TÍNH. Đo lại tấm mica trước khi cắt.',36,D,'start')
# 1. khung
k=.74; x0,y0=250,330; P=lambda x,y:(x0+x*k,y0+y*k)
def u(i): # duong bien khung, thut vao i
    r=(R-i)*k; a=P(i,i); b=P(W-i,H-i); return f'M{a[0]} {a[1]}H{b[0]}V{b[1]-r}A{r} {r} 0 0 1 {b[0]-r} {b[1]}H{a[0]+r}A{r} {r} 0 0 1 {a[0]} {b[1]-r}z'
o.append(f'<path fill-rule="evenodd" fill="#cfd6dc" stroke="#111" stroke-width="3" d="{u(0)}{u(T)}"/>')
def nhat(cx,cy,a0,k,w):
    for i in range(N):
        g=math.radians(a0+(i+.5)*90/N); l(cx+(R-T)*k*math.cos(g),cy+(R-T)*k*math.sin(g),cx+(R-E)*k*math.cos(g),cy+(R-E)*k*math.sin(g),D,w)
nhat(*P(R,H-R),90,k,1.6); nhat(*P(W-R,H-R),0,k,1.6)
a,b=P(0,0),P(W,H)
for x in(a[0],b[0]): l(x,235,x,y0-6,'#999',2)
do(a[0],262,b[0],262,f'≈ {W} mm')
for y in(a[1],b[1]): l(125,y,x0-6,y,'#999',2)
do(150,a[1],150,b[1],f'≈ {H} mm')
do(b[0]+48,a[1],b[0]+48,b[1]-R*k,f'{H-R} mm',32); l(b[0]+6,b[1]-R*k,b[0]+66,b[1]-R*k,'#999',2)
do(a[0]+R*k,b[1]+48,b[0]-R*k,b[1]+48,f'{W-2*R} mm',32)
for x in(a[0]+R*k,b[0]-R*k): l(x,b[1]+6,x,b[1]+66,'#999',2)
mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; t(mx,my-60,'KHUNG SẮT HỘP',46); t(mx,my-4,f'{T} × {T} mm',46); t(mx,my+62,'Mép ngoài khung = mép mica',32,'#555'); t(mx,my+108,'Hai góc trên vuông, hai góc dưới bo',32,'#555')
c=P(R,H-R); g=math.radians(135); l(*c,c[0]+R*k*math.cos(g),c[1]+R*k*math.sin(g),X,3); o.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="6" fill="{X}"/>'); t(c[0]+14,c[1]-14,f'R ≈ {R}',34,X,'start')
# 2. goc phong to
k2=3.05; cx,cy=1720+R*k2-60,430; r1,r2=R*k2,(R-T)*k2; th=130
o.append(f'<path fill="#dfe4e8" stroke="#111" stroke-width="4" d="M{cx-r1} {cy-th}V{cy}A{r1} {r1} 0 0 0 {cx} {cy+r1}H{cx+th}V{cy+r2}H{cx}A{r2} {r2} 0 0 1 {cx-r2} {cy}V{cy-th}z"/>')
nhat(cx,cy,90,k2,1.0*k2)
t(1540,262,'GÓC BO PHÓNG TO',40,'#111','start')
t(cx+30,cy+20,f'{N} NHÁT',92,D); t(cx+30,cy+78,'mỗi góc, lưỡi 1 ly',40); t(cx+30,cy+150,f'Nhát cách nhau {vn(B,1)} mm',36,X); t(cx+30,cy+196,'(đo ở mặt ngoài, tim tới tim)',30,X)
g=math.radians(147); px,py=cx+r1*math.cos(g),cy+r1*math.sin(g); l(px-4,py+2,1440,cy+r1*.72,'#111',3); 
for i,s in enumerate(('Mặt ngoài','GIỮ LẠI,','không cắt đứt')): t(1435,cy+r1*.72+42+i*42,s,34,'#111')
l(cx-r1,cy,cx-r2+40,cy,X,3,'stroke-dasharray="10 8"'); l(cx,cy+r1,cx,cy+r2-40,X,3,'stroke-dasharray="10 8"')
# 3. thanh thang truoc khi be
y=1530; M=[0,H-R,H-R+CUNG,H-R+CUNG+W-2*R,H-R+2*CUNG+W-2*R,2*(H-R)+2*CUNG+W-2*R]; kk=2440/M[-1]; q=lambda m:130+m*kk
t(130,y-135,'THANH SẮT THẲNG TRƯỚC KHI BẺ (nhìn ngang)',40,'#111','start')
o.append(f'<rect x="130" y="{y-20}" width="2440" height="62" fill="#dfe4e8" stroke="#111" stroke-width="4"/>')
for s in(1,3):
    for i in range(N): x=q(M[s]+(i+.5)*B); l(x,y-20,x,y+34,D,2)
    t((q(M[s])+q(M[s+1]))/2,y-46,f'{N} nhát',38,D)
for i in range(6): l(q(M[i]),y+46,q(M[i]),y+122,'#999',2)
for i in range(5): do(q(M[i]),y+92,q(M[i+1]),y+92,vn(M[i+1]-M[i]),34)
l(130,y+126,130,y+182,'#999',2); l(2570,y+126,2570,y+182,'#999',2); do(130,y+160,2570,y+160,f'Tổng {vn(M[-1])} mm + cây ngang trên {W} mm, hai đầu cắt chéo 45°',36)
# 4. bang
y=1785
t(130,y,'Sắt khác thì đổi số nhát (1 góc):',36,'#111','start')
for i,z in enumerate((20,25,30,40)):
    x=130+i*285; o.append(f'<rect x="{x}" y="{y+25}" width="270" height="120" rx="12" fill="{"#fbe9ea" if z==T else "#f2f4f6"}" stroke="{D if z==T else "#aab"}" stroke-width="3"/>'); t(x+135,y+72,f'Hộp {z}',34); t(x+135,y+127,f'{so(z)} nhát',44,D)
t(1370,y,f'Bán kính khác thì đổi khoảng cách (hộp {T}, vẫn {N} nhát):',36,'#111','start')
for i,z in enumerate((150,180,200,220,250)):
    x=1370+i*243; c=math.pi/2*z; o.append(f'<rect x="{x}" y="{y+25}" width="230" height="120" rx="12" fill="{"#e6eff7" if z==R else "#f2f4f6"}" stroke="{X if z==R else "#aab"}" stroke-width="3"/>'); t(x+115,y+72,f'R {z}',34); t(x+115,y+127,f'{vn(c/N,1)} mm',42,X)
t(130,y+205,'Cắt thử một khúc ngắn trước: lưỡi rung thì đường cắt rộng hơn 1 ly, số nhát sẽ ít lại. Bẻ khít rồi hàn mặt trong.',34,'#111','start')
F=os.path.abspath('../logotd/node_modules/@fontsource/be-vietnam-pro')
open('v.html','w').write(f'<meta charset=utf8><style>@import url("{F}/700.css");body{{margin:0}}svg{{display:block}}text{{font-family:"Be Vietnam Pro";font-weight:700}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2700" height="2050" fill="none"><rect width="2700" height="2050" fill="#fff"/>{"".join(o)}</svg>')
print(N,B,CUNG,[round(m) for m in M],{z:so(z) for z in(20,25,30,40)})
