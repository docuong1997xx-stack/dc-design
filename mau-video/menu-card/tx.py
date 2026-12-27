from PIL import Image
R='/home/user/dc-design/du-an/'
o=lambda f:Image.open(R+f).convert('RGB')
m=o('2026-12-25-mr-ken-menu/thiet-ke/menu-mr-ken-70x100cm-NGA-ANH-HAN-TRUNG-BAN-DUYET.png'); m.save('tx/mk.png')
k=o('2026-12-26-ken-spa-bang-gia-1000x1500/thiet-ke/CHOT-menu-doc-ken-spa/menu-doc-ken-spa-1000x1500-nen-do-do-xem-truoc.png'); k.save('tx/ks_full.png')
px=k.load(); 
rows=[y for y in range(250,800) if sum(px[600,y])>690 and sum(px[2300,y])>690]; print('dai kem',rows[0],rows[-1],k.size)
print([ (y,px[30,y]) for y in range(380,700,16)])
n=o('2026-12-26-oh-nails-menu-a4/thiet-ke/menu-oh-nails-A4-BAN-DUYET.png'); n.save('tx/oh.png'); print(n.size)
c=o('2026-12-26-ken-spa-card-visit/thiet-ke/CHOT-card-ken-spa/card-ken-spa-xem-truoc.png'); c.crop((80,80,2080,1280)).save('tx/c1.png'); c.crop((80,1360,2080,2560)).save('tx/c2.png')
d=o('2026-12-25-days-spa-card-visit/thiet-ke/card-days-spa-tong-hop-5-mau-BAN-DUYET.png'); print(d.size); d.resize((d.width//3,d.height//3)).save('tx/days_s.png')
S=Image.new('RGB',(1500,1000)); S.paste(k.crop((0,300,2400,760)).resize((1000,192)),(0,0)); S.paste(Image.open('tx/c1.png').resize((480,288)),(0,200)); S.paste(Image.open('tx/c2.png').resize((480,288)),(500,200)); S.paste(m.crop((0,300,2800,1300)).resize((1000,357)),(0,500)); S.paste(Image.open('tx/days_s.png').resize((480,789)),(1010,0)); S.save('t.png')
