# 3 anh hop den 2D -> khung doc 1080x1920, noi them nen mo tren duoi
from PIL import Image,ImageFilter
import numpy as np
for t,cx,k in(('goc',647,.93),('vuong',632,1.0),('treo',610,.93)):
    a=np.asarray(Image.open(f'../hopden/hop-den-{t}-dc-design.jpg').convert('RGB')); q=Image.fromarray(np.pad(a,((420,900),(0,0),(0,0)),'reflect')); w=round(1080/k)
    M=np.zeros((q.height,q.width),np.float32); y=np.arange(q.height)[:,None]; M+=np.clip((460-y)/110,0,1)+np.clip((y-1614)/110,0,1); q=Image.composite(q.filter(ImageFilter.GaussianBlur(26)),q,Image.fromarray((np.clip(M,0,1)*255).astype(np.uint8)))
    x=min(max(cx-w//2,0),1254-w); y0=440-round((960-627*k)/k); q.crop((x,y0,x+w,y0+round(1920/k))).resize((1080,1920),Image.LANCZOS).save(f'r/{t}.png')
