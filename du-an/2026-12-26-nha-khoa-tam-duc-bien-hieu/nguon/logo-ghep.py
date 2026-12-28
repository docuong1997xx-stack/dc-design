from l import L
F=''.join(f'@import url("node_modules/@fontsource/{f}.css");' for f in('be-vietnam-pro/800','anton/400'))
s=''
for i in L: s+=f'<g transform="translate({60+(i-1)*570} 190)"><svg width="520" height="520" viewBox="0 0 800 800">{L[i]}</svg><text x="260" y="580" font-size="44" text-anchor="middle">MẪU {i}</text></g>'
k=2780/5292; ox=60; oy=900
bong='<filter id="n" x="-5%" y="-20%" width="110%" height="150%"><feDropShadow dx="7" dy="9" stdDeviation="5" flood-color="#000" flood-opacity=".38"/></filter>'
cx=ox+(1608-678)*k; cy=oy+(678-258)*k; r=277*k
sign=f'<rect x="{ox}" y="{oy}" width="2780" height="{1584*k}" fill="#F4F5F6" stroke="#9aa0a6" stroke-width="6"/><svg x="{ox}" y="{oy}" width="2780" height="{1584*k}" viewBox="678 258 5292 1584"><g filter="url(#n)"><image href="xanh.png" width="6342" height="2394"/></g><g filter="url(#n)"><image href="do.png" width="6342" height="2394"/></g></svg><g filter="url(#n)"><svg x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" viewBox="0 0 800 800">{L[1]}</svg></g>'
open('to.html','w').write(f'''<!doctype html><meta charset=utf8><style>{F}body{{margin:0}}.c text,.c{{font-family:'Be Vietnam Pro';font-weight:800}}</style><svg class=c xmlns="http://www.w3.org/2000/svg" width="2900" height="1830"><defs>{bong}</defs><rect width="2900" height="1830" fill="#fff"/><text x="60" y="90" font-size="54">LOGO NHA KHOA TÂM ĐỨC · 5 MẪU · TRÒN 800 MM</text><text x="2840" y="90" font-size="48" fill="#C4121A" text-anchor="end">BẢN DUYỆT</text><path d="M60 122H2840" stroke="#1a1a1a" stroke-width="4"/>{s}<text x="60" y="865" font-size="44">MẪU 1 ĐẶT LÊN BIỂN CHỮ NỔI</text>{sign}<text x="60" y="1795" font-size="34">Nền logo mica trắng sữa, hình cắt mica xanh và đỏ cùng màu chữ</text></svg>''')
