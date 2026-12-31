import sys
F='/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro'
GR='#166A38'; W,H=1280,543
img='/tmp/claude-0/s/706593541384/scratchpad/pb/goc.jpg'
o=[f'<defs><filter id="sb" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="17"/></filter>'
   f'<filter id="ds" x="-40%" y="-40%" width="180%" height="180%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.25"/></filter></defs>']
o.append(f'<image href="file://{img}" x="0" y="0" width="{W}" height="{H}"/>')
# nen sang mo sau chu (che chu cu)
o.append('<rect x="120" y="106" width="1040" height="170" rx="34" fill="#ffffff" opacity="0.93" filter="url(#sb)"/>')
# badge trang sau logo
o.append('<rect x="556" y="22" width="170" height="86" rx="14" fill="#ffffff" filter="url(#ds)"/>')
# logo ceo
bx=[586,625,664]; cols=['#3DA935','#E7382B','#F6A81C']; ch=['c','e','o']
for x,c,l in zip(bx,cols,ch):
    o.append(f'<rect x="{x}" y="38" width="35" height="35" rx="4" fill="{c}"/>')
    o.append(f'<text x="{x+17.5}" y="66" text-anchor="middle" font-size="30" style="fill:#fff;font-family:Be Vietnam Pro;font-weight:800">{l}</text>')
o.append('<text x="641" y="96" text-anchor="middle" font-size="14" textLength="54" lengthAdjust="spacingAndGlyphs" style="fill:#6b7075;font-family:Be Vietnam Pro;font-weight:700;letter-spacing:3px">GROUP</text>')
def t(txt,y,fs,tl):
    return (f'<text x="639" y="{y}" text-anchor="middle" font-size="{fs}" textLength="{tl}" lengthAdjust="spacingAndGlyphs" '
            f'style="fill:{GR};font-family:Be Vietnam Pro;font-weight:800">{txt}</text>')
o.append(t('GIẢI GIAO LƯU',159,60,320))
o.append(t('CPICKLEBALL PHÚ QUỐC - CHT PICKLEBALL SUNNY HANOI',221,49,988))
o.append(t('NĂM 2026',261,41,160))
svg=(f'<meta charset=utf8><style>@import url("{F}/700.css");@import url("{F}/800.css");body{{margin:0}}</style>'
     f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(o)}</svg>')
open(sys.argv[1],'w').write(svg)
