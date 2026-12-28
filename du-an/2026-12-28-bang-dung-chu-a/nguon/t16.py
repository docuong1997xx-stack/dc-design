# kho 1000x1600: cat nen 600x1200 -> 600x960 (bo t o tren), xep lai chu
N=['1a','2a','3a','4a','5a','1b','2b','3b','4b','5b']
CAT={'1a':100,'2a':50,'3a':145,'4a':100,'5a':180,'1b':130,'2b':110,'3b':70,'4b':130,'5b':160}
F=''.join(f'@import url("node_modules/@fontsource/{f}.css");' for f in('dancing-script/700','playfair-display/800','pacifico/400','paytone-one/400','barlow-condensed/700','lobster/400','anton/400'))
def t(s,y,w,f,c,m=999,x=300,st=''): return f'<div class=t data-x={x} data-y={y} data-w={w} data-m={m} style="font-family:\'{f}\';color:{c};{st}">{s}</div>'
B='letter-spacing:.2em;font-weight:700;'; P='font-weight:800;'
C={'1a':t('hello',122,300,'Dancing Script','#E8C35A',125)+t('SUMMER',228,490,'Playfair Display','#fff',st=P)+t('SMOOTHIE',284,400,'Barlow Condensed','#E8C35A',50,st=B),
'2a':t('HELLO',152,440,'Paytone One','#0F6B4A')+t('SUMMER',295,520,'Paytone One','#E4322B')+t('SMOOTHIE',372,440,'Barlow Condensed','#0F6B4A',62,st=B),
'3a':t('Hello',130,330,'Pacifico','#fff',118)+t('Summer',250,440,'Pacifico','#FFF3C4',135),
'4a':t('HELLO',130,300,'Anton','#fff',105)+t('SUMMER',272,430,'Anton','#FFE14D',148)+t('SMOOTHIE',332,400,'Barlow Condensed','#0B4F90',50,st=B+'text-shadow:none;'),
'5a':t('Hello',150,360,'Lobster','#C8432B',155)+t('Summer',288,460,'Lobster','#2F5D3A',170)+t('SMOOTHIE',352,400,'Barlow Condensed','#C8432B',52,st=B),
'1b':t('Bánh Mì',140,480,'Playfair Display','#fff',st=P)+t('&amp;',210,60,'Dancing Script','#E8C35A',80)+t('COFFEE',322,470,'Playfair Display','#E8C35A',st=P),
'2b':t('BÁNH MÌ',165,510,'Paytone One','#E4322B')+t('COFFEE',310,510,'Paytone One','#3A1D0F'),
'3b':t('Bakery',165,440,'Pacifico','#fff',148)+t('&amp; Coffee',318,480,'Pacifico','#FFF3C4',148),
'4b':t('BÁNH MÌ',225,510,'Anton','#fff',190)+t('COFFEE',425,510,'Anton','#FFE14D',190),
'5b':t('Bánh Mì',150,460,'Lobster','#C8432B',175,285)+t('&amp; Coffee',295,440,'Lobster','#4A2A17',170,275)}
SH={'1':'none','2':'none','3':'0 3px 14px #a8323c99','4':'0 3px 0 #0b5fa8,0 6px 18px #0b4f9088','5':'none'}
j=open('t5.py').read(); js=j[j.index('<script>'):j.index('</script>')+9]
h=f'<!doctype html><meta charset=utf8><style>{F}body{{margin:0;width:6000px}}.p{{position:relative;width:600px;height:960px;float:left;overflow:hidden;background-size:600px 1200px}}.t{{position:absolute;white-space:nowrap;line-height:1}}</style>'+''.join(f'<div class=p id=p{n} style="background-image:url(p{n}.jpg);background-position:0 -{CAT[n]}px;text-shadow:{SH[n[0]]}">{C[n]}</div>' for n in N)+js
open('t.html','w').write(h)
R='#C4121A'; s=''
for i in range(5):
    x=50+i*570
    s+=f'<text x="{x+270}" y="178" font-size="44" text-anchor="middle">MẪU {i+1}</text>'
    for k,y,l in(('a',205,'MẶT TRƯỚC'),('b',1155,'MẶT SAU')): s+=f'<image href="{i+1}{k}.png" x="{x}" y="{y}" width="540" height="864"/><rect x="{x}" y="{y}" width="540" height="864" fill="none" stroke="#0003" stroke-width="2"/><text x="{x+270}" y="{y+910}" font-size="32" fill="{R}" text-anchor="middle">{l}</text>'
open('to.html','w').write(f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:B;src:url(../fonts/bevn.ttf)}}body{{margin:0}}text{{font-family:B;font-weight:800}}</style><svg id=a xmlns="http://www.w3.org/2000/svg" width="2920" height="2170"><rect width="2920" height="2170" fill="#fff"/><text x="50" y="80" font-size="54">TẤM BIỂN HAI MẶT · 5 MẪU</text><text x="2870" y="80" font-size="48" fill="{R}" text-anchor="end">BẢN DUYỆT</text><path d="M50 112H2870" stroke="#1a1a1a" stroke-width="4"/>{s}<text x="50" y="2140" font-size="40">Mỗi tấm ngang 1000 × cao 1600 mm</text></svg>''')
