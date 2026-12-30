"""Sua loi net xep chong bi rong thanh soc ngay trong PDF: gop cac lop giong nhau thanh mot khoi dac.
python3 cong-cu/gop-lop-chong.py vao.pdf ra.pdf   (can pymupdf, skia-pathops; PDF da lam phang bang lam-pdf-gon-cho-corel.py)"""
import sys,re,pymupdf,pathops
d=pymupdf.open(sys.argv[1]); N=0
def gop(m):
    global N
    subs=[]
    for l in m.group(0).split('\n'):
        t=l.split()
        if t and t[-1]=='m': subs.append([])
        if t and t[-1] in 'mlch': subs[-1].append(l)
    f=lambda S:[float(v) for l in S for v in l.split()[:-1]]; sig=lambda S:tuple(l.split()[-1] for l in S)
    for lop in range(len(subs),2,-1):
        if len(subs)%lop: continue
        k=len(subs)//lop; ok=True
        for i in range(len(subs)-k):
            if sig(subs[i])!=sig(subs[i+k]): ok=False; break
            D=[y-x for x,y in zip(f(subs[i]),f(subs[i+k]))]
            if max(D[::2])-min(D[::2])>.02 or max(D[1::2])-min(D[1::2])>.02: ok=False; break
        if ok: break
    else: return m.group(0)
    A=pathops.Path()
    for j in range(lop):
        p=pathops.Path(fillType=pathops.FillType.EVEN_ODD)
        for S in subs[j*k:(j+1)*k]:
            for l in S: *v,o=l.split(); v=list(map(float,v)); {'m':p.moveTo,'l':p.lineTo,'c':p.cubicTo}.get(o,lambda:p.close())(*v)
        A=pathops.op(A,p,pathops.PathOp.UNION)
    A.simplify(fix_winding=True); A.convertConicsToQuads(.02); F=lambda *q:' '.join('%.3f'%c for r in q for c in r); out=[]; c=None
    for v,p in A.segments:
        if v=='moveTo': out.append(F(*p)+' m'); c=p[0]
        elif v=='lineTo': out.append(F(*p)+' l'); c=p[0]
        elif v=='curveTo': out.append(F(*p)+' c'); c=p[-1]
        elif v=='qCurveTo':
            for q,e in zip(p[:-1],[((p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2) for i in range(len(p)-2)]+[p[-1]]): out.append(F(*[(a[0]+2/3*(q[0]-a[0]),a[1]+2/3*(q[1]-a[1])) for a in(c,e)],e)+' c'); c=e
        else: out.append('h')
    N+=1; print('gop',lop,'lop'); return '\n'.join(out)+'\nf\n'
for p in d:
    for x in p.get_contents(): d.update_stream(x,re.sub(r'(?:[-\d. ]+ [mlc]\n|h\n)+f\*\n',gop,d.xref_stream(x).decode('latin1')).encode('latin1'))
d.save(sys.argv[2],garbage=4,deflate=True); print('da gop',N,'hinh')
