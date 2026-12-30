"""Chuyen mau (tren xuong) bang nhieu lop dac chong nhau, khong ho khe: Corel nao cung mo dung."""
import pathops
from fontTools.svgLib.path import parse_path
def hinh(d): p=pathops.Path(); parse_path(d,p.getPen()); p.simplify(fix_winding=True); return p
def chuoi(A):
    d=''; f=lambda q:'%.3f %.3f'%tuple(q)
    for v,p in A.segments:
        if v=='moveTo': d+='M'+f(p[0])
        elif v=='lineTo': d+='L'+f(p[0])
        elif v=='curveTo': d+='C'+' '.join(map(f,p))
        elif v=='qCurveTo' and p[-1] is None:   # vong kin toan diem dieu khien
            p=p[:-1]; g_=lambda i:((p[i][0]+p[(i+1)%len(p)][0])/2,(p[i][1]+p[(i+1)%len(p)][1])/2); d+='M'+f(g_(-1)); d+=''.join('Q'+f(p[i])+' '+f(g_(i)) for i in range(len(p)))
        elif v=='qCurveTo':
            for i in range(len(p)-2): e=((p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2); d+='Q'+f(p[i])+' '+f(e)
            d+='Q'+f(p[-2])+' '+f(p[-1])
        else: d+='Z'
    return d
def mau(st,t):
    t=min(1,max(0,t)); i=max(k for k in range(len(st)-1) if st[k][0]<=t); a,b=st[i],st[i+1]; u=(t-a[0])/(b[0]-a[0]); h=lambda c:[int(c[j:j+2],16) for j in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(p+(q-p)*u) for p,q in zip(h(a[1]),h(b[1])))
def lat(A,st,y,cao,n=18):   # A: hinh; st: moc mau; y,cao: khoang chuyen mau
    if isinstance(A,str): A=hinh(A)
    x0,y0,x1,y1=A.bounds; r=[]
    for i in range(n):
        a=y0+(y1-y0)*i/n; b=y0+(y1-y0)*(i+1)/n; c=mau(st,((a+b)/2-y)/cao)
        if i: h=pathops.Path(); p=h.getPen(); p.moveTo((x0-5,a)); p.lineTo((x1+5,a)); p.lineTo((x1+5,y1+5)); p.lineTo((x0-5,y1+5)); p.closePath(); q=pathops.op(A,h,pathops.PathOp.INTERSECTION)
        else: q=A
        r.append([chuoi(q),c])
    return r
