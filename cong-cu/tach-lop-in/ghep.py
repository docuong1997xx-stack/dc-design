"""Lop net (pdf) + nen anh (png) -> PDF CMYK cho Corel."""
import sys,os,subprocess,io,pymupdf,numpy as np
from PIL import Image
os.environ['ICC']='../icc/x/usr/share/color/icc/colord/FOGRA39L_coated.icc'
import phang; T,ra=sys.argv[1:3]
phang.lam(f'{T}-net.pdf',f'{T}-p.pdf',72)
d=pymupdf.open(f'{T}-p.pdf'); assert len(d)==1; p=d[0]; b=io.BytesIO(); im=Image.open(f'{T}-nen.png').convert('RGB')
if T in('tram','gtram'):   # nen do chuyen mau: rac nhieu rat nhe cho khoi hien soc khi doi CMYK
    v=np.asarray(im).astype(np.float32).copy(); h,w=v.shape[:2]; a_,b_=(.615,.745) if T=='tram' else (.64,.775); y0,y1,x0,x1=int(h*a_),int(h*b_),int(w*.05),int(w*.95); q=v[y0:y1,x0:x1]; do=(q[...,0]>90)&(q[...,1]<75)&(q[...,2]<70)
    from scipy.ndimage import gaussian_filter as gf
    q[do]=(np.stack([gf(q[...,i]*do,(0,25)) for i in range(3)],-1)/(gf(do.astype(np.float32),(0,25))[...,None]+1e-3)+np.random.default_rng(1).normal(0,1.8,q.shape[:2])[...,None])[do]; im=Image.fromarray(np.clip(v,0,255).astype(np.uint8))
im.save(b,'JPEG',quality=93,subsampling=0); p.insert_image(p.rect,stream=b.getvalue(),overlay=False,keep_proportion=False); d.save(f'{T}-r.pdf',garbage=4,deflate=True); print(T,im.size,[round(v/72*25.4,1) for v in p.rect[2:]])
subprocess.run([sys.executable,'/home/user/dc-design/cong-cu/sang-cmyk.py',f'{T}-r.pdf',ra],check=True)
import importlib.util
e=pymupdf.open(ra); z=1400/e[0].rect.width; px=e[0].get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csCMYK)
from PIL import ImageCms
t=ImageCms.buildTransform(ImageCms.getOpenProfile(os.environ['ICC']),ImageCms.createProfile('sRGB'),'CMYK','RGB',1,ImageCms.Flags.BLACKPOINTCOMPENSATION); ImageCms.applyTransform(Image.frombytes('CMYK',(px.w,px.h),px.samples),t).save(f'{T}-xem.jpg',quality=90)
print(ra,os.path.getsize(ra)//1024,'KB','phong',e[0].get_fonts())
