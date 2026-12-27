"""EXR tuyen tinh -> PNG: them quang sang (bloom) cho ban dem, nen vung sang nhe"""
import sys,numpy as np,subprocess
from PIL import Image,ImageFilter
import OpenEXR
def load(f):
    p=OpenEXR.File(f).channels(); k='RGBA' if 'RGBA' in p else 'RGB'; return np.array(p[k].pixels)[:,:,:3].astype(np.float32)
def blur(a,s):
    from scipy.ndimage import gaussian_filter
    return np.stack([gaussian_filter(a[:,:,i],s) for i in range(3)],2)
def go(f,o,night,scale=1.0,k=1.0):
    a=load(f); w=a.shape[1]
    if night:
        L=a.max(2,keepdims=True); br=np.minimum(a,1.6)*np.clip((L-.75)/.35,0,1); u=w/2560*scale
        a=a+k*(.07*blur(br,7*u)+.09*blur(br,22*u)+.08*blur(br,60*u))
    t=.80; a=np.where(a>t,t+(1-t)*(1-np.exp(-(a-t)/(1-t))),a)   # vai sang mem
    s=np.where(a<=.0031308,a*12.92,1.055*np.power(np.clip(a,1e-9,None),1/2.4)-.055)
    Image.fromarray((np.clip(s,0,1)*255+.5).astype(np.uint8)).save(o)
if __name__=='__main__': go(sys.argv[1],sys.argv[2],sys.argv[3]=='dem',float(sys.argv[4]) if len(sys.argv)>4 else 1)
