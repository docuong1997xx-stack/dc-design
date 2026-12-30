"""Doi file PDF phang (da chay lam-pdf-gon-cho-corel.py) tu RGB sang CMYK.  python sang-cmyk.py vao.pdf ra.pdf [xem.jpg]
THEO_ANH=1: dung khi anh nam lien tren nen phang, de quanh anh khong hien mang mo.
Bang mau: FOGRA39L Coated, lay tu goi Ubuntu colord-data (apt-get download colord-data; dpkg -x), dat duong dan vao bien ICC."""
import sys,re,io,os,itertools,numpy as np,pymupdf
from PIL import Image,ImageCms
from scipy.optimize import minimize
IC=os.environ['ICC']; P=ImageCms.getOpenProfile(IC); R=ImageCms.createProfile('sRGB'); L=ImageCms.createProfile('LAB')
B=ImageCms.Flags.BLACKPOINTCOMPENSATION
di=ImageCms.buildTransform(R,P,'RGB','CMYK',1,B); ve=ImageCms.buildTransform(P,R,'CMYK','RGB',1,B)
r2l=ImageCms.buildTransform(R,L,'RGB','LAB',1,B); c2l=ImageCms.buildTransform(P,L,'CMYK','LAB',1,B)
def lab(m,t,v): a=np.array(ImageCms.applyTransform(Image.fromarray(np.array(v,np.uint8).reshape(1,-1,len(m)),m),t)).astype(np.int16)[0]; return np.c_[a[:,0]/2.55,((a[:,1:]+128)%256)-128]
def mau(c):   # cong thuc muc gan mau goc nhat, uu tien muc den thay cho xanh/do cho chu net
    if min(c)>.995: return (0,0,0,0),0
    if max(c)<.02: return (0,0,0,100),0
    if os.environ.get('THEO_ANH'): return tuple(round(v/2.55,1) for v in ImageCms.applyTransform(Image.new('RGB',(1,1),tuple(round(v*255) for v in c)),di).getpixel((0,0))),0   # nen phang cung cong thuc muc voi anh
    g=[round(v*255) for v in c]; dich=lab('RGB',r2l,g)[0]; x=np.array(ImageCms.applyTransform(Image.new('RGB',(1,1),tuple(g)),di).getpixel((0,0)))/2.55; tot=None
    for buoc in (12,6,3,1):
        X=[x+np.array(d)*buoc for d in itertools.product((-2,-1,0,1,2),repeat=4)] if tot is None or 1 else []
        for _ in range(12):
            X=np.clip(np.round([x+np.array(d)*buoc for d in itertools.product((-1,0,1),repeat=4)]),0,100); e=np.linalg.norm(lab('CMYK',c2l,np.round(X*2.55))-dich,axis=1); s=e+.02*X[:,:3].sum(1); k=s.argmin()
            if tot is not None and s[k]>=tot[0]-1e-9: break
            tot=(s[k],e[k]); x=X[k]
    return tuple(int(v) for v in x),tot[1]
def doi(vao,ra,xem=None):
    d=pymupdf.open(vao); nho={}
    def ch(m):
        c=tuple(float(v) for v in m.group(1,2,3))
        if c not in nho: nho[c]=mau(c); print('#%02x%02x%02x'%tuple(round(v*255) for v in c),'-> C%g M%g Y%g K%g'%nho[c][0],'lech %.1f'%nho[c][1])
        return ' '.join('%g'%(v/100) for v in nho[c][0])+(' k' if m.group(4)=='rg' else ' K')
    for p in d:
        assert not p.get_fonts(),'con phong chu'
        for x in p.get_contents(): d.update_stream(x,re.sub(r'([\d.]+) ([\d.]+) ([\d.]+) (rg|RG)\b',ch,d.xref_stream(x).decode('latin1')).encode('latin1'))
        for q in p.get_images():
            im=Image.open(io.BytesIO(d.xref_stream_raw(q[0]))).convert('RGB'); b=io.BytesIO(); j=ImageCms.applyTransform(im,di); j.info.pop('icc_profile',None); j.save(b,'JPEG',quality=88,subsampling=0,optimize=True)
            d.update_stream(q[0],b.getvalue(),compress=False)
            for k,v in (('Filter','/DCTDecode'),('ColorSpace','/DeviceCMYK'),('Decode','[1 0 1 0 1 0 1 0]')): d.xref_set_key(q[0],k,v)
    d.save(ra,garbage=4,deflate=True)
    e=pymupdf.open(ra); t=b''.join(e.xref_stream(x) for p in e for x in p.get_contents()); assert not re.search(rb'\b(rg|RG|g|G)\b',t); assert all(q[5]=='DeviceCMYK' for p in e for q in p.get_images())
    print('CMYK 100%%, %d KB, muc nhieu nhat %d%%'%(os.path.getsize(ra)//1024,max(sum(v[0]) for v in nho.values())))
    if xem:
        px=e[0].get_pixmap(matrix=pymupdf.Matrix(2.4,2.4),colorspace=pymupdf.csCMYK); ImageCms.applyTransform(Image.frombytes('CMYK',(px.w,px.h),px.samples),ve).save(xem,quality=92)
if __name__=='__main__': doi(*sys.argv[1:4])
