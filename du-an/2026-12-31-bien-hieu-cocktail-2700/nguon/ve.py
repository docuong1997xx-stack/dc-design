"""Mau bien hieu ngang 2700, bo 1 goc, co hinh ly cocktail. BAN DUYET theo hinh chu ve tay."""
import sys
W,H,RX,RY=2700,900,270,240   # ngang; cao la em de xuat; goc tren phai bo theo 270 x 240
k=.5; w,h=W*k,H*k; rx,ry=RX*k,RY*k
o=[]
def t(x,y,s,f,c='#F2E3B8',a='middle',ff='Be Vietnam Pro',w=700,sp=0): o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:{ff};font-weight:{w};letter-spacing:{sp}px">{s}</text>')
# nen tuong
o.append(f'<rect x="-40" y="-40" width="{w+80}" height="{h+80}" fill="#1a1d22"/>')
for i in range(0,int(w+80),6): o.append(f'<rect x="{i-40}" y="-40" width="3" height="{h+80}" fill="#000" opacity="0.06"/>')
# than bien: chu nhat bo 1 goc tren phai
d=f'M0 0 H{w-rx} A {rx} {ry} 0 0 1 {w} {ry} V{h} H0 Z'
o.append(f'<path d="{d}" fill="#0E2A2A" stroke="#C9A24B" stroke-width="6"/>')
o.append(f'<path d="{d}" fill="none" stroke="#1d4b47" stroke-width="2" transform="translate(9,9) scale({(w-18)/w},{(h-18)/h})"/>')
# ly cocktail (martini) ben phai, kieu neon
cx,cy=w*0.72,h*0.52; sz=h*0.4
def L(x1,y1,x2,y2,col='#5BD6C8',wd=7): o.append(f'<path d="M{cx+x1} {cy+y1} L{cx+x2} {cy+y2}" stroke="{col}" stroke-width="{wd}" stroke-linecap="round"/>')
L(-sz*0.7,-sz*0.75,sz*0.7,-sz*0.75)      # mieng ly
L(-sz*0.7,-sz*0.75,0,sz*0.05)            # thanh trai
L(sz*0.7,-sz*0.75,0,sz*0.05)             # thanh phai
L(0,sz*0.05,0,sz*0.72)                    # chan
L(-sz*0.42,sz*0.72,sz*0.42,sz*0.72)      # de
o.append(f'<circle cx="{cx+sz*0.33}" cy="{cy-sz*0.52}" r="{sz*0.12}" fill="none" stroke="#F2C14E" stroke-width="6"/>')  # trai olive/chanh
L(sz*0.33,-sz*0.64,sz*0.62,-sz*0.95,'#F2C14E',5)  # que
# nuoc trong ly
o.append(f'<path d="M{cx-sz*0.6} {cy-sz*0.6} L{cx+sz*0.6} {cy-sz*0.6} L{cx} {cy+sz*0.02} Z" fill="#17827a" opacity="0.6"/>')
# chu
t(w*0.07,h*0.47,'TÊN QUÁN',h*0.19,'#F2E3B8','start',w=800,sp=2)
t(w*0.07,h*0.63,'COCKTAIL &amp; WINE BAR',h*0.07,'#C9A24B','start',w=600,sp=4)
# ghi chu kich thuoc
o.append(f'<text x="{w/2}" y="{h+44}" font-size="22" text-anchor="middle" style="fill:#9aa;font-family:Be Vietnam Pro;font-weight:600">Ngang 2700 · cao 900 (đề xuất) · bo 1 góc 270 × 240 mm</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/600.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w+80}" height="{h+100}" viewBox="-40 -40 {w+80} {h+100}" fill="none">{"".join(o)}</svg>')
