import cv2,numpy as np
s=open('../dt79/ve.py').read(); i=s.index('c=g[62:248'); j=s.index('# anh phong'); q=s[i:j]
a=q.index('b=cv2.resize'); b=q.index('L=cv2.cvtColor'); K=8; h=1488
b_=cv2.resize(cv2.imread('logo-goc.png').astype(np.float32),(h,h),interpolation=cv2.INTER_CUBIC); b_=cv2.GaussianBlur(b_,(0,0),1.6)
d={'cv2':cv2,'np':np,'K':8,'b':b_,'g':None}; exec(q[b:].replace("5))","9))"),d)
l=cv2.imread('logo.png',-1); m=l[...,3:]/255.; cv2.imwrite('ss.jpg',np.hstack([cv2.resize(cv2.imread('logo-goc.png'),(900,900)),cv2.resize((l[...,:3]*m+40*(1-m)).astype(np.uint8),(900,900))]))
