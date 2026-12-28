import json
D=json.load(open('h.json')); x0,z0,x1,z1=D['b']; k=1460/(z1-z0); q=.78
W0=(x1-x0)*k; X0,Yb=1290,1590
fx=lambda x:X0+(x-x0)*k*q; fy=lambda z:Yb-(40+(z-z0)*k)*q
d=lambda P:''.join('M'+'L'.join(f'{fx(x):.1f} {fy(z):.1f}' for x,z in r[:-1])+'Z' for p in P for r in p)
R='#C4121A'; o=[]
def T(x,y,s,z=34,c='#1a1a1a',a='middle',r=0): o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" {f"transform=\'rotate({r} {x} {y})\'" if r else ""}>{s}</text>')
def H(a,b,y,s,z=34): 
    o.append(f'<path d="M{a} {y-14}V{y+14}M{b} {y-14}V{y+14}M{a} {y}H{b}" class=k />'); T((a+b)/2,y-14,s,z,R)
def V(a,b,x,s,z=34,side=-1):
    o.append(f'<path d="M{x-14} {a}H{x+14}M{x-14} {b}H{x+14}M{x} {a}V{b}" class=k />'); T(x-14 if side<0 else x+36,(a+b)/2,s,z,R,r=-90)
o.append(f'<path d="{d(D["de"])}" fill="#fff" stroke="#555" stroke-width="2.5" fill-rule="evenodd"/>')
for n,P,h,t in D['lop']: o.append(f'<path d="{d(P)}" fill="{h}" fill-rule="evenodd" {"stroke=\'#9fc3d0\' stroke-width='1'" if n in("da","ong") else ""}/>')
cx=fx(0); o.append(f'<rect x="{cx-280*q}" y="{Yb-40*q}" width="{560*q}" height="{40*q}" fill="#1c1c1e"/>')
top=fy(z1); rim=fy(1164); 
H(fx(x0),fx(x1),top-40,f'{W0:.0f} mm',38); V(top,Yb,fx(x0)-70,'1500 mm',38); 
H(cx-280*q,cx+280*q,Yb+62,'Đế 560 mm',32)
V(fy(1164),fy(540),fx(x1)+50,f'{(1164-540)*k:.0f} mm',30,1); V(fy(540),Yb,fx(x1)+50,f'{(540-z0)*k+40:.0f} mm',30,1)
# mat ben
sx=2270; o+= [f'<rect x="{sx}" y="{top}" width="{120*q}" height="{Yb-40*q-top}" fill="#EFEFEC" stroke="#555" stroke-width="2.5"/>',f'<rect x="{sx-6}" y="{top}" width="6" height="{Yb-40*q-top}" fill="#FF7A00"/>',f'<rect x="{sx+60*q-180*q}" y="{Yb-40*q}" width="{360*q}" height="{40*q}" fill="#1c1c1e"/>']
H(sx,sx+120*q,top-40,'',38); T(sx+60*q,top-64,'120 mm',38,R); H(sx+60*q-180*q,sx+60*q+180*q,Yb+62,'360 mm',32)
T(sx+60*q,(top+Yb)/2,'HÔNG UỐN FORMEX',32,'#444',r=-90)
T(fx((x0+x1)/2),285,'MẶT TRƯỚC',36); T(sx+60*q,285,'MẶT BÊN',36)
W,HH=2500,1860
s=f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:B;src:url(../fonts/bevn.ttf)}}body{{margin:0}}text{{font-family:B;font-weight:800}}.k{{stroke:{R};stroke-width:3;fill:none}}</style><svg id=a xmlns="http://www.w3.org/2000/svg" width={W} height={HH}><rect width={W} height={HH} fill="#fff"/>
<text x=60 y=110 font-size=60>BIỂN ĐỨNG HÌNH LY COCKTAIL</text><text x={W-60} y=110 font-size=44 fill="{R}" text-anchor=end>BẢN DUYỆT</text><path d="M60 145H{W-60}" stroke="#1a1a1a" stroke-width=4 />
<image href="3d.png" x=60 y=190 width="1050" height="1488" preserveAspectRatio="xMidYMid slice"/>{''.join(o)}
<text x=60 y=1780 font-size=38>Mặt mica dán nổi màu · Hông uốn Formex dày 120 mm (1 tấc 2) · Có đế · Chiều cao, ngang và đế là số đề xuất</text></svg>'''
open('to.html','w').write(s); print(W0)
