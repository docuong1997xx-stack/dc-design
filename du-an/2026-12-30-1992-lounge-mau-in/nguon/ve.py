"""Bo cuc mau in 1992 Lounge 800 x 1250 mm. Ban ve rong 1000, cao 1562.5 (1 don vi = 0,8 mm)."""
import numpy as np,random,math,os,sys
from PIL import Image,ImageFilter
sys.path.insert(0,'../lounge'); sys.argv=['x','0.8']; import ve2 as n
H=1562.5; XD,XM,XT,VG,VS='#0E2A57','#0FA0BC','#0B4C63','#E9A916','#FFC21F'
rng=np.random.default_rng(5); random.seed(5)
# vet co: nen xanh dam, hai dau xo soi
def co(w=2600,h=880):
    x=np.linspace(0,1,w)[None]; y=np.arange(h); 
    def soi(k,a): z=rng.normal(size=h+400); z=np.convolve(z,np.hanning(k)/np.hanning(k).sum(),'same')[200:200+h]; return a*z/z.std()
    t=y/h; L=.030+.030*np.sin(t*5+2.2)+.05*(1-t)+soi(90,.014)+soi(30,.007); R=.965+.022*np.sin(t*6+.5)-.05*t+soi(90,.014)+soi(30,.007)
    a=np.clip((x-L[:,None])/.006,0,1)*np.clip((R[:,None]-x)/.006,0,1)
    st=rng.normal(size=(h,w//40+8)); st=np.asarray(Image.fromarray(st.astype(np.float32)).resize((w,h),Image.BICUBIC)); k=np.hanning(17)/np.hanning(17).sum(); st=np.apply_along_axis(lambda q:np.convolve(q,k,'same'),0,st)
    st/=st.std()
    e=np.minimum(x-L[:,None],R[:,None]-x); kho=np.clip(1-e/.17,0,1)   # dau vet co: kho, lo soi
    a*=1-np.clip((st*1.1-1.7)*2.2,0,1)*kho**3*.6
    a*=np.clip((y-6-8*np.sin(x*9)-soi(9,0)[0])/3,0,1).T if 0 else 1
    c1,c2,c3=[np.array([int(q[i:i+2],16) for i in(1,3,5)],float) for q in('#0A3F56','#0D6E88','#17A0B8')]; m=np.clip(kho**1.2+st*.10,0,1)[...,None]; C=c1*(1-m)+np.where(m>.55,c3,c2)*m; C=c1*(1-m)+(c2*(1-m)+c3*m)*m; C=C*(1+np.clip(st[...,None],-1.5,1.5)*.03)
    Image.fromarray(np.dstack([np.clip(C,0,255),a*255]).astype(np.uint8),'RGBA').save('co.png')
co()
P=lambda t:'M'+'L'.join('%.1f %.1f'%tuple(p) for p in t)
# Happy: net tay tu ban neon, dua ve o moi
hp=[L for a,_,_,L in n.N if a=='Happy'][0]; f=lambda p:(150+(p[0]-120)*.955,206+(p[1]-256)*.86)
from scipy.ndimage import gaussian_filter1d as G
def tron(t,sg=9):   # chia deu theo chieu dai roi lam muot, giu nguyen hai dau
    t=np.array(t,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(t,axis=0).T))]; k=d>=0; q=np.linspace(0,d[-1],max(8,int(d[-1]))); a=np.c_[np.interp(q,d,t[:,0]),np.interp(q,d,t[:,1])]
    m=40; b=np.r_[2*a[0]-a[1:m+1][::-1] if len(a)>m else a[:0],a,2*a[-1]-a[-m-1:-1][::-1] if len(a)>m else a[:0]]; b=G(b,sg,axis=0); return b[m:-m] if len(a)>m else a
happy=''.join(f'<path d="{P(tron([f(p) for p in t]))}"/>' for t in hp)
def bo(C,R):   # khung bo goc deu
    C=[np.array(c,float) for c in C]; o=''
    for i,c in enumerate(C):
        u=C[i-1]-c; v=C[(i+1)%4]-c; u/=np.hypot(*u); v/=np.hypot(*v); th=np.arccos(u@v)/2; t=R/np.tan(th); a,b=c+u*t,c+v*t; o+=f'{"L" if o else "M"}{a[0]:.1f} {a[1]:.1f}A{R} {R} 0 0 1 {b[0]:.1f} {b[1]:.1f}'
    return o+'Z'
# song bien
def song():
    o='<defs>'+''.join(f'<linearGradient id="s{i}" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for i,(a,b) in enumerate((('#A5DDE8','#5CC0D4'),('#5FC3D6','#1F9FBC'),('#2FAAC4','#0A7FA3'),('#1590B0','#075F85'))))+'</defs>'
    g=lambda y0,A,ph,x:y0+A*np.sin(x/1000*math.pi*1.75+ph)+A*.22*np.sin(x/1000*math.pi*4.1+ph*2)
    X=np.linspace(-10,1010,120)
    for i,(y0,A,ph) in enumerate(((1452,-30,2.02),(1470,-31,1.9),(1494,-28,1.74),(1524,-22,1.5))): o+=f'<path d="{P(list(zip(X,g(y0,A,ph,X))))}L1010 1580L-10 1580Z" fill="url(#s{i})"/>'
    for _ in range(95):
        y0=random.uniform(1450,1565); u=(y0-1450)/115; A=-30+9*u; ph=2.0-.5*u; x0=random.uniform(-250,850); l=random.uniform(180,620); X=np.linspace(x0,x0+l,40); t=np.linspace(0,1,40); w=random.uniform(1.2,4.6)*np.sin(t*math.pi)**.7; Y=g(y0,A,ph,X)+random.uniform(-5,5)*t
        o+=f'<path d="{P(list(zip(X,Y-w))+list(zip(X,Y+w))[::-1])}Z" fill="{random.choice(("#D9F3F7","#BFE9F0","#FFFFFF","#0B7698","#8AD3E0"))}" opacity="{random.uniform(.25,.75):.2f}"/>'
    return o
T=lambda x,y,s,f,c,t,e='':f'<text x="{x}" y="{y}" font-size="{s}" font-family="{f}" fill="{c}" text-anchor="middle" {e}>{t}</text>'
dai=lambda s,w:f'textLength="{w}" lengthAdjust="spacingAndGlyphs"'
FR="font-family='Fr'"; gach=lambda y,a,b,w=6.5:f'<path d="M{a} {y}H{b}" stroke="{XD}" stroke-width="{w}" stroke-linecap="round"/>'
o=f'<rect width="1000" height="{H}" fill="#FCF6F0"/><defs><linearGradient id="mo" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset=".985" stop-color="#000"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1100"><rect width="1000" height="1100" fill="url(#mo)"/></mask></defs><image href="nen.png" width="1000" height="1100" preserveAspectRatio="none" mask="url(#m)"/>'
o+=T(516,132,126,'Fr',XD,'1992','font-weight="750" textLength="286" lengthAdjust="spacingAndGlyphs"')+T(516,186,42,'Mo',XD,'LOUNGE','font-weight="700" textLength="268"')+gach(172,248,354)+gach(172,678,784)
o+=f'<g fill="none" stroke="{XM}" stroke-width="14.5" stroke-linecap="round" stroke-linejoin="round">{happy}</g>'
o+=f'<g transform="translate(572 504) rotate(-4.5)">{T(0,0,176,"FrI",XD,"HOUR",dai(0,512)+chr(32)+chr(102)+"ont-weight=\'850\'")}</g><path d="M404 546Q592 494 790 522Q598 512 412 555Q400 557 404 546Z" fill="{VG}" stroke="{VG}" stroke-width="5" stroke-linejoin="round"/>'
# bang khuyen mai
o+=f'<g transform="translate(508 1092) rotate(-3.6)"><path d="{bo([(-384,-148),(414,-148),(352,150),(-430,150)],40)}" fill="none" stroke="{VG}" stroke-width="7"/><image href="co.png" x="-440" y="-140" width="880" height="282" preserveAspectRatio="none"/>'
o+=T(8,-34,106,'Mo','#fff','BUY 1 GET 1','font-weight="800" transform="skewX(-10)" textLength="640" lengthAdjust="spacingAndGlyphs"')+T(6,114,176,'FrI',VS,'FREE',"font-weight='850' "+dai(0,500))+'</g>'
o+=T(500,1306,50,'Mo',XD,'COCKTAILS &amp; WINE','font-weight="700" textLength="590"')+gach(1289,84,172)+gach(1289,828,916)
SO=song()
o+=SO+f'<rect x="178" y="1330" width="644" height="104" rx="46" fill="#FFFDFA" stroke="{VG}" stroke-width="6.5"/><g fill="none" stroke="{XD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="258" cy="1382" r="34"/><path d="M258 1361V1383L273 1392"/></g>'+T(556,1403,62,'Mo',XD,'12:00 – 17:00','font-weight="700" textLength="456" lengthAdjust="spacingAndGlyphs"')
A=os.path.abspath('../fonts'); W=int(os.environ.get('RONG','1600'))
css=f'@font-face{{font-family:Fr;src:url({A}/fraunces.ttf);font-weight:100 900}}@font-face{{font-family:FrI;src:url({A}/frauncesi.ttf);font-weight:100 900}}@font-face{{font-family:Mo;src:url({A}/montserrat.ttf);font-weight:100 900}}body{{margin:0}}svg{{display:block}}text{{font-variation-settings:"SOFT" 0,"WONK" 0,"opsz" 20}}'
open('in.html','w').write(f'<!doctype html><meta charset=utf8><style>{css}</style><svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{H}" viewBox="0 0 1000 {H}">{o}</svg>')
