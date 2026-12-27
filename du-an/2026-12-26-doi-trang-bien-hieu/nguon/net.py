import numpy as np,sys
from scipy.interpolate import CubicSpline,PchipInterpolator
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from shapely import affinity as af
ADD=9.5
S={}
S['B']=[[(301,110,52),(146,418,50)],
[(128,232,30),(108,212,50),(110,180,48),(135,143,42),(182,107,36),(250,79,32),(330,66,28),(396,79,34),(428,122,52),(414,170,54),(372,212,44),(316,235,32),(255,241,30)],
[(262,241,30),(330,243,32),(380,262,46),(398,305,56),(382,355,54),(338,405,48),(272,446,38),(200,468,35),(140,471,40),(86,452,44),(65,418,44),(78,391,36),(96,390,22)]]
S['a']=[[(588,262,30),(548,254,30),(508,277,36),(473,325,44),(460,368,44),(474,391,38),(505,374,28),(545,335,26),(575,290,24)],
[(596,264,42),(561,348,42),(554,382,42),(570,392,36),(597,378,28),(632,350,24),(672,300,6)]]
S['k']=[[(760,119,48),(645,386,46)],
[(690,300,22),(709,266,18),(742,243,20),(777,242,28),(789,264,34),(770,293,28),(736,309,22),(698,310,20)],
[(708,310,40),(718,350,42),(736,381,40),(762,390,34),(792,373,26),(850,316,6)]]
E=[(858,328,18),(905,311,22),(940,282,28),(943,252,32),(921,239,24),(881,255,30),(851,300,44),(836,345,48),(845,378,44),(873,392,34),(910,384,30),(950,351,28),(985,308,25)]
S['e1']=[E+[(1008,268,24),(1016,240,28)]]
S['r']=[[(1020,213,46),(1012,238,36),(1030,256,34),(1064,258,36)],
[(1068,263,42),(1031,345,48),(1024,376,46),(1040,386,36),(1068,372,28),(1102,340,24),(1146,290,6)]]
S['y']=[[(1158,254,44),(1122,342,46),(1122,372,44),(1145,384,40),(1180,364,30),(1226,315,6)],
[(1251,254,44),(1215,342,46),(1182,430,44),(1150,503,44),(1108,557,40),(1064,575,38),(1041,548,38),(1054,502,32),(1092,459,26),(1142,420,24),(1200,382,24),(1248,348,24),(1294,314,18)]]
S['va']=[[(1602,366,12),(1568,379,30),(1531,362,38),(1500,330,42),(1447,254,40),(1431,205,34),(1444,165,32),(1484,132,24),(1514,151,28),(1504,189,25),(1464,223,22),(1405,270,28),(1368,322,46),(1376,366,44),(1410,381,32),(1456,374,24),(1500,350,22),(1534,309,22),(1562,254,24)],
[(1543,249,16),(1590,249,16)]]
S['C']=[[(1916,182,30),(1950,166,44),(1980,118,46),(1967,70,42),(1925,56,32),(1870,72,42),(1800,127,60),(1745,208,74),(1716,300,78),(1732,365,68),(1772,401,48),(1822,406,36),(1880,386,30),(1938,346,26),(1990,296,6)]]
S['o']=[[(2050,244,26),(2003,271,38),(1973,325,44),(1975,375,42),(2000,391,32),(2040,369,30),(2072,325,28),(2085,280,26),(2076,250,24),(2050,244,26)],
[(2006,268,8),(2030,302,16),(2060,323,18),(2098,328,22),(2140,312,22),(2165,285,22)]]
f=[(2283,97,30),(2262,120,56),(2230,170,74),(2192,238,66),(2150,325,48),(2122,405,42),(2104,472,40),(2113,508,40),(2140,493,34),(2164,444,30),(2179,392,28),(2186,345,28)]
S['f1']=[f]; S['f2']=[[(x+120,y+3,w) for x,y,w in f]]
S['ngang']=[[(2150,328,20),(2230,330,20),(2350,332,20)]]
sh=lambda dx,dy,q:[(x+dx,y+dy,w) for x,y,w in q]
S['e2']=[sh(1530,7,E[:-1]+[(990,302,8)])]; S['e3']=[sh(1672,7,E[:-1])+[(2650,325,20),(2656,314,16)]]
S['luon']=[[(248,581,12),(330,574,16),(520,543,24),(760,501,29),(1000,474,30),(1240,466,30),(1450,465,30),(1650,481,30),(1850,519,30),(2050,563,29),(2200,582,28),(2330,573,25),(2440,543,20),(2530,506,14),(2582,481,11)]]
def vuot(P,sm):
    """duong tam: duong cong muot nhat (it doi do cong nhat) di gan cac diem"""
    from scipy.sparse import diags,identity,csr_matrix
    from scipy.sparse.linalg import spsolve
    cl=np.allclose(P[0],P[-1]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; h=3.0; n=int(s[-1]/h)+1; t=np.linspace(0,s[-1],n); out=[]
    for rep in range(2):
        if rep: # tham so theo do dai that
            c=np.c_[out[0],out[1]]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; j=[int(np.argmin(np.hypot(*(c-p[:2]).T)+.15*abs(t-ss)*0+np.where(abs(t-ss)<60,0,1e6))) for p,ss in zip(P,s)]; j[0]=0; j[-1]=n-1; s=np.maximum.accumulate(L[j]+np.arange(len(j))*1e-3); t=np.linspace(0,s[-1],n)
        i0=np.clip(np.searchsorted(t,s)-1,0,n-2); f=(s-t[i0])/(t[1]-t[0]); m=len(P); A=csr_matrix((np.r_[1-f,f],(np.r_[np.arange(m),np.arange(m)],np.r_[i0,i0+1])),shape=(m,n)); W=np.ones(m); W[[0,-1]]=6
        D3=diags([-1.,3.,-3.,1.],[0,1,2,3],shape=(n-3,n)); D2=diags([1.,-2.,1.],[0,1,2],shape=(n-2,n)); h_=t[1]-t[0]; K=(D3.T@D3)*(sm**6/h_**5)*1e-0/ (100.)+(D2.T@D2)*1e-2/h_**3*sm**3/1000
        if cl: 
            C=csr_matrix((np.array([1,-1,1,-1,-1,1])*30.,([0,0,1,1,1,1],[0,n-1,1,0,n-1,n-2])),shape=(2,n)); K=K+C.T@C
        out=[spsolve((A.T@diags(W)@A+K).tocsc(),A.T@(W*P[:,q])) for q in(0,1)]
    w=PchipInterpolator(s,P[:,2])(t); from scipy.ndimage import gaussian_filter1d; w=gaussian_filter1d(w,6,mode='nearest')
    tt=np.linspace(0,1,n*3); u=np.linspace(0,1,n); return np.c_[CubicSpline(u,out[0])(tt),CubicSpline(u,out[1])(tt),np.interp(tt,u,w)]
MU=16.
def quet(P,add,muot=None):
    muot=muot or MU
    P=np.array(P,float); 
    if len(P)==2: 
        u=np.linspace(0,1,120)[:,None]; q=P[0]+(P[1]-P[0])*u
    else:
        q=vuot(P,muot)
    r=(q[:,2]+add)/2; c=[Point(x,y).buffer(k,quad_segs=32) for (x,y,_),k in zip(q,r)]
    return unary_union([a.union(b).convex_hull for a,b in zip(c,c[1:])])
def don(F,r=2.2):
    F=F.buffer(r,quad_segs=24).buffer(-r,quad_segs=24)
    return unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>450]) for p in (F.geoms if hasattr(F,'geoms') else [F])])
def tao(add=ADD): 
    P={k:unary_union([quet(q,add if k!='luon' else add*.8) for q in v]) for k,v in S.items()}; return P,don(unary_union(list(P.values())))
if __name__=='__main__':
    P,F=tao(); from luoi import ve
    print(F.bounds,F.geom_type)
    ve('M2.png',1780,30,2700,640,F,(0,0,0)); ve('M1.png',30,30,1330,640,F,(0,0,0)); 
    d=''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords)+'Z' for p in (F.geoms if hasattr(F,'geoms') else [F]) for r in [p.exterior,*p.interiors])
    open('net.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='1900' height='450' viewBox='0 0 2700 640'><rect width='2700' height='640' fill='#fff'/><path d='{d}' fill-rule='evenodd'/></svg>")
