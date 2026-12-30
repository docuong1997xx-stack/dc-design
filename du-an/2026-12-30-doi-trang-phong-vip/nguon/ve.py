"""Bang dung Nha hang Doi Trang - phong VIP, 790 x 1600 mm. Don vi ban ve = mm."""
import cv2,numpy as np,os
g=cv2.imread('g.jpg').astype(np.float32)
# logo: phong 8 lan, lam sac net lai theo tung mau (kem / vang / xanh dam)
c=g[62:248,358:544]; K=8; b=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4); b=cv2.bilateralFilter(np.clip(b,0,255),15,28,9); b=cv2.GaussianBlur(b,(0,0),2.2)
L=cv2.cvtColor((b/255).astype(np.float32),cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor((b/255).astype(np.float32),cv2.COLOR_BGR2HSV); st=lambda v,t,k:1/(1+np.exp(-(v-t)*k))
kem=np.array([184,226,246],np.float32); xanh=np.array([28,54,16],np.float32); h=b.shape[0]; yy,xx=np.mgrid[:h,:h]; R=np.hypot(xx-h/2,yy-h/2)/K
v=st(hsv[...,1],.46,34)*(R<66); t=st(-L,-.50,34)*(R<66); mau=cv2.GaussianBlur(b,(0,0),5); s=np.clip(mau*np.array([.75,1.03,1.05]),0,255)
o=kem*(1-v[...,None])+s*v[...,None]; o=o*(1-t[...,None])+xanh*t[...,None]; a=np.clip((66-R)*K,0,1)*255
cv2.imwrite('logo.png',np.dstack([np.clip(o,0,255),a]).astype(np.uint8))
# anh phong: bo khung cu, phong to
p=g[624:1256,34:866]; p=cv2.resize(p,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4); p=p+.55*(p-cv2.GaussianBlur(p,(0,0),2.6)); cv2.imwrite('phong.jpg',np.clip(p,0,255),[1,93])
print(p.shape)
V,VN,T='#E3B864','#FFD98A','#FFF3DC'
X=395; t=lambda y,s,f,c,x,w,k='':f'<text x="{X}" y="{y}" font-size="{s}" font-family="{f}" font-weight="{w}" fill="{c}" text-anchor="middle" {k}>{x}</text>'
PY,PW=548,744; PH=PW*632/832
o=f'''<defs><radialGradient id="n" gradientUnits="userSpaceOnUse" cx="395" cy="430" r="1150"><stop offset="0" stop-color="#1F4C3B"/><stop offset=".55" stop-color="#17392C"/><stop offset="1" stop-color="#0E271E"/></radialGradient>
<linearGradient id="v" x2="0" y2="1"><stop offset="0" stop-color="#FFE7A8"/><stop offset=".55" stop-color="#FBCF74"/><stop offset="1" stop-color="#E9B24C"/></linearGradient>
<linearGradient id="m" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".13" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset=".985" stop-color="#000"/></linearGradient><mask id="k"><rect x="0" y="{PY}" width="790" height="{PH}" fill="url(#m)"/></mask></defs>
<rect width="790" height="1600" fill="url(#n)"/><image href="phong.jpg" x="23" y="{PY}" width="{PW}" height="{PH}" preserveAspectRatio="none" mask="url(#k)"/>
<rect x="13" y="13" width="764" height="1574" rx="5" fill="none" stroke="{V}" stroke-width="3.2"/><rect x="22.5" y="22.5" width="745" height="1555" rx="2" fill="none" stroke="{V}" stroke-width="1.1" opacity=".7"/>
<g transform="translate(395 116) scale(.93) translate(-395 -128)"><circle cx="395" cy="128" r="88" fill="none" stroke="{V}" stroke-width="2.4"/><circle cx="395" cy="128" r="83" fill="none" stroke="{V}" stroke-width="1.1"/><circle cx="395" cy="128" r="77" fill="#F6E2B8"/><circle cx="395" cy="128" r="72.5" fill="none" stroke="#CBA35A" stroke-width="1.1"/><image href="logo.png" x="{395-93*1.1+.5}" y="{128-93*1.1+1}" width="{186*1.1}" height="{186*1.1}" clip-path="circle(34.5%)"/></g>'''
o+=t(265,60,'Sa','#F7DFB2','NHÀ HÀNG',700,'textLength="352"')+t(391,113,'Se','url(#v)','ĐỒI TRĂNG',750,'letter-spacing="1.6"')
o+=f'<path d="M62 419H352M438 419H728" stroke="{V}" stroke-width="1.8"/><path d="M395 407Q397 417 407 419Q397 421 395 431Q393 421 383 419Q393 417 395 407Z" fill="{VN}"/>'
o+=t(497,60,'Sa',T,'PHÒNG VIP',750,'textLength="336"')+t(543,38,'Sa','#F1DDB4','VIP DINING ROOM',600,'textLength="400"')
o+=t(1148,52,'Se','#F7E3BC','Ẩm thực ba miền · Bia tươi',600,'textLength="640"')
o+=t(1220,54,'Sa',T,'PHỤC VỤ TỪ',750,'textLength="350"')+t(1376,190,'Se','url(#v)','17H',800,'textLength="396"')+t(1452,66,'Sa',T,'HẰNG NGÀY',750,'textLength="420"')
o+=f'<path d="M80 1476H710" stroke="{V}" stroke-width="1.8"/>'+t(1551,78,'Sa','url(#v)','0902 804 804',800,'textLength="520"')
A=os.path.abspath('node_modules/@fontsource-variable'); ff=''.join(f"@font-face{{font-family:{n};src:url({A}/{d}/files/{d}-{s}-wght-normal.woff2);font-weight:100 900;unicode-range:{u}}}" for n,d in(('Se','noto-serif'),('Sa','noto-sans')) for s,u in(('latin','U+0000-00FF,U+2000-206F'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9')))
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>{ff}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="790" height="1600">{o}</svg>')
