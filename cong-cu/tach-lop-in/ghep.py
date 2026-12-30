"""Lop net (pdf) + nen anh (png) -> PDF CMYK cho Corel."""
import sys,os,subprocess,io,pymupdf,numpy as np
from PIL import Image
os.environ['ICC']='../icc/x/usr/share/color/icc/colord/FOGRA39L_coated.icc'
import phang; T,ra=sys.argv[1:3]
phang.lam(f'{T}-net.pdf',f'{T}-p.pdf',72)
d=pymupdf.open(f'{T}-p.pdf'); assert len(d)==1; p=d[0]; b=io.BytesIO(); im=Image.open(f'{T}-nen.png').convert('RGB'); im.save(b,'JPEG',quality=93,subsampling=0); p.insert_image(p.rect,stream=b.getvalue(),overlay=False,keep_proportion=False); d.save(f'{T}-r.pdf',garbage=4,deflate=True); print(T,im.size,[round(v/72*25.4,1) for v in p.rect[2:]])
subprocess.run([sys.executable,'/home/user/dc-design/cong-cu/sang-cmyk.py',f'{T}-r.pdf',ra],check=True)
import importlib.util
e=pymupdf.open(ra); z=1400/e[0].rect.width; px=e[0].get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csCMYK)
from PIL import ImageCms
t=ImageCms.buildTransform(ImageCms.getOpenProfile(os.environ['ICC']),ImageCms.createProfile('sRGB'),'CMYK','RGB',1,ImageCms.Flags.BLACKPOINTCOMPENSATION); ImageCms.applyTransform(Image.frombytes('CMYK',(px.w,px.h),px.samples),t).save(f'{T}-xem.jpg',quality=90)
print(ra,os.path.getsize(ra)//1024,'KB','phong',e[0].get_fonts())
