import cv2,numpy as np,json
from scipy.interpolate import splprep,PPoly,BPoly
from PIL import Image
im=np.array(Image.open('goc.png').convert('RGB')).astype(int); print(im.shape)
m=((im[...,2]-im[...,0])>90).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
ks=[i for i in range(1,n) if st[i,4]>5000]; print([st[i].tolist() for i in ks])
k=2000/1932
# goc nhon can giu (toa do tren hinh 1932)
G={'tren':[[(1448,682),(1032,558),(985,521),(561,1022)]],'duoi':[[(1591,470),(1450,815),(608,1222),(434,727)]],'tren_lo':[[(810,540),(625,966)]],'duoi_lo':[[(660,1213),(702,1213),(742,1402)]]}
S={'tren':5,'duoi':3.5,'tren_lo':5,'duoi_lo':4}
out={}
ks.sort(key=lambda i:st[i,1])
for ten,i in zip(('tren','duoi'),ks[:2]):
    mm=(lab==i).astype(np.uint8)*255
    cs,h=cv2.findContours(mm,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    ext=max([c for c,q in zip(cs,h[0]) if q[3]<0],key=cv2.contourArea); lo=max([c for c,q in zip(cs,h[0]) if q[3]>=0],key=cv2.contourArea)
    for t,c in((ten,ext),(ten+'_lo',lo)):
        p=c[:,0,:].astype(float); idx=sorted({int(np.argmin(((p-np.array(g)*k)**2).sum(1))) for g in G[t][0]})
        P=[]
        for a,b in zip(idx,idx[1:]+[idx[0]+len(p)]):
            q=np.array([p[j%len(p)] for j in range(a,b+1)]); w=np.ones(len(q)); w[0]=w[-1]=300
            L=np.hypot(*(q[-1]-q[0]))
            if len(q)<75*k: P.append([q[0].tolist(),q[-1].tolist()]); continue   # doan ngan: keo thang
            tck,_=splprep(q.T,w=w,s=len(q)*S[t],k=3)
            pp=[BPoly.from_power_basis(PPoly.from_spline((tck[0],c,3))) for c in tck[1]]
            for j in range(pp[0].c.shape[1]):
                if pp[0].x[j+1]-pp[0].x[j]>1e-9: P.append([[pp[0].c[r,j],pp[1].c[r,j]] for r in range(4)])
        out[t]=P; print(t,'so doan cong',len(P))
json.dump(out,open('net.json','w'))
