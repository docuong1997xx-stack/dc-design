import re,sys,json
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from map import G
K=1.3505; Q=Image.open('sosanh.png').convert('RGB').crop((0,0,2000,474)); Z=2.0
def nen(): return Q.resize((int(2000*K*Z),int(474*K*Z)),3)   # mm = px*K + ox
OX=40-30*K; OY=40-(505-475)*K
f=ImageFont.truetype('../fonts/montserrat.ttf',20)
def ve(o,x0,y0,x1,y1,F=None,col=(0,60,255)):
    im=Image.new('RGB',(int((x1-x0)*Z),int((y1-y0)*Z)),'white'); im.paste(nen(),(int((OX-x0)*Z),int((OY-y0)*Z))); d=ImageDraw.Draw(im,'RGBA')
    if F is not None:
        for p in (F.geoms if hasattr(F,'geoms') else [F]):
            for r in [p.exterior,*p.interiors]: d.line([((x-x0)*Z,(y-y0)*Z) for x,y in r.coords],fill=col+(255,),width=2)
    for x in range(int(x0//50+1)*50,int(x1),50): d.line([((x-x0)*Z,0),((x-x0)*Z,im.height)],fill=(0,0,0,70)); d.text(((x-x0)*Z+2,2),str(x),font=f,fill='red')
    for y in range(int(y0//50+1)*50,int(y1),50): d.line([(0,(y-y0)*Z),(im.width,(y-y0)*Z)],fill=(0,0,0,70)); d.text((2,(y-y0)*Z+2),str(y),font=f,fill='red')
    im.save(o)
if __name__=='__main__':
    ve('L1.png',30,30,740,500,G); ve('L2.png',700,100,1380,640,G); ve('L3.png',1300,20,2000,560,G); ve('L4.png',1960,60,2680,560,G)
