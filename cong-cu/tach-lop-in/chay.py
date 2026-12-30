import sys,time,cv2,numpy as np; from sr import net
T=time.time(); W=lambda f,a:cv2.imwrite(f,a.astype(np.uint8),[1,93])
g=cv2.imread('../dt79/g.jpg').astype(np.float32); W('phong.jpg',net(g[624:1256,34:866])); W('logo-goc.png',net(g[62:248,358:544])); print('phong',round(time.time()-T))
g=cv2.imread('../mon/g.jpg').astype(np.float32); cw=446; ch=cw*272/470
for i in range(6): cx=(286.5,774)[i%2]; cy=(373,794,1215)[i//2]; W(f'm{i}.jpg',net(g[round(cy-ch/2):round(cy+ch/2),round(cx-cw/2):round(cx+cw/2)]))
print('mon',round(time.time()-T))
