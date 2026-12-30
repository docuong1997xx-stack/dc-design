import json,sys,os,pathops
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.transformPen import TransformPen
T=sys.argv[1]; V='../dt79/node_modules/@fontsource-variable/'; F_='../thap/node_modules/@fontsource/'
D={'Se':(V+'noto-serif/files/noto-serif-%s-wght-normal.woff2',1),'SeI':(V+'noto-serif/files/noto-serif-%s-wght-italic.woff2',1),'Sa':(V+'noto-sans/files/noto-sans-%s-wght-normal.woff2',1),'Sr':(F_+'sriracha/files/sriracha-%s-400-normal.woff2',0),'Ba':(F_+'baloo-2/files/baloo-2-%s-800-normal.woff2',0)}
C={}
def phong(f,w,s):
    k=(f,w,s)
    if k not in C:
        t=TTFont(D[f][0]%s); 
        if D[f][1]: t=iv(t,{'wght':w,**{a.axisTag:a.defaultValue for a in t['fvar'].axes if a.axisTag!='wght'}})
        C[k]=(t.getGlyphSet(),t.getBestCmap(),t['head'].unitsPerEm)
    return C[k]
o=[]; Q=[]; J=json.load(open(f'{T}-chu.json'))
for t in J:
    A=pathops.Path()
    for ch,(x,y,_) in zip(t['s'],t['P']):
        if ch==' ': continue
        for s in('latin','vietnamese'):
            g,c,u=phong(t['f'],t['w'],s)
            if ord(ch) in c: break
        else: raise SystemExit('thieu '+ch)
        k=t['z']/u; q=pathops.Path(); g[c[ord(ch)]].draw(TransformPen(q.getPen(glyphSet=g),(k*t['sx'],0,0,-k,x,y))); q.simplify(fix_winding=True)
        if t['sw']: r=pathops.Path(q); r.stroke(t['sw'],pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4); r.convertConicsToQuads(.02); q=pathops.op(q,r,pathops.PathOp.UNION)
        A=pathops.op(A,q,pathops.PathOp.UNION)
    Q.append(A)
# cac lop bong giong nhau xep chong: gop thanh mot khoi dac (de rieng se bi rong thanh soc)
import re
def dich(t): m=re.fullmatch(r'translate\(([-\d.e]+)[ ,]+([-\d.e]+)\)',t['t']); return (float(m[1]),float(m[2])) if m else None
i=0
while i<len(J):
    j=i+1
    while j<len(J) and dich(J[i]) and dich(J[j]) and all(J[j][k]==J[i][k] for k in('s','m','sw','z')): j+=1
    if j-i>1:
        a=dich(J[i])
        for k in range(i+1,j):
            b=dich(J[k]); q=pathops.Path(); Q[k].draw(TransformPen(q.getPen(),(1,0,0,1,b[0]-a[0],b[1]-a[1]))); Q[i]=pathops.op(Q[i],q,pathops.PathOp.UNION); Q[k]=pathops.Path()
        print('gop',j-i,'lop',J[i]['s'])
    i=j
for A in Q:
    d=''
    for v,p in A.segments:
        f=lambda q:'%.3f %.3f'%tuple(q)
        if v=='moveTo': d+='M'+f(p[0])
        elif v=='lineTo': d+='L'+f(p[0])
        elif v=='curveTo': d+='C'+' '.join(map(f,p))
        elif v=='qCurveTo':
            for i in range(len(p)-2): e=((p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2); d+='Q'+f(p[i])+' '+f(e)
            d+='Q'+f(p[-2])+' '+f(p[-1])
        else: d+='Z'
    o.append(d)
json.dump(o,open(f'{T}-net.json','w')); print(T,len(o),'dong chu')
