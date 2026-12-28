from PIL import Image
a=Image.open('a.png').convert('RGB'); N=['1a','2a','3a','1b','2b','3b']
for i,n in enumerate(N): a.crop((i%3*1080+3,i//3*2160+3,i%3*1080+1077,i//3*2160+2157)).save('p'+n+'.jpg',quality=95)
F=''.join(f'@import url("node_modules/@fontsource/{f}.css");' for f in('dancing-script/700','playfair-display/800','pacifico/400','paytone-one/400','barlow-condensed/700','lobster/400','anton/400'))
def t(s,y,w,f,c,m=999,x=300,st=''): return f'<div class=t data-x={x} data-y={y} data-w={w} data-m={m} style="font-family:\'{f}\';color:{c};{st}">{s}</div>'
B='letter-spacing:.2em;font-weight:700;'
C={'1a':t('hello',178,300,'Dancing Script','#E8C35A',170)+t('SUMMER',318,500,'Playfair Display','#fff',st='font-weight:800;')+t('SMOOTHIE',385,400,'Barlow Condensed','#E8C35A',52,st=B),
'1b':t('Bánh Mì',215,480,'Playfair Display','#fff',st='font-weight:800;')+t('&amp;',285,60,'Dancing Script','#E8C35A',80)+t('COFFEE',400,470,'Playfair Display','#E8C35A',st='font-weight:800;'),
'2a':t('HELLO',185,440,'Paytone One','#0F6B4A')+t('SUMMER',330,520,'Paytone One','#E4322B')+t('SMOOTHIE',410,440,'Barlow Condensed','#0F6B4A',62,st=B),
'2b':t('BÁNH MÌ',225,510,'Paytone One','#E4322B')+t('COFFEE',370,510,'Paytone One','#3A1D0F'),
'3a':t('Hello',190,330,'Pacifico','#fff',150)+t('Summer',345,480,'Pacifico','#FFF3C4',170),
'3b':t('Bakery',205,440,'Pacifico','#fff',150)+t('&amp; Coffee',360,480,'Pacifico','#FFF3C4',150)}
SH={'1':'text-shadow:none','2':'text-shadow:none','3':'text-shadow:0 3px 14px #a8323c99'}
h=f'<!doctype html><meta charset=utf8><style>{F}body{{margin:0;width:3600px}}.p{{position:relative;width:600px;height:1200px;float:left;overflow:hidden;background-size:100% 100%}}.t{{position:absolute;white-space:nowrap;line-height:1}}</style>'+''.join(f'<div class=p id=p{n} style="background-image:url(p{n}.jpg);{SH[n[0]]}">{C[n]}</div>' for n in N)
h+='''<script>document.fonts.ready.then(async()=>{const T=[...document.querySelectorAll('.t')];await Promise.all(T.map(e=>{const s=getComputedStyle(e);return document.fonts.load(s.fontWeight+' 50px '+s.fontFamily,e.textContent)}));T.forEach(e=>{const d=e.dataset;e.style.fontSize='100px';const s=Math.min(100*d.w/e.offsetWidth,+d.m);e.style.fontSize=s+'px';e.style.left=(d.x-e.offsetWidth/2)+'px';const p=document.createElement('span');p.style.cssText='display:inline-block;width:0;height:0';e.append(p);const r=p.getBoundingClientRect().bottom-e.getBoundingClientRect().top;p.remove();e.style.top=(d.y-r)+'px'});window.OK=1})</script>'''
open('t.html','w').write(h)
