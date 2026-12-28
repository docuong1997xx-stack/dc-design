import json
s=''
for j,i in enumerate(range(2,6)):
    D=json.load(open(f'h{i}.json')); x0,z0,x1,z1=D['b']; w=round((x1-x0)*1460/(z1-z0)); X=50+j*690
    s+=f'<image href="d{i}.png" x="{X}" y="220" width="650" height="921"/><text x="{X}" y="195" font-size="44">MẪU {i}</text><text x="{X}" y="1200" font-size="36" fill="#C4121A">Cao 1500 × ngang {w} mm</text>'
open('to4.html','w').write(f'''<!doctype html><meta charset=utf8><style>@font-face{{font-family:B;src:url(../fonts/bevn.ttf)}}body{{margin:0}}text{{font-family:B;font-weight:800}}</style><svg id=a xmlns="http://www.w3.org/2000/svg" width="2820" height="1310"><rect width="2820" height="1310" fill="#fff"/><text x="50" y="85" font-size="52">BIỂN ĐỨNG HÌNH LY COCKTAIL · 4 MẪU THÊM</text><text x="2770" y="85" font-size="40" fill="#C4121A" text-anchor="end">BẢN DUYỆT</text><path d="M50 118H2770" stroke="#1a1a1a" stroke-width="4"/>{s}<text x="50" y="1272" font-size="32">Mặt mica dán nổi màu · Hông uốn Formex dày 120 mm · Đế 600 × 400 mm · Cao tính cả đế</text></svg>''')
