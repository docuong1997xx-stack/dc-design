import sys
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource'
W,H=1200,1800
imp='\n'.join('@import url("%s");'%u for u in [
 F+'/alfa-slab-one/400.css',F+'/pacifico/400.css',F+'/dancing-script/400.css',F+'/dancing-script/700.css',
 F+'/be-vietnam-pro/700.css',F+'/be-vietnam-pro/800.css'])
o=[]
o.append(f'<rect width="{W}" height="{H}" fill="#161616"/>')
o.append('<rect x="80" y="120" width="1040" height="1560" fill="none" stroke="#fff" stroke-width="6"/>')
o.append('<text x="600" y="475" text-anchor="middle"><tspan font-size="178" style="fill:#fff;font-family:Alfa Slab One">1992</tspan><tspan font-size="56" dx="24" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:700;letter-spacing:7px">WINE STORE</tspan></text>')
o.append('<text x="600" y="610" text-anchor="middle" font-size="92" style="fill:#fff;font-family:Dancing Script;font-weight:700">Sun, Sip &amp; Smokes</text>')
o.append('<text x="600" y="900" text-anchor="middle" font-size="205" style="fill:#fff;font-family:Pacifico">Welcome</text>')
o.append('<text x="600" y="1120" text-anchor="middle" font-size="74" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800;letter-spacing:1px">Opening Hours</text>')
o.append('<text x="600" y="1228" text-anchor="middle" font-size="78" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:700;letter-spacing:2px">08:30 - 23:00</text>')
o.append('<line x1="330" y1="1288" x2="870" y2="1288" stroke="#fff" stroke-width="4"/>')
o.append('<text x="600" y="1400" text-anchor="middle" font-size="86" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800;letter-spacing:5px">DAILY</text>')
o.append('<text x="600" y="1510" text-anchor="middle" font-size="50" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800;letter-spacing:4px">HOTLINE</text>')
o.append('<text x="600" y="1615" text-anchor="middle" font-size="96" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800">+84 389032992</text>')
svg=f'<meta charset=utf8><style>{imp}\nbody{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(o)}</svg>'
open(sys.argv[1],'w').write(svg)
