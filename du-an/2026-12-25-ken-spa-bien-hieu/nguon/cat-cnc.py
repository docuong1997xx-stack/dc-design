#!/usr/bin/env python3
# Chuyen cac path trong SVG 1:1 bien Ken Spa thanh file PDF net cat CNC (stroke, khong fill).
import re, math, sys, zlib

SVG='/home/user/dc-design/du-an/2026-12-25-ken-spa-bien-hieu/thiet-ke/CHOT-bien-ken-spa/ken-spa-ban-ve-1-1-co-that.svg'
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/706593541384/scratchpad/ks/ken-spa-cat-cnc-5000x600.pdf'

UNIT=10.0/25.4*72.0          # 10 mm / don vi SVG -> pt
PH=60.0*UNIT                 # chieu cao trang (pt)
def X(x): return x*UNIT
def Y(y): return (60.0-y)*UNIT   # lat truc y

# ---- parser path tuyet doi (M L H V C Q A Z, chu hoa) ----
TOK=re.compile(r'[A-Za-z]|-?\d*\.?\d+(?:[eE][-+]?\d+)?')
def nums(it,n):
    return [float(next(it)) for _ in range(n)]

def arc_to_beziers(x0,y0,rx,ry,phi,large,sweep,x,y):
    # endpoint -> center, roi chia cung <=90 do thanh bezier
    out=[]
    if rx==0 or ry==0 or (x0==x and y0==y):
        return [('L',x,y)]
    phi=math.radians(phi); cosp=math.cos(phi); sinp=math.sin(phi)
    dx=(x0-x)/2; dy=(y0-y)/2
    x1=cosp*dx+sinp*dy; y1=-sinp*dx+cosp*dy
    rx=abs(rx); ry=abs(ry)
    lam=x1*x1/(rx*rx)+y1*y1/(ry*ry)
    if lam>1: s=math.sqrt(lam); rx*=s; ry*=s
    sign=-1 if large==sweep else 1
    num=rx*rx*ry*ry-rx*rx*y1*y1-ry*ry*x1*x1
    den=rx*rx*y1*y1+ry*ry*x1*x1
    co=sign*math.sqrt(max(0,num/den)) if den else 0
    cxp=co*rx*y1/ry; cyp=-co*ry*x1/rx
    cx=cosp*cxp-sinp*cyp+(x0+x)/2
    cy=sinp*cxp+cosp*cyp+(y0+y)/2
    def ang(ux,uy,vx,vy):
        d=math.hypot(ux,uy)*math.hypot(vx,vy)
        c=max(-1,min(1,(ux*vx+uy*vy)/d))
        a=math.acos(c)
        if ux*vy-uy*vx<0: a=-a
        return a
    th1=ang(1,0,(x1-cxp)/rx,(y1-cyp)/ry)
    dth=ang((x1-cxp)/rx,(y1-cyp)/ry,(-x1-cxp)/rx,(-y1-cyp)/ry)
    if not sweep and dth>0: dth-=2*math.pi
    if sweep and dth<0: dth+=2*math.pi
    n=max(1,int(math.ceil(abs(dth)/(math.pi/2))))
    delta=dth/n
    t=4/3*math.tan(delta/4)
    for i in range(n):
        a1=th1+i*delta; a2=a1+delta
        c1=math.cos(a1); s1=math.sin(a1); c2=math.cos(a2); s2=math.sin(a2)
        p1x=cx+rx*cosp*c1-ry*sinp*s1; p1y=cy+rx*sinp*c1+ry*cosp*s1
        p2x=cx+rx*cosp*c2-ry*sinp*s2; p2y=cy+rx*sinp*c2+ry*cosp*s2
        d1x=-rx*cosp*s1-ry*sinp*c1; d1y=-rx*sinp*s1+ry*cosp*c1
        d2x=-rx*cosp*s2-ry*sinp*c2; d2y=-rx*sinp*s2+ry*cosp*c2
        out.append(('C',p1x+t*d1x,p1y+t*d1y,p2x-t*d2x,p2y-t*d2y,p2x,p2y))
    return out

def parse(d):
    it=iter(TOK.findall(d)); segs=[]; cx=cy=sx=sy=0; cmd=None
    try:
        while True:
            tok=next(it)
            if tok.isalpha(): cmd=tok
            else: it=iter([tok]+list(it))  # day lai so
            if cmd=='M':
                cx,cy=nums(it,2); sx,sy=cx,cy; segs.append(('M',cx,cy))
                cmd='L'
            elif cmd=='L':
                cx,cy=nums(it,2); segs.append(('L',cx,cy))
            elif cmd=='H':
                cx=nums(it,1)[0]; segs.append(('L',cx,cy))
            elif cmd=='V':
                cy=nums(it,1)[0]; segs.append(('L',cx,cy))
            elif cmd=='C':
                a=nums(it,6); segs.append(('C',*a)); cx,cy=a[4],a[5]
            elif cmd=='Q':
                qx,qy,ex,ey=nums(it,4)
                c1x=cx+2/3*(qx-cx); c1y=cy+2/3*(qy-cy)
                c2x=ex+2/3*(qx-ex); c2y=ey+2/3*(qy-ey)
                segs.append(('C',c1x,c1y,c2x,c2y,ex,ey)); cx,cy=ex,ey
            elif cmd=='A':
                rx,ry,rot,la,sw,ex,ey=nums(it,7)
                for s in arc_to_beziers(cx,cy,rx,ry,rot,int(la),int(sw),ex,ey): segs.append(s)
                cx,cy=ex,ey
            elif cmd in('Z','z'):
                segs.append(('Z',)); cx,cy=sx,sy
    except StopIteration:
        pass
    return segs

def ops_for(d):
    o=[]
    for s in parse(d):
        if s[0]=='M': o.append(f"{X(s[1]):.3f} {Y(s[2]):.3f} m")
        elif s[0]=='L': o.append(f"{X(s[1]):.3f} {Y(s[2]):.3f} l")
        elif s[0]=='C': o.append(f"{X(s[1]):.3f} {Y(s[2]):.3f} {X(s[3]):.3f} {Y(s[4]):.3f} {X(s[5]):.3f} {Y(s[6]):.3f} c")
        elif s[0]=='Z': o.append("h")
    return o

t=open(SVG).read()
paths=re.findall(r'<path id="([^"]+)"[^>]*\sd="([^"]+)"',t)
SKIP={'nen-alu-01-nen'}   # bo nen (trung canh ngoai cua vien)
LW=1.0
body=["0 0 0 1 K", f"{LW} w", "1 J", "1 j"]
for pid,d in paths:
    if pid in SKIP: continue
    body += ops_for(d)
    body.append("S")
stream="\n".join(body).encode()
comp=zlib.compress(stream)

# ---- ghi PDF ----
objs=[]
objs.append(b"<< /Type /Catalog /Pages 2 0 R >>")
objs.append(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
objs.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {5000/25.4*72:.3f} {600/25.4*72:.3f}] /Contents 4 0 R /Resources << >> >>".encode())
objs.append(b"<< /Length "+str(len(comp)).encode()+b" /Filter /FlateDecode >>\nstream\n"+comp+b"\nendstream")
pdf=b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n"; off=[]
for i,o in enumerate(objs,1):
    off.append(len(pdf)); pdf+=f"{i} 0 obj\n".encode()+o+b"\nendobj\n"
xref=len(pdf); pdf+=f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
for o in off: pdf+=f"{o:010d} 00000 n \n".encode()
pdf+=f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode()
open(OUT,'wb').write(pdf)
print("xuat",OUT,"| path",len(paths)-len(SKIP),"| KB",len(pdf)//1024)
