im=["alfa-slab-one/400","anton/400","be-vietnam-pro/700","be-vietnam-pro/800","lobster/400","paytone-one/400","dela-gothic-one/400"]
css=''.join(f'@import url("node_modules/@fontsource/{x}.css");' for x in im)
T=lambda x,y,s,f,c,t,a='middle',e='':f'<text x="{x}" y="{y}" font-size="{s}" font-family="{f}" fill="{c}" text-anchor="{a}" {e}>{t}</text>'
B="'Be Vietnam Pro','Noto Sans CJK KR','Noto Sans KR',sans-serif"; w8='font-weight="800"'; w7='font-weight="700"'
img=lambda f,x,y,w,h,e='':f'<image href="{f}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMax meet" {e}/>'
W,H=760,920
# A doi tien
P='#E3175E'
cur=['USD','EUR','KRW','JPY','CNY','RUB','THB','AUD']; col=['#2E8B57','#2F6FD0','#7A4BC2','#D0483C','#D9930D','#1B9AAA','#C23B86','#4B63C9']
A=f'<rect width="{W}" height="{H}" fill="#FFF4F8"/><rect x="22" y="22" width="{W-44}" height="{H-44}" rx="26" fill="none" stroke="#F3A6C2" stroke-width="4"/>'
A+=T(380,122,66,B,P,'ĐỔI NGOẠI TỆ',e=w8)+f'<rect x="50" y="158" width="660" height="150" rx="30" fill="{P}" stroke="#F2C14E" stroke-width="6"/>'+T(380,262,82,'Anton','#fff','MONEY EXCHANGE',e='letter-spacing="3"')
A+=T(380,400,72,B,P,'환전소 · 外币兑换',e=w8)+T(380,480,52,B,'#5A2340','ОБМЕН ВАЛЮТ',e=w8)+T(380,548,42,B,'#5A2340','GELDWECHSEL · 外貨両替',e=w7)
for i,(c,k) in enumerate(zip(cur,col)):
    x=52+(i%4)*168; y=596+(i//4)*142; A+=f'<rect x="{x}" y="{y}" width="152" height="118" rx="16" fill="{k}"/><rect x="{x+9}" y="{y+9}" width="134" height="100" rx="10" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"/>'+T(x+76,y+76,46,B,'#fff',c,e=w8)
# B nuoc ep
Bb=f'<rect width="{W}" height="{H}" fill="#FFE21C"/><image href="../chua/p2a.jpg" x="0" y="-322" width="760" height="1524"/>'
Bb+=T(380,158,138,"'Paytone One'",'#E0301E','NƯỚC ÉP',e='stroke="#fff" stroke-width="14" paint-order="stroke" stroke-linejoin="round" textLength="640" lengthAdjust="spacingAndGlyphs"')+T(380,244,70,"'Paytone One'",'#0F6B34','TRÁI CÂY TƯƠI')+T(380,296,37,B,'#5A3A00','FRESH JUICE · 생과일주스 · 鲜榨果汁',e=w8+' textLength="620" lengthAdjust="spacingAndGlyphs"')
# C kem
C_='<rect width="760" height="920" fill="#BFF1EA"/>'+''.join(f'<rect x="{i*152}" y="0" width="76" height="92" fill="#FF6FA3"/><circle cx="{i*152+38}" cy="92" r="38" fill="#FF6FA3"/><rect x="{i*152+76}" y="0" width="76" height="92" fill="#fff"/><circle cx="{i*152+114}" cy="92" r="38" fill="#fff"/>' for i in range(5))
C_+=T(380,318,205,"'Paytone One'",'#E8336F','KEM',e='stroke="#fff" stroke-width="20" paint-order="stroke" stroke-linejoin="round"')+T(380,416,64,"'Paytone One'",'#0D6E6A','MÁT LẠNH MỖI NGÀY')+T(380,474,40,B,'#0D6E6A','ICE CREAM · 아이스크림 · 冰淇淋',e=w8)
def que(x,y,s,c,d):
    h=f'<g transform="translate({x} {y}) scale({s})"><path d="M-78 40L0 300L78 40Z" fill="#E9A85B"/>'
    h+=''.join(f'<path d="M{-78+i*26} 40L{-78+i*26+50-i*4} {40+165-abs(i-2)*28}" stroke="#C67F33" stroke-width="5"/><path d="M{78-i*26} 40L{78-i*26-50+i*4} {40+165-abs(i-2)*28}" stroke="#C67F33" stroke-width="5"/>' for i in range(5))
    return h+f'<circle cx="0" cy="-70" r="66" fill="{d}"/><circle cx="-44" cy="8" r="60" fill="{c}"/><circle cx="44" cy="8" r="60" fill="{c}"/><path d="M-104 14q14 52 40 26q22 44 44 6q20 48 42 0q26 40 44-4q24 26 38-28z" fill="{c}"/><circle cx="-24" cy="-94" r="13" fill="#fff" opacity=".75"/><circle cx="-66" cy="-14" r="11" fill="#fff" opacity=".7"/></g>'
C_+=que(150,700,.70,'#FFE08A','#FFF6DA')+que(610,700,.70,'#9C6B4A','#7A4A2E')+que(380,678,.80,'#FF8FB5','#FFD3E1')
# D tour
D_='<defs><linearGradient id="gd" x2="0" y2="1"><stop offset="0" stop-color="#0A5FC2"/><stop offset=".62" stop-color="#25B3E6"/></linearGradient></defs><rect width="760" height="920" fill="url(#gd)"/><circle cx="600" cy="560" r="82" fill="#FFD84A"/><path d="M0 640Q190 590 380 640T760 640V920H0Z" fill="#0B7FB8"/><path d="M0 720Q190 670 380 720T760 720V920H0Z" fill="#F7DFA5"/>'
D_+='<path d="M150 780q30-100 6-170" stroke="#7A4B22" stroke-width="22" fill="none"/>'+''.join(f'<path transform="translate(157 612) rotate({a}) scale(.78)" d="M0 0Q70 -46 150 6Q74 -8 0 0Z" fill="#128A4A"/>' for a in(-150,-112,-70,-28,10,150,190))
D_+='<path d="M410 700L640 700L604 752H446Z" fill="#fff"/><path d="M520 692V572L612 692Z" fill="#fff"/><path d="M508 692V596L436 692Z" fill="#FFE3E3"/>'
D_+=T(380,170,134,'Anton','#fff','TOUR ĐẢO',e='letter-spacing="2" textLength="640" lengthAdjust="spacingAndGlyphs"')+f'<rect x="60" y="214" width="640" height="104" rx="22" fill="#FFD84A"/>'+T(380,290,62,B,'#0A3E80','CHO THUÊ XE MÁY',e=w8+' textLength="580" lengthAdjust="spacingAndGlyphs"')+T(380,386,46,B,'#fff','ISLAND TOUR · BIKE RENTAL',e=w8+' textLength="640" lengthAdjust="spacingAndGlyphs"')+T(380,450,42,B,'#fff','섬 투어 · 海岛游 · ТУРЫ',e=w8)+T(380,860,58,B,'#0A3E80','ĐẶT VÉ TẠI ĐÂY',e=w8)
open('tx.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}body{{margin:0;display:flex;gap:12px}}</style>'+''.join(f'<svg id="{n}" xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{s}</svg>' for n,s in zip('ABCD',(A,Bb,C_,D_))))
