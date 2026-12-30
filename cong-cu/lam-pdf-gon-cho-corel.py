"""PDF -> PDF phang cho CorelDRAW: khong lop cat, khong trong suot, chu gop theo dong, net vun thanh duong cong"""
import pymupdf,io,sys,math,zlib,numpy as np
from PIL import Image
import pathops
from collections import Counter
V=lambda p:np.array([p.x,p.y])
def subs(items):
    S=[];cur=None
    def new(a): S.append([a,[]]); return S[-1]
    for i in items:
        if i[0] in 'lc':
            P=[V(q) for q in i[1:]]
            if cur is None or np.abs(P[0]-cur).max()>1e-3: new(P[0])
            S[-1][1].append(tuple(P[1:])); cur=P[-1]
        else:
            if i[0]=='re': r=i[1]; Q=[(r.x0,r.y0),(r.x1,r.y0),(r.x1,r.y1),(r.x0,r.y1)]; Q=Q if (len(i)<3 or i[2]>0) else Q[::-1]
            else: q=i[1]; Q=[(p.x,p.y) for p in(q.ul,q.ur,q.lr,q.ll)]
            Q=[np.array(x,float) for x in Q]; s=new(Q[0]); s[1]+=[(x,) for x in Q[1:]]; cur=None
    return S
import cv2
def muot(s,tol):   # bot diem thua, lech khong qua tol, giu nguyen dinh nhon
    if len(s[1])<60 or sum(len(x)==1 for x in s[1])<.8*len(s[1]): return s
    P=np.array([s[0]]+[x[-1] for x in s[1]]); k=1e5/np.abs(P).max(); q=cv2.approxPolyDP((P).astype(np.float32).reshape(-1,1,2),tol,True)[:,0,:].astype(float)
    return [q[0],[(v,) for v in q[1:]]]
def topath(S):
    p=pathops.Path(); 
    for a,L in S:
        p.moveTo(*a)
        for x in L: p.lineTo(*x[0]) if len(x)==1 else p.cubicTo(*[float(v) for q in x for v in q])
        p.close()
    return p
def frompath(p):
    S=[];
    for v,pts in p.segments:
        P=[np.array(q,float) for q in pts]
        if v=='moveTo': S.append([P[0],[]])
        elif v=='lineTo': S[-1][1].append((P[0],))
        elif v=='curveTo': S[-1][1].append(tuple(P))
        elif v=='qCurveTo':
            c=S[-1][1][-1][-1] if S[-1][1] else S[-1][0]
            on=[(P[k]+P[k+1])/2 for k in range(len(P)-2)]+[P[-1]]
            for q,e in zip(P[:-1],on): S[-1][1].append((c+2/3*(q-c),e+2/3*(q-e),e)); c=e
    return S
def bb(S): A=np.array([S_[0] for S_ in S]+[q for S_ in S for x in S_[1] for q in x]); return np.r_[A.min(0),A.max(0)]
def lam(src,dst,dpi,khung=None):   # khung: o cua tung anh (pt), gop cac manh anh lam mot
    d=pymupdf.open(src); objs=[None,None]; kids=[]; tk=[]
    add=lambda b:(objs.append(b),len(objs))[1]
    for pg in d:
        W,H=pg.rect.width,pg.rect.height; D=pg.get_drawings(extended=True); tb=pg.trimbox; mb=pg.rect
        # hinh: vi tri trong thu tu ve + vung cat
        lg=pg.get_bboxlog(); imgs=[]; k=0; clips=[]; seq=[]
        cp=[]; 
        for x in D:
            while cp and cp[-1][0]>=x.get('level',0): cp.pop()
            if x['type']=='clip': cp.append((x['level'],x.get('scissor'),x['items'],x.get('even_odd')))
            elif x['type']=='fs': seq+=[(dict(x,type='f'),list(cp)),(dict(x,type='s'),list(cp))]   # to + vien tach lam hai
            elif x['type']!='group': seq.append((x,list(cp)))
        n=0
        for t,r in lg:
            if t in('fill-path','stroke-path'): n+=1
            elif t=='fill-image': imgs.append((n,pymupdf.Rect(r)&pg.rect))
        if khung: imgs=[(min(k for k,r in imgs if (r&K).get_area()>1),K) for K in map(pymupdf.Rect,khung)]
        assert n==len(seq),(n,len(seq))
        E=[]   # (loai, mau, luat, S, do day)
        def dat(k):
            for z,r in imgs:
                if z!=k: continue
                # khung cat cua hinh: lop cat nho nhat chua hinh
                c=[] if khung else [q['scissor'] for q in D if q['type']=='clip' and q.get('scissor') and abs((q['scissor']&r).get_area()-q['scissor'].get_area())<.02*q['scissor'].get_area() and q['scissor'].get_area()>.25*r.get_area()]
                R=min(c,key=lambda q:q.get_area()) if c else r; R=R&r&pg.rect
                m=dpi/72; ir=pymupdf.IRect(math.floor(R.x0*m),math.floor(R.y0*m),math.floor(R.x1*m) if R.x1>W-.05 else math.ceil(R.x1*m),math.floor(R.y1*m) if R.y1>H-.05 else math.ceil(R.y1*m)); px=pg.get_pixmap(matrix=pymupdf.Matrix(m,m),clip=pymupdf.Rect(ir.x0/m,ir.y0/m,ir.x1/m,ir.y1/m)); im=Image.frombytes('RGB',(px.w,px.h),px.samples)
                b=io.BytesIO(); im.save(b,'JPEG',quality=93 if dpi>300 else 87,subsampling=0 if dpi>300 else 2,optimize=True); E.append(('i',b.getvalue(),im.size,(px.x/m,px.y/m,(px.x+px.w)/m,(px.y+px.h)/m),None))
        for k,(x,cl) in enumerate(seq):
            dat(k); S=subs(x['items']); 
            if khung: S=[[np.clip(s[0],0,(W,H)),[tuple(np.clip(q,0,(W,H)) for q in z) for z in s[1]]] for s in S]   # khong tran ra ngoai trang
            if not S: continue
            if x.get('fill_opacity') not in(None,1) or x.get('stroke_opacity') not in(None,1): tk.append(('mo',x.get('fill_opacity'),x.get('stroke_opacity')))
            if 'f' in x['type']:
                b=bb(S); big=max(b[2]-b[0],b[3]-b[1]); S=[muot(s,big*.00025) for s in S]; eo=bool(x.get('even_odd'))
                for lv,sc,it,ceo in cl:
                    if sc is None: continue
                    if len(it)==1 and it[0][0]=='re' or not it:
                        if sc.x0<=b[0]+.05 and sc.y0<=b[1]+.05 and sc.x1>=b[2]-.05 and sc.y1>=b[3]-.05: continue
                        cs=[[np.array([sc.x0,sc.y0]),[(np.array([sc.x1,sc.y0]),),(np.array([sc.x1,sc.y1]),),(np.array([sc.x0,sc.y1]),)]]]
                    else: cs=subs(it)
                    A,B=topath(S),topath(cs); A.fillType=pathops.FillType.EVEN_ODD if eo else pathops.FillType.WINDING; r=pathops.op(A,B,pathops.PathOp.INTERSECTION); S=frompath(r); eo=r.fillType==pathops.FillType.EVEN_ODD; tk.append(('cat',))
                    if not S: break
                if not S: continue
                c=tuple(round(v,4) for v in x['fill']); b=bb(S); h=b[3]-b[1]
                if E and E[-1][0]=='f' and E[-1][1]==c and E[-1][2]==eo:
                    o=E[-1][4]; ov=min(o[3],b[3])-max(o[1],b[1]); hm=max(min(o[3]-o[1],h),1e-6); gap=max(b[0]-o[2],o[0]-b[2])
                    if h<H*.25 and gap<1.6*max(h,o[3]-o[1]) and gap>-1.2*max(h,o[3]-o[1]) and (ov>.0 or -ov<.6*max(h,o[3]-o[1])) and (b[2]-b[0])<W*.5:
                        E[-1][3].extend(S); E[-1]=E[-1][:4]+(np.r_[np.minimum(o[:2],b[:2]),np.maximum(o[2:],b[2:])],); continue
                E.append(('f',c,eo,S,b))
            if 's' in x['type']:
                c=tuple(round(v,4) for v in x['color']); w=round(x['width'],3); cp_=bool(x.get('closePath'))
                if E and E[-1][0]=='s' and E[-1][1]==c and E[-1][2]==(w,cp_) and len(S)==1 and len(S[0][1])==1: E[-1][3].extend(S)
                else: E.append(('s',c,(w,cp_),S,None))
        dat(len(seq))
        f=lambda v:('%.3f'%v).rstrip('0').rstrip('.') if '.' in '%.3f'%v else '%d'%v
        Z=lambda q:f(q[0])+' '+f(H-q[1]); out=[]; xo=[]
        for e in E:
            if e[0]=='i':
                n=add(b'<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length %d>>stream\n'%(*e[2],len(e[1]))+e[1]+b'\nendstream'); xo.append(n); x0,y0,x1,y1=e[3]; out.append(f'q {f(x1-x0)} 0 0 {f(y1-y0)} {f(x0)} {f(H-y1)} cm /I{n} Do Q'); continue
            out.append(' '.join(f(v) for v in e[1])+(' rg' if e[0]=='f' else ' RG'))
            if e[0]=='s': out.append(f(e[2][0])+' w 1 J 1 j')
            for a,L in e[3]:
                out.append(Z(a)+' m'); out+=[Z(x[0])+' l' if len(x)==1 else ' '.join(map(Z,x))+' c' for x in L]
                if e[0]=='f' or e[2][1]: out.append('h')
            out.append(('f*' if e[2] else 'f') if e[0]=='f' else 'S')
        st=zlib.compress('\n'.join(out).encode(),9); cn=add(b'<</Filter/FlateDecode/Length %d>>stream\n'%len(st)+st+b'\nendstream')
        bx=lambda r:'[%s]'%' '.join(f(v) for v in(r[0],r[1],r[2],r[3])); X=' '.join(f'/I{n} {n} 0 R' for n in xo); mx=(W-tb.width)/2; my=(H-tb.height)/2
        kids.append(add(f'<</Type/Page/Parent 2 0 R/MediaBox{bx((0,0,W,H))}/TrimBox{bx((mx,my,W-mx,H-my))}/Resources<</XObject<<{X}>>>>/Contents {cn} 0 R>>'.encode()))
        print(' trang',pg.number,'vat',len(E),dict(Counter(e[0] for e in E)),'doan',sum(len(s[1]) for e in E if e[0]!='i' for s in e[3]),dict(Counter(tk)))
    objs[0]=b'<</Type/Catalog/Pages 2 0 R>>'; objs[1]=f'<</Type/Pages/Kids[{" ".join(f"{k} 0 R" for k in kids)}]/Count {len(kids)}>>'.encode()
    o=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); off=[]
    for i,b in enumerate(objs,1): off.append(len(o)); o+=b'%d 0 obj\n'%i+b+b'\nendobj\n'
    x=len(o); o+=b'xref\n0 %d\n0000000000 65535 f \n'%(len(objs)+1)+b''.join(b'%010d 00000 n \n'%v for v in off)+b'trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n'%(len(objs)+1,x); open(dst,'wb').write(o)
    a,b=pymupdf.open(src),pymupdf.open(dst)
    for i in range(len(a)):
        z=2400/a[i].rect.width; f_=lambda p:np.frombuffer((q:=p.get_pixmap(matrix=pymupdf.Matrix(z,z))).samples,np.uint8).reshape(q.h,q.w,3).astype(int)
        A,B=f_(a[i]),f_(b[i]); hh,ww=min(len(A),len(B)),min(A.shape[1],B.shape[1]); A,B=A[:hh,:ww],B[:hh,:ww]; e=np.abs(A-B).max(2); print('  so: lech TB %.2f, diem lech >90: %d'%(e.mean(),(e>90).sum()),[round(v/72*25.4,1) for v in b[i].rect[2:]]); Image.fromarray(B.astype(np.uint8)).save(f'{dst[:-4]}-{i}.png'); Image.fromarray(np.where(e>90,0,255).astype(np.uint8)).save(f'{dst[:-4]}-{i}-l.png')
if __name__=='__main__': lam(sys.argv[1],sys.argv[2],float(sys.argv[3]))
