"""Dat chu trung khit voi chu tren anh mau: do muc in that cua tung dong roi tinh co chu, gian chu, chan chu."""
import cv2,numpy as np,functools
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.boundsPen import BoundsPen
R='/tmp/claude-0/s/706593541384/scratchpad/dt79/node_modules/@fontsource-variable'
D={'Se':('noto-serif','normal'),'SeI':('noto-serif','italic'),'Sa':('noto-sans','normal')}
@functools.lru_cache(None)
def fo(f,w):
    d,i=D[f]; r=[]
    for s in('latin','vietnamese'):
        t=TTFont(f'{R}/{d}/files/{d}-{s}-wght-{i}.woff2'); r.append(iv(t,{'wght':w}))
    return r
@functools.lru_cache(None)
def muc(t,f,w):
    x=0; B=[]
    for c in t:
        F=next(z for z in fo(f,w) if ord(c) in z.getBestCmap()); n=F.getBestCmap()[ord(c)]; u=F['head'].unitsPerEm; p=BoundsPen(F.getGlyphSet()); F.getGlyphSet()[n].draw(p)
        if p.bounds: B.append((x+p.bounds[0]/u,x+p.bounds[2]/u,p.bounds[1]/u,p.bounds[3]/u))
        x+=F['hmtx'][n][0]/u
    B=np.array(B); return B[0,0],B[-1,1],B[:,2].min(),B[:,3].max()
def do(g,y0,y1,x0,x1,ng):
    L=g[y0:y1,x0:x1].max(2)>ng; ys=np.where(L.sum(1)>0)[0]; xs=np.where(L.sum(0)>0)[0]; return x0+xs[0],x0+xs[-1]+1,y0+ys[0],y0+ys[-1]+1
def dat(t,f,w,o):   # o: khung muc tren anh -> (x bat dau, chan chu, co chu, gian chu)
    a,b,c,d=muc(t,f,w); s=(o[3]-o[2])/(d-c); return o[0]-a*s,o[3]+c*s,s,((o[1]-o[0])-(b-a)*s)/(len(t)-1)
def css(goc=R):
    U=(('latin','U+0000-00FF,U+2000-206F'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9'))
    return ''.join(f"@font-face{{font-family:{n};src:url({goc}/{d}/files/{d}-{s}-wght-{i}.woff2);font-weight:100 900;unicode-range:{u}}}" for n,(d,i) in D.items() for s,u in U)
