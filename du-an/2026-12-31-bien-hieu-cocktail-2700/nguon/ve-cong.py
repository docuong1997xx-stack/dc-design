"""Bien 1992 LOUNGE CONG theo mai: nen alu cong, tren khung sat cong theo. Chu noi vang. BAN DUYET."""
import sys
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'
# khung ve
Wd,Hd=2860,1360
# duong tim cua bang: ngang roi cong xuong ben phai (theo vong cung mai)
TH=540  # be day bang
center="M110,470 H2000 Q2430,470 2560,900"
o=[]
o.append(f'<rect x="0" y="0" width="{Wd}" height="{Hd}" fill="{WALL}"/>')
# bong do
o.append(f'<path d="{center}" fill="none" stroke="#000" stroke-width="{TH+18}" stroke-linecap="butt" opacity="0.18" transform="translate(14,20)"/>')
# vien vang ngoai
o.append(f'<path d="{center}" fill="none" stroke="{GOLD2}" stroke-width="{TH+14}" stroke-linecap="butt"/>')
# mat bang alu
o.append(f'<path d="{center}" fill="none" stroke="{ALU}" stroke-width="{TH}" stroke-linecap="butt"/>')
# ==== khung sat cong theo o tren ====
top1="M110,150 H2010 Q2470,150 2610,610"
top2="M110,210 H2005 Q2455,210 2590,650"
for p in (top1,top2):
    o.append(f'<path d="{p}" fill="none" stroke="{STEEL}" stroke-width="16" stroke-linecap="round"/>')
    o.append(f'<path d="{p}" fill="none" stroke="{STEEL2}" stroke-width="4" stroke-linecap="round" opacity="0.6"/>')
# thanh dung noi khung voi bang
import math
for xx in (260,620,980,1340,1700,1960):
    o.append(f'<line x1="{xx}" y1="175" x2="{xx}" y2="235" stroke="{STEEL}" stroke-width="12"/>')
    o.append(f'<line x1="{xx}" y1="235" x2="{xx}" y2="200" stroke="{STEEL}" stroke-width="0"/>')
# chan treo xuong bang (gan khung vao mat bang)
for xx in (300,760,1220,1680):
    o.append(f'<line x1="{xx}" y1="230" x2="{xx}" y2="320" stroke="{STEEL2}" stroke-width="10"/>')
def t(x,y,s,f,c=GOLD,a='middle',wt=800,sp=0): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;filter:url(#g)">{s}</text>')
o.insert(0,'<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
# logo chai
bx,by=300,470; bw,bh=150,360
o.append(f'<path d="M{bx-bw*0.28} {by-bh*0.5} h{bw*0.56} v{bh*0.12} q0 {bh*0.07} {bw*0.22} {bh*0.14} q{bw*0.22} {bh*0.07} {bw*0.22} {bh*0.2} V{by+bh*0.5} h{-bw*1.84} V{by-bh*0.07} q0 {-bh*0.13} {bw*0.22} {-bh*0.2} q{bw*0.22} {-bh*0.07} {bw*0.22} {-bh*0.14} Z" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<rect x="{bx-bw*0.58}" y="{by+bh*0.08}" width="{bw*1.16}" height="{bh*0.3}" rx="4" fill="{GOLD}" opacity="0.85" filter="url(#g)"/>')
# chu
t(560,560,'1992',360,GOLD,'start',sp=2)
t(1520,470,'LOUNGE',180,GOLD,'start',sp=4)
o.append(f'<line x1="1520" y1="520" x2="1980" y2="520" stroke="{GOLD2}" stroke-width="3" opacity="0.8"/>')
t(1240,700,'WINE  ·  COCKTAILS',120,GOLD,'middle',wt=700,sp=6)
o.append(f'<text x="{Wd/2}" y="{Hd-34}" font-size="30" text-anchor="middle" style="fill:#3c3f44;font-family:Be Vietnam Pro;font-weight:700">Biển 1992 LOUNGE cong theo mái · nền alu · khung sắt cong phía trên · chữ nổi vàng · bản duyệt</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">{"".join(o)}</svg>')
