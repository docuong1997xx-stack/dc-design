"""Luu anh CMYK kieu thang (khong nen JPEG am ban + Decode) de Corel khong dao mau.
Corel bo qua /Decode [1 0 ...] cua anh JPEG CMYK -> anh hien am ban (chu chup man hinh 30/12/2026).
Chay CUOI CUNG cho moi file CMYK co anh: python anh-cho-corel.py vao.pdf ra.pdf
Tra net mau ve CMYK thuong (DeviceCMYK): da thay Corel hien dung mau."""
import sys,re,io,zlib,os,pymupdf,numpy as np
from PIL import Image
v,r=sys.argv[1:3]; d=pymupdf.open(v); da=set(); ds=set(); n=0
for p in d:
    for x in p.get_contents(): ds.add(x)
    for i in p.get_images(full=True):
        x=i[0]
        if x in da: continue
        da.add(x)
        if d.xref_get_key(x,'Filter')[1]!='/DCTDecode': continue
        im=Image.open(io.BytesIO(d.xref_stream_raw(x)))
        if im.mode!='CMYK': continue
        a=np.asarray(im)                       # PIL da lat lai vi co nhan Adobe: a = muc that
        dec=d.xref_get_key(x,'Decode')[1]; assert dec.startswith('[1 0'),('kieu anh la',dec)
        h,w=a.shape[:2]; b=a.astype(np.int16).reshape(h,-1); u=b.copy(); u[1:]-=b[:-1]
        t=np.empty((h,w*4+1),np.uint8); t[:,0]=2; t[:,1:]=u&255
        d.update_stream(x,zlib.compress(t.tobytes(),9),new=False,compress=False)
        for k,q in (('Filter','/FlateDecode'),('DecodeParms',f'<</Predictor 15/Colors 4/BitsPerComponent 8/Columns {w}>>'),('ColorSpace','/DeviceCMYK'),('Decode','null'),('BitsPerComponent','8')): d.xref_set_key(x,k,q)
        n+=1
for x in ds:
    s=d.xref_stream(x).decode('latin1'); s2=re.sub(r'/FG cs\s+([\d.]+ [\d.]+ [\d.]+ [\d.]+) scn',r'\1 k',s); s2=re.sub(r'/FG CS\s+([\d.]+ [\d.]+ [\d.]+ [\d.]+) SCN',r'\1 K',s2)
    if s2!=s: d.update_stream(x,s2.encode('latin1'))
for p in d:
    if d.xref_get_key(p.xref,'Resources/ColorSpace')[0]!='null': d.xref_set_key(p.xref,'Resources/ColorSpace','null')
d.xref_set_key(d.pdf_catalog(),'OutputIntents','null'); 
for x in range(1,d.xref_length()):             # bo han cac khoa rong, tranh Corel hieu sai
    o=d.xref_object(x)
    if re.search(r'/(Decode|ColorSpace|OutputIntents) null',o): d.update_object(x,re.sub(r'/(Decode|ColorSpace|OutputIntents) null','',o))
d.save(r,garbage=4,deflate=True)
b=open(r,'rb').read(); print(os.path.basename(r),n,'anh da doi',len(b)//1024,'KB','ICCBased con',b.count(b'ICCBased'))
