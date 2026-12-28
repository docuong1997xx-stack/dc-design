D='/home/user/dc-design/du-an/2026-12-28-korea-market-bat-standee/thiet-ke/'
k=.45; bw,bh,sw,sh=3000*k,650*k,800*k,1800*k; X=170; Y=330; X2=X+bw+230
def ng(x1,x2,y,t): return f'<path d="M{x1} {y-22}V{y+22}M{x2} {y-22}V{y+22}M{x1} {y}H{x2}M{x1+18} {y-9}L{x1} {y}L{x1+18} {y+9}M{x2-18} {y-9}L{x2} {y}L{x2-18} {y+9}" class=d /><rect x="{(x1+x2)/2-len(t)*13-32}" y="{y-28}" width="{len(t)*26+64}" height="56" fill="#fff"/><text x="{(x1+x2)/2}" y="{y+16}" class=n>{t}</text>'
def doc(y1,y2,x,t): return f'<g transform="translate({x},{(y1+y2)/2}) rotate(-90)">'+ng(-(y2-y1)/2,(y2-y1)/2,0,t)+'</g>'
def the(x,y,a,b): return f'<text x="{x}" y="{y}" class=a>{a}</text><text x="{x}" y="{y+62}" class=b>{b}</text>'
W=X2+sw+80; H=Y+sh+90
s=f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:B;src:url(../fonts/bevn.ttf)}}body{{margin:0}}text{{font-family:B;font-weight:800;fill:#1a1a1a}}.d{{fill:none;stroke:#c4121a;stroke-width:4}}.n{{font-size:46px;fill:#c4121a;text-anchor:middle}}.a{{font-size:44px}}.b{{font-size:44px;fill:#c4121a}}.t{{font-size:58px}}</style>
<svg id=a xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#fff"/>
<text x="60" y="92" class=t>KOREA MARKET · KÍCH THƯỚC VÀ SỐ LƯỢNG IN</text><path d="M60 122H{W-60}" stroke="#1a1a1a" stroke-width="4"/>
<image href="file://{D}bat-3000x650-xem-truoc.png" x="{X}" y="{Y}" width="{bw}" height="{bh}" preserveAspectRatio="none"/>
<image href="file://{D}standee-800x1800-xem-truoc.png" x="{X2}" y="{Y}" width="{sw}" height="{sh}" preserveAspectRatio="none"/>
<text x="{X}" y="205" class=a>1. BẠT NGANG</text><text x="{X2}" y="205" class=a>2. STANDEE</text>
{ng(X,X+bw,Y-52,'3000 mm')}{doc(Y,Y+bh,X-62,'650 mm')}{ng(X2,X2+sw,Y-52,'800 mm')}{doc(Y,Y+sh,X2-62,'1800 mm')}'''
y=Y+bh+90; h=66; cw=[90,430,480,200,150]; T=[['STT','TÊN','NGANG × CAO','CHẤT LIỆU','SL'],['1','Bạt ngang','3000 × 650 mm','In bạt','1 tấm'],['2','Standee','800 × 1800 mm','In bạt','1 tấm']]
for r,row in enumerate(T):
    x=X; hh=92
    for c,v in enumerate(row):
        s+=f'<rect x="{x}" y="{y}" width="{cw[c]}" height="{hh}" fill="{"#1a1a1a" if r==0 else "#fff"}" stroke="#1a1a1a" stroke-width="3"/><text x="{x+cw[c]/2}" y="{y+(60 if r else 58)}" text-anchor="middle" font-size="{34 if r==0 else 40}" style="fill:{"#fff" if r==0 else "#c4121a" if c in(2,4) else "#1a1a1a"}">{v}</text>'; x+=cw[c]
    y+=hh
s+=f'<text x="{X}" y="{y+76}" class=b>TỔNG CỘNG: 2 TẤM, MỖI THỨ 1 TẤM</text></svg>'
open('kt.html','w').write(s); print(W,H)
