"""Chong file PDF len anh da duyet de thay net chu lech. Trung thi xam trang; ĐỎ = chi co trong anh mau, XANH = chi co trong file.
python3 cong-cu/chong-mau.py file.pdf anh-mau.png ra.jpg [x0,y0,x1,y1 mm]   (soi tung vung chu, anh chup thi bo qua)"""
import sys,cv2,numpy as np,pymupdf
p=pymupdf.open(sys.argv[1])[0]; mm=72/25.4; v=[float(t)*mm for t in sys.argv[4].split(',')] if len(sys.argv)>4 else [0,0,p.rect.width,p.rect.height]
k=min(1800/max(v[2]-v[0],v[3]-v[1]),8); q=p.get_pixmap(matrix=pymupdf.Matrix(k,k),clip=v,alpha=False); f=np.frombuffer(q.samples,np.uint8).reshape(q.h,q.w,3)[...,::-1]
g=cv2.imread(sys.argv[2]); z=g.shape[1]/p.rect.width; g=g[int(v[1]*z):int(v[3]*z),int(v[0]*z):int(v[2]*z)]; g=cv2.resize(g,(q.w,q.h),interpolation=cv2.INTER_AREA if g.shape[1]>q.w else cv2.INTER_CUBIC)
a,b=cv2.cvtColor(f,6),cv2.cvtColor(g,6); D=(np.abs(cv2.GaussianBlur(a,(0,0),2).astype(int)-cv2.GaussianBlur(b,(0,0),2))>60).astype(np.uint8); D=cv2.morphologyEx(D,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,_,st,_=cv2.connectedComponentsWithStats(D)
print('cho lech ro:',sorted([(int(s[4]),[round((v[0]+s[0]/k)/mm),round((v[1]+s[1]/k)/mm)]) for s in st[1:]],reverse=True)[:10],'(diem anh, [mm ngang, mm cao])'); cv2.imwrite(sys.argv[3],np.dstack([a,a,b]))
