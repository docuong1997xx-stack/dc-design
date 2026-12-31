"""Bien hieu ngang 1992 WINE STORE, 2700, bo 1 goc. Theo mat tien that chu gui. BAN DUYET."""
import sys,math
W,H,RX,RY=2700,900,270,240
k=.5; w,h=W*k,H*k; rx,ry=RX*k,RY*k
GOLD='#F3C537'; GOLD2='#E8B21E'; GREY='#C9C4BA'; BG='#1b1b1d'
o=[]
def t(x,y,s,f,c=GOLD,a='middle',wt=700,sp=0): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;filter:url(#g)">{s}</text>')
o.append(f'<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
# than bien, bo goc tren phai
d=f'M0 0 H{w-rx} A {rx} {ry} 0 0 1 {w} {ry} V{h} H0 Z'
o.append(f'<rect x="-40" y="-40" width="{w+80}" height="{h+90}" fill="#101011"/>')
o.append(f'<path d="{d}" fill="{BG}" stroke="{GOLD2}" stroke-width="4"/>')
# ===== logo chai ruou =====
bx,by=w*0.115,h*0.30; bw,bh=w*0.052,h*0.4
o.append(f'<path d="M{bx-bw*0.28} {by-bh*0.5} h{bw*0.56} v{bh*0.12} q0 {bh*0.07} {bw*0.22} {bh*0.14} q{bw*0.22} {bh*0.07} {bw*0.22} {bh*0.2} V{by+bh*0.5} h{-bw*1.84} V{by+bh*0.0-bh*0.07} q0 {-bh*0.13} {bw*0.22} {-bh*0.2} q{bw*0.22} {-bh*0.07} {bw*0.22} {-bh*0.14} Z" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<rect x="{bx-bw*0.58}" y="{by+bh*0.08}" width="{bw*1.16}" height="{bh*0.3}" rx="3" fill="{GOLD}" opacity="0.85" filter="url(#g)"/>')
# ===== 1992 WINE STORE =====
t(w*0.175,h*0.38,'1992',h*0.34,GOLD,'start',wt=800,sp=1)
t(w*0.585,h*0.33,'WINE',h*0.155,GOLD,'start',wt=800,sp=2)
t(w*0.585,h*0.48,'STORE',h*0.155,GOLD,'start',wt=800,sp=2)
# ===== dong dich vu =====
t(w*0.5,h*0.66,'WINE  ·  LIQUOR  ·  CIGARS  ·  TOBACCO',h*0.098,GOLD,wt=700,sp=3)
# ===== dia chi + sdt =====
o.append(f'<line x1="{w*0.08}" y1="{h*0.75}" x2="{w*0.92}" y2="{h*0.75}" stroke="{GOLD2}" stroke-width="1.5" opacity="0.5"/>')
t(w*0.5,h*0.845,'Lô SS19 S01, Khu tổ hợp du lịch Sonasea, Đặc khu Phú Quốc',h*0.058,GREY,wt=600,sp=1)
t(w*0.5,h*0.93,'☎  086 679 2292',h*0.062,GOLD,wt=700,sp=1)
o.append(f'<text x="{w/2}" y="{h+46}" font-size="22" text-anchor="middle" style="fill:#8a8a90;font-family:Be Vietnam Pro;font-weight:600">Biển ngang 2700 · cao 900 (đề xuất) · bo 1 góc 270 × 240 mm · theo mặt tiền 1992 WINE STORE</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w+80}" height="{h+100}" viewBox="-40 -40 {w+80} {h+100}" fill="none">{"".join(o)}</svg>')
