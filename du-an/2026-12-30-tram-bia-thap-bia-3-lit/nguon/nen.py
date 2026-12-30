"""Lay thap bia, ly bia, ban go tu anh chu gui; xoa chu cu; keo cao cho du ti le 1:2."""
import cv2,numpy as np
g=cv2.imread('g.jpg').astype(np.float32); H,W=g.shape[:2]; B,G,R=g[...,0],g[...,1],g[...,2]
xanh=((G>R+12)&(G<62)&(R<26)&(B<34)); xanh[1370:]=0; xanh[:,:]=cv2.erode(xanh.astype(np.uint8),np.ones((7,7)))>0
w=xanh.astype(np.float32); f=lambda s:cv2.GaussianBlur(g*w[...,None],(0,0),s)/(cv2.GaussianBlur(w,(0,0),s)[...,None]+1e-6)
nen=f(45); m0=np.array([12,39,2],np.float32); cw=np.clip(cv2.GaussianBlur(w,(0,0),45)*8,0,1)[...,None]; nen=nen*cw+m0*(1-cw); nen=cv2.GaussianBlur(nen,(0,0),25)
rng=np.random.default_rng(1); hat=cv2.GaussianBlur(rng.normal(size=(H,W,1)).astype(np.float32),(0,0),1.1)
hat=hat[...,None]*2.2 if hat.ndim==2 else hat*2.2
# mep thap: doi xung qua truc giua
sang=g.max(2)>75
def trai(y): r=np.where(sang[y,20:200])[0]; return 20+r[0] if len(r) else np.nan
def phai(y): r=np.where(sang[y,250:420])[0]; return 250+r[-1]
ys=np.arange(605,680,5); c=np.median([(trai(y)+phai(y))/2 for y in ys if 380<phai(y)<395]); print('truc',c)
me=np.array([2*c-trai(y) for y in range(380,900)]); ok=~np.isnan(me); me=np.interp(np.arange(520),np.where(ok)[0],me[ok]); me=cv2.GaussianBlur(me[None].astype(np.float32),(0,0),4)[0]
for y in(400,560,700,760,790,850,880): print(y,round(float(me[y-380])),phai(y))
# phan nhanh vang de len thap: lay doi xung ben trai
yy,xx=np.mgrid[:H,:W].astype(np.float32); guong=cv2.remap(g,np.float32(2*c-xx),yy,cv2.INTER_LINEAR); v=np.zeros((H,W),np.float32); v[752:798,330:376]=1; v=cv2.GaussianBlur(v,(0,0),3)[...,None]; g=g*(1-v)+guong*v
m=np.zeros((H,W),np.float32); m[0:363,:]=1
for y in range(363,1012):
    e=max(366,0) if y<380 else me[y-380]+(1 if 690<y<765 else 4) if y<880 else 345
    if y>845: e=max(e,345)
    m[y,int(e):]=1
m[363:380,:]=np.maximum(m[363:380,:],0); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
o=g*(1-m)+(nen+hat)*m
T=2*W-H; tren=np.repeat(nen[:1],T,0)+cv2.GaussianBlur(rng.normal(size=(T,W)).astype(np.float32),(0,0),1.1)[...,None]*2.2; o=np.vstack([tren,o]); print(o.shape)
# la goc phai: hoa sang len nen
g0=cv2.imread('g.jpg').astype(np.float32); la=g0[0:275,738:936].copy(); la=np.clip(la-np.array([16,46,8]),0,None)*1.12; t=np.clip((np.arange(198)-2)/14,0,1)[None,:,None]; la*=t; la=cv2.resize(la,None,fx=1.28,fy=1.28,interpolation=cv2.INTER_LANCZOS4); h,l=la.shape[:2]; o[:h,-l:]=np.clip(o[:h,-l:]+la,0,255)
o=cv2.resize(o,(1800,3600),interpolation=cv2.INTER_LANCZOS4); o=o+.45*(o-cv2.GaussianBlur(o,(0,0),2)); cv2.imwrite('nen.jpg',np.clip(o,0,255).astype(np.uint8),[1,93]); cv2.imwrite('nen-nho.jpg',cv2.resize(np.clip(o,0,255).astype(np.uint8),(900,1800)))
