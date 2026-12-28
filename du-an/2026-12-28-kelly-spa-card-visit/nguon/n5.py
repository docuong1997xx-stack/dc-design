import math
from PIL import Image,ImageFont
src=open('k.py').read().split("css='''")[0]
exec(src)   # mau 1: truoc, sau, qr, IC
c=Image.open('h5.png').convert('RGBA'); R={}
for n,b in dict(sen=(0,0,2048,2048),lan=(2048,0,4096,2048),da=(0,2048,2048,4096)).items():
    a=c.crop(b); a=a.crop(a.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox()); a.save(n+'.png'); R[n]=a.height/a.width; print(n,a.size)
FN={'Yes':'yeseva','Bev':'bevn','Fra':'fraunces','Pla':'playfair','Mar':'marcellus','Jos':'josefin','Phi':'philosopher','Mon':'montserrat'}
def W(t,f,w,ls=0):
    F=ImageFont.truetype(f'../fonts/{FN[f]}.ttf',200)
    try: F.set_variation_by_axes([{'Weight':w}.get(a['name'].decode() if isinstance(a['name'],bytes) else a['name'],a['default']) for a in F.get_variation_axes()])
    except OSError: pass
    return F.getlength(t)/200+ls*len(t)
def F_(x,y,t,f,rong,c,w=400,ls=0,a='start'):   # ls tinh theo co chu
    s=rong/W(t,f,w,ls); return T(x+(ls*s/2 if a=='middle' else 0),y,t,f,round(s,2),c,w,round(ls*s,2),a)
def dt(x,y,k,c): return f'<g transform="translate({x},{y}) scale({k})"><path d="{IC}" fill="{c}"/></g>'
def oqr(t,cx,y,q,v,nen='#fff',chu='#222',lb=30,r=12): return f'<rect x="{cx-q/2-14}" y="{y-14}" width="{q+28}" height="{q+28}" rx="{r}" fill="{nen}" stroke="{v}" stroke-width="3"/>'+qr(t,cx-q/2,y,q)+T(cx,y+q+14+lb*1.12,t,'Bev',lb,chu,800,0,'middle')
def gr(i,a,b,x2=1,y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
BG='<rect x="-20" y="-20" width="940" height="580" fill="%s"/>'
def anh(n,x,y,w,ex=''): return f'<image href="{n}.png" x="{x}" y="{y}" width="{w}" height="{w*R[n]}" {ex}/>'
SDT='0392 200 636'; MS='MASSAGE TẠI NHÀ'
# 2 hong sen
D2='#8a1f45'
t2=f'<defs>{gr("a2","#fff6f4","#f6ccd6")}</defs>'+BG%'url(#a2)'+f'<circle cx="190" cy="250" r="250" fill="#fff" opacity=".55"/>'+anh('sen',2,30,400)+F_(628,206,'KELLY SPA','Pla',440,D2,800,.01,'middle')+f'<path d="M428 246H590M666 246H828" stroke="{D2}" stroke-width="2.500"/><path d="M628 230c10 8 10 24 0 32c-10-8-10-24 0-32z" fill="#e8799b"/>'+F_(628,318,MS,'Bev',400,'#5b2036',700,.03,'middle')+f'<rect x="408" y="358" width="440" height="92" rx="46" fill="{D2}"/>'+dt(436,378,2.2,'#ffd3de')+F_(504,424,SDT,'Bev',312,'#fff',800)
s2=BG%'#fff3f3'+f'<path d="M-20 -20H372V560H-20Z" fill="{D2}"/>'+anh('sen',95,292,170)+F_(186,108,'KELLY','Pla',250,'#ffe3e9',800,0,'middle')+F_(186,190,'SPA','Pla',150,'#ffe3e9',800,0,'middle')+F_(186,248,MS,'Bev',280,'#fff',700,.02,'middle')+F_(640,122,SDT,'Bev',430,D2,800,0,'middle')+oqr('Zalo',516,206,196,'#e8799b',chu=D2,lb=38)+oqr('Instagram',764,206,196,'#e8799b',chu=D2,lb=38)+f'<path d="M430 158H850" stroke="#e8799b" stroke-width="2.500"/>'
# 3 tim lan
t3=f'<defs><radialGradient id="a3" cx=".5" cy=".25" r=".85"><stop offset="0" stop-color="#f3dcff"/><stop offset=".45" stop-color="#d9b3ee"/><stop offset="1" stop-color="#b57fd6"/></radialGradient></defs>'+BG%'url(#a3)'+anh('lan',160,-18,640)+f'<path d="M-20 300C220 210 640 390 920 270V560H-20Z" fill="#43105a"/><path d="M-20 300C220 210 640 390 920 270" fill="none" stroke="#f0cf86" stroke-width="5"/>'+F_(450,424,'KELLY SPA','Fra',500,'#ffe7b0',800,.02,'middle')+F_(56,498,MS,'Bev',356,'#fff',700,.02)+dt(488,466,1.8,'#f0cf86')+F_(540,498,SDT,'Bev',304,'#fff',800)
s3=BG%'#fbf5ff'+f'<path d="M-20 400H920V560H-20Z" fill="#43105a"/><path d="M-20 400H920" stroke="#d9ab4f" stroke-width="5"/>'+oqr('Zalo',165,64,226,'#b57fd6',chu='#43105a',lb=38)+oqr('Instagram',735,64,226,'#b57fd6',chu='#43105a',lb=38)+F_(450,150,'KELLY','Fra',250,'#43105a',800,0,'middle')+F_(450,232,'SPA','Fra',156,'#43105a',800,0,'middle')+f'<path d="M340 262H560" stroke="#d9ab4f" stroke-width="3"/>'+F_(450,304,'MASSAGE','Bev',200,'#7a2f9c',800,.02,'middle')+F_(450,360,'TẠI NHÀ','Bev',176,'#7a2f9c',800,.02,'middle')+dt(106,428,3.4,'#f0cf86')+F_(204,500,SDT,'Bev',590,'#fff',800,.02)
# 4 den vang
def sen4(cx,cy,k):
    p=''
    for a in(-72,-48,-24,0,24,48,72):
        L=100-abs(a)*.28; p+=f'<path d="M0 0C{-26} {-L*.35} {-20} {-L*.8} 0 {-L}C20 {-L*.8} 26 {-L*.35} 0 0Z" transform="rotate({a})"/>'
    return f'<g transform="translate({cx},{cy}) scale({k})" fill="#14110c" stroke="#dcb566" stroke-width="3.4" stroke-linejoin="round">{p}</g>'
G4='<defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbe9b7"/><stop offset=".5" stop-color="#d3a24a"/><stop offset="1" stop-color="#f7e0a3"/></linearGradient></defs>'
KH='<rect x="26" y="26" width="848" height="488" fill="none" stroke="#dcb566" stroke-width="3.500"/><rect x="38" y="38" width="824" height="464" fill="none" stroke="#dcb566" stroke-width="1.300"/>'
t4=G4%'g4'+BG%'#14110c'+KH+sen4(450,172,1.02)+F_(450,300,'KELLY SPA','Mar',640,'url(#g4)',400,.03,'middle')+F_(450,378,MS,'Jos',470,'#fff6df',600,.1,'middle')+dt(228,410,2.3,'#dcb566')+F_(298,458,SDT,'Bev',372,'#fff',800)
s4=G4%'h4'+BG%'#14110c'+KH+F_(72,122,'KELLY SPA','Mar',300,'url(#h4)',400,.02)+F_(72,166,MS,'Jos',300,'#fff6df',600,.06)+''.join(F_(72,y,t,'Bev',r,'#ffffff',800) for y,t,r in((272,'0392',258),(372,'200',194),(472,'636',194)))+oqr('Zalo',508,160,186,'#dcb566',chu='#f7e0a3',lb=38,r=6)+oqr('Instagram',738,160,186,'#dcb566',chu='#f7e0a3',lb=38,r=6)
# 5 nau dat, da nong
N5='#6b3a22'
lua=f'<path d="M0 0C-13 -10 -10 -26 1 -44C12 -28 13 -10 0 0Z" fill="#ffb234"/><path d="M0 -3C-6 -9 -5 -17 0 -26C6 -17 6 -9 0 -3Z" fill="#fff3bf"/>'
t5=f'<defs>{gr("a5","#fbf3e6","#f1dfc6")}</defs>'+BG%'url(#a5)'+f'<path d="M42 560V250A170 170 0 0 1 382 250V560Z" fill="#c9805a"/><path d="M26 560V250A186 186 0 0 1 398 250V560" fill="none" stroke="#c9805a" stroke-width="3"/>'+anh('da',20,282,384)+f'<g transform="translate({20+384*.487},{282+6}) scale(1.150)">{lua}</g>'+F_(432,164,'KELLY','Phi',410,N5,700,.02)+F_(432,278,'SPA','Phi',236,N5,700,.04)+f'<path d="M690 242H842" stroke="#c9805a" stroke-width="4"/>'+F_(434,354,MS,'Bev',404,'#c05f34',800,.02)+f'<rect x="430" y="392" width="416" height="86" rx="16" fill="{N5}"/>'+dt(452,410,2.1,'#f3cfa9')+F_(516,454,SDT,'Bev',300,'#fff',800)
s5=BG%N5+f'<path d="M-20 -20H920V330H-20Z" fill="#f7ead7"/>'+oqr('Zalo',164,46,216,'#c9805a',chu=N5,lb=36)+oqr('Instagram',424,46,216,'#c9805a',chu=N5,lb=36)+anh('da',574,96,290)+f'<g transform="translate({574+290*.487},{96+4}) scale(.9)">{lua}</g>'+dt(40,372,3.100,'#f3cfa9')+F_(130,436,SDT,'Bev',724,'#fff',800,.01)+F_(48,502,'KELLY SPA','Phi',270,'#f3cfa9',700,.02)+F_(854,502,MS,'Bev',420,'#fff',700,.02,'end')
M=[('XANH NGỌC',truoc,sau),('HỒNG SEN',t2,s2),('TÍM HOA LAN',t3,s3),('ĐEN VÀNG',t4,s4),('NÂU ĐẤT',t5,s5)]
ff=''.join(f'@font-face{{font-family:{a};src:url(../fonts/{b}.ttf);font-weight:100 900}}' for a,b in FN.items())
h=f'<meta charset=utf8><style>{ff}body{{margin:0;background:#ededea}}#a{{position:relative;width:1960px;height:{130+5*640+20}px}}svg{{position:absolute;box-shadow:0 8px 24px #0004}}p{{position:absolute;margin:0;font:800 30px Bev;color:#222}}</style><div id=a><p style="left:50px;top:34px;font-size:44px">KELLY SPA · CARD VISIT 2 MẶT · 5 MẪU</p><p style="right:50px;top:46px;font-size:30px;color:#777">90 × 54 mm</p>'
for i,(n,a,b) in enumerate(M):
    y=130+i*640; h+=f'<p style="left:50px;top:{y}px">MẪU {i+1} · {n}</p>'
    for x,q,m in((50,a,'t'),(1010,b,'s')): h+=f'<svg id={m}{i+1} style="left:{x}px;top:{y+48}px" width=900 height=540 viewBox="0 0 900 540" xmlns="http://www.w3.org/2000/svg">{q}</svg>'
open('n5.html','w').write(h+'</div>')
