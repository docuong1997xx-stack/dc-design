import pymupdf,lam,cv2,re,numpy as np
d=pymupdf.open('b.pdf'); p=d[0]; k=72/25.4; h=p.rect.height; p.set_mediabox(pymupdf.Rect(2*k,h-305*k,428*k,h-2*k)); d.save('c0.pdf')
d=pymupdf.open('c0.pdf'); m=[float(v) for v in d.xref_get_key(d[0].xref,'MediaBox')[1].strip('[]').split()]; print(m); d.xref_set_key(d[0].xref,'TrimBox','[%f %f %f %f]'%(m[0]+3*k,m[1]+3*k,m[2]-3*k,m[3]-3*k)); d.save('c.pdf')
import json; lam.lam('c.pdf','kelly.pdf',300,json.load(open('o.json')))
o=pymupdf.open('kelly.pdf'); g=o[0]; print('kho',[round(v/k,2) for v in g.rect[2:]],'trim',[round(v/k,2) for v in g.trimbox],'phong',g.get_fonts(),'net',len(g.get_drawings()),'hinh',len(g.get_images()))
import os; print('nang KB',os.path.getsize('kelly.pdf')//1024)
L=eval(re.search(r"^LK=(.*)$",open('../kmenu/m.py').read(),re.M).group(1)); z=200/72*1.0; im=g.get_pixmap(matrix=pymupdf.Matrix(4,4)); a=np.frombuffer(im.samples,np.uint8).reshape(im.h,im.w,3)[:,:,::-1].copy(); s=im.w/2130
D=cv2.QRCodeDetector()
for (n_,t),x in zip(L,(144,573,1124,1684)):
    c=a[int(1305*s):int(1475*s),int((x-4)*s):int((x+166)*s)]; v=''
    for f in(1,.7,1.5): v=v or D.detectAndDecode(cv2.resize(c,None,fx=f,fy=f))[0]
    print(n_,'quet dung' if v==t else 'KHONG' )
