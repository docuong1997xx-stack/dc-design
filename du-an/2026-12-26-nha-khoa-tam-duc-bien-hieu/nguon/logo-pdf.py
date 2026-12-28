import json,math
n=json.load(open('net.json')); W=800/25.4*72; k=W/1888
X=lambda p:f'{(p[0]-56)*k:.3f} {W-(p[1]-56)*k:.3f}'
def d(t):
    P=n[t]; return X(P[0][0])+' m\n'+'\n'.join(' '.join(X(p) for p in q[1:])+(' l' if len(q)==2 else ' c') for q in P)+'\nh\n'
rgb=lambda h:' '.join(f'{int(h[i:i+2],16)/255:.4f}' for i in(1,3,5))+' rg\n'
r=W/2; c=r*.5522847498
tr=f'{W:.3f} {r:.3f} m {W:.3f} {r+c:.3f} {r+c:.3f} {W:.3f} {r:.3f} {W:.3f} c {r-c:.3f} {W:.3f} 0 {r+c:.3f} 0 {r:.3f} c 0 {r-c:.3f} {r-c:.3f} 0 {r:.3f} 0 c {r+c:.3f} 0 {W:.3f} {r-c:.3f} {W:.3f} {r:.3f} c h\n'
st=(rgb('#FCFCFD')+'0.6 0.6 0.6 RG 0.5 w\n'+tr+'B\n'+rgb('#4FD8F6')+d('tren')+d('tren_lo')+'f*\n'+rgb('#00ADEE')+d('duoi')+d('duoi_lo')+'f*\n').encode()
o=[b'<</Type/Catalog/Pages 2 0 R>>',b'<</Type/Pages/Kids[3 0 R]/Count 1>>',f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {W:.4f} {W:.4f}]/Resources<<>>/Contents 4 0 R>>'.encode(),b'<</Length %d>>stream\n'%len(st)+st+b'endstream']
f=b'%PDF-1.4\n'; off=[]
for i,b in enumerate(o,1): off.append(len(f)); f+=b'%d 0 obj'%i+b+b'endobj\n'
xr=len(f); f+=b'xref\n0 5\n0000000000 65535 f \n'+b''.join(b'%010d 00000 n \n'%i for i in off)+b'trailer<</Size 5/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF'%xr
open('logo-tam-duc-tron-800mm.pdf','wb').write(f)
import fitz,numpy as np,cv2
p=fitz.open('logo-tam-duc-tron-800mm.pdf')[0]; print('mm',[round(v/72*25.4,2) for v in p.rect[2:]],'hinh',len(p.get_drawings()),'anh',len(p.get_images()),'font',len(p.get_fonts()))
z=1888/W; px=p.get_pixmap(matrix=fitz.Matrix(z,z)); a=np.frombuffer(px.samples,np.uint8).reshape(px.h,px.w,3).astype(int)
g=cv2.cvtColor(cv2.imread('goc.png'),cv2.COLOR_BGR2RGB)[56:56+px.h,56:56+px.w].astype(int)
A=(a[...,2]-a[...,0])>90; B=(g[...,2]-g[...,0])>90; print('trung hinh goc %.2f%%'%(100*(A&B).sum()/(A|B).sum()))
dt=cv2.distanceTransform((~A).astype(np.uint8),cv2.DIST_L2,5); print('khe giua hai mang (mm) ~',round(2*dt[690:1000,560:1300][cv2.ximgproc.thinning((~A[690:1000,560:1300]).astype(np.uint8)*255)>0].min()*800/1888,1) if hasattr(cv2,'ximgproc') else 'bo qua')
px.save('pdf.png')
