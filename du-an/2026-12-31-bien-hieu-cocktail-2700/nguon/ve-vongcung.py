"""Bien 1992 LOUNGE - tam CONG VONG CUNG (theo mau that chu lam). Chu om theo duong cong.
   python ve-vongcung.py ra.(html|svg) [clean]"""
import sys
CLEAN = len(sys.argv)>2 and sys.argv[2]=='clean'
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; ALU2='#141416'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'
Wd,Hd=2640,1460
# hai canh cong (cuoi mim), dai band ~ deu
TOP="M300,470 Q1320,1040 2340,470"
BOT="M300,830 Q1320,1420 2340,830"
FILL="M300,470 Q1320,1040 2340,470 L2340,830 Q1320,1420 300,830 Z"
o=[f'''<defs>
<filter id="g" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<path id="t1" d="M470,560 Q1320,1240 2170,560"/>
<path id="t2" d="M430,720 Q1320,1420 2210,720"/>
</defs>''']
if not CLEAN: o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
# khung sat cong theo (tren)
o.append(f'<path d="M280,430 Q1320,1000 2360,430" fill="none" stroke="{STEEL}" stroke-width="15"/>')
o.append(f'<path d="M292,452 Q1320,1022 2348,452" fill="none" stroke="{STEEL2}" stroke-width="7" opacity="0.6"/>')
for xx in (560,900,1320,1740,2080):
    import math
    o.append(f'<line x1="{xx}" y1="430" x2="{xx}" y2="480" stroke="{STEEL2}" stroke-width="10"/>')
# bong + than + vien
o.append(f'<path d="{FILL}" fill="#000" opacity="0.18" transform="translate(12,16)"/>')
o.append(f'<path d="{FILL}" fill="{ALU}" stroke="{GOLD2}" stroke-width="6"/>')
o.append(f'<path d="{TOP}" fill="none" stroke="{GOLD2}" stroke-width="3" opacity="0.5"/>')
# chu om theo cong
o.append(f'<text style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:800;filter:url(#g)"><textPath href="#t1" startOffset="50%" text-anchor="middle"><tspan font-size="210" letter-spacing="2">1992</tspan><tspan font-size="100" letter-spacing="4" baseline-shift="20" dx="16">LOUNGE</tspan></textPath></text>')
o.append(f'<text style="fill:{GOLD};font-family:Be Vietnam Pro;font-weight:700;filter:url(#g)"><textPath href="#t2" startOffset="50%" text-anchor="middle"><tspan font-size="74" letter-spacing="3">WINE · COCKTAILS · WINE · COCKTAILS</tspan></textPath></text>')
if not CLEAN:
    o.append(f'<text x="{Wd/2}" y="{Hd-20}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · biển cong vòng cung theo mái · nền alu · khung sắt cong theo · chữ nổi vàng · bản duyệt</text>')
VB = '250 405 2160 840' if CLEAN else f'0 0 {Wd} {Hd}'
VW,VH = (2160,840) if CLEAN else (Wd,Hd)
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="{VB}">{"".join(o)}</svg>')
