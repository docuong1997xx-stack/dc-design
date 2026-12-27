from PIL import Image,ImageFilter
import numpy as np
k=Image.open('tx/ks_full.png'); o=Image.new('RGB',(2400,3600-210)); o.paste(k.crop((0,0,2400,410)),(0,0)); o.paste(k.crop((0,620,2400,3600)),(0,410)); o.save('tx/ks.png')
d=Image.open('/home/user/dc-design/du-an/2026-12-25-days-spa-card-visit/thiet-ke/card-days-spa-tong-hop-5-mau-BAN-DUYET.png').convert('RGB'); a=np.asarray(d).astype(int); bg=a[2,2]; m=(np.abs(a-bg).max(2)>14)
c=m[:,300:900].mean(1)>.9; e=np.flatnonzero(np.diff(np.r_[0,c.astype(int),0])); rs=[(x,y) for x,y in zip(e[::2],e[1::2]) if y-x>400]; print(rs)
for i,(y0,y1) in enumerate(rs):
    r=m[y0+30:y1-30,:].mean(0)>.95; f=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0])); print(i,f[:4]); d.crop((int(f[0])+2,int(y0)+2,int(f[1])-2,int(y1)-2)).save(f'tx/d{i+1}.png')
q=Image.open('tx/mk.png'); q.resize((700,1000)).filter(ImageFilter.GaussianBlur(9)).resize((2800,4000),Image.BICUBIC).save('tx/mk_mo.png')
S=Image.new('RGB',(1500,560)); [S.paste(Image.open(f'tx/d{i}.png').resize((290,174)),(295*(i-1),0)) for i in range(1,6)]; S.paste(Image.open('tx/ks.png').resize((260,367)),(0,185)); S.save('t.png')
