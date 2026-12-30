import os,cv2,numpy as np
from sr import net
def lay():
    os.chdir('../thap'); s=open('nen.py').read(); s=s[:s.index('o=cv2.resize(o,(1800,3600)')]; d={}; exec(s,d); os.chdir('../net4'); return d['o']
cv2.imwrite('nen.jpg',net(lay()).astype(np.uint8),[1,93])
