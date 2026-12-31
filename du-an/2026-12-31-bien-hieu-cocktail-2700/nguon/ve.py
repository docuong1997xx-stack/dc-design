"""Bien hieu ngang 1992 LOUNGE, 2700, bo 1 goc, tong mau theo bang neon da lam. BAN DUYET."""
import sys
W,H,RX,RY=2700,900,270,240
k=.5; w,h=W*k,H*k; rx,ry=RX*k,RY*k
CREAM='#F3E7C4'; GOLD='#E3B23C'; PINK='#F24B9B'; BLUE='#3FA9F5'; RED='#F0353B'; LEM='#E9D64B'
o=[]
def t(x,y,s,f,c=CREAM,a='middle',w=700,sp=0,ff='Be Vietnam Pro'): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:{ff};font-weight:{w};letter-spacing:{sp}px">{s}</text>')
# than bien den, bo goc tren phai
d=f'M0 0 H{w-rx} A {rx} {ry} 0 0 1 {w} {ry} V{h} H0 Z'
o.append(f'<rect x="-40" y="-40" width="{w+80}" height="{h+90}" fill="#101014"/>')
o.append(f'<path d="{d}" fill="#0a0a0c" stroke="{GOLD}" stroke-width="5"/>')
o.append(f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0.5" transform="translate(10,10) scale({(w-20)/w},{(h-20)/h})"/>')
# ===== chu ben trai =====
cx=w*0.30
t(cx,h*0.42,'1992',h*0.42,CREAM,w=800,sp=4)
# LOUNGE co gach hai ben
t(cx,h*0.60,'L O U N G E',h*0.13,GOLD,w=600,sp=8)
dy=h*0.555
o.append(f'<line x1="{cx-w*0.205}" y1="{dy}" x2="{cx-w*0.145}" y2="{dy}" stroke="{GOLD}" stroke-width="3"/>')
o.append(f'<line x1="{cx+w*0.145}" y1="{dy}" x2="{cx+w*0.205}" y2="{dy}" stroke="{GOLD}" stroke-width="3"/>')
t(cx,h*0.78,'WINE  ·  COCKTAILS',h*0.095,PINK,w=600,sp=4)
# ===== hai ly ben phai =====
def glass_martini(gx,gy,s,col):
    o.append(f'<path d="M{gx-s*0.6} {gy-s*0.6} L{gx+s*0.6} {gy-s*0.6} L{gx} {gy+s*0.02} Z" fill="{col}" opacity="0.22"/>')
    for a,b,c,dd in [(-s*0.65,-s*0.62,s*0.65,-s*0.62),(-s*0.65,-s*0.62,0,s*0.1),(s*0.65,-s*0.62,0,s*0.1),(0,s*0.1,0,s*0.72),(-s*0.4,s*0.72,s*0.4,s*0.72)]:
        o.append(f'<path d="M{gx+a} {gy+b} L{gx+c} {gy+dd}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
def glass_wine(gx,gy,s,col):
    o.append(f'<path d="M{gx-s*0.34} {gy-s*0.15} Q{gx-s*0.36} {gy+s*0.28} {gx} {gy+s*0.34} Q{gx+s*0.36} {gy+s*0.28} {gx+s*0.34} {gy-s*0.15} Z" fill="{col}" opacity="0.22"/>')
    o.append(f'<path d="M{gx-s*0.4} {gy-s*0.62} Q{gx-s*0.42} {gy+s*0.3} {gx} {gy+s*0.36} Q{gx+s*0.42} {gy+s*0.3} {gx+s*0.4} {gy-s*0.62} Z" fill="none" stroke="{col}" stroke-width="6"/>')
    o.append(f'<path d="M{gx} {gy+s*0.36} V{gy+s*0.78}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M{gx-s*0.4} {gy+s*0.82} H{gx+s*0.4}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M{gx-s*0.36} {gy-s*0.15} Q{gx} {gy-s*0.05} {gx+s*0.36} {gy-s*0.15}" fill="none" stroke="{col}" stroke-width="4"/>')
sz=h*0.26; by=h*0.46
glass_martini(w*0.66,by,sz,BLUE)
glass_wine(w*0.80,by+sz*0.04,sz,RED)
# lat chanh ben ly martini
lx,ly=w*0.66-sz*0.72,by-sz*0.5; lr=sz*0.2
o.append(f'<circle cx="{lx}" cy="{ly}" r="{lr}" fill="none" stroke="{LEM}" stroke-width="5"/>')
for i in range(8):
    import math; an=i*math.pi/4
    o.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+lr*0.8*math.cos(an)}" y2="{ly+lr*0.8*math.sin(an)}" stroke="{LEM}" stroke-width="2.5"/>')
# ghi chu
o.append(f'<text x="{w/2}" y="{h+46}" font-size="22" text-anchor="middle" style="fill:#8a8a90;font-family:Be Vietnam Pro;font-weight:600">Biển ngang 2700 · cao 900 (đề xuất) · bo 1 góc 270 × 240 mm · tông theo bảng neon</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w+80}" height="{h+100}" viewBox="-40 -40 {w+80} {h+100}" fill="none">{"".join(o)}</svg>')
