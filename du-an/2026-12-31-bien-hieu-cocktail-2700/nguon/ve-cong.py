"""Bien 1992 LOUNGE CONG theo mai (duoi uon xuong BEN TRAI). Nen alu cong, tren khung sat cong theo. BAN DUYET."""
import sys
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'
Wd,Hd=2860,1360; TH=540
center="M2750,470 H860 Q430,470 300,900"
o=['<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
o.append(f'<rect x="0" y="0" width="{Wd}" height="{Hd}" fill="{WALL}"/>')
o.append(f'<path d="{center}" fill="none" stroke="#000" stroke-width="{TH+18}" opacity="0.18" transform="translate(14,20)"/>')
o.append(f'<path d="{center}" fill="none" stroke="{GOLD2}" stroke-width="{TH+14}"/>')
o.append(f'<path d="{center}" fill="none" stroke="{ALU}" stroke-width="{TH}"/>')
# khung sat cong theo o tren
for p in ("M2750,150 H850 Q390,150 250,610","M2750,210 H855 Q405,210 270,650"):
    o.append(f'<path d="{p}" fill="none" stroke="{STEEL}" stroke-width="16" stroke-linecap="round"/>')
    o.append(f'<path d="{p}" fill="none" stroke="{STEEL2}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>')
for xx in (2600,2240,1880,1520,1160,900): o.append(f'<line x1="{xx}" y1="175" x2="{xx}" y2="235" stroke="{STEEL}" stroke-width="12"/>')
for xx in (2560,2100,1640,1180): o.append(f'<line x1="{xx}" y1="230" x2="{xx}" y2="320" stroke="{STEEL2}" stroke-width="10"/>')
def t(x,y,s,f,c=GOLD,a='middle',wt=800,sp=0): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;filter:url(#g)">{s}</text>')
# logo chai (ben trai cua khoi chu, x=1050)
bx,by=980,470; bw,bh=150,360
o.append(f'<path d="M{bx-bw*0.28} {by-bh*0.5} h{bw*0.56} v{bh*0.12} q0 {bh*0.07} {bw*0.22} {bh*0.14} q{bw*0.22} {bh*0.07} {bw*0.22} {bh*0.2} V{by+bh*0.5} h{-bw*1.84} V{by-bh*0.07} q0 {-bh*0.13} {bw*0.22} {-bh*0.2} q{bw*0.22} {-bh*0.07} {bw*0.22} {-bh*0.14} Z" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<rect x="{bx-bw*0.58}" y="{by+bh*0.08}" width="{bw*1.16}" height="{bh*0.3}" rx="4" fill="{GOLD}" opacity="0.85" filter="url(#g)"/>')
t(1210,560,'1992',360,GOLD,'start',sp=2)
t(2080,470,'LOUNGE',150,GOLD,'start',sp=2)
o.append(f'<line x1="2080" y1="515" x2="2700" y2="515" stroke="{GOLD2}" stroke-width="3" opacity="0.8"/>')
t(1800,700,'WINE · COCKTAILS · WINE · COCKTAILS',92,GOLD,'middle',wt=700,sp=2)
o.append(f'<text x="{Wd/2}" y="{Hd-34}" font-size="30" text-anchor="middle" style="fill:#3c3f44;font-family:Be Vietnam Pro;font-weight:700">Biển 1992 LOUNGE cong theo mái (đuôi uốn trái) · nền alu · khung sắt cong trên · chữ nổi vàng · bản duyệt</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">{"".join(o)}</svg>')
