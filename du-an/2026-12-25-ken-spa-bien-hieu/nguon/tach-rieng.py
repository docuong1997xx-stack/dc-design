import pymupdf,io,numpy as np
from pypdf import PdfReader,PdfWriter,Transformation
from PIL import Image
P='/tmp/claude-0/s/706593541384/scratchpad/kennhe/'; mm=72/25.4
s=open(P+'gop9.py').read(); a=s.index("mon(1,'2. MENU"); b=s.index("w=PdfWriter()"); s=s[:a]+s[b:]
s=s.replace('W,H=5080,2890','W,H=5080,1120').replace("[p for f in fs for p","[p for f in fs[:1] for p").replace("'g9.pdf'","P0+'t/1.pdf'").replace("chu('1. BIỂN","chu('BIỂN"); g={'P0':P}
import contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s,'x','exec'),g)
fs=g['fs']
for n,f in ((2,fs[1]),(3,fs[2]),(4,fs[3])):
    w=PdfWriter()
    for p in PdfReader(f).pages: q=w.add_page(p); q.scale_by(.9)
    w.write(f'{P}t/{n}.pdf')
T={1:'1-bien-hieu-ken-spa-4500x540mm',2:'2-menu-doc-ken-spa-900x1350mm',3:'3-menu-ngang-ken-spa-378x267mm',4:'4-card-visit-ken-spa-81x48,6mm-2-mat'}
for n,t in T.items():
    d=pymupdf.open(f'{P}t/{n}.pdf'); R={}
    for p in d:
        for i in p.get_images(full=True):
            for r in p.get_image_rects(i[0]): R[i[0]]=max(R.get(i[0],0),r.width/mm)
    for x,w in R.items():
        im=Image.open(io.BytesIO(d.extract_image(x)['image'])).convert('RGB'); big=w>60; k=min(1,(200 if big else 330)/(im.width/w*25.4)); m=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS) if k<.97 else im
        b=io.BytesIO(); m.save(b,'JPEG',quality=86 if big else 90,subsampling=2 if big else 0,optimize=True)
        if d.xref_get_key(x,'SMask')[0]=='xref': print('co mat na',n,x)
        if len(b.getvalue())<.95*len(d.xref_stream_raw(x)):
            d.update_stream(x,b.getvalue(),new=False,compress=False)
            for a,v in(('Filter','/DCTDecode'),('DecodeParms','null'),('ColorSpace','/DeviceRGB'),('BitsPerComponent','8'),('Width',str(m.width)),('Height',str(m.height))): d.xref_set_key(x,a,v)
    d.save(f'{P}t/{t}.pdf',garbage=4,deflate=True,deflate_images=False)
    z=pymupdf.open(f'{P}t/{t}.pdf')
    for i,p in enumerate(z):
        q=p.get_pixmap(matrix=pymupdf.Matrix(*[1100/p.rect.width]*2)); q.save(f'{P}t/v{n}{i}.png')
        so=''
        if n>1:
            o=pymupdf.open(fs[n-1])[i]; A,B=[np.frombuffer((h:=y.get_pixmap(matrix=pymupdf.Matrix(1100/y.rect.width,1100/y.rect.width))).samples,np.uint8).reshape(h.h,h.w,3)[:h.h-2].astype(int) for y in(o,p)]; m=min(len(A),len(B)); so='lech TB so goc %.2f'%abs(A[:m]-B[:m]).mean()
        print(t,i,'trang',[round(v/mm,1) for v in p.rect[2:]],'xen',[round(v/mm,1) for v in (p.trimbox.width,p.trimbox.height)],'font',len(p.get_fonts()),so)
o=Image.new('RGB',(3400,1700),'#777'); 
for f,x,y in (('v10',0,0),('v20',0,270),('v30',1120,270),('v40',2240,270),('v41',2240,980),): o.paste(Image.open(f'{P}t/{f}.png'),(x,y))
o.save(P+'t/xem.png')
