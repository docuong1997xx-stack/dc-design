"""Bien hieu ngang 1992 LOUNGE, 2700, bo 1 goc, CHU NOI vang tren nen dam (kieu bien WINE STORE). BAN DUYET."""
import sys,math
W,H,RX,RY=2700,900,270,240
k=.5; w,h=W*k,H*k; rx,ry=RX*k,RY*k
GOLD='#F3C537'; GOLD2='#E8B21E'; BG='#1b1b1d'
o=[]
def t(x,y,s,f,c=GOLD,a='middle',wt=700,sp=0): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;filter:url(#g)">{s}</text>')
o.append(f'<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
d=f'M0 0 H{w-rx} A {rx} {ry} 0 0 1 {w} {ry} V{h} H0 Z'
o.append(f'<path d="{d}" fill="{BG}" stroke="{GOLD2}" stroke-width="4"/>')
# logo chai ruou
bx,by=w*0.115,h*0.42; bw,bh=w*0.052,h*0.42
o.append(f'<path d="M{bx-bw*0.28} {by-bh*0.5} h{bw*0.56} v{bh*0.12} q0 {bh*0.07} {bw*0.22} {bh*0.14} q{bw*0.22} {bh*0.07} {bw*0.22} {bh*0.2} V{by+bh*0.5} h{-bw*1.84} V{by+bh*0.0-bh*0.07} q0 {-bh*0.13} {bw*0.22} {-bh*0.2} q{bw*0.22} {-bh*0.07} {bw*0.22} {-bh*0.14} Z" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<rect x="{bx-bw*0.58}" y="{by+bh*0.1}" width="{bw*1.16}" height="{bh*0.3}" rx="3" fill="{GOLD}" opacity="0.85" filter="url(#g)"/>')
# 1992 LOUNGE
t(w*0.185,h*0.47,'1992',h*0.4,GOLD,'start',wt=800,sp=1)
t(w*0.605,h*0.44,'LOUNGE',h*0.165,GOLD,'start',wt=800,sp=2)
# gach hai ben LOUNGE
dy=h*0.52
o.append(f'<line x1="{w*0.605}" y1="{dy}" x2="{w*0.93}" y2="{dy}" stroke="{GOLD2}" stroke-width="2.5" opacity="0.8"/>')
# WINE · COCKTAILS
t(w*0.5,h*0.74,'WINE  ·  COCKTAILS',h*0.13,GOLD,wt=700,sp=5)
o.append(f'<text x="{w/2}" y="{h+46}" font-size="22" text-anchor="middle" style="fill:#8a8a90;font-family:Be Vietnam Pro;font-weight:600">Biển ngang 1992 LOUNGE · 2700 · cao 900 (đề xuất) · bo 1 góc 270 × 240 mm · chữ nổi vàng</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w+80}" height="{h+100}" viewBox="-40 -40 {w+80} {h+100}" fill="none"><rect x="-40" y="-40" width="{w+80}" height="{h+90}" fill="#101011"/>{"".join(o)}</svg>')
