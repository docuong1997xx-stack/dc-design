"""3 tam Doi Trang dung lai theo dung vi tri, co chu cua anh mau khach gui."""
import cv2
from khop import *
from thu import L
V,VN,T='#E3B864','#FFD98A','#FFF3DC'
W={'HOTLINE: 0902 804 804':700,'0902 804 804':600}
SUB={'TRẠM BIA BA MIỀN':('tram','MIỀN',845,975,805,1100),'ĐỒI TRĂNG':('dt79','NG',352,445,585,770)}
DOI={('dt79','NHÀ HÀNG'):(268,333,252,680),('tram','HOTLINE: 0902 804 804'):(1675,1746,250,950),('dt79','PHÒNG VIP'):(488,550,300,600),('tram','ĐỒI TRĂNG'):(966,1012,440,760),('mon','TRẠM BIA BA MIỀN'):(30,100,260,820),('dt79','17H'):(1400,1549,260,640),('dt79','PHỤC VỤ TỪ'):(1335,1400,280,620)}
def dong(n):
    g=cv2.imread(f'../{n}/g.jpg'); r={}
    for t,f,w,y0,y1,x0,x1,ng in L[n]:
        w=W.get(t,w); y0,y1,x0,x1=DOI.get((n,t),(y0,y1,x0,x1)); o=list(do(g,y0,y1,x0,x1,ng))
        if t in SUB and SUB[t][0]==n:
            _,st,a,b,c,d=SUB[t]; q=do(g,a,b,c,d,ng); _,y,s,_=dat(st,f,w,q); A,B,_,_=muc(t,f,w); x=o[0]-A*s; k=((o[1]-o[0])-(B-A)*s)/(len(t)-1)
        else: x,y,s,k=dat(t,f,w,o)
        r[t]=(f,w,x,y,s,k,(o[0]+o[1])/2)
    return r
def chu(t,d,mau,fx=1,fy=None,sz=None,cx=None,dy=0):
    f,w,x,y,s,k,c=d; fy=fy or fx; sz=sz or fx; X=(c*fx if cx is None else cx)-(c-x)*sz
    return f'<text x="{X:.2f}" y="{y*fy+dy:.2f}" font-size="{s*sz:.2f}" font-family="{f}" font-weight="{w}" fill="{mau}" letter-spacing="{k*sz:.3f}">{t}</text>'
sao=lambda x,y,r,c=VN:f'<path d="M{x} {y-r}Q{x+r*.16} {y-r*.16} {x+r} {y}Q{x+r*.16} {y+r*.16} {x} {y+r}Q{x-r*.16} {y+r*.16} {x-r} {y}Q{x-r*.16} {y-r*.16} {x} {y-r}Z" fill="{c}"/>'
def ra(n,w,h,o): open(f'{n}.html','w').write(f'<!doctype html><meta charset=utf8><style>{css()}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{o}</svg>')
logo=lambda cx,cy,k,day:f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate(-395 -128)"><circle cx="395" cy="128" r="89" fill="{day}" stroke="{V}" stroke-width="2.4"/><circle cx="395" cy="128" r="83" fill="none" stroke="{V}" stroke-width="1.1"/><circle cx="395" cy="128" r="77" fill="#F6E2B8"/><circle cx="395" cy="128" r="72.5" fill="none" stroke="#CBA35A" stroke-width="1.1"/><image href="logo.png" x="{395-93+.5}" y="{128-93+1}" width="186" height="186" clip-path="circle(38%)"/></g>'
# --- mo ban 1200x1800
s=open('../tram/x.html').read(); i=s.index('<defs>'); dau=s[i:s.index('<g transform="translate(600 698)')]; d=dong('tram')
dau=dau.replace('#7A2010','#6A1E10').replace('#A83A20','#96361F'); o=dau+logo(600,787,1.045,'#143A2C')
for t,m in zip([l[0] for l in L['tram']],('url(#v)','#F7DFB2',T,'#FFEFC4','#FBDD9E',T,T,VN)):
    if t=='31/12/2026': o+=f'<rect x="67" y="1172" width="1066" height="205" rx="20" fill="url(#d)" stroke="{V}" stroke-width="4"/>'
    o+=chu(t,d[t],m)
o+=f'<path d="M180 1045H515M685 1045H1020M108 1592H1092" stroke="{V}" stroke-width="2"/>'+sao(600,1038,14); ra('tram',1200,1800,o)
# --- phong VIP 790x1600
s=open('../dt79/x.html').read(); i=s.index('<defs>'); dau=s[i:s.index('<g transform="translate(395 116)')]; fx,fy=790/900,1600/1800
dau=dau.replace('548',f'{620*fy:.1f}'); d=dong('dt79'); o=dau+logo(395,153*fy,.965,'none')
for t,m in zip([l[0] for l in L['dt79']],('#F7DFB2','url(#v)',T,'#D9CBA8','#E9D9B4',T,'url(#v)',T,'#F7DFB2')): o+=chu(t,d[t],m,fx,fy,fx)
o+=f'<path d="M{96*fx} {473*fy}H{335*fx}M{565*fx} {473*fy}H{804*fx}M{121*fx} {1657*fy}H{779*fx}" stroke="{V}" stroke-width="1.8"/>'+sao(395,470*fy,10); ra('dt79',790,1600,o)
# --- 6 mon 1100x1400
s=open('../mon/x.html').read(); i=s.index('<defs>'); dau=s[i:s.index('<text')].replace('stroke-width="4"','stroke-width="3"'); d=dong('mon'); fx,fy=1100/1080,1400/1560; z=.95; o=dau
for t,m,y in zip([l[0] for l in L['mon']][:3],('url(#v)',T,'#FFD15C'),(1,3,5)): o+=chu(t,d[t],m,fx,fy,z,550,y)
for i in range(6):
    x=(62,568)[i%2]; y=194+i//2*378; H=272
    o+=f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="470" height="{H}" rx="90" ry="82"/></clipPath><rect x="{x}" y="{y}" width="470" height="{H}" rx="90" ry="82" fill="#0b2a1e" filter="url(#b)"/><image href="m{i}.jpg" x="{x}" y="{y}" width="470" height="{H}" clip-path="url(#c{i})"/>'
    a,b=L['mon'][3+i][0],L['mon'][9+i][0]; f,w,xx,yy,ss,k,c=d[a]; o+=chu(a,(f,w,xx,0,ss,k,c),'#FFD15C',1,1,z,x+235,y+H+45); f,w,xx,yy,ss,k,c=d[b]; o+=chu(b,(f,w,xx,0,ss,k,c),T,1,1,z*1.04,x+235,y+H+79)
o+=''.join(sao(550+q,1352,7) for q in(-36,0,36)); ra('mon',1100,1400,o)
