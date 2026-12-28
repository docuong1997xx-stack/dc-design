import pymupdf,io,numpy as np
from PIL import Image
d=pymupdf.open('g9.pdf'); p=d[0]; U=p.rect.width/4572  # don vi tren trang cho 1 mm that
R={}
for i in p.get_images(full=True):
    for r in p.get_image_rects(i[0]): R[i[0]]=max(R.get(i[0],0),r.width/U)
t0=t1=0; dp=[]
for x,mm in R.items():
    raw=d.extract_image(x); im=Image.open(io.BytesIO(raw['image'])).convert('RGB'); dpi=im.width/mm*25.4
    muc=200 if mm>60 else 330   # menu 1m x 1,5m xem tu xa; A3 va card xem gan
    k=min(1,muc/dpi); n=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS) if k<.97 else im
    b=io.BytesIO(); n.save(b,'JPEG',quality=86 if mm>60 else 90,subsampling=0 if mm<=60 else 2,optimize=True,progressive=False); L=len(d.xref_stream_raw(x)); t0+=L
    if len(b.getvalue())<L*.95:
        d.update_stream(x,b.getvalue(),new=False,compress=False)
        for a,v in(('Filter','/DCTDecode'),('DecodeParms','null'),('ColorSpace','/DeviceRGB'),('BitsPerComponent','8'),('Width',str(n.width)),('Height',str(n.height))): d.xref_set_key(x,a,v)
    t1+=len(d.xref_stream_raw(x)); dp.append((round(mm),round(dpi),round(n.width/mm*25.4)))
print('anh',t0,'->',t1); print(sorted(set(dp)))
d.save('k9.pdf',garbage=4,deflate=True,deflate_images=False)

d.close(); q=pymupdf.open('k9.pdf')[0]; print([round(v/72*25.4,1) for v in q.rect],'font',len(q.get_fonts()),'anh',len(q.get_images()))
q.get_pixmap(matrix=pymupdf.Matrix(.2315,.2315)).save('g9.png')
D=q.get_drawings(); o=pymupdf.open('cu.pdf')[0].get_drawings(); mm=72/25.4
# 3 khung mau lon nhat cua bien, menu: do that
k=[[round(v/mm,1) for v in (x['rect'].width,x['rect'].height)] for x in D[:14]]; k0=[[round(v/mm,1) for v in (x['rect'].width,x['rect'].height)] for x in o[:14]]; print(k0);print(k)
