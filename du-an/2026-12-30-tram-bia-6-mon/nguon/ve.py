"""Tram Bia Ba Mien - 6 mon, 2200 x 2800 mm. Ban ve 1100 x 1400 (1 don vi = 2 mm)."""
import cv2,numpy as np,os
g=cv2.imread('g.jpg').astype(np.float32); print(g.shape); k=g.shape[1]/1080
PW,PH=470,272; cw=446; ch=cw*PH/PW
for i in range(6):
    cx=(286.5,774)[i%2]; cy=(373,794,1215)[i//2]; p=g[round((cy-ch/2)*k):round((cy+ch/2)*k),round((cx-cw/2)*k):round((cx+cw/2)*k)]
    p=cv2.resize(p,(PW*3,PH*3),interpolation=cv2.INTER_LANCZOS4); p=p+.55*(p-cv2.GaussianBlur(p,(0,0),3)); cv2.imwrite(f'm{i}.jpg',np.clip(p,0,255).astype(np.uint8),[1,92])
V,T='#E3B864','#FFF3DC'
t=lambda x,y,s,f,c,z,w,k='':f'<text x="{x}" y="{y}" font-size="{s}" font-family="{f}" font-weight="{w}" fill="{c}" text-anchor="middle" {k}>{z}</text>'
o=f'''<defs><radialGradient id="n" gradientUnits="userSpaceOnUse" cx="550" cy="420" r="1100"><stop offset="0" stop-color="#22523D"/><stop offset=".55" stop-color="#143A2A"/><stop offset="1" stop-color="#08231A"/></radialGradient><linearGradient id="v" x2="0" y2="1"><stop offset="0" stop-color="#FFEBB5"/><stop offset=".5" stop-color="#FBCF74"/><stop offset="1" stop-color="#E6AC48"/></linearGradient><filter id="b" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#000" flood-opacity=".5"/></filter></defs>
<rect width="1100" height="1400" fill="url(#n)"/><rect x="17" y="17" width="1066" height="1366" rx="12" fill="none" stroke="{V}" stroke-width="4"/><rect x="28" y="28" width="1044" height="1344" rx="7" fill="none" stroke="{V}" stroke-width="1.3" opacity=".7"/>'''
o+=t(550,134,96,'Se','url(#v)','TRẠM BIA BA MIỀN',750,'textLength="984"')
o+=t(346,203,47,'SeI',T,'Không thử dù chỉ 1 lần!',650)+t(850,205,66,'SeI','#FFD15C','Ghiền đó!!',800)
M=[('Cua','Crab'),('Tôm khô sấy','Dried shrimp'),('Cá thòi lòi','Mudskipper'),('Vộp rừng','Mangrove clams'),('Phá lấu rau rừng','Braised offal with wild greens'),('Gỏi cá giỏi','Local fish salad')]
for i,(a,b) in enumerate(M):
    x=(62,568)[i%2]; y=232+i//2*378; o+=f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="90" ry="82"/></clipPath><rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="90" ry="82" fill="#0b2a1e" filter="url(#b)"/><image href="m{i}.jpg" x="{x}" y="{y}" width="{PW}" height="{PH}" clip-path="url(#c{i})"/><rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="90" ry="82" fill="none" stroke="{V}" stroke-width="3.5"/>'
    o+=t(x+PW/2,y+PH+49,53,'SeI','#FFD15C',a,800,'textLength="476" lengthAdjust="spacingAndGlyphs"' if i==4 else '')+t(x+PW/2,y+PH+90,32,'Sa',T,b,600)
A=os.path.abspath('../dt79/node_modules/@fontsource-variable'); U=(('latin','U+0000-00FF,U+2000-206F'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9'))
ff=''.join(f"@font-face{{font-family:{n};src:url({A}/{d}/files/{d}-{s}-wght-{i}.woff2);font-weight:100 900;unicode-range:{u}}}" for n,d,i in(('Se','noto-serif','normal'),('SeI','noto-serif','italic'),('Sa','noto-sans','normal')) for s,u in U)
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>{ff}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1100" height="1400">{o}</svg>')
