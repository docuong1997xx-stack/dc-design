"""Bien 1992 LOUNGE: tam thang ngang, ngay cho 1992 (ben trai) be cong vo 1,4m. BAN DUYET."""
import sys
CLEAN = len(sys.argv)>2 and sys.argv[2]=='clean'
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'; INK='#3a3d44'
Wd,Hd=3340,1520; TH=560
o=['<defs><filter id="g" x="-18%" y="-18%" width="136%" height="136%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
if not CLEAN: o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
C="M3170,430 H1240 Q770,430 640,1140"
Fr1="M3170,120 H1230 Q750,120 600,880"
Fr2="M3170,176 H1235 Q760,176 625,905"
# bong + than bien
o.append(f'<path d="{C}" fill="none" stroke="#000" stroke-width="{TH+20}" opacity="0.18" transform="translate(16,22)"/>')
o.append(f'<path d="{C}" fill="none" stroke="{GOLD2}" stroke-width="{TH+14}"/>')
o.append(f'<path d="{C}" fill="none" stroke="{ALU}" stroke-width="{TH}"/>')
# khung sat cong theo (tren)
for p in (Fr1,Fr2): o.append(f'<path d="{p}" fill="none" stroke="{STEEL}" stroke-width="15"/>')
for xx in (3020,2620,2220,1820,1420): o.append(f'<line x1="{xx}" y1="60" x2="{xx}" y2="150" stroke="{STEEL2}" stroke-width="11"/>')
def T(x,y,s,f,c=GOLD,a='start',wt=800,sp=0,gl=True):
    o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;{"filter:url(#g)" if gl else ""}">{s}</text>')
# ly cocktail ngay truoc 1992
cx,cy,r=1420,400,150
o.append(f'<path d="M{cx-r} {cy-r} L{cx} {cy+r*0.15} L{cx+r} {cy-r} Z" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx}" y1="{cy+r*0.15}" x2="{cx}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" filter="url(#g)"/>')
o.append(f'<line x1="{cx-r*0.5}" y1="{cy+r*0.95}" x2="{cx+r*0.5}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx+r*0.35}" y1="{cy-r*0.72}" x2="{cx+r*0.78}" y2="{cy-r*1.05}" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<circle cx="{cx+r*0.82}" cy="{cy-r*1.08}" r="{r*0.14}" fill="{GOLD}" filter="url(#g)"/>')
# chu
T(1600,540,'1992',320,GOLD,'start',800,2)
T(2470,455,'LOUNGE',140,GOLD,'start',800,6)
T(2205,665,'WINE · COCKTAILS · WINE · COCKTAILS',92,GOLD,'middle',700,2)
# kich thuoc cong vo 1,4m (duong goi y tren tuong)
if not CLEAN:
    o.append(f'<path d="M1240 1300 Q900 1300 700 1180" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="14 10"/>')
    o.append(f'<text x="980" y="1360" font-size="46" text-anchor="middle" style="fill:{INK};font-family:Be Vietnam Pro;font-weight:800">bẻ cong vô 1,4 m</text>')
if not CLEAN:
    o.append(f'<text x="{Wd/2}" y="{Hd-24}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · biển ngang, bẻ cong vô bên trái chỗ 1992 (1,4m) · nền alu · khung sắt cong theo · chữ nổi vàng · bản duyệt</text>')
VB = '300 40 2960 1200' if CLEAN else f'0 0 {Wd} {Hd}'
VW,VH = (2960,1200) if CLEAN else (Wd,Hd)
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VB}">{"".join(o)}</svg>')
