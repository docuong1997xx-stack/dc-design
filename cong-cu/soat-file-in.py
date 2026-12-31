"""Soat file PDF truoc khi giao. Can: pip install pymupdf pillow numpy opencv-python-headless ; poppler (pdftocairo).
python3 cong-cu/soat-file-in.py file.pdf [--kho 900x1800] [--mau anh-da-duyet.jpg] [--ra thu-muc-anh]
In LOI (phai sua), CHU Y (phai xem), va xuat anh phong to de NHIN BANG MAT. May bao sach chua phai la dat."""
import argparse,os,re,subprocess,sys,tempfile
import pymupdf,numpy as np,cv2
A=argparse.ArgumentParser(); A.add_argument('pdf'); A.add_argument('--kho'); A.add_argument('--mau'); A.add_argument('--ra'); a=A.parse_args()
loi,y=[],[]; ra=a.ra or tempfile.mkdtemp(prefix='soat-'); os.makedirs(ra,exist_ok=True); ten=os.path.splitext(os.path.basename(a.pdf))[0]
e=subprocess.run(['pdftocairo','-png','-scale-to','300',a.pdf,os.path.join(ra,'_t')],capture_output=True,text=True).stderr.strip()
[os.remove(os.path.join(ra,f)) for f in os.listdir(ra) if f.startswith('_t')]
if e: loi.append('cau truc file hong: '+e.splitlines()[0])
d=pymupdf.open(a.pdf)
if d.is_repaired: loi.append('cau truc file hong (phai va moi mo duoc)')
mb=os.path.getsize(a.pdf)/1e6
if mb>10: y.append(f'file nang {mb:.1f} MB')
def nhom(items):   # tach mot hinh thanh cac duong khep kin
    G=[];cuoi=None
    for i in items:
        if i[0]=='re': G.append([i[1].tl,i[1].br]); cuoi=None; continue
        P=list(i[1]) if i[0]=='qu' else [p for p in i[1:] if isinstance(p,pymupdf.Point)]
        if cuoi is None or abs(P[0]-cuoi)>.02: G.append([])
        G[-1]+=P; cuoi=P[-1]
    return [np.array([[p.x,p.y] for p in g]) for g in G]
for n,p in enumerate(d,1):
    w,h=[v/72*25.4 for v in p.rect[2:]]; T=f'trang {n}: '; print(T+f'{w:.1f} x {h:.1f} mm, {mb:.2f} MB, {len(p.get_drawings())} hinh net, {len(p.get_images())} anh')
    if a.kho:
        W,H=map(float,a.kho.lower().split('x'))
        if abs(W-w)>1 or abs(H-h)>1: loi.append(T+f'sai kho, can {W:g} x {H:g} mm')
    if p.get_fonts(): loi.append(T+f'con {len(p.get_fonts())} phong chu, chua chuyen thanh net')
    s=b''.join(d.xref_stream(x) or b'' for x in p.get_contents()); r=len(re.findall(rb'\s(?:rg|RG)\s',s))
    if r: loi.append(T+f'con {r} mau RGB, chua phai CMYK')
    for i in p.get_images(full=True):
        if d.xref_get_key(i[0],'Filter')[1]=='/DCTDecode' and i[5] in('DeviceCMYK','ICCBased'):
            r=d.xref_stream_raw(i[0]); import re as _re
            if b'Adobe' in r[:4000] or d.xref_get_key(i[0],'Decode')[1]!='null': loi.append(T+'anh CMYK con nhan Adobe/Decode, vao Corel dao mau: chay anh-cho-corel.py')
        if i[5] not in('DeviceCMYK','DeviceGray','ICCBased'): loi.append(T+f'anh con mau {i[5]}')
        if i[5]=='ICCBased':
            z=d.xref_get_key(i[0],'ColorSpace')[1]; z=re.search(r'ICCBased (\d+) 0 R',z if z.startswith('[') else d.xref_object(int(z.split()[0])))
            if not z or d.xref_get_key(int(z.group(1)),'N')[1]!='4': loi.append(T+'anh dung bang mau khong phai CMYK')
        for b in p.get_image_rects(i[0]):
            q=i[2]/(b.width/72); can=40 if max(w,h)>1500 else 90 if max(w,h)>600 else 220
            if q<can: y.append(T+f'anh {q:.0f} diem/inch, hoi thap so voi kho nay (nen tu {can})')
    for g in p.get_drawings():
        G=[k for k in nhom(g['items']) if len(k)>5]
        if len(G)>2 and g['type']!='s' and g.get('even_odd'):
            m=[(k.min(0),np.ptp(k,0),len(k)) for k in G]
            for c in m:
                cung=[x for x in m if x[2]==c[2] and np.abs(x[1]-c[1]).max()<.5 and np.abs(x[0]-c[0]).max()<max(c[1])*.2]
                if len(cung)>2: loi.append(T+f'{len(cung)} lop giong nhau xep chong trong mot hinh, se bi rong thanh soc, vi tri {[round(v/72*25.4) for v in g["rect"]]} mm'); break
    px=p.get_pixmap(dpi=min(72,int(1200/max(w,h)*25.4)+1),colorspace=pymupdf.csCMYK,alpha=False); m=np.frombuffer(px.samples,np.uint8).reshape(px.h,px.w,4).astype(int).sum(2)/2.55
    if np.percentile(m,99.9)>310: y.append(T+f'muc day {np.percentile(m,99.9):.0f}%, de lem')
    # anh phong to: chia giay thanh 2 den 4 o
    z=3200/max(p.rect.width,p.rect.height); px=p.get_pixmap(matrix=pymupdf.Matrix(z,z),alpha=False); im=np.frombuffer(px.samples,np.uint8).reshape(px.h,px.w,3)[...,::-1].copy()
    c,o=(1,2) if h>w*1.3 else (2,1) if w>h*1.3 else (2,2)
    for i in range(o):
        for j in range(c): f=f'{ra}/{ten}-t{n}-{i*c+j+1}.jpg'; cv2.imwrite(f,im[i*px.h//o:(i+1)*px.h//o,j*px.w//c:(j+1)*px.w//c],[1,88]); print('  xem:',f)
    if a.mau and n==1:
        g=cv2.imread(a.mau); assert g is not None,'khong mo duoc anh mau'
        if abs(g.shape[1]/g.shape[0]-px.w/px.h)>.02: y.append('anh mau khac ti le voi file, khong so duoc')
        else:
            g=cv2.resize(g,(px.w,px.h),interpolation=cv2.INTER_AREA); f=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,6),(0,0),2).astype(float); D=np.abs(f(g)-f(im)); D=cv2.GaussianBlur(np.maximum(D-25,0),(0,0),20); O=[]
            for _ in range(3):
                yy,xx=np.unravel_index(D.argmax(),D.shape); 
                if D[yy,xx]<2: break
                u,v=[int(np.clip(t-250,0,max(l-500,0))) for t,l in((yy,px.h),(xx,px.w))]; O.append(np.hstack([g[u:u+500,v:v+500],im[u:u+500,v:v+500]])); D[max(yy-250,0):yy+250,max(xx-250,0):xx+250]=0
            if O: cv2.imwrite(f'{ra}/{ten}-so-mau.jpg',np.vstack(O)); y.append(f'{len(O)} cho khac anh mau, xem {ra}/{ten}-so-mau.jpg (trai: mau, phai: file)')
for x in dict.fromkeys(loi): print('LOI:',x)
for x in dict.fromkeys(y): print('CHU Y:',x)
print('KET QUA:','CO LOI' if loi else 'may khong thay loi, con phai nhin anh'); sys.exit(bool(loi))
