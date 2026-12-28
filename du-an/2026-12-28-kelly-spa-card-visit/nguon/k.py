import segno
from PIL import Image
a=Image.open('h0.png').convert('RGBA'); a=a.crop(a.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox()); a.save('hoa.png'); hr=a.height/a.width
LK={'Zalo':('LINK_ZALO','m'),'Instagram':('LINK_INSTAGRAM','m')}  # doc lai tu anh ma QR khach gui
def qr(t,x,y,s):
    q=segno.make(LK[t][0],error=LK[t][1],boost_error=False,micro=False); m=[list(r) for r in q.matrix]; n=len(m); u=s/n; d=''
    for j,r in enumerate(m):
        i=0
        while i<n:
            if r[i]:
                k=i
                while k<n and r[k]: k+=1
                d+=f'M{x+i*u:.3f} {y+j*u:.3f}h{(k-i)*u:.3f}v{u+.02:.3f}h{-(k-i)*u:.3f}z'; i=k
            else: i+=1
    print(t,n,'o', round(u/10,2),'mm'); return f'<path d="{d}" fill="#0c2f2a"/>'
V='url(#v)'; IC='M6.6 10.8c1.4 2.8 3.8 5.2 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.3 0 .7-.2 1z'
D='''<defs><linearGradient id="v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e2ae"/><stop offset=".5" stop-color="#d9b066"/><stop offset="1" stop-color="#f3dca3"/></linearGradient>
<radialGradient id="n" gradientUnits="userSpaceOnUse" cx="660" cy="250" r="720"><stop offset="0" stop-color="#1f6b5d"/><stop offset=".55" stop-color="#124a41"/><stop offset="1" stop-color="#0a2f2a"/></radialGradient></defs>'''
def T(x,y,t,f,s,c,w=400,ls=0,a='start'): return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{s}" letter-spacing="{ls}" fill="{c}" text-anchor="{a}">{t}</text>'
truoc=D+f'''<rect x="-20" y="-20" width="940" height="580" fill="url(#n)"/>
<circle cx="742" cy="262" r="236" fill="none" stroke="{V}" stroke-width="2.500"/><circle cx="742" cy="262" r="252" fill="none" stroke="{V}" stroke-width="1" opacity=".6"/>
<image href="hoa.png" x="505" y="12" width="500" height="{500*hr}"/>
{T(52,190,'KELLY','Yes',138,V)}{T(54,318,'SPA','Yes',126,V,400,8)}
<path d="M326 276H470" stroke="#d9b066" stroke-width="3"/>
{T(56,388,'MASSAGE TẠI NHÀ','Bev',43,'#fffaf0',700,2)}
<g transform="translate(50,418) scale(2.500)"><path d="{IC}" fill="#f3d48c"/></g>{T(120,466,'0392 200 636','Bev',54,'#ffffff',800)}'''
Q=228; y0=236
sau=D.replace('id="v"','id="v2"').replace('id="n"','id="n2"')+f'''<rect x="-20" y="-20" width="940" height="580" fill="#fbf5ea"/>
<path d="M-20 -20H920V196H-20Z" fill="#124a41"/><path d="M-20 196H920" stroke="#d9b066" stroke-width="5"/>
{T(48,82,'KELLY SPA','Yes',58,'#f3dca3')}{T(852,78,'MASSAGE TẠI NHÀ','Bev',34,'#fffaf0',700,1,'end')}
<g transform="translate(78,100) scale(3.4)"><path d="{IC}" fill="#f3d48c"/></g>{T(176,168,'0392 200 636','Bev',84,'#ffffff',800,3)}
<image href="hoa.png" x="-150" y="330" width="290" height="{290*hr}"/><image href="hoa.png" x="762" y="330" width="290" height="{290*hr}"/>'''
for t,cx in(('Zalo',288),('Instagram',612)):
    sau+=f'<rect x="{cx-Q/2-16}" y="{y0-16}" width="{Q+32}" height="{Q+32}" rx="14" fill="#fff" stroke="#d9b066" stroke-width="3"/>'+qr(t,cx-Q/2,y0,Q)+T(cx,518,t,'Bev',36,'#124a41',800,0,'middle')
css='''<style>@font-face{font-family:Yes;src:url(../fonts/yeseva.ttf)}@font-face{font-family:Bev;src:url(../fonts/bevn.ttf);font-weight:100 900}body{margin:0;background:#e9e9e6}#a{position:relative;width:1960px;height:660px}svg{position:absolute;top:60px;box-shadow:0 8px 26px #0005}p{position:absolute;margin:0;top:16px;font:700 24px Bev;color:#333}</style>'''
S=lambda i,l,c:f'<svg id={i} style="left:{l}px" width=900 height=540 viewBox="0 0 900 540" xmlns="http://www.w3.org/2000/svg">{c}</svg>'
open('k.html','w').write('<meta charset=utf8>'+css+f'<div id=a><p style="left:50px">MẶT TRƯỚC</p><p style="left:1010px">MẶT SAU</p><p style="right:50px;color:#c8102e">BẢN DUYỆT · 90 × 54 mm</p>{S("t",50,truoc)}{S("s",1010,sau)}</div>')
