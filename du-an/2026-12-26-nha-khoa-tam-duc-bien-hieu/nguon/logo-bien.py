from xem import LOGO,DIA
F='@import url("node_modules/@fontsource/be-vietnam-pro/800.css");'
k=2780/5292; ox=60; oy=1130; cx=ox+(1608-678)*k; cy=oy+(678-258)*k; r=277*k
V='viewBox="56 56 1888 1888"'
bong='<filter id="n" x="-5%" y="-20%" width="110%" height="150%"><feDropShadow dx="7" dy="9" stdDeviation="5" flood-color="#000" flood-opacity=".38"/></filter>'
R='#C4121A'; q=lambda x1,y1,x2,y2:f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{R}" stroke-width="3"/>'
L=790; x0=250; y0=230; a=L/800
s=f'<svg x="{x0}" y="{y0}" width="{L}" height="{L}" {V}>{DIA}{LOGO}</svg>'
s+=q(x0,185,x0+L,185)+q(x0,170,x0,200)+q(x0+L,170,x0+L,200)+f'<rect x="{x0+L/2-105}" y="162" width="210" height="46" fill="#fff"/><text x="{x0+L/2}" y="198" font-size="38" text-anchor="middle">800 mm</text>'
s+=q(190,y0,190,y0+L)+q(175,y0,205,y0)+q(175,y0+L,205,y0+L)+f'<g transform="translate(190 {y0+L/2}) rotate(-90)"><rect x="-105" y="-23" width="210" height="46" fill="#fff"/><text y="13" font-size="38" text-anchor="middle">800 mm</text></g>'
T=[('Tròn nền: mica trắng sữa, 800 mm','#FCFCFD'),('Phần răng trên: xanh nhạt','#4FD8F6'),('Phần răng dưới và vòng ôm: xanh đậm','#00ADEE')]
s+=''.join(f'<rect x="1180" y="{375+i*110}" width="70" height="70" rx="8" fill="{c}" stroke="#aaa" stroke-width="2"/><text x="1280" y="{424+i*110}" font-size="42">{t}</text>' for i,(t,c) in enumerate(T))
s+='<text x="1180" y="760" font-size="42">Cả hình răng: ngang khoảng 569 × cao khoảng 489 mm</text>'
sign=f'<rect x="{ox}" y="{oy}" width="2780" height="{1584*k}" fill="#F4F5F6" stroke="#9aa0a6" stroke-width="6"/><svg x="{ox}" y="{oy}" width="2780" height="{1584*k}" viewBox="678 258 5292 1584"><g filter="url(#n)"><image href="xanh.png" width="6342" height="2394"/></g><g filter="url(#n)"><image href="do.png" width="6342" height="2394"/></g></svg><g filter="url(#n)"><svg x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" {V}>{DIA}{LOGO}</svg></g>'
open('bien.html','w').write(f'''<!doctype html><meta charset=utf8><style>{F}body{{margin:0}}text{{font-family:'Be Vietnam Pro';font-weight:800}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2900" height="2020"><defs>{bong}</defs><rect width="2900" height="2020" fill="#fff"/><text x="60" y="90" font-size="54">BIỂN NHA KHOA TÂM ĐỨC · LOGO CỦA ANH</text><text x="2840" y="90" font-size="48" fill="{R}" text-anchor="end">BẢN DUYỆT</text><path d="M60 122H2840" stroke="#1a1a1a" stroke-width="4"/>{s}<text x="60" y="1095" font-size="42">ĐẶT LÊN BIỂN CHỮ NỔI</text>{sign}</svg>''')
