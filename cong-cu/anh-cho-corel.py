"""Luu anh CMYK kieu sach nhat cho Corel: JPEG byte that, BO nhan Adobe, KHONG /Decode.
Loi cu: anh co ca nhan Adobe lan /Decode[1 0..] -> Corel dao mau hai lan (am ban). Chu bao 30/12.
Lay mau that bang pymupdf (da tinh ca Decode), ghi lai JPEG byte that nen Corel doc thang.
Dung: python anh-cho-corel.py vao.pdf ra.pdf [chatluong]   (mac dinh 88)"""
import sys,re,io,pymupdf,numpy as np
from PIL import Image
def bo_adobe(j):   # bo doan APP14 'Adobe' de khong con tin hieu dao mau
    out=bytearray(j[:2]); i=2
    while i<len(j)-1:
        if j[i]!=0xFF: break
        m=j[i+1]
        if m in(0xD8,0xD9) or 0xD0<=m<=0xD7: out+=j[i:i+2]; i+=2; continue
        if m==0xDA: out+=j[i:]; break
        ln=(j[i+2]<<8)|j[i+3]
        if m==0xEE and j[i+4:i+9]==b'Adobe': i+=2+ln; continue
        out+=j[i:i+2+ln]; i+=2+ln
    return bytes(out)
def lam(vao,ra,q=88):
    d=pymupdf.open(vao); da={}; n=0
    for p in d:
        for i in p.get_images(full=True):
            x=i[0]
            if x in da: continue
            if d.xref_get_key(x,'ColorSpace')[1] not in('/DeviceCMYK',) and i[5] not in('DeviceCMYK','ICCBased'): da[x]=0; continue
            px=pymupdf.Pixmap(d,x)                       # mau that, da tinh ca Decode va nhan Adobe
            if px.colorspace is None or px.n-px.alpha!=4: da[x]=0; continue
            A=np.frombuffer(px.samples,np.uint8).reshape(px.h,px.w,px.n)[:,:,:4]
            b=io.BytesIO(); Image.fromarray(255-A,'CMYK').save(b,'JPEG',quality=q,progressive=True,optimize=True)  # PIL dao khi ghi -> byte that
            raw=bo_adobe(b.getvalue())
            d.update_stream(x,raw,new=False,compress=False)
            for k,v in (('Filter','/DCTDecode'),('ColorSpace','/DeviceCMYK'),('BitsPerComponent','8'),('Decode','null'),('DecodeParms','null'),('SMask','null')): d.xref_set_key(x,k,v)
            da[x]=1; n+=1
    # bo khoa rong va OutputIntent (de Corel khong tu doan)
    for x in range(1,d.xref_length()):
        o=d.xref_object(x)
        if re.search(r'/(Decode|DecodeParms|SMask|OutputIntents) null',o): d.update_object(x,re.sub(r'\s*/(Decode|DecodeParms|SMask|OutputIntents) null','',o))
    d.xref_set_key(d.pdf_catalog(),'OutputIntents','null')
    d.save(ra,garbage=4,deflate=True); 
    import os; print(os.path.basename(ra),n,'anh JPEG',os.path.getsize(ra)//1024,'KB')
if __name__=='__main__': lam(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 88)
