import json,sys,os,re,pathops
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
from fontTools.pens.transformPen import TransformPen
T=sys.argv[1]; V='../dt79/node_modules/@fontsource-variable/'; F_='../thap/node_modules/@fontsource/'
D={'Se':(V+'noto-serif/files/noto-serif-%s-wght-normal.woff2',1),'SeI':(V+'noto-serif/files/noto-serif-%s-wght-italic.woff2',1),'Sa':(V+'noto-sans/files/noto-sans-%s-wght-normal.woff2',1),'Sr':(F_+'sriracha/files/sriracha-%s-400-normal.woff2',0),'Ma':(F_+'mali/files/mali-%s-700-normal.woff2',0),'Pp':(F_+'playpen-sans/files/playpen-sans-%s-800-normal.woff2',0),'Ba':(F_+'baloo-2/files/baloo-2-%s-800-normal.woff2',0)}
C={}
def phong(f,w,s):
    k=(f,w,s)
    if k not in C:
        t=TTFont(D[f][0]%s); 
        if D[f][1]: t=iv(t,{'wght':w,**{a.axisTag:a.defaultValue for a in t['fvar'].axes if a.axisTag!='wght'}})
        C[k]=(t.getGlyphSet(),t.getBestCmap(),t['head'].unitsPerEm)
    return C[k]
import io,uharfbuzz as hb
HB={}
def bien_the(f,w,chu):   # phong viet tay doi kieu chu theo chu dung canh (calt): lay dung kieu trinh duyet da ve trong anh mau
    if (f,w) not in HB: b=io.BytesIO(); t=TTFont(D[f][0]%'latin'); t.flavor=None; t.save(b); HB[f,w]=(hb.Font(hb.Face(b.getvalue())),t.getGlyphOrder())
    F,G=HB[f,w]; b=hb.Buffer(); b.add_str(chu); b.guess_segment_properties(); hb.shape(F,b,{}); return {i.cluster:G[i.codepoint] for i in b.glyph_infos}
GOC={'hoi Ít'}   # cum nay anh mau dung kieu chu goc. Cum moi thi chong len anh mau (cong-cu/chong-mau.py) roi chon
o=[]; Q=[]; J=json.load(open(f'{T}-chu.json'))
for t in J:
    A=pathops.Path()
    kieu=bien_the(t['f'],t['w'],t['s']) if t['f']=='Sr' and t['s'] not in GOC else {}
    ghepchu=bien_the(t['f'],t['w'],t['s']) if t['f'] in('Se','SeI','Sa') and 'fi' in t['s'] and not t.get('ls') else None   # chu ghep fi: mot net chung
    for n,(ch,(x,y,_)) in enumerate(zip(t['s'],t['P'])):
        if ch==' ': continue
        if ghepchu and n and t['s'][n-1]+ch=='fi' and n not in ghepchu: continue
        for s in('latin','vietnamese'):
            g,c,u=phong(t['f'],t['w'],s)
            if ord(ch) in c: break
        else: raise SystemExit('thieu '+ch)
        k=t['z']/u; q=pathops.Path(); ten=c[ord(ch)]; ten=kieu.get(n,ten) if s=='latin' else ten; ten=ghepchu[n] if ghepchu and t['s'][n:n+2]=='fi' and n+1 not in ghepchu else ten; g[ten].draw(TransformPen(q.getPen(glyphSet=g),(k*t['sx'],0,0,-k,x,y))); q.simplify(fix_winding=True)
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
from lat import lat
H=open(f'../{T}/xs.html').read(); g=re.search(r'id="v".*?</linearGradient>',H); DM=[(float('0'+a if a[0]=='.' else a),c) for a,c in re.findall(r'offset="([\d.]+)" stop-color="(#\w+)"',g[0])] if g else None
for t,A in zip(J,Q):
    if T[0]=='g' and t['m']=='url(#v)': o.append(lat(A,DM,t['bb'][0],t['bb'][1])); continue
    d=''
    for v,p in A.segments:
        f=lambda q:'%.3f %.3f'%tuple(q)
        if v=='moveTo': d+='M'+f(p[0])
        elif v=='lineTo': d+='L'+f(p[0])
        elif v=='curveTo': d+='C'+' '.join(map(f,p))
        elif v=='qCurveTo' and p[-1] is None:   # vong kin toan diem dieu khien
            p=p[:-1]; g_=lambda i:((p[i][0]+p[(i+1)%len(p)][0])/2,(p[i][1]+p[(i+1)%len(p)][1])/2); d+='M'+f(g_(-1)); d+=''.join('Q'+f(p[i])+' '+f(g_(i)) for i in range(len(p)))
        elif v=='qCurveTo':
            for i in range(len(p)-2): e=((p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2); d+='Q'+f(p[i])+' '+f(e)
            d+='Q'+f(p[-2])+' '+f(p[-1])
        else: d+='Z'
    o.append(d)
json.dump(o,open(f'{T}-net.json','w')); print(T,len(o),'dong chu')
