"""Chu tren tu bia, quay bia trong anh quan: cho khong doc ro thi giu anh goc, ten quan viet lai dung."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
a=cv2.imread('quan.jpg').astype(np.float32); s=open('../tram/ve.py').read(); i=s.index('u=g.astype'); j=s.index('p=g[0:692]'); D={'np':np,'cv2':cv2,'g':cv2.imread('../tram/g.jpg').astype(np.float32)}; exec(s[i:j],D); g=D['g']
b=np.clip(cv2.resize(g[0:692],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC),0,255)
m=np.zeros(a.shape[:2],np.float32)
for x0,y0,x1,y1 in((24,446,118,487),(132,604,292,692)): m[y0*4:y1*4,x0*4:x1*4]=1
m=cv2.GaussianBlur(m,(0,0),7)[...,None]; a=a*(1-m)+b*m
for x0,y0,x1,y1,cx,cy,w,h,ma in((25,462,115,477,70,474.6,85,10,'#7A1D0C'),(148,624,281,644,214.5,641,127,12.8,'#6E2A12')):
    X0,Y0,X1,Y1=[int(v*4) for v in(x0,y0,x1,y1)]; e=40; q=a[Y0-e:Y1+e,X0-e:X1+e]; L=q.sum(2); k=(L>np.percentile(L[e:-e,e:-e],55)-25).astype(np.float32); k=cv2.erode(k,np.ones((5,5))); G=lambda v:cv2.GaussianBlur(v,(0,0),22); f=G(q*k[...,None])/(G(k)[...,None]+1e-4); z=np.zeros(L.shape,np.float32); z[e+6:-e-6,e+10:-e-10]=1; z=cv2.GaussianBlur(z,(0,0),6)[...,None]; a[Y0-e:Y1+e,X0-e:X1+e]=q*(1-z)+f*z
    im=Image.new('L',(X1-X0+160,Y1-Y0+160),0); F=ImageFont.truetype('../fonts/playfair.ttf',200); F.set_variation_by_axes([900]); t=Image.new('L',(2600,420),0); ImageDraw.Draw(t).text((60,300),'TRẠM BIA BA MIỀN',font=F,fill=255,anchor='ls'); bb=t.getbbox(); t=t.crop(bb); cap=h*4/142; t=t.resize((int(w*4),int(t.height*cap)),Image.LANCZOS); bot=int((bb[3]-300)*cap); 
    X=int(cx*4-w*2); Y=int(cy*4+bot-t.height); z=np.zeros(a.shape[:2],np.float32); z[Y:Y+t.height,X:X+t.width]=np.asarray(t)/255.; z=cv2.GaussianBlur(z,(0,0),.8)[...,None]; c=np.array([int(ma[i:i+2],16) for i in(5,3,1)],np.float32); a=a*(1-z*.95)+c*z*.95
cv2.imwrite('quan2.jpg',np.clip(a,0,255).astype(np.uint8),[1,93]); cv2.imwrite('ss.jpg',np.clip(a[1720:2768,60:1260],0,255))
