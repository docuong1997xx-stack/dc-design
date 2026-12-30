"""Tram Bia Ba Mien - Doi Trang, 2000 x 3000 mm. Ban ve 1200 x 1800 (1 don vi = 1,667 mm)."""
import cv2,numpy as np,os
g=cv2.imread('g.jpg').astype(np.float32); print(g.shape); k=g.shape[1]/1200
u=g.astype(np.uint8); m=np.zeros(u.shape[:2],np.uint8)   # xoa vien cu trong anh, giu du be ngang
for a in(24,36,1164,1176): m[20:700,a-3:a+3]=255
for a in(24,36): m[a-3:a+3,20:1180]=255
m[455:485,20:42]=0; m[5:12,16:1184]=255; m[4:30,0:30]=255; m[4:30,1170:1200]=255
g=cv2.inpaint(u,m,3,cv2.INPAINT_TELEA).astype(np.float32); p=g[0:692]; ph=p.shape[0]/p.shape[1]*1200
p=cv2.resize(p,(2400,round(ph*2)),interpolation=cv2.INTER_LANCZOS4); p=p+.5*(p-cv2.GaussianBlur(p,(0,0),2.2)); cv2.imwrite('quan.jpg',np.clip(p,0,255).astype(np.uint8),[1,92])
V,VN,T='#E3B864','#FFD98A','#FFF3DC'; X=600
t=lambda y,s,f,c,x,w,k='':f'<text x="{X}" y="{y}" font-size="{s}" font-family="{f}" font-weight="{w}" fill="{c}" text-anchor="middle" {k}>{x}</text>'
o=f'''<defs><linearGradient id="n" x2="0" y2="1"><stop offset="0" stop-color="#15100D"/><stop offset=".45" stop-color="#231711"/><stop offset=".72" stop-color="#1B1712"/><stop offset="1" stop-color="#0A2A1F"/></linearGradient>
<linearGradient id="v" x2="0" y2="1"><stop offset="0" stop-color="#FFEBB5"/><stop offset=".5" stop-color="#FBCF74"/><stop offset="1" stop-color="#E0A23C"/></linearGradient>
<linearGradient id="d"><stop offset="0" stop-color="#7A2010"/><stop offset=".5" stop-color="#A83A20"/><stop offset="1" stop-color="#7A2010"/></linearGradient>
<linearGradient id="m" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".78" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="k"><rect width="1200" height="{ph}" fill="url(#m)"/></mask></defs>
<rect width="1200" height="1800" fill="url(#n)"/><image href="quan.jpg" width="1200" height="{ph}" preserveAspectRatio="none" mask="url(#k)"/>
<rect x="24" y="24" width="1152" height="1752" rx="7" fill="none" stroke="{V}" stroke-width="4.4"/><rect x="36" y="36" width="1128" height="1728" rx="3" fill="none" stroke="{V}" stroke-width="1.5" opacity=".75"/>
<g transform="translate(600 698) scale(1.1) translate(-395 -128)"><circle cx="395" cy="128" r="89" fill="#143A2C" stroke="{V}" stroke-width="2.6"/><circle cx="395" cy="128" r="83" fill="none" stroke="{V}" stroke-width="1.1"/><circle cx="395" cy="128" r="77" fill="#F6E2B8"/><circle cx="395" cy="128" r="72.5" fill="none" stroke="#CBA35A" stroke-width="1.1"/><image href="logo.png" x="{395-93*1.1+.5}" y="{128-93*1.1+1}" width="{186*1.1}" height="{186*1.1}" clip-path="circle(34.5%)"/></g>'''
o+=t(924,103,'Se','url(#v)','TRẠM BIA BA MIỀN',750,'textLength="1060"')+t(1000,52,'Sa','#F7DFB2','ĐỒI TRĂNG',650,'textLength="420"')
o+=f'<path d="M80 982H350M850 982H1120" stroke="{V}" stroke-width="2.6"/>'
o+=t(1090,66,'Sa',T,'CHÍNH THỨC MỞ BÁN TỪ',750,'textLength="900"')
o+=f'<rect x="66" y="1118" width="1068" height="214" rx="24" fill="url(#d)" stroke="{V}" stroke-width="5"/>'+t(1291,184,'Se','#FFEFC4','31/12/2026',800,'textLength="960"')
o+=t(1416,74,'SeI','#FBDD9E','Phong vị Hà Nội nơi đảo ngọc',600,'textLength="1000"')+t(1498,52,'Sa',T,'BIA HƠI HÀ NỘI · ẨM THỰC BA MIỀN',650,'textLength="1030"')
o+=f'<path d="M80 1532H1120" stroke="{V}" stroke-width="2.6"/>'+t(1609,56,'Sa',T,'164 đường 30/4, Dương Đông, Phú Quốc',600,'textLength="1050"')+t(1719,96,'Sa','url(#v)','HOTLINE: 0902 804 804',800,'textLength="1064" lengthAdjust="spacingAndGlyphs"')
A=os.path.abspath('../dt79/node_modules/@fontsource-variable'); U=(('latin','U+0000-00FF,U+2000-206F'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9'))
ff=''.join(f"@font-face{{font-family:{n};src:url({A}/{d}/files/{d}-{s}-wght-{i}.woff2);font-weight:100 900;unicode-range:{u}}}" for n,d,i in(('Se','noto-serif','normal'),('SeI','noto-serif','italic'),('Sa','noto-sans','normal')) for s,u in U)
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>{ff}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1800">{o}</svg>')
