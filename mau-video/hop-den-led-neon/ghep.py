import sys,subprocess,math,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30
def F(z,w=800): f=ImageFont.truetype('../fonts/montserrat.ttf',z); f.set_variation_by_axes([w]); return f
ZL,TEN='0373.93.24.27','Xưởng Quảng Cáo Phú Quốc'
VANG=(255,214,120)
# (giay, [(anh, tu giay)], (x0,y0,zoom0),(x1,y1,zoom1), dong 1, dong 2)
L3=lambda p,q:[(p,0),(q,1.7),(p,1.82),(q,1.95),(p,2.03),(q,2.2)]
C=[(5,L3('a01','a02'),(540,960,1.0),(540,960,1.08),'QUÁN CỦA BẠN','CHÌM TRONG TỐI?'),
(5,[('a03',0)],(540,960,1.08),(540,960,1.0),'BẢNG LED NEON','SÁNG RÕ TỪ XA'),
(4,[('goc',0)],(540,960,1.0),(540,950,1.05),'HỘP ĐÈN ÔM GÓC','HAI PHÍA ĐỀU THẤY'),
(4,[('a04',0)],(540,940,1.08),(540,960,1.0),'NÉT NEON MỀM','UỐN THEO CHỮ'),
(6,[('a06',0),('a07',2.8)],(540,960,1.0),(540,960,1.07),'BAN NGÀY ĐẸP','BAN ĐÊM SÁNG'),
(4,[('vuong',0)],(540,950,1.05),(540,960,1.0),'HỘP ĐÈN VUÔNG','GẮN TRƯỚC CỬA'),
(5,L3('a09','a10'),(540,960,1.0),(540,950,1.08),'HỘP ĐÈN TRÒN','TREO MẶT TIỀN'),
(6,[('a11',0)],(560,960,1.0),(2270,960,1.0),'MỖI TIỆM','MỘT KIỂU ĐÈN'),
(6,[('a12',0)],(2270,960,1.0),(560,960,1.0),'SPA, NAIL, CÀ PHÊ','ĐỀU LÀM ĐƯỢC'),
(3.5,[('treo',0)],(540,960,1.0),(540,950,1.05),'HỘP ĐÈN TREO','CÓ TAY ĐỠ'),
(3.5,[('a13',0)],(540,960,1.07),(540,960,1.0),'HÌNH VẼ RIÊNG','CHO QUÁN BẠN'),
(3,[('a14',0)],(540,960,1.0),(540,960,1.05),'XEM MẪU 3D TRƯỚC','CHỐT MỚI LÀM'),
(5,[('cuoi',0)],(540,960,1.0),(540,960,1.07),None,None)]
T0=[sum(c[0] for c in C[:i]) for i in range(len(C)+1)]; TONG=T0[-1]; assert TONG==60,TONG
A={}
def img(n):
    if n not in A:
        q=Image.open(f'r/{"a02" if n=="cuoi" else n}.png').convert('RGB'); A[n]=q.resize((round(q.width*H/q.height),H),Image.LANCZOS) if q.height!=H else q
        if n=='cuoi': A[n]=Image.open('r/a02.png').convert('RGB').resize((W,H)).filter(ImageFilter.GaussianBlur(9))
    return A[n]
def canh(i,t):
    d,L,a,b,_,_=C[i]; u=min(max(t/d,0),1); u=u*u*(3-2*u)*.5+u*.5
    x,y,z=[p+(q-p)*u for p,q in zip(a,b)]
    n=[l for l in L if l[1]<=max(t,0)][-1]; im=img(n[0]); f=W/z; g=H/z
    x=min(max(x,f/2),im.width-f/2); y=min(max(y,g/2),im.height-g/2)
    tr=lambda im: im.transform((W,H),Image.AFFINE,(1/z,0,x-f/2,0,1/z,y-g/2),Image.BICUBIC)
    o=tr(im); k=L.index(n)
    if i==4 and k==1 and t-n[1]<.7: o=Image.blend(tr(img(L[0][0])),o,(t-n[1])/.7)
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
    d.text((540,640),'HỘP ĐÈN',font=F(118,850),fill=VANG,anchor='mm'); d.text((540,772),'LED NEON',font=F(118,850),fill=VANG,anchor='mm')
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
    c=[(0,3),(1,2.5),(2,2),(3,2),(4,1.5),(4,5),(5,2),(6,3.5),(7,1.6),(7,4.6),(8,1.0),(9,1.8),(10,1.8),(11,1.5),(12,3)]; w,h=486,864; S=Image.new('RGB',(5*(w+18)+18,3*(h+18)+18),'white'); d=ImageDraw.Draw(S)
    for k,(i,s) in enumerate(c):
        x,y=18+(w+18)*(k%5),18+(h+18)*(k//5); S.paste(khung(int((T0[i]+s)*FPS)).resize((w,h),Image.LANCZOS),(x,y)); d.ellipse((x+w-74,y+h-74,x+w-10,y+h-10),fill=(200,22,34)); d.text((x+w-42,y+h-42),str(i+1),font=F(36),fill='white',anchor='mm')
    S.save('anh-lam-video.jpg',quality=88)
else:
    k=int(sys.argv[1]); N=TONG*FPS; q=int(N/4); a,b=k*q,(k+1)*q
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'p{k}.mp4'],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(khung(n).tobytes())
    p.stdin.close(); p.wait(); print('xong',k)
