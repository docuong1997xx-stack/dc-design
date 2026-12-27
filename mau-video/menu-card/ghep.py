import sys,subprocess,math,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30
def F(z,w=800): f=ImageFont.truetype('../fonts/montserrat.ttf',z); f.set_variation_by_axes([w]); return f
ZL,TEN='0373.93.24.27','Xưởng Quảng Cáo Phú Quốc'
VANG=(255,214,120)
# (giay, [(anh, tu giay)], (x0,y0,zoom0),(x1,y1,zoom1), dong 1, dong 2)
L3=lambda *k:[(k[0],0),(k[1],1.6),(k[0],1.72),(k[1],1.85),(k[0],1.93),(k[1],2.1)]
# canh phang: ('f',hinh,mau nen,(x,y,rong) dau,(x,y,rong) cuoi)
C=[(5,L3('a01t','a01'),(540,960,1.0),(540,980,1.07),'MUỐN LÀM','MENU QUÁN?'),
(5,[('a02',0)],(540,960,1.08),(540,960,1.0),'BẢNG GIÁ SPA','ĐẶT TRƯỚC CỬA'),
(4,('f','mk','#F58220',(95,560,1300),(95,1150,1300)),None,None,'MÓN NÀO','HÌNH MÓN ĐÓ'),
(4,('f','mk','#F58220',(1400,475,680),(1400,700,680)),None,None,'CÓ TIẾNG NGA, ANH','HÀN, TRUNG'),
(6,[('a03',0)],(540,960,1.0),(540,960,1.12),'MENU A4','ĐỂ BÀN, CẦM TAY'),
(4,[('a04',0)],(540,1000,1.1),(540,960,1.0),'TÊN QUÁN, MÀU SẮC','TUỲ BẠN CHỌN'),
(5,L3('a05t','a05'),(540,960,1.0),(540,940,1.07),'CẦN CARD VISIT?','LÀM HAI MẶT'),
(6,[('a06',0)],(540,900,1.12),(540,1000,1.0),'NHIỀU MÀU','NHIỀU KIỂU CARD'),
(6,('f','kn','#8F2C4A',(40,405,1330),(2590,405,1330)),None,None,'MENU NGANG','GIÁ RÕ RÀNG'),
(3.5,[('a07',0)],(520,960,1.0),(560,960,1.07),'CARD VISIT','ĐẸP TỪNG MẶT'),
(3.5,('f','ks','#8F2C4A',(60,415,1140),(60,800,1140)),None,None,'BẢNG GIÁ','CHỮ TO, DỄ ĐỌC'),
(3,[('a08',0)],(540,960,1.0),(540,960,1.05),'XEM MẪU TRƯỚC','CHỐT MỚI LÀM'),
(5,[('cuoi',0)],(540,960,1.0),(540,960,1.07),None,None)]
T0=[sum(c[0] for c in C[:i]) for i in range(len(C)+1)]; TONG=T0[-1]; assert TONG==60,TONG
A={}
def img(n):
    if n not in A:
        if n=='cuoi': A[n]=Image.open('r/a01.png').convert('RGB').filter(ImageFilter.GaussianBlur(11))
        elif n[-1]=='t': A[n]=Image.fromarray((np.asarray(Image.open(f'r/{n[:-1]}.png').convert('RGB'))*np.array([.24,.25,.30])).astype(np.uint8))
        elif n[0]=='a': A[n]=Image.open(f'r/{n}.png').convert('RGB')
        else: A[n]=Image.open(f'tx/{n}.png').convert('RGB')
    return A[n]
YP=440
def phang(L,u):
    _,n,mau,a,b=L; x,y,w=[p+(q-p)*u for p,q in zip(a,b)]; im=img(n); h=w*(H-YP)/W; o=Image.new('RGB',(W,H),mau); s=w/W
    k=im.transform((W,H-YP),Image.AFFINE,(s,0,x,0,s,y),Image.BICUBIC); o.paste(k,(0,YP)); ImageDraw.Draw(o).rectangle((0,YP-6,W,YP),fill=VANG); return o
def canh(i,t):
    d,L,a,b,_,_=C[i]; u=min(max(t/d,0),1); u=u*u*(3-2*u)*.5+u*.5
    if L[0]=='f': return phang(L,u)
    x,y,z=[p+(q-p)*u for p,q in zip(a,b)]
    n=[l for l in L if l[1]<=max(t,0)][-1]; im=img(n[0]); f=W/z; g=H/z
    x=min(max(x,f/2),im.width-f/2); y=min(max(y,g/2),im.height-g/2)
    tr=lambda im: im.transform((W,H),Image.AFFINE,(1/z,0,x-f/2,0,1/z,y-g/2),Image.BICUBIC)
    o=tr(im); k=L.index(n)
    return o
def vuachu(d,s,z,w,mw):
    while d.textlength(s,font=F(z,w))>mw: z-=2
    return F(z,w)
def nen():  # lop co dinh: man toi, thuong hieu, thanh Zalo
    m=np.zeros((H,W),np.float32); y=np.arange(H)[:,None]
    m+=np.clip(1-(y-120)/420,0,1)**1.1*185; m=np.maximum(m,np.clip((y-1290)/330,0,1)*150)
    o=Image.fromarray(np.dstack([np.zeros((H,W,3),np.uint8)+np.array([12,10,10],np.uint8),m.astype(np.uint8)]),'RGBA'); return o
def thanh(lon=False):
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o)
    d.rounded_rectangle((60,92,330,176),18,fill=(200,22,34)); d.text((195,134),'DC DESIGN',font=F(39),fill='white',anchor='mm'); d.text((352,134),TEN,font=F(37,700),fill='white',anchor='lm')
    y=1450; d.rounded_rectangle((60,y,1020,y+146),40,fill=(200,22,34)); d.rounded_rectangle((84,y+22,286,y+124),26,fill='white'); d.text((185,y+72),'Zalo',font=F(66),fill=(0,104,255),anchor='mm')
    f=vuachu(d,ZL,110,800,690); d.text((653,y+73),ZL,font=f,fill='white',anchor='mm'); return o
def nho():
    o=Image.new('RGBA',(W,H)); ImageDraw.Draw(o).text((540,1630),'Hình mẫu thiết kế',font=F(32,600),fill=(255,255,255,235),anchor='mm'); return o
def chu(a,b):
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); fa=vuachu(d,a,92,850,950); fb=vuachu(d,b,92,850,950); z=min(fa.size,fb.size) if abs(fa.size-fb.size)<14 else None
    if z: fa=fb=F(z,850)
    s=Image.new('RGBA',(W,H)); e=ImageDraw.Draw(s)
    for D,off,c1,c2 in((e,5,(0,0,0,190),(0,0,0,190)),(d,0,'white',VANG)): D.text((60,256+off),a,font=fa,fill=c1,anchor='lm'); D.text((60,256+fa.size*.5+fb.size*.60+off),b,font=fb,fill=c2,anchor='lm')
    s=s.filter(ImageFilter.GaussianBlur(7)); s.alpha_composite(o); return s
def cuoi():
    o=Image.new('RGBA',(W,H),(14,10,10,150)); d=ImageDraw.Draw(o)
    d.rounded_rectangle((330,250,750,374),26,fill=(200,22,34)); d.text((540,312),'DC DESIGN',font=F(62),fill='white',anchor='mm'); d.text((540,430),TEN,font=vuachu(d,TEN,60,700,940),fill='white',anchor='mm')
    d.text((540,640),'MENU, BẢNG GIÁ',font=vuachu(d,'MENU, BẢNG GIÁ',118,850,960),fill=VANG,anchor='mm'); d.text((540,772),'CARD VISIT',font=F(112,850),fill=VANG,anchor='mm')
    d.text((540,970),'NHẮN ZALO NGAY',font=F(64),fill='white',anchor='mm')
    d.text((540,1330),'CMT8, KP10, Đặc khu Phú Quốc',font=F(48,700),fill='white',anchor='mm'); d.text((540,1396),'tỉnh An Giang',font=F(48,700),fill='white',anchor='mm'); return o
def nut():
    o=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(o); d.rounded_rectangle((50,1040,1030,1216),46,fill=(200,22,34)); d.rounded_rectangle((78,1068,300,1188),28,fill='white'); d.text((189,1127),'Zalo',font=F(74),fill=(0,104,255),anchor='mm'); d.text((666,1128),ZL,font=vuachu(d,ZL,120,850,690),fill='white',anchor='mm'); return o
def mo(l,a,dy=0,dx=0):
    if a>=1 and not dy and not dx: return l
    p=np.asarray(l).copy(); p[:,:,3]=(p[:,:,3]*a).astype(np.uint8); q=Image.fromarray(p)
    return q.transform((W,H),Image.AFFINE,(1,0,-dx,0,1,-dy),Image.BILINEAR) if dx or dy else q
LN,LT,LH=nen(),thanh(),nho(); NT=LN.copy(); NT.alpha_composite(LT); NT.alpha_composite(LH); CH={}; CU,NU=cuoi(),nut()
def khung(n):
    t=n/FPS; i=max(k for k in range(len(C)) if T0[k]<=t+1e-9); s=t-T0[i]; im=canh(i,s)
    if i and s<.35: im=Image.blend(canh(i-1,C[i-1][0]),im,s/.35)
    im=im.convert('RGBA'); e=1-(1-min(s/.4,1))**3
    if i==len(C)-1:
        if s<.35: im=Image.blend(Image.alpha_composite(im,NT),im,s/.35)
        im.alpha_composite(mo(CU,min(s/.35,1))); z=1+.025*math.sin(s*2*math.pi*.9)*(s>.6); k=mo(NU,min(s/.35,1))
        k=k.transform((W,H),Image.AFFINE,(1/z,0,540-540/z,0,1/z,1128-1128/z),Image.BICUBIC); im.alpha_composite(k)
    else:
        im.alpha_composite(NT)
        if i not in CH: CH[i]=chu(C[i][4],C[i][5])
        im.alpha_composite(CH[i] if e>=1 else mo(CH[i],e if i or n else 1,0,round(-70*(1-e)) if i else 0) if i else CH[i])
    return im.convert('RGB')
if sys.argv[1]=='anh':
    L=[khung(int((T0[i]+C[i][0]*.72)*FPS)) for i in range(len(C))]+[khung(int(.9*FPS))]
    S=Image.new('RGB',(7*300,2*534)); [S.paste(x.resize((296,526)),(300*(k%7),534*(k//7))) for k,x in enumerate(L)]; S.save('kiemtra.png'); khung(int(2.9*FPS)).save('k1.png')
else:
    k=int(sys.argv[1]); N=TONG*FPS; q=int(N/4); a,b=k*q,(k+1)*q
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'p{k}.mp4'],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(khung(n).tobytes())
    p.stdin.close(); p.wait(); print('xong',k)
