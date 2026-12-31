"""Bien 1992 LOUNGE - tam cong SAU, hai dau be len 90 do (giua thang, hai dau dung).
   Chu de THANG NGANG o giua. python ve-vongcung.py ra.(html|svg) [clean]"""
import sys
CLEAN = len(sys.argv)>2 and sys.argv[2]=='clean'
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'
Wd,Hd=2680,1460; TH=300
C="M490,560 Q490,1150 840,1150 H1840 Q2190,1150 2190,560"   # hai dau dung 90 do, giua ngang
o=['<defs><filter id="g" x="-8%" y="-8%" width="116%" height="116%"><feGaussianBlur stdDeviation="2.3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
if not CLEAN: o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
o.append(f'<path d="{C}" fill="none" stroke="#000" stroke-width="{TH+22}" opacity="0.17" transform="translate(12,16)"/>')
o.append(f'<path d="{C}" fill="none" stroke="{STEEL}" stroke-width="{TH+60}"/>')
o.append(f'<path d="{C}" fill="none" stroke="{STEEL2}" stroke-width="{TH+60}" stroke-dasharray="2 150" opacity="0.5"/>')
o.append(f'<path d="{C}" fill="none" stroke="{GOLD2}" stroke-width="{TH+14}"/>')
o.append(f'<path d="{C}" fill="none" stroke="{ALU}" stroke-width="{TH}"/>')
# gia do tren doan ngang
for xx in (980,1330,1700): o.append(f'<line x1="{xx}" y1="958" x2="{xx}" y2="1002" stroke="{STEEL2}" stroke-width="10"/>')
o.append(f'<line x1="900" y1="958" x2="1780" y2="958" stroke="{STEEL}" stroke-width="12" stroke-linecap="round"/>')
# CHU THANG NGANG o giua
o.append(f'<text x="1340" y="1128" text-anchor="middle" style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:800;filter:url(#g)"><tspan font-size="196" letter-spacing="2">1992</tspan><tspan font-size="92" letter-spacing="4" dx="22" baseline-shift="16">LOUNGE</tspan></text>')
o.append(f'<text x="1340" y="1268" text-anchor="middle" font-size="62" letter-spacing="3" style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:700;filter:url(#g)">WINE · COCKTAILS · WINE · COCKTAILS</text>')
if not CLEAN:
    o.append(f'<text x="{Wd/2}" y="{Hd-20}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · tấm cong sâu, hai đầu bẻ lên 90° · chữ để thẳng · nền alu · khung sắt cong theo · chữ nổi vàng · bản duyệt</text>')
VB = '300 380 2080 1000' if CLEAN else f'0 0 {Wd} {Hd}'
VW,VH = (2080,1000) if CLEAN else (Wd,Hd)
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VB}">{"".join(o)}</svg>')
