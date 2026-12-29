"""Menu A3 Kelly Spa mau 1, kho in 420 x 297 + chua xen 3 mm. Chay trong thu muc co ../kmenu"""
import os,re,sys
from logo import D
os.chdir('../kmenu'); src=open('m.py').read(); exec(src[:src.index("P2=")]); os.chdir('../kvec')
css=''.join(f'@import url({N1}{w}.css);' for w in(500,700,800)) if 'N1' in globals() else ''
m=re.search(r"^N1='([^']*)'",src,re.M).group(1); css=''.join(f'@import url({m}{w}.css);' for w in(500,700,800)); M=open('../kmenu/m.css').read(); A=M[:M.index('/* 2 */')]
ff=''.join(f'@font-face{{font-family:{a};src:url(../fonts/{b}.ttf);font-weight:100 900}}' for a,b in(('Yes','yeseva'),('Mon','montserrat'),('Bev','bevn')))+'@font-face{font-family:GV;src:url(npm/node_modules/@fontsource/great-vibes/files/great-vibes-latin-400-normal.woff2)}'
logo_=f'<div class=lo><svg viewBox="8 5 90 83"><path d="{D}" fill="#f3d692"/></svg><span>Kelly Spa</span></div>'
P=P1; i=P.index('<header>')+8; j=P.index('<h1>'); P=P[:i]+logo_+P[j:]; P=P.replace('url(p_','url(../kmenu/p_')
h=f'''<!doctype html><meta charset=utf8><style>{css}{ff}{A}
body{{margin:0;background:#f8efe1}}#m1 .k i{{opacity:1;color:#9c897a}}#pg{{width:2130px;height:1515px;position:relative;font-family:Mon,"Noto Sans KR"}}#pg section{{position:absolute;left:15px;top:15px;overflow:visible;box-shadow:none;background:none}}
#hb{{position:absolute;left:-10px;top:-10px;width:2150px;height:233px;background:#4e2f1c}}#hg{{position:absolute;left:-10px;top:223px;width:2150px;height:8px;background:#cf9f4d}}
#m1 header{{background:none;border:0;gap:44px;padding:0 58px 0 62px}}.lo{{width:204px;text-align:center;flex:none}}.lo svg{{display:block;height:132px;margin:0 auto}}.lo span{{display:block;font:400 48px/50px GV;color:#f3d692;margin-top:0;white-space:nowrap}}
#m1 h1{{font-size:142px}}</style><div id=pg><div id=hb></div><div id=hg></div><section id=m1>{P}</section></div>
<script>document.fonts.ready.then(()=>{{let lo=[];document.querySelectorAll('.f').forEach(e=>{{let s=parseFloat(getComputedStyle(e).fontSize),s0=s;while(e.scrollWidth>e.clientWidth+.5&&s>10){{s-=.5;e.style.fontSize=s+'px'}}if(s<s0)lo.push(e.textContent+' '+s0+'>'+s)}});window.LO=lo}})</script>'''
# tong nau dat, bot do
for x,y in(('#8a3b12','#73502f'),('#5a3520','#4f3a2d'),('#4e2f1c','#4a352a'),('#3c2415','#33261e'),('#cf9f4d','#c2a068'),('#d9bb88','#d3bf9a'),('#e6d2b1','#e2d5bd'),('#f6e8d2','#f1e8d8'),('#f8efe1','#f5eee1')): assert x in h,x; h=h.replace(x,y)
open('menu.html','w').write(h)
