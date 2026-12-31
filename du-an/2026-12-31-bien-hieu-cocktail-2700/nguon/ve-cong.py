"""Bien 1992 LOUNGE. Dang chu L cong mem: ngang 270cm + ben trai cong len 140cm (theo to ghi tay 31/12).
   python ve-cong.py ra.(html|svg) [clean]"""
import sys
CLEAN = len(sys.argv)>2 and sys.argv[2]=='clean'
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'; INK='#3a3d44'
Wd,Hd=2680,1600; TH=476
# tim tuong: ngang 270cm (phai), cong len 140cm (trai)
C="M2412,1120 H900 A150 150 0 0 1 760,980 L560,210"
o=['<defs><filter id="g" x="-14%" y="-14%" width="128%" height="128%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
if not CLEAN: o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
# bong
o.append(f'<path d="{C}" fill="none" stroke="#000" stroke-width="{TH+70}" opacity="0.16" transform="translate(16,20)"/>')
# khung sat bao quanh
o.append(f'<path d="{C}" fill="none" stroke="{STEEL}" stroke-width="{TH+64}"/>')
o.append(f'<path d="{C}" fill="none" stroke="{STEEL2}" stroke-width="{TH+64}" stroke-dasharray="2 148" opacity="0.5"/>')
# vien vang + mat alu
o.append(f'<path d="{C}" fill="none" stroke="{GOLD2}" stroke-width="{TH+14}"/>')
o.append(f'<path d="{C}" fill="none" stroke="{ALU}" stroke-width="{TH}"/>')
# gia do tren canh ngang
rail=840
o.append(f'<line x1="1050" y1="{rail}" x2="2360" y2="{rail}" stroke="{STEEL}" stroke-width="13" stroke-linecap="round"/>')
for xx in (1150,1500,1850,2200): o.append(f'<line x1="{xx}" y1="{rail}" x2="{xx}" y2="882" stroke="{STEEL2}" stroke-width="10"/>')
def T(x,y,s,f,c=GOLD,a='start',wt=800,sp=0,gl=True,rot=None):
    tr=f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}"{tr} style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;{"filter:url(#g)" if gl else ""}">{s}</text>')
# ly cocktail
cx,cy,r=1065,1000,130
o.append(f'<path d="M{cx-r} {cy-r} L{cx} {cy+r*0.15} L{cx+r} {cy-r} Z" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx}" y1="{cy+r*0.15}" x2="{cx}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" filter="url(#g)"/>')
o.append(f'<line x1="{cx-r*0.5}" y1="{cy+r*0.95}" x2="{cx+r*0.5}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx+r*0.35}" y1="{cy-r*0.72}" x2="{cx+r*0.78}" y2="{cy-r*1.05}" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<circle cx="{cx+r*0.82}" cy="{cy-r*1.08}" r="{r*0.14}" fill="{GOLD}" filter="url(#g)"/>')
# chu tren canh ngang
T(1200,1080,'1992',270,GOLD,'start',800,2)
T(1850,1008,'LOUNGE',100,GOLD,'start',800,4)
T(1640,1300,'WINE · COCKTAILS · WINE · COCKTAILS',76,GOLD,'middle',700,2)
# kich thuoc
if not CLEAN:
    o.append(f'<line x1="900" y1="1452" x2="2412" y2="1452" stroke="{INK}" stroke-width="3"/>')
    for xx in (900,2412): o.append(f'<line x1="{xx}" y1="1438" x2="{xx}" y2="1466" stroke="{INK}" stroke-width="3"/>')
    T(1656,1500,'270 cm',44,INK,'middle',800,gl=False)
    o.append(f'<line x1="360" y1="980" x2="300" y2="210" stroke="{INK}" stroke-width="3"/>')
    for p in ((360,980),(300,210)): o.append(f'<line x1="{p[0]-14}" y1="{p[1]}" x2="{p[0]+14}" y2="{p[1]}" stroke="{INK}" stroke-width="3"/>')
    T(250,590,'150 cm (dốc mái)',40,INK,'middle',800,gl=False,rot=-76)
    o.append(f'<text x="{Wd/2}" y="{Hd-22}" font-size="28" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · ngang 270cm, cạnh hông ôm dốc mái ~150cm · nền alu · khung sắt cong theo · chữ nổi vàng · bản duyệt</text>')
VB = '250 150 2200 1320' if CLEAN else f'0 0 {Wd} {Hd}'
VW,VH = (2200,1320) if CLEAN else (Wd,Hd)
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VB}">{"".join(o)}</svg>')
