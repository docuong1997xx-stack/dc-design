from PIL import Image,ImageEnhance
import cv2,numpy as np
K=5000/1080; S={n:Image.open(f'../san/{n}.png').convert('RGB') for n in('cv','cv2','cv3')}
M=dict(swe=('cv3',0,0,0),back=('cv3',0,1,0),aloe=('cv3',0,1,1),viet=('cv',0,0,1),stone=('cv3',0,0,1),four=('cv3',1,0,0),thai=('cv3',0,2,0),scrub=('cv3',0,2,1),
 foot=('cv',0,0,0),face=('cv',0,2,0),heel=('cv',0,1,1),wash=('cv',0,2,1),ear=('cv3',1,1,1),eye=('cv2',0,0,1),nail=('cv',1,0,1))
for n,(s,h,i,j) in M.items():
    x,y=h*540+i*181.3+12,j*179+12; im=S[s].crop([int(v*K) for v in(x,y,x+154,y+154)]).resize((700,700),1); ImageEnhance.Color(im).enhance(1.06).save(f'p_{n}.jpg',quality=92)
N=Image.open('new.jpg').convert('RGB'); k=N.width/600
N.crop([int(v*k) for v in(20,0,294,274)]).resize((700,700),1).save('p_preg.jpg',quality=92); N.crop([int(v*k) for v in(308,4,594,290)]).resize((700,700),1).save('p_wax.jpg',quality=92)
G=cv2.imread('lg1.png',0)/255.; a=np.clip((G-.3)/.32,0,1); a=a*a*(3-2*a)
a[:,:100]=0;a[:,2480:]=0;a[:70]=0;a[1580:]=0;a[1290:1450,2180:]=0
ys,xs=np.where(a>.3); a=a[ys.min()-8:ys.max()+8,xs.min()-8:xs.max()+8]
def lu(b,n): b=cv2.resize(b,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); o=np.dstack([np.zeros(b.shape)]*3+[b*255]).clip(0,255).astype('uint8'); cv2.imwrite(n,o); print(n,o.shape)
lu(a,'logo.png'); c=int(.655*a.shape[0]); e=a[:c]; xs=np.where(e.max(0)>.3)[0]; lu(e[:,xs.min()-6:xs.max()+6],'hinh.png')
# logo to mau san (vang / trang)
for n in('logo','hinh'):
    A=cv2.imread(n+'.png',-1)[...,3]; h,w=A.shape; yy,xx=np.mgrid[0:h,0:w]; t=((xx/w+yy/h)/2)[...,None]
    c=[np.array(v,float) for v in((247,226,166),(214,166,76),(245,223,160))]; g=np.where(t<.5,c[0]+(c[1]-c[0])*t*2,c[1]+(c[2]-c[1])*(t*2-1))
    for k,rgb in(('v',g),('t',np.full((h,w,3),255.))): Image.fromarray(np.dstack([rgb,A]).round().astype('uint8')).save(f'{n}_{k}.png')
