from PIL import Image
d=Image.open('/home/user/dc-design/du-an/2026-12-25-days-spa-card-visit/thiet-ke/card-days-spa-tong-hop-5-mau-BAN-DUYET.png').convert('RGB')
for i,y in enumerate((94,924,1754,2584,3414)): d.crop((52,y+2,1248,y+718)).save(f'tx/d{i+1}.png')
