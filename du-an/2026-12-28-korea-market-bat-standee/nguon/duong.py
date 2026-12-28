import json,glob,io,os
import uharfbuzz as hb, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image,ImageDraw,ImageFilter
N='../menu/npm/node_modules/'; ca={}
def tai(p):
    f=TTFont(p); f.flavor=None; b=io.BytesIO(); f.save(b); face=hb.Face(b.getvalue()); return f,face
def phong(q):
    f=q['f']; w=int(f[:3])
    if 'Arv' in f: p,v=[N+'@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2'],{'wght':900,'wdth':62.5 if q['st']=='extra-condensed' else 87.5}
    elif 'Mont' in f: p,v=['../fonts/montserrat.ttf'],{'wght':w}
    elif 'Pac' in f: p,v=['../fonts/pacifico.ttf'],{}
    else: p,v=sorted(glob.glob(N+f'@fontsource/noto-sans-kr/files/noto-sans-kr-*-{w}-normal*.woff2')),{}
    return p,v
kr={}
def chon(ps,ch):
    for p in ps:
        if p not in ca:
            t=TTFont(p,lazy=True); ca[p]=[None,set(t.getBestCmap())]
        if ord(ch) in ca[p][1]:
            if ca[p][0] is None: ca[p][0]=tai(p)
            return p
    raise Exception('thieu chu '+ch)
def net(q):
    ps,v=phong(q); runs=[]
    for c in q['t']:
        p=chon(ps,c) if len(ps)>1 else ps[0]
        if len(ps)==1: chon(ps,c)
        if runs and runs[-1][0]==p: runs[-1][1]+=c
        else: runs.append([p,c])
    out=pathops.Path(); x=0
    for p,t in runs:
        tt,face=ca[p][0]; font=hb.Font(face); up=face.upem
        if v: font.set_variations(v)
        b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font,b,{'liga':False,'clig':False} if q['ls'] else {})
        for i,pos in zip(b.glyph_infos,b.glyph_positions):
            s=100/up; dp=pathops.Path(); font.draw_glyph_with_pen(i.codepoint,dp.getPen())
            k=q['k']*s; dp.draw(TransformPen(out.getPen(),(k,0,0,-k,q['ox']+(x+pos.x_offset*s)*q['k'],q['oy']-pos.y_offset*k)))
            x+=pos.x_advance*s+q['ls']+(q['ws'] if t[i.cluster]==' ' else 0)
    out.simplify(fix_winding=True); return out
def dich(p,dy):
    o=pathops.Path(); p.draw(TransformPen(o.getPen(),(1,0,0,1,0,dy))); return o
def quet(p,d):   # khoi day: quet theo chieu xuong
    parts=[p,dich(p,d)]
    for ct in p.contours:
        a=None; st=None
        for vb,pt in ct.segments:
            if vb=='moveTo': a=st=pt[0]; continue
            if vb in('closePath','endPath'): pt=(st,); vb='lineTo'
            if vb=='lineTo' and abs(pt[0][0]-a[0])<1e-6: a=pt[-1]; continue
            segs=[pt]
            if vb=='qCurveTo' and len(pt)>2:
                from fontTools.pens.basePen import decomposeQuadraticSegment as dq
                segs=dq(pt)
            for g in segs:
                o=pathops.Path(); P=o.getPen(); D=lambda z:(z[0],z[1]+d); P.moveTo(a); getattr(P,vb)(*g); P.lineTo(D(g[-1])); getattr(P,vb)(*([D(z) for z in g[:-1][::-1]]+[D(a)])); P.closePath(); o.simplify(fix_winding=True); parts.append(o); a=g[-1]
    r=pathops.Path(); pathops.union([p for p in parts],r.getPen()) if False else None
    r=parts[0]
    for o in parts[1:]: r=pathops.op(r,o,pathops.PathOp.UNION)
    return r
def day(p,w):
    s=pathops.Path(p); s.stroke(w,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4); s.convertConicsToQuads(); return pathops.op(p,s,pathops.PathOp.UNION)
def svg(p):
    s=SVGPathPen(None,ntos=lambda v:f'{v:.3f}'.rstrip('0').rstrip('.')); p.draw(s); return s.getCommands()
GH=json.load(open('gh.json')); O=[]; lech=0
for n,q in enumerate(GH):
    m=net(q); b=m.bounds; e=max(abs(b[0]-q['x']),abs(b[1]-q['y']),abs(b[2]-q['x']-q['w']),abs(b[3]-q['y']-q['h'])); lech=max(lech,e)
    if e>.8: print('lech',q['t'],round(e,2))
    r={'mat':svg(m)}; ng=day(m,q['vien']) if q['vien'] else m
    if q['vien']: r['vien']=svg(ng)
    if q['d']: r['ext']=svg(quet(ng,q['d']))
    if q['bong']:
        import re; z=2; x0,y0,x1,y1=b[0]-30,b[1]-30,b[2]+40,b[3]+80; im=Image.new('L',(int((x1-x0)*z),int((y1-y0)*z)),0)
    O.append((r,q,ng,b))
json.dump(None,open('/dev/null','w'))
print('chu',len(GH),'lech lon nhat',round(lech,2),'mm')
import cv2,numpy as np
def ve(p,x0,y0,W,H,z):
    from fontTools.pens.recordingPen import RecordingPen
    im=np.zeros((H,W),np.uint8); cs=[]
    for ct in p.contours:
        pts=[]
        for vb,pt in ct.segments:
            if vb in('moveTo','lineTo'): pts.append(pt[0])
            elif vb=='qCurveTo':
                from fontTools.pens.basePen import decomposeQuadraticSegment as dq
                for c,e in (dq(pt) if len(pt)>1 else [(pt[0],pt[0])]):
                    a=pts[-1]; pts+=[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*e[1]) for t in(.25,.5,.75,1)]
            elif vb=='curveTo':
                a=pts[-1]; c,d,e=pt; pts+=[tuple((1-t)**3*a[i]+3*t*(1-t)**2*c[i]+3*t*t*(1-t)*d[i]+t**3*e[i] for i in(0,1)) for t in(.25,.5,.75,1)]
        cs.append(np.array([[(x-x0)*z,(y-y0)*z] for x,y in pts],np.int32))
    cv2.fillPoly(im,cs,255); return im
out=[]
for n,(r,q,ng,b) in enumerate(O):
    if q['bong']:
        x0,y0=b[0]-30,b[1]-30; w,h=int(b[2]-b[0]+90),int(b[3]-b[1]+120); z=2; k=q['d']
        a=ve(ng,x0-k*.6,y0-k*1.6,w*z,h*z,z); a=cv2.GaussianBlur(a,(0,0),5*z); im=np.zeros((h*z,w*z,4),np.uint8); im[...,0]=58; im[...,2]=4; im[...,3]=a; Image.fromarray(im).save(f'bong{n}.png'); r['bong']=[f'bong{n}.png',x0,y0,w,h]
    out.append(r)
open('p.js','w').write('window.P='+json.dumps(out))
