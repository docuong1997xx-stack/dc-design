import sys
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource'
W,H=1200,1800
imp='\n'.join('@import url("%s");'%u for u in [
 F+'/alfa-slab-one/400.css',F+'/pacifico/400.css',F+'/dancing-script/400.css',F+'/dancing-script/700.css',
 F+'/be-vietnam-pro/700.css',F+'/be-vietnam-pro/800.css'])
o=[]
o.append(f'<rect width="{W}" height="{H}" fill="#161616"/>')
o.append('<rect x="96" y="150" width="1008" height="1500" fill="none" stroke="#fff" stroke-width="5"/>')
# 1992 WINE STORE
o.append('<text x="600" y="430" text-anchor="middle"><tspan font-size="150" style="fill:#fff;font-family:Alfa Slab One">1992</tspan><tspan font-size="48" dx="22" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:700;letter-spacing:6px">WINE STORE</tspan></text>')
o.append('<text x="600" y="540" text-anchor="middle" font-size="76" style="fill:#fff;font-family:Dancing Script;font-weight:700">Sun, Sip &amp; Smokes</text>')
o.append('<text x="600" y="800" text-anchor="middle" font-size="165" style="fill:#fff;font-family:Pacifico">Welcome</text>')
o.append('<text x="600" y="1010" text-anchor="middle" font-size="60" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800;letter-spacing:1px">Opening Hours</text>')
o.append('<text x="600" y="1098" text-anchor="middle" font-size="62" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:700;letter-spacing:2px">08:30 - 23:00</text>')
o.append('<line x1="360" y1="1150" x2="840" y2="1150" stroke="#fff" stroke-width="3"/>')
o.append('<text x="600" y="1250" text-anchor="middle" font-size="72" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800;letter-spacing:4px">DAILY</text>')
o.append('<text x="600" y="1420" text-anchor="middle" font-size="46" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800">HOTLINE: +84 389032992</text>')
svg=f'<meta charset=utf8><style>{imp}\nbody{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(o)}</svg>'
open(sys.argv[1],'w').write(svg)
