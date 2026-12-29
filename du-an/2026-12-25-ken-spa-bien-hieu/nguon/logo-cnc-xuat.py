"""2 logo Ken Spa cat CNC (tim net, 1:1) va anh xem truoc bien co logo hai ben"""
import json,re,zlib
J=json.load(open('logo.json')); R1,R2=220.5,209.7
g=lambda v:('%.3f'%v).rstrip('0').rstrip('.') or '0'
# --- PDF
W,H=40+441+60+441+40,40+441+40; K=72/25.4; C=[(40+R1,H/2),(40+441+60+R1,H/2)]; o=['0 0 0 RG','0.28 w','1 j 1 J']
P=lambda c,x,y:g((c[0]+x)*K)+' '+g((H-c[1]-y)*K)
def tron(c,r):
    k=.5522848*r; return [P(c,r,0)+' m']+[' '.join(P(c,*q) for q in z)+' c' for z in(((r,k),(k,r),(0,r)),((-k,r),(-r,k),(-r,0)),((-r,-k),(-k,-r),(0,-r)),((k,-r),(r,-k),(r,0)))]+['h S']
for c in C:
    o+=tron(c,R1)+tron(c,R2)
    for a,b in J: o+=[P(c,*a)+' m']+[' '.join(P(c,*q) for q in z)+' c' for z in b]+['h S']
st=zlib.compress('\n'.join(o).encode(),9)
ob=[b'<</Type/Catalog/Pages 2 0 R>>',b'<</Type/Pages/Kids[3 0 R]/Count 1>>',f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {g(W*K)} {g(H*K)}]/Resources<<>>/Contents 4 0 R>>'.encode(),b'<</Filter/FlateDecode/Length %d>>stream\n'%len(st)+st+b'\nendstream']
f=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
for i,b in enumerate(ob,1): off.append(len(f)); f+=b'%d 0 obj\n'%i+b+b'\nendobj\n'
x=len(f); f+=b'xref\n0 5\n0000000000 65535 f \n'+b''.join(b'%010d 00000 n \n'%v for v in off)+b'trailer\n<</Size 5/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%x; open('2-logo-ken-spa-cat-cnc.pdf','wb').write(f); print(W,H,len(f))
# --- anh
D=''.join('M%s %sC'%(g(a[0]),g(a[1]))+' '.join(' '.join(g(v) for q in z for v in q) for z in b)+'Z' for a,b in J)
s=open('/home/user/dc-design/du-an/2026-12-25-ken-spa-bien-hieu/thiet-ke/CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.svg').read()
chu=''.join(f'<path d="{d}"/>' for d in re.findall(r'id="mat-mica-trang-0\d-\w" d="([^"]*)"',s)); dv=re.search(r'id="mat-alu-long-dich-vu"[^>]*? d="([^"]*)"',s).group(1); dv='Z'.join(dv.split('Z')[1:])
RED,GOLD,WH='#8F2C4A','#C39B4E','#F6F5F0'
lg=lambda x:f'<g transform="translate({x} 270)"><circle r="{R1}" fill="{GOLD}"/><circle r="{R2}" fill="{RED}"/><path d="{D}" fill="{WH}" fill-rule="evenodd"/></g>'
x1=115+R1; kx=115+441+80; ex=kx+2397; bx=ex+80; BW=4500-115-441-80-bx; k=(BW-110)/1098*9
sign=f'<rect width="4500" height="540" fill="{GOLD}"/><rect x="36" y="36" width="4428" height="468" fill="{RED}"/>{lg(x1)}{lg(4500-x1)}<g fill="{WH}" transform="translate({kx-74.229*9:.1f} 0) scale(9)" id="k">{chu}</g><rect x="{bx+5.4}" y="{49.5+5.4}" width="{BW-10.8}" height="{441-10.8}" rx="50" fill="none" stroke="{GOLD}" stroke-width="10.8"/><g fill="{WH}" fill-rule="evenodd" id="d" transform="translate({bx+BW/2:.1f} 270) scale({k:.3f}) translate(-420.2 -30)"><path d="{dv}"/></g>'
q='#C4121A'
def ng(a,b,y,t,f=30): return f'<path d="M{a} {y}H{b}" stroke="{q}" stroke-width="3"/><path fill="{q}" d="M{a} {y}l14 -5v10zM{b} {y}l-14 -5v10z"/><rect x="{(a+b)/2-len(t)*f*.34}" y="{y-f*.6}" width="{len(t)*f*.68}" height="{f*1.2}" fill="#fff"/><text x="{(a+b)/2}" y="{y+f*.36}" font-size="{f}" text-anchor="middle">{t}</text>'
z=2280/4500; cat=''
for i,t in enumerate(('LOGO BÊN TRÁI','LOGO BÊN PHẢI')):
    cx=620+i*1160; m=1.9; cat+=f'<g transform="translate({cx} 985) scale({m})" fill="none" stroke="#111" stroke-width="1.1"><circle r="{R1}"/><circle r="{R2}"/><path d="{D}"/></g><text x="{cx}" y="500" font-size="36" text-anchor="middle">{t}</text>'+ng(cx-R1*m,cx+R1*m,540,'viền ngoài 441 mm')+ng(cx-R2*m,cx+R2*m,1430,'mặt alu 419 mm')+ng(cx-189.7*m,cx+189.8*m,1482,'hình logo 380 × 225 mm')
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>@import url("/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro/800.css");body{{margin:0}}svg{{display:block}}text{{font-family:"Be Vietnam Pro";font-weight:800;fill:#111}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2400" height="1530"><rect width="2400" height="1530" fill="#fff"/><text x="60" y="78" font-size="46">BIỂN KEN SPA: LOGO HAI BÊN</text><text x="2340" y="78" font-size="38" text-anchor="end" style="fill:{q}">BẢN DUYỆT</text><g transform="translate(60 110) scale({z:.4f})">{sign}</g><text x="1200" y="430" font-size="30" text-anchor="middle">Cả biển 4500 × 540 mm</text>{cat}</svg>')
