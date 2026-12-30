from PIL import Image,ImageDraw,ImageFont
a=Image.open('x.png').convert('RGB'); a.crop((100,40,1480,860)).save('x1.png')
a=a.resize((1185,2400),Image.LANCZOS); W,H=a.size; L,T=50,110
s=Image.new('RGB',(W+L+170,H+T+110),'white'); s.paste(a,(L,T)); d=ImageDraw.Draw(s)
F=ImageFont.truetype('../fonts/montserrat.ttf',34); F.set_variation_by_axes([700]); R='#C1121F'
d.text((L,40),'ĐỒI TRĂNG · PHÒNG VIP · 790 × 1600 mm · BẢN DUYỆT',font=F,fill='#222')
y=T+H+36; x=L+W+45; d.line((L,y,L+W,y),fill=R,width=4); d.line((x,T,x,T+H),fill=R,width=4)
for p in(((L,y),(L+22,y-9),(L+22,y+9)),((L+W,y),(L+W-22,y-9),(L+W-22,y+9)),((x,T),(x-9,T+22),(x+9,T+22)),((x,T+H),(x-9,T+H-22),(x+9,T+H-22))): d.polygon(p,fill=R)
d.text((L+W/2,y+36),'790 mm',font=F,fill='#222',anchor='mm')
t=Image.new('RGB',(240,54),'white'); ImageDraw.Draw(t).text((120,27),'1600 mm',font=F,fill='#222',anchor='mm'); s.paste(t.rotate(90,expand=True),(x+20,T+H//2-120))
s.save('doi-trang-phong-vip-79x160.jpg',quality=88,optimize=True)
