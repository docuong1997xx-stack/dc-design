"""Bien 1992 LOUNGE - tam THANG ngang (cai bien tren trong to ghi tay). BAN DUYET."""
import sys
GOLD='#F3C537'; GOLD2='#E8B21E'; ALU='#1c1c1f'; ALU2='#111113'; STEEL='#9a9ea6'; STEEL2='#6d7178'; WALL='#b9bcc1'; INK='#3a3d44'
Wd,Hd=3120,1180
X,Y,W,H=210,250,2700,760
b1=H*0.58
o=['<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>']
o.append(f'<rect width="{Wd}" height="{Hd}" fill="{WALL}"/>')
def T(x,y,s,f,c=GOLD,a='start',wt=800,sp=0,gl=True):
    o.append(f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="{a}" style="fill:{c};font-family:Be Vietnam Pro;font-weight:{wt};letter-spacing:{sp}px;{"filter:url(#g)" if gl else ""}">{s}</text>')
# khung sat tren
for yy in (Y-62,Y-40): o.append(f'<path d="M{X-20} {yy} H{X+W+20}" stroke="{STEEL}" stroke-width="16" stroke-linecap="round"/>')
for xx in range(X+160,X+W,360): o.append(f'<line x1="{xx}" y1="{Y-58}" x2="{xx}" y2="{Y+4}" stroke="{STEEL2}" stroke-width="11"/>')
T(X+W+40,Y-44,'khung sắt',40,INK,'start',700,gl=False)
# than bien, bong do
o.append(f'<rect x="{X+14}" y="{Y+20}" width="{W}" height="{H}" fill="#000" opacity="0.2"/>')
# band1
o.append(f'<rect x="{X}" y="{Y}" width="{W}" height="{b1}" fill="{ALU}"/>')
# band2 (alu hoi sang hon)
o.append(f'<rect x="{X}" y="{Y+b1}" width="{W}" height="{H-b1}" fill="{ALU2}"/>')
o.append(f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" fill="none" stroke="{GOLD2}" stroke-width="5"/>')
o.append(f'<line x1="{X}" y1="{Y+b1}" x2="{X+W}" y2="{Y+b1}" stroke="{GOLD2}" stroke-width="2" opacity="0.5"/>')
# ly cocktail (martini) ben trai band1
cx=X+260; cy=Y+b1*0.46; r=b1*0.36
o.append(f'<path d="M{cx-r} {cy-r} L{cx} {cy+r*0.15} L{cx+r} {cy-r} Z" fill="none" stroke="{GOLD}" stroke-width="12" stroke-linejoin="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx}" y1="{cy+r*0.15}" x2="{cx}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" filter="url(#g)"/>')
o.append(f'<line x1="{cx-r*0.5}" y1="{cy+r*0.95}" x2="{cx+r*0.5}" y2="{cy+r*0.95}" stroke="{GOLD}" stroke-width="12" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<line x1="{cx+r*0.35}" y1="{cy-r*0.72}" x2="{cx+r*0.78}" y2="{cy-r*1.05}" stroke="{GOLD}" stroke-width="9" stroke-linecap="round" filter="url(#g)"/>')
o.append(f'<circle cx="{cx+r*0.82}" cy="{cy-r*1.08}" r="{r*0.14}" fill="{GOLD}" filter="url(#g)"/>')
# chu band1: 1992  LOUNGE
T(X+470,Y+b1*0.66,'1992',b1*0.72,GOLD,'start',800,2)
T(X+1430,Y+b1*0.6,'LOUNGE',b1*0.34,GOLD,'start',800,8)
# band2: WINE . COCKTAILS . WINE . COCKTAILS
T(X+W/2,Y+b1+(H-b1)*0.68,'WINE · COCKTAILS · WINE · COCKTAILS',(H-b1)*0.44,GOLD,'middle',700,6)
o.append(f'<text x="{Wd/2}" y="{Hd-26}" font-size="30" text-anchor="middle" style="fill:#555;font-family:Be Vietnam Pro;font-weight:700">1992 LOUNGE · biển thẳng ngang · nền alu · khung sắt trên · chữ nổi vàng · ly cocktail · bản duyệt</text>')
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
open(sys.argv[1],'w').write(f'<meta charset=utf8><style>@import url("{F}/400.css");@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">{"".join(o)}</svg>')
