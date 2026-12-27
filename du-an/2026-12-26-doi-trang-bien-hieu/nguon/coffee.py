import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from shapely.geometry import Point
from shapely.ops import unary_union
SH=.35
def duong(nut,rong,ref,dx=0,dy=0):
    """nut: diem dau roi tung bo 3 (tay, tay, diem) trong he chu dung; rong: (doan.t, be day)"""
    n=np.array(nut,float); u=np.linspace(0,1,160)[:,None]; C=[];T=[]
    for i in range((len(n)-1)//3):
        b=n[3*i:3*i+4]; C.append(((1-u)**3*b[0]+3*(1-u)**2*u*b[1]+3*(1-u)*u*u*b[2]+u**3*b[3])[(i>0):]); T.append((i+u[:,0])[(i>0):])
    C=np.vstack(C); T=np.concatenate(T); L=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))]
    r=np.array(rong,float); s=np.linspace(0,L[-1],int(L[-1]/.8)); w=PchipInterpolator(np.interp(r[:,0],T,L),r[:,1])(s); w=gaussian_filter1d(w,22,mode='nearest')
    x,y=np.interp(s,L,C[:,0]),np.interp(s,L,C[:,1]); x=x-SH*(y-ref)+dx; y=y+dy
    d=[Point(a,b).buffer(c/2,quad_segs=48) for a,b,c in zip(x,y,w)]; return unary_union([p.union(q).convex_hull for p,q in zip(d,d[1:])])
def coffee():
    G={}
    G['C']=duong([(1907,192),(1929,182),(1945,156),(1945,121),(1945,87),(1918,65),(1878,65),(1802,65),(1738,152),(1738,258),(1738,350),(1790,414),(1862,414),(1932,414),(1986,364),(2020,300)],
        [(0,50),(.5,54),(1,55),(1.5,48),(2,42),(2.4,54),(2.75,72),(3,82),(3.3,86),(3.6,76),(4,50),(4.4,34),(5,20)],240)
    k=.56; cx,cy,rx,ry=2029,326,50,73
    G['o']=duong([(cx,cy-ry),(cx-rx*k,cy-ry),(cx-rx,cy-ry*k),(cx-rx,cy),(cx-rx,cy+ry*k),(cx-rx*k,cy+ry),(cx,cy+ry),(cx+rx*k,cy+ry),(cx+rx,cy+ry*k),(cx+rx,cy),(cx+rx,cy-ry*k),(cx+rx*k,cy-ry),(cx,cy-ry)],
        [(0,33),(.5,42),(1,50),(1.5,47),(2,37),(2.5,32),(3,34),(3.5,32),(4,33)],340)
    G['noi']=duong([(2020,262),(2006,290),(2032,327),(2088,328),(2124,329),(2146,341),(2184,341),(2260,341),(2320,341),(2408,341)],[(0,24),(.5,26),(1,30),(2,30),(3,30)],340)
    f=[(2132,338),(2176,304),(2212,240),(2212,178),(2212,128),(2204,97),(2186,97),(2164,97),(2147,146),(2147,215),(2145,290),(2147,350),(2149,420),(2151,484),(2162,518),(2183,518),(2203,518),(2212,488),(2212,446),(2212,398),(2199,358),(2160,338)]
    w=[(0,24),(.5,30),(1,36),(1.5,37),(2,32),(2.5,31),(3,35),(3.5,48),(4,52),(4.5,50),(5,41),(5.5,33),(6,30),(7,30)]
    G['f1']=duong(f,w,340); G['f2']=duong(f,w,340,124,0)
    e=[(858,341),(896,338),(921,312),(921,281),(921,262),(909,251),(890,251),(862,251),(843,288),(843,331),(843,373),(858,399),(887,399),(926,399),(960,364),(976,316)]
    we=[(0,29),(.6,30),(1,38),(1.5,38),(2,33),(2.5,42),(3,52),(3.5,53),(4,43),(4.4,29),(5,20)]
    G['e2']=duong(e,we,340,1542,6); G['e3']=duong(e,we,340,1682,8)
    return G
