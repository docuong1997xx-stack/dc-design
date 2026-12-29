import pymupdf
p=pymupdf.open('/home/user/dc-design/tai/logo-tam-duc.pdf')[0]; K=25.4/72; P=[]; import numpy as np; t=np.linspace(0,1,400)[:,None]
for d in p.get_drawings():
    o='';cur=None; pts=[]
    for i in d['items']:
        q=[(z.x*K,z.y*K) for z in i[1:] if hasattr(z,'x') and not hasattr(z,'x0')]
        if cur is None or max(abs(cur[0]-q[0][0]),abs(cur[1]-q[0][1]))>.01: o+='M%.2f %.2f'%q[0]
        o+=('L' if i[0]=='l' else 'C')+' '.join('%.2f %.2f'%z for z in q[1:]); cur=q[-1]; Q=np.array(q); pts.append(Q if len(Q)==2 else (1-t)**3*Q[0]+3*t*(1-t)**2*Q[1]+3*t*t*(1-t)*Q[2]+t**3*Q[3])
    A=np.vstack(pts); r=[A[:,0].min(),A[:,1].min(),A[:,0].max(),A[:,1].max()]; P.append((o,'#%02X%02X%02X'%tuple(round(c*255) for c in d['fill']),[float(v) for v in r])); print(P[-1][1:],set(i[0] for i in d['items']))
x0=min(P[1][2][0],P[2][2][0]); x1=max(P[1][2][2],P[2][2][2]); y0=min(P[1][2][1],P[2][2][1]); y1=max(P[1][2][3],P[2][2][3]); r=round
print(x0,x1,y0,y1)
C='#C4121A'
def ng(a,b,y,t,e,f=34):
    return f'<path d="M{a} {e}V{y} M{b} {e}V{y}" stroke="#8a9099" stroke-width="1.5"/><path d="M{a} {y}H{b}" stroke="{C}" stroke-width="3.5"/><path fill="{C}" d="M{a} {y}l16 -6v12zM{b} {y}l-16 -6v12z"/><rect x="{(a+b)/2-len(t)*f*.36}" y="{y-f*.7}" width="{len(t)*f*.72}" height="{f*1.4}" fill="#fff"/><text x="{(a+b)/2}" y="{y+f*.36}" font-size="{f}" text-anchor="middle">{t}</text>'
def do(a,b,x,t,e,f=34):
    return f'<path d="M{e} {a}H{x} M{e} {b}H{x}" stroke="#8a9099" stroke-width="1.5"/><path d="M{x} {a}V{b}" stroke="{C}" stroke-width="3.5"/><path fill="{C}" d="M{x} {a}l-6 16h12zM{x} {b}l-6 -16h12z"/><g transform="translate({x} {(a+b)/2}) rotate(-90)"><rect x="{-len(t)*f*.36}" y="{-f*.7}" width="{len(t)*f*.72}" height="{f*1.4}" fill="#fff"/><text y="{f*.36}" font-size="{f}" text-anchor="middle">{t}</text></g>'
g=f'<circle cx="400" cy="400" r="399" fill="{P[0][1]}" stroke="#333" stroke-width="2.5" stroke-dasharray="12 8"/>'+''.join(f'<path fill-rule="evenodd" d="{a}" fill="{c}"/>' for a,c,_ in P[1:])
g+=ng(0,800,-62,'800 mm',400,44)+do(0,800,-62,'800 mm',400,44)+'<!--R-->'+ng(x0,x1,862,f'{r(x1-x0)} mm',(y0+y1)/2)+do(y0,y1,862,f'{r(y1-y0)} mm',(x0+x1)/2)
# net keo di qua hinh: ve hinh de len tren
G=g.split('<circle')[0]; dims=g[g.index('<path d="M0 400'):]; hinh=g[:g.index('<path d="M0 400')]
m=[(P[1][1],'Răng trên: xanh nhạt'),(P[2][1],'Răng dưới: xanh đậm'),(P[0][1],'Nền: trắng')]
leg=''.join(f'<rect x="{-90+i*350}" y="955" width="46" height="46" rx="6" fill="{c}" stroke="#888" stroke-width="2"/><text x="{-32+i*350}" y="976" font-size="23">{t}</text><text x="{-32+i*350}" y="1002" font-size="19" style="font-weight:500">{c}</text>' for i,(c,t) in enumerate(m))
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1460" viewBox="-140 -230 1080 1314"><rect x="-140" y="-230" width="1080" height="1314" fill="#fff"/><text x="-100" y="-158" font-size="46">LOGO NHA KHOA TÂM ĐỨC: IN DECAL</text><path d="M-100 -134H900" stroke="#111" stroke-width="3"/>{dims.split('<!--R-->')[0]}{hinh[:hinh.index('/>')+2]}{dims.split('<!--R-->')[1]}{hinh[hinh.index('/>')+2:]}{leg}<text x="-90" y="1054" font-size="25">Cắt tròn 800 mm theo đường nét đứt.</text></svg>'
open('d.html','w').write(f'<!doctype html><meta charset=utf8><style>@import url("/tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource/be-vietnam-pro/800.css");body{{margin:0}}svg{{display:block}}text{{font-family:"Be Vietnam Pro";font-weight:800;fill:#111}}</style>{s}')
