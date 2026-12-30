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
o=[]
for t in json.load(open(f'{T}-chu.json')):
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
