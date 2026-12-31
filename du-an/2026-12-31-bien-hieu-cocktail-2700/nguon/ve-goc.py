"""Bien 1992 LOUNGE the o tho: mat chinh thang + be GOC o canh. Theo to chu ghi tay 31/12. BAN DUYET."""
import sys
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#232327'; ALU2='#17171a'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#eceef0'; INK='#2a2d33'
Wd,Hd=2600,1680
o=['<defs><filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
o.append(f'<rect x="0" y="0" width="{Wd}" height="{Hd}" fill="{WALL}"/>')
def tx(x,y,s,f,c=GOLD,a='middle',wt=800,sp=0,rot=None,gl=True):
    tr=f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}"{tr} style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;{"filter:url(#g)" if gl else ""}">{s}</text>')
def bottle(bx,by,bw,bh):
    o.append(f'<path d="M{bx-bw*0.28} {by-bh*0.5} h{bw*0.56} v{bh*0.12} q0 {bh*0.07} {bw*0.22} {bh*0.14} q{bw*0.22} {bh*0.07} {bw*0.22} {bh*0.2} V{by+bh*0.5} h{-bw*1.84} V{by-bh*0.07} q0 {-bh*0.13} {bw*0.22} {-bh*0.2} q{bw*0.22} {-bh*0.07} {bw*0.22} {-bh*0.14} Z" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round" filter="url(#g)"/>')
    o.append(f'<rect x="{bx-bw*0.58}" y="{by+bh*0.08}" width="{bw*1.16}" height="{bh*0.3}" rx="3" fill="{GOLD}" opacity="0.85" filter="url(#g)"/>')
# ====== 1. MAT CHINH (thang) ======
tx(120,120,'MẶT CHÍNH (tấm thẳng)',46,INK,'start',700,gl=False)
X,Y,W,H=120,170,2000,470
# khung sat tren
for yy in (Y-56,Y-34): o.append(f'<path d="M{X} {yy} H{X+W}" stroke="{STEEL}" stroke-width="14" stroke-linecap="round"/>')
for xx in range(X+120,X+W,300): o.append(f'<line x1="{xx}" y1="{Y-50}" x2="{xx}" y2="{Y}" stroke="{STEEL2}" stroke-width="9"/>')
tx(X+W+30,Y-40,'khung sắt',40,INK,'start',700,gl=False)
# band 1: 1992 LOUNGE
o.append(f'<rect x="{X}" y="{Y}" width="{W}" height="{H*0.56}" fill="{ALU2}" stroke="{GOLD2}" stroke-width="3"/>')
bottle(X+130,Y+H*0.28,120,H*0.42)
tx(X+230,Y+H*0.38,'1992',H*0.42,GOLD,'start',800,sp=1)
tx(X+900,Y+H*0.37,'LOUNGE',H*0.22,GOLD,'start',800,sp=3)
# band 2: alu, WINE . COCKTAILS . WINE . COCKTAILS
o.append(f'<rect x="{X}" y="{Y+H*0.56}" width="{W}" height="{H*0.44}" fill="{ALU}" stroke="{GOLD2}" stroke-width="3"/>')
tx(X+W/2,Y+H*0.82,'WINE · COCKTAILS · WINE · COCKTAILS',H*0.2,GOLD,'middle',700,sp=3)
tx(X+W+30,Y+H*0.82,'nền alu',40,INK,'start',700,gl=False)
# ====== 2. BE GOC (canh) ======
tx(120,870,'BẺ GÓC Ở CẠNH (nhìn từ góc nhà)',46,INK,'start',700,gl=False)
gx,gy=120,930; mw,mh=1500,540; rw=360  # mat chinh rong mw, mat ben (tra ve) rong rw
# mat ben (tra ve) ben trai - ve nghieng gia 3D
import math
# mat chinh (truoc)
o.append(f'<path d="M{gx+rw} {gy} h{mw} v{mh} h{-mw} Z" fill="{ALU2}" stroke="{GOLD2}" stroke-width="3"/>')
# mat ben trai (nghieng vao trong)
o.append(f'<path d="M{gx} {gy-70} L{gx+rw} {gy} V{gy+mh} L{gx} {gy+mh+70} Z" fill="{ALU}" stroke="{GOLD2}" stroke-width="3"/>')
# chu mat chinh
tx(gx+rw+70,gy+mh*0.42,'1992',mh*0.4,GOLD,'start',800,sp=1)
tx(gx+rw+560,gy+mh*0.33,'LOUNGE',mh*0.19,GOLD,'start',800,sp=2)
tx(gx+rw+70,gy+mh*0.8,'WINE · COCKTAILS',mh*0.17,GOLD,'start',700,sp=2)
# chu mat ben: doc
tx(gx+rw*0.42,gy+mh*0.5,'WINE · COCKTAILS',mh*0.15,GOLD,'middle',700,sp=2,rot=-90)
o.append(f'<text x="{Wd/2}" y="{Hd-28}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · tấm thẳng bẻ góc ở cạnh · nền alu · khung sắt trên · chữ nổi vàng · bản duyệt</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">{"".join(o)}</svg>')
