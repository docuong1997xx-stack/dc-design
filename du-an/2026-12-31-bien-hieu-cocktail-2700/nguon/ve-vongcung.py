"""Bien 1992 LOUNGE - tam CONG vong cung theo mai, CHU DE THANG NGANG (theo mau that chu ve).
   python ve-vongcung.py ra.(html|svg) [clean]"""
import sys
CLEAN = len(sys.argv)>2 and sys.argv[2]=='clean'
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'
Wd,Hd=2660,1340
TOP="M300,540 Q1330,820 2360,540"
BOT="M300,960 Q1330,1240 2360,960"
FILL="M300,540 Q1330,820 2360,540 L2360,960 Q1330,1240 300,960 Z"
o=['<defs><filter id="g" x="-8%" y="-8%" width="116%" height="116%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
if not CLEAN: o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
# khung sat cong theo (tren)
o.append(f'<path d="M282,500 Q1330,780 2378,500" fill="none" stroke="{STEEL}" stroke-width="15"/>')
o.append(f'<path d="M294,520 Q1330,800 2366,520" fill="none" stroke="{STEEL2}" stroke-width="7" opacity="0.6"/>')
for xx in (560,900,1330,1760,2100): o.append(f'<line x1="{xx}" y1="500" x2="{xx}" y2="552" stroke="{STEEL2}" stroke-width="10"/>')
# bong + than + vien
o.append(f'<path d="{FILL}" fill="#000" opacity="0.18" transform="translate(12,16)"/>')
o.append(f'<path d="{FILL}" fill="{ALU}" stroke="{GOLD2}" stroke-width="6"/>')
# CHU THANG NGANG
o.append(f'<text x="1330" y="820" text-anchor="middle" style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:800;filter:url(#g)"><tspan font-size="208" letter-spacing="2">1992</tspan><tspan font-size="96" letter-spacing="5" dx="26" baseline-shift="18">LOUNGE</tspan></text>')
o.append(f'<text x="1330" y="1000" text-anchor="middle" font-size="70" letter-spacing="4" style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:700;filter:url(#g)">WINE · COCKTAILS · WINE · COCKTAILS</text>')
if not CLEAN:
    o.append(f'<text x="{Wd/2}" y="{Hd-20}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · tấm cong vòng cung theo mái, chữ để thẳng · nền alu · khung sắt cong theo · chữ nổi vàng · bản duyệt</text>')
VB = '280 485 2110 810' if CLEAN else f'0 0 {Wd} {Hd}'
VW,VH = (2110,810) if CLEAN else (Wd,Hd)
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VB}">{"".join(o)}</svg>')
