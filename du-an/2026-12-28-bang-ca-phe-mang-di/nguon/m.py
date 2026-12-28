from PIL import Image
import math
a=Image.open('a.png').convert('RGBA'); print(a.size)
K=['den','sua','cam','duong','tac']
for i,k in enumerate(K):
    c=a.crop((i%3*1080,i//3*1620,i%3*1080+1080,i//3*1620+1440)); b=c.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); c.crop(b).save(k+'.png'); print(k,b)
a.crop((2160,1800,3240,2880)).convert('RGB').save('hero.jpg',quality=95)
M=[('den','CÀ PHÊ ĐEN','BLACK COFFEE'),('sua','CÀ PHÊ SỮA','MILK COFFEE'),('cam','CAM VẮT','ORANGE JUICE'),('duong','TRÀ ĐƯỜNG','SWEET TEA'),('tac','TRÀ TẮC','KUMQUAT TEA')]
F=''.join(f'@import url("node_modules/@fontsource/{f}.css");' for f in('anton/400','bungee/400','alfa-slab-one/400','paytone-one/400','dela-gothic-one/400','phudu/800','phudu/900','barlow-condensed/700','barlow-condensed/800','lobster/400','be-vietnam-pro/800','saira-extra-condensed/800'))
def t(s,x,y,w,cls,col,al='l',mx=0,st=''): # x,y duong chan chu; w be ngang phai vua; mx co chu toi da
    return f'<div class="t {cls}" data-x={x} data-y={y} data-w={w} data-a={al} data-m={mx or 999} style="color:{col};{st}">{s}</div>'
def im(k,x,y,h,st=''): 
    return f'<img src="{k}.png" style="left:{x}px;top:{y}px;height:{h}px;{st}">'
S=[]
# 1 den vang
o='<img src=hero.jpg style="left:70px;top:702px;width:720px"><div class=r style="left:0;top:700px;width:860px;height:215px;background:linear-gradient(#120b07 25%,#120b0700)"></div><div class=r style="left:0;top:700px;width:210px;height:660px;background:linear-gradient(90deg,#120b07 72px,#120b0700)"></div><div class=r style="left:650px;top:700px;width:210px;height:660px;background:linear-gradient(-90deg,#120b07 72px,#120b0700)"></div>'
o+=t('CÀ PHÊ MANG ĐI',430,212,770,'an','#FFC928','m')+'<div class=r style="left:45px;top:245px;width:770px;height:84px;background:#FFC928"></div>'+t('COFFEE TO GO',430,309,730,'an','#120b07','m',62,'letter-spacing:.22em')
for i,(k,v,e) in enumerate(M):
    y=446+i*104; o+=t(v,50,y,440,'an','#fff','l',75)+t(e,810,y-3,330,'bc','#FFC928','r',58)
    if i<4:o+=f'<div class=r style="left:50px;top:{y+11}px;width:760px;height:2px;background:#FFC92855"></div>'
S.append(('#120b07',o))
# 2 xanh la, hang co hinh
o='<div class=r style="left:0;top:0;width:860px;height:350px;background:#0F4A33"></div>'+t('CÀ PHÊ MANG ĐI',430,175,770,'pt','#FFF3D6','m')+t('COFFEE TO GO',430,297,770,'pt','#F5B32F','m',104)
for i,(k,v,e) in enumerate(M):
    y=350+i*197; L=i%2==0; o+=f'<div class=r style="left:0;top:{y}px;width:860px;height:{198 if i<4 else 230}px;background:{"#FFF6E2" if L else "#F7DFAE"}"></div>'
    o+=im(k,55,y+8,181)+t(v,235,y+108,580,'pt','#0F4A33','l',100)+t(e,238,y+170,575,'bc','#B4501A','l',62)
S.append(('#FFF6E2',o))
# 3 do retro
rays=''.join(f'<path d="M600 900L{600+1800*math.cos(math.radians(q))} {900+1800*math.sin(math.radians(q))}L{600+1800*math.cos(math.radians(q+7.5))} {900+1800*math.sin(math.radians(q+7.5))}Z" fill="#D93A22"/>' for q in range(0,360,15))
o=f'<svg class=r style="left:0;top:0" width=860 height=1360>{rays}</svg>'+im('sua',452,560,770)
o+=t('CÀ PHÊ',430,215,700,'al','#FFF1D0','m',0,'text-shadow:7px 7px 0 #6E0F0A')+t('MANG ĐI',430,407,740,'al','#FFD23F','m',0,'text-shadow:7px 7px 0 #6E0F0A')+t('COFFEE TO GO',430,490,740,'an','#FFF1D0','m',66,'letter-spacing:.2em')
for i,(k,v,e) in enumerate(M):
    y=630+i*157; o+=t(v,48,y,390,'an','#FFF1D0','l',88,'text-shadow:4px 4px 0 #6E0F0A')+t(e,50,y+51,400,'bc','#FFD23F','l',50)
S.append(('#C4281B',o))
# 4 o mau
C=['#F2C9A1','#FFD84D','#FF9B54','#F47C6C','#B9DE6F']; N='#14213D'
o=f'<div class=r style="left:0;top:0;width:860px;height:330px;background:{N}"></div>'+t('CÀ PHÊ MANG ĐI',430,170,775,'pd','#fff','m')+t('COFFEE TO GO',430,288,775,'pd','#FFD84D','m',118)
P=[(0,330,430,540),(430,330,430,540),(0,870,287,490),(287,870,286,490),(573,870,287,490)]
for (k,v,e),c,(x,y,w,h) in zip(M,C,P):
    b=w>400; hh=332 if b else 285; R={'den':.655,'sua':.67,'cam':.755,'duong':.73,'tac':.72}[k]
    o+=f'<div class=r style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>'
    p0=x+(38 if x==0 else 14); p1=x+w-(38 if x+w>=859 else 14); cx=(p0+p1)/2
    o+=f'<div class=c style="left:{p0}px;width:{p1-p0}px;top:{y+18}px;height:{hh}px"><img class=s src="{k}.png" style="height:{hh}px"></div>'+t(v,cx,y+hh+(108 if b else 86),p1-p0,'pd',N,'m',84 if b else 66)+t(e,cx,y+hh+(166 if b else 138),p1-p0,'bc',N,'m',56 if b else 48)
S.append(('#F2C9A1',o))
# 5 hinh ly giay
o='''<svg class=r style="left:0;top:0" width=860 height=1360><defs><linearGradient id=g x1=0 x2=1><stop offset=0 stop-color="#e3dccf"/><stop offset=.12 stop-color="#fff"/><stop offset=.8 stop-color="#fff"/><stop offset=1 stop-color="#d9d0c0"/></linearGradient><linearGradient id=h x1=0 x2=1><stop offset=0 stop-color="#4b2a17"/><stop offset=.14 stop-color="#6b3e22"/><stop offset=.8 stop-color="#6b3e22"/><stop offset=1 stop-color="#452614"/></linearGradient></defs>
<path d="M62 172L118 1325Q120 1335 130 1335H730Q740 1335 742 1325L798 172Z" fill="url(#g)"/><path d="M78.4 510L115.3 1270H744.7L781.6 510Z" fill="url(#h)"/>
<path d="M112 100Q116 40 150 40H710Q744 40 748 100Z" fill="#1d1d1b"/><rect x=70 y=96 width=720 height=40 rx=14 fill="#2c2c29"/><rect x=42 y=132 width=776 height=52 rx=20 fill="#1d1d1b"/></svg>'''
o+=t('Cà Phê Mang Đi',430,325,640,'lo','#6b3e22','m')+t('COFFEE TO GO',430,462,600,'bc','#D9481C','m',128)
for i,(k,v,e) in enumerate(M):
    y=606+i*146; o+=t(' '.join(q.capitalize() for q in v.lower().split()),430,y,600,'lo','#FFF3D6','m',104)+t(e,430,y+51,560,'bc','#FFC24A','m',50)
S.append(('#8FD0E0',o))
cs='.an{font-family:Anton}.bc{font-family:"Barlow Condensed";font-weight:800}.pt{font-family:"Paytone One"}.al{font-family:"Alfa Slab One"}.dg{font-family:"Dela Gothic One"}.lo{font-family:Lobster}.pd{font-family:Phudu;font-weight:900}'
h=f'<!doctype html><meta charset=utf8><style>{F}body{{margin:0}}#a{{width:2760px;height:2980px;background:#fff;position:relative}}.m{{position:absolute;width:860px;height:1360px;overflow:hidden}}.m *{{position:absolute}}.t{{white-space:nowrap;line-height:1}}.c{{display:flex;justify-content:center}}.m .s{{position:static}}{cs}.n{{position:absolute;font:800 46px "Be Vietnam Pro";color:#222}}</style><div id=a>'
for i,(bg,x) in enumerate(S):
    X=45+i%3*905; Y=95+i//3*1470; h+=f'<div class=n style="left:{X}px;top:{Y-68}px">MẪU {i+1}</div><div class=m id=m{i+1} style="left:{X}px;top:{Y}px;background:{bg}">{x}</div>'
X=45+2*905; h+=f'<div class=n style="left:{X}px;top:1900px;width:860px;line-height:1.5;text-align:center">BẢNG CÀ PHÊ MANG ĐI<br><span style="color:#C4281B">BẢN DUYỆT</span><br>Ngang 860 × cao 1360 mm<br>Hình ly minh họa</div></div>'
h+='''<script>document.fonts.ready.then(async()=>{const T=[...document.querySelectorAll('.t')];await Promise.all([...new Set(T.map(e=>getComputedStyle(e).fontWeight+' 50px '+getComputedStyle(e).fontFamily))].map(f=>document.fonts.load(f,'CÀ PHÊ ĐEN SỮA VẮT ĐƯỜNG TẮC cà phê mang đi')));
const c=document.createElement('canvas').getContext('2d');window.LO=T.map(e=>{const d=e.dataset;e.style.fontSize='100px';let s=100*d.w/e.offsetWidth;s=Math.min(s,+d.m);e.style.fontSize=s+'px';const w=e.offsetWidth;e.style.left=(d.a=='l'?+d.x:d.a=='r'?d.x-w:d.x-w/2)+'px';
const p=document.createElement('span');p.style.cssText='position:static;display:inline-block;width:0;height:0';e.append(p);const b=p.offsetTop+0;const r=p.getBoundingClientRect().bottom-e.getBoundingClientRect().top;p.remove();e.style.top=(d.y-r)+'px';return e.closest('.m').id+' '+e.textContent+' '+s.toFixed(0)})})</script>'''
open('m.html','w').write(h)
