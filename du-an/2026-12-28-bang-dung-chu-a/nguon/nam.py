R='#C4121A'; s=''
T=['Xanh đậm','Vàng tươi','Hồng','Xanh biển','Kem màu nước']
for i in range(5):
    x=50+i*570
    s+=f'<text x="{x+270}" y="178" font-size="44" text-anchor="middle">MẪU {i+1}</text>'
    for k,y in(('a',205),('b',1375)): s+=f'<image href="{i+1}{k}.png" x="{x}" y="{y}" width="540" height="1080"/><rect x="{x}" y="{y}" width="540" height="1080" fill="none" stroke="#0003" stroke-width="2"/>'
    s+=f'<text x="{x+270}" y="1340" font-size="32" fill="{R}" text-anchor="middle">MẶT TRƯỚC</text><text x="{x+270}" y="2510" font-size="32" fill="{R}" text-anchor="middle">MẶT SAU</text>'
open('to.html','w').write(f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:B;src:url(../fonts/bevn.ttf)}}body{{margin:0}}text{{font-family:B;font-weight:800}}</style><svg id=a xmlns="http://www.w3.org/2000/svg" width="2920" height="2600"><rect width="2920" height="2600" fill="#fff"/><text x="50" y="80" font-size="54">TẤM BIỂN HAI MẶT · 5 MẪU</text><text x="2870" y="80" font-size="48" fill="{R}" text-anchor="end">BẢN DUYỆT</text><path d="M50 112H2870" stroke="#1a1a1a" stroke-width="4"/>{s}<text x="50" y="2572" font-size="36">Mỗi tấm ngang 600 × cao 1200 mm</text></svg>''')
