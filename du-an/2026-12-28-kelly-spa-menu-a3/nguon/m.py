import sys,segno
SV=dict(
swe=('BODY SWEDISH','MASSAGE TOÀN THÂN NHẸ','바디 스웨디시','Шведский массаж',{45:250,60:300,90:450}),
back=('BACK, NECK & SHOULDER','MASSAGE CỔ VAI GÁY','등, 목 & 어깨 마사지','Массаж спины, шеи и плеч',{60:300,90:450,120:600}),
aloe=('BODY ALOE VERA','MASSAGE NHA ĐAM','알로에 베라 바디 마사지','Массаж тела с алоэ вера',{60:400,90:600,120:800}),
viet=('BODY MASSAGE VIETNAM','MASSAGE VIỆT NAM','베트남식 바디 마사지','Вьетнамский массаж тела',{60:400,90:600,120:800}),
stone=('BODY HOT STONE','MASSAGE ĐÁ NÓNG','핫스톤 바디 마사지','Массаж тела горячими камнями',{60:400,90:600,120:800}),
four=('BODY FOUR HANDS','MASSAGE 2 NGƯỜI LÀM','포핸드 마사지','Массаж в четыре руки',{60:500,90:750}),
thai=('THAI MASSAGE','MASSAGE THÁI LAN / XOAY VÀ BẺ NGƯỜI','타이 마사지','Тайский массаж',{60:400,90:600}),
scrub=('BODY SCRUB','TẨY TẾ BÀO CHẾT TOÀN THÂN','전신 스크럽','Скраб для тела',{60:300}),
preg=('PREGNANCY MASSAGE','MASSAGE BẦU','임산부 마사지','Массаж для беременных',{60:400}),
foot=('FOOT MASSAGE','MASSAGE CHÂN','발 마사지','Массаж стоп',{45:200,60:250}),
face=('FACIAL','MASSAGE MẶT','페이셜 마사지','Массаж лица',{60:300,90:450}),
heel=('HEEL SCRUB','CHÀ GÓT CHÂN','발 뒤꿈치 스크럽','Скраб для пяток',{60:300}),
wash=('WASH HAIR','GỘI ĐẦU','머리 감기','Мытье головы',{45:200,60:300,90:450}),
ear=('EAR CLEANING','LẤY RÁY TAI','귀 청소','Чистка ушей',{0:150}),
wax=('WAX ARM','TẨY LÔNG TAY','팔 왁싱','Восковая эпиляция рук',{0:150}),
eye=('EYELASH EXTENSIONS','NỐI MI','속눈썹 연장','Наращивание ресниц',{0:500}))
L=list(SV)[:9]; R=list(SV)[9:]
NA=[('MANICURE OR PEDICURE + GEL COLOR','COMBO CẮT DA TAY HOẶC CHÂN + SƠN GEL','매니큐어 또는 페디큐어 + 젤 컬러','Маникюр или педикюр + гель-лак',350),
('MANICURE','CẮT DA TAY','매니큐어','Маникюр',150),('PEDICURE','CẮT DA CHÂN','페디큐어','Педикюр',150),
('GEL COLOR','SƠN GEL','젤 컬러링','Покрытие гель-лаком',250),('SELF-DRYING PAINT','SƠN TỰ KHÔ','일반 매니큐어','Обычный лак',150)]
NT='LÀM MÓNG / 네일 케어 / Маникюр / Педикюр'; SDT='0392 200 636'
LK=[(n,'DIEN-LINK-KHACH-XAC-NHAN') for n in('Zalo','Instagram','WhatsApp','BANK')]  # link va ma ngan hang khong luu o kho cong khai
def q1(t,c):
    m=[list(r) for r in segno.make(t,error='m',boost_error=False,micro=False).matrix]; n=len(m); d=''.join(f'M{i} {j}h1.02v1.02h-1.02z' for j,r in enumerate(m) for i,v in enumerate(r) if v)
    return f'<svg viewBox="-2.500 -2.500 {n+5} {n+5}"><rect x="-2.500" y="-2.500" width="{n+5}" height="{n+5}" fill="#fff"/><path d="{d}" fill="{c}"/></svg>'
def qrs(c): return '<div class=qs>'+''.join(f'<div class=q>{q1(t,c)}<b>{n}</b></div>' for n,t in LK)+'</div>'
IC='<svg class=ic viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8c1.4 2.8 3.8 5.2 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.3 0 .7-.2 1z"/></svg>'
def tx(s,gop=1): e,v,k,r=s[:4]; return f'<div class=tx><div class="e f">{e}</div><div class="v f">{v}</div>'+(f'<div class="k f">{k} <i>·</i> {r}</div>' if gop else f'<div class="k f">{k}</div><div class="k f">{r}</div>')+'</div>'
def gia(p): return '<div class=gs>'+''.join(f'<div class=g>{f"<s>{t}’</s>" if t else ""}<b>{v}</b></div>' for t,v in p.items())+'</div>'
def cot(p):   # 4 cot co dinh
    if 0 in p: return f'<div class=c4><div class=one><b>{p[0]}</b></div></div>'
    return '<div class=c4>'+''.join(f'<div class=c><b>{p.get(t,"")}</b></div>' for t in(45,60,90,120))+'</div>'
def an(n): return f'<div class="p a-{n}" style="background-image:url(p_{n}.jpg)"></div>'
def nail(gop=1,g0=1): return '<div class=nl><div class=nh><span>NAILS</span><em>'+NT+'</em></div><div class=ng>'+''.join(f'<div class="n n{i}">{tx(n,gop if i else gop and g0)}<div class=np>{n[4]}</div></div>' for i,n in enumerate(NA))+'</div></div>'
lg=lambda n,c,w,r: f'<img class=lg src="{n}_{"t" if c=="#fff" else "v"}.png" style="width:{w}px">'
from PIL import Image
RT={n:(lambda i:i.height/i.width)(Image.open(n+'.png')) for n in('logo','hinh')}
logo=lambda c,w: lg('logo',c,w,RT['logo']); hinh=lambda c,w: lg('hinh',c,w,RT['hinh'])
VG='linear-gradient(135deg,#f7e2a6,#d6a64c 50%,#f5dfa0)'
tel=f'<div class=tel>{IC}<span>{SDT}</span></div>'
hd='<div class=hd><i></i><div class=c4>'+''.join(f'<div class=c>{t}’</div>' for t in(45,60,90,120))+'</div></div>'
P1=f'<header>{hinh(VG,190)}<h1>KELLY SPA</h1>{tel}</header><main><div class="pn l">{hd}'+''.join(f'<div class=r>{an(n)}{tx(SV[n])}{cot(SV[n][4])}</div>' for n in L)+f'</div><div class="pn t">{hd}'+''.join(f'<div class=r>{an(n)}{tx(SV[n])}{cot(SV[n][4])}</div>' for n in R)+nail()+f'</div></main><footer>{qrs("#3c2415")}</footer>'
P2=f'<aside>{logo(VG,300)}{tel}{qrs("#173a29")}<img src=hoa.png></aside><main><div class=l>'+''.join(f'<div class=r>{an(n)}{tx(SV[n],0)}{gia(SV[n][4])}</div>' for n in L)+'</div><div class=t>'+''.join(f'<div class=r>{an(n)}{tx(SV[n],0)}{gia(SV[n][4])}</div>' for n in R)+nail()+'</div></main>'
P3=f'<header>{hinh(VG,200)}<div><h1>KELLY SPA</h1>{tel}</div>{qrs("#0d1f3d")}</header><main>'+''.join(f'<div class=r>{an(n)}<div class=o>{tx(SV[n],0)}{gia(SV[n][4])}</div></div>' for n in L+R)+nail(1,0)+'</main>'
P4=f'<header><h1>KELLY SPA</h1>{tel}<div class=vm>{logo(VG,250)}</div></header><img class=h1 src=sen.png><main><div class="pn l">{hd}'+''.join(f'<div class=r>{tx(SV[n])}{cot(SV[n][4])}</div>' for n in L)+f'</div><div class="pn t">{hd}'+''.join(f'<div class=r>{tx(SV[n])}{cot(SV[n][4])}</div>' for n in R)+f'{nail()}</div></main><footer>{qrs("#5a1230")}</footer>'
P5=f'<header>{hinh("#fff",170)}<h1>KELLY SPA</h1>{tel}</header><main>'+''.join(f'<div class=r>{an(n)}{tx(SV[n],0)}{gia(SV[n][4])}</div>' for n in L+R)+f'</main><aside>{nail(1,0)}{qrs("#053f3d")}</aside>'
FT={'Yes':'yeseva','Pla':'playfair','Mon':'montserrat','Phi':'philosopher','Bev':'bevn'}
N1='../hv/npm/node_modules/@fontsource/noto-sans-kr/'; N2='../menu/npm/node_modules/@fontsource/'
css=''.join(f'@import url({N1}{w}.css);@import url({N2}alegreya-sans/{w}.css);' for w in(500,700,800))+''.join(f'@import url({N2}roboto-condensed/{w}.css);' for w in(500,700,800))+''.join(f'@font-face{{font-family:{a};src:url(../fonts/{b}.ttf);font-weight:100 900}}' for a,b in FT.items())+open('m.css').read()
T=['KEM NÂU ĐẤT','XANH THIÊN NHIÊN','NAVY VÀNG','RUBY HỒNG','XANH NGỌC HIỆN ĐẠI']
h=f'<!doctype html><meta charset=utf8><style>{css}</style><div id=a><div class=tt>KELLY SPA · MENU A3 NGANG 420 × 297 mm · 5 MẪU</div>'
for i,p in enumerate([P1,P2,P3,P4,P5]): h+=f'<div class=ten>MẪU {i+1} · {T[i]}</div><section id=m{i+1}>{p}</section>'
h+='''</div><script>document.fonts.ready.then(()=>{let lo=[];document.querySelectorAll('.f').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize),s0=s;while(e.scrollWidth>e.clientWidth+.5&&s>10){s-=.5;e.style.fontSize=s+'px'}if(s<s0*.86)lo.push([e.closest('section').id,e.textContent,s0,s])});
document.querySelectorAll('section *').forEach(e=>{if(e.clientHeight&&e.scrollHeight>e.clientHeight+4&&!e.matches('.f,h1,svg *'))lo.push(['CAO',e.closest('section').id,e.className,e.scrollHeight,e.clientHeight])});
document.querySelectorAll('section').forEach(s=>{let b=s.getBoundingClientRect();s.querySelectorAll('.f,.q,.g,.np,.c,.tel').forEach(e=>{let r=e.getBoundingClientRect();if(r.right>b.right-20||r.bottom>b.bottom-18||r.left<b.left+20||r.top<b.top+18)lo.push(['RA',s.id,e.textContent.slice(0,30)])})});window.LO=lo})</script>'''
open('m.html','w').write(h)
