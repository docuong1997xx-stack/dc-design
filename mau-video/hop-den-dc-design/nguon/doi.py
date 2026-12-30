"""Doi thuong hieu tren anh mau hop den: xoa hinh/chu cu trong tung mat, dat chu DC DESIGN dung phoi canh."""
import cv2,numpy as np,sys,os,subprocess,json
U=os.environ.get('ANH','.')
M=dict(
 goc=('aa85387f-image.jpg',[
  ('a',1.3,[(356,352),(643,107),(643,330),(349,541)]),('b',2.35,[(650,107),(1095,421),(1101,613),(650,330)]),
  ('c',2.0,[(205,851),(638,572),(638,835),(192,1071)]),('d',1.35,[(647,572),(951,757),(963,993),(647,835)])]),
 vuong=('508230d0-image.jpg',[('e',1.0,[(299,353),(645,197),(648,606),(296,716)]),('f',.92,[(649,197),(925,339),(930,704),(651,606)])]),
 treo=('50de88a8-image.jpg',[('g',1.75,[(291,292),(1014,494),(1019,961),(291,811)])]))
def nen(a,q,sang):
    h,w=a.shape[:2]; q=np.array(q,float); c=q.mean(0); mk=np.zeros((h,w),np.uint8); d=q+(c-q)/np.linalg.norm(c-q,axis=1)[:,None]*13
    cv2.fillPoly(mk,[d.round().astype(int)],1); F=mk>0; g=a.astype(np.float32).min(2) if 0 else cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)
    ys,xs=np.nonzero(F); X=(xs-c[0])/300; Y=(ys-c[1])/300; P=np.stack([X**i*Y**j for i in range(6) for j in range(6-i)],1)
    ok=np.ones(len(xs),bool); v=g[F]
    for _ in range(6):
        k,*_r=np.linalg.lstsq(P[ok],v[ok],rcond=None); ok=v>P@k-9
    t=np.zeros((h,w),np.uint8); t[F]=(~ok); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); t=cv2.dilate(t,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*sang+1,)*2))&mk
    T=t[F]>0; o=a.astype(np.float32).copy()
    for ch in range(3):
        v=a[...,ch][F].astype(np.float32); k,*_r=np.linalg.lstsq(P[~T],v[~T],rcond=None); fit=P@k
        R=np.zeros((h,w),np.float32); W=R.copy(); R[F]=(v-fit)*~T; W[F]=~T; r=cv2.GaussianBlur(R,(0,0),14)/np.maximum(cv2.GaussianBlur(W,(0,0),14),1e-3)
        m=cv2.GaussianBlur(t.astype(np.float32),(0,0),1.5)*mk; full=np.zeros((h,w),np.float32); full[F]=fit; o[...,ch]=o[...,ch]*(1-m)+(full+r)*m
    return o,g,F
def rec(a,q,r,H=500): 
    W=int(H*r); return cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[W,0],[W,H],[0,H]])),(W,H))
if __name__=='__main__':
    che=sys.argv[1]; rng=np.random.default_rng(3); ds=[]
    for ten,(f,ms) in M.items():
        a=cv2.imread(f'{U}/{f}'); o=a.astype(np.float32)
        for k,r,q in ms:
            if che=='xem': ds.append(cv2.resize(rec(a,q,r),None,fx=.6,fy=.6)); continue
            o2,g,F=nen(np.clip(o,0,255).astype(np.uint8),q,18 if ten=='vuong' else 9); o=np.where(F[...,None],o2,o)
            ink=a[F][g[F]<np.percentile(g[F],1.5)].mean(0)
            t=cv2.imread(f't-{k}.png',cv2.IMREAD_UNCHANGED)[...,3]; H,W=t.shape; s=3
            t=cv2.GaussianBlur(t,(0,0),1.2); K=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32(q)*s)
            al=cv2.resize(cv2.warpPerspective(t,K,(a.shape[1]*s,a.shape[0]*s),flags=cv2.INTER_AREA),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA); al=cv2.GaussianBlur(al.astype(np.float32),(0,0),.55)/255
            if ten=='vuong': gl=cv2.GaussianBlur(al,(0,0),5)[...,None]*.5; o=o*(1-gl)+np.array([255,255,250])*gl   # quang sang quanh chu nhu anh goc
            o=o*(1-al[...,None])+(ink+rng.normal(0,1.5,al.shape)[...,None])*al[...,None]
        if che!='xem': cv2.imwrite(f'hop-den-{ten}-dc-design.jpg',np.clip(o,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
    if che=='xem':
        W=max(d.shape[1] for d in ds); H=300; cv2.imwrite('xem.jpg',np.vstack([np.hstack([cv2.copyMakeBorder(d,0,0,0,710-d.shape[1],cv2.BORDER_CONSTANT) for d in (ds+[np.zeros_like(ds[0])])[i:i+2]]) for i in(0,2,4,6)]))
