import base64,json
S=8.7134; F=json.load(open('f.json')); L,T,R_,B=F['L'],F['T'],F['R'],F['B']; cx,cy,cr=F['C']; cr+=.04
b64={n:'data:image/png;base64,'+base64.b64encode(open(n+'.png','rb').read()).decode() for n in('xanh','do')}
o=[]; A=o.append; XB,CAM='#0b63b0','#c2500a'
def t(x,y,s,f=26,c='#222',a='middle',w=600,rot=None): A(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{f}" fill="{c}" text-anchor="{a}" font-weight="{w}"'+(f' transform="rotate(-90 {x:.1f} {y:.1f})"' if rot else '')+f'>{s}</text>')
def ln(x1,y1,x2,y2,c,w=2,d=''): A(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {d}/>')
def r5(v): return int(round(v/5)*5)
def so(v,goc): return (str(goc),XB) if goc else (f'≈{r5(v)}',CAM)
def dn(x1,x2,y,mm,goc=None,f=26,up=True):
    s,c=so(mm,goc); ln(x1,y,x2,y,c); [ln(x,y-9,x,y+9,c) for x in(x1,x2)]; t((x1+x2)/2,y-9 if up else y+f+2,s,f,c,w=700)
def dd(y1,y2,x,mm,goc=None,f=26,ben=0):
    s,c=so(mm,goc); ln(x,y1,x,y2,c); [ln(x-9,y,x+9,y,c) for y in(y1,y2)]
    if ben: t(x+16,(y1+y2)/2+f*.35,s,f,c,'start',700)
    else: t(x-10,(y1+y2)/2,s,f,c,w=700,rot=1)
NET=json.load(open('net.json'))
n=0
def net(ten,x,y,k,bx):
    q=k*S; A(f'<path fill="{dict(xanh="#00a651",do="#ed1c24")[ten]}" fill-rule="evenodd" transform="translate({x-bx[0]*q:.3f} {y-bx[1]*q:.3f}) scale({q:.5f})" d="{NET[ten]}"/>')
def anh(ten,x,y,k,box=None):
    global n; n+=1; q=k*S; bx=box or (0,0,1057,399)
    A(f'<clipPath id="c{n}"><rect x="{x}" y="{y}" width="{(bx[2]-bx[0])*q:.2f}" height="{(bx[3]-bx[1])*q:.2f}"/></clipPath><image clip-path="url(#c{n})" href="{b64[ten]}" x="{x-bx[0]*q:.2f}" y="{y-bx[1]*q:.2f}" width="{1057*q:.2f}" height="{399*q:.2f}"/>')
W,H=2800,2130
A(f'<rect width="{W}" height="{H}" fill="#fff"/>')
t(80,82,'NHA KHOA TÂM ĐỨC - BẢN VẼ KÍCH THƯỚC CHO THỢ',50,a='start',w=800)
t(80,126,'Đơn vị: mm.',28,a='start'); t(250,126,'Số xanh: ghi sẵn trên bản vẽ gốc.',28,XB,'start',700); t(735,126,'Số cam có dấu ≈: đo theo tỷ lệ trên hình, làm tròn 5 mm, sai số khoảng ±5 mm (khung ±15 mm).',28,CAM,'start',700)
A('<rect x="2490" y="38" width="230" height="58" rx="8" fill="#c8102e"/>'); t(2605,78,'BẢN DUYỆT',32,'#fff',w=800)
# 1 tong the
k=.29; X0,Y0=190,330; px=lambda x:X0+(x-L)*S*k; py=lambda y:Y0+(y-T)*S*k
t(80,192,'1. TOÀN BỘ BIỂN',34,a='start',w=800)
A(f'<rect x="{X0}" y="{Y0}" width="{px(R_)-X0:.1f}" height="{py(B)-Y0:.1f}" fill="#fff" stroke="#111" stroke-width="3"/>')
anh('do',X0,Y0,k,(L,T,R_,B)); anh('xanh',X0,Y0,k,(L,T,R_,B))
A(f'<circle cx="{px(cx):.1f}" cy="{py(cy):.1f}" r="{cr*S*k:.1f}" fill="#f7f7f4" stroke="#111" stroke-width="2.5"/>'); t(px(cx),py(cy)-2,'LOGO',28,w=700); t(px(cx),py(cy)+30,'Ø 800',28,XB,w=700)
g='stroke-dasharray="7 7"'; nl,nr,tl,tr=411.46,695.33,325.75,782.2
dn(X0,px(R_),Y0-82,(R_-L)*S,f=32); 
for a,b,z in((L,nl,None),(nl,nr,2474),(nr,R_,None)): dn(px(a),px(b),Y0-28,(b-a)*S,z)
for x in(nl,nr): ln(px(x),Y0-28,px(x),py(76)-4,'#aaa',1.5,g)
yb=py(B)+48
for a,b,z in((L,cx-cr,None),(cx-cr,cx+cr,800),(tl,tr,3977),(tr,R_,None)): dn(px(a),px(b),yb,(b-a)*S,z)
for x,y in((cx-cr,cy),(cx+cr,cy),(tl,249),(tr,249)): ln(px(x),py(y)+4,px(x),yb,'#aaa',1.5,g)
dn(px(cx+cr),px(tl),yb,(tl-cx-cr)*S,up=False)
dd(Y0,py(B),X0-42,(B-T)*S,f=32)
xr=px(R_)+42; ys=[(T,76,None,0),(76,118.8,374,0),(118.8,135.47,None,0),(135.47,156.33,None,0),(156.33,248.26,800,0),(248.26,278.3,None,0),(278.3,288.4,None,0),(288.4,B,None,0)]
for a,b,z,_ in ys: dd(py(a),py(b),xr,(b-a)*S,z,24,1)
for y,x in((76,nr),(118.8,nr),(135.47,696),(156.33,tr),(248.26,tr),(278.3,932),(288.4,932)): ln(px(x)+6,py(y),xr,py(y),'#aaa',1.5,g)
for y,s in(((76+118.8)/2,'chữ NHA KHOA'),((135.47+156.33)/2,'dấu mũ'),((156.33+248.26)/2,'chữ TÂM ĐỨC'),(283.3,'địa chỉ')): t(xr+100,py(y)+8,s,22,'#555','start',500)
dd(Y0,py(cy-cr),px(cx),(cy-cr-T)*S,f=24,ben=1)
dn(X0,px(140.05),py(297),(140.05-L)*S,f=22); dn(px(931.39),px(R_),py(297),(R_-931.39)*S,f=22)
# 2 tung chu
y2=1165; k=.385; t(80,y2,'2. TỪNG CHỮ',34,a='start',w=800); t(330,y2,'(R = rộng nhất, C = cao, tính cả nét bo và râu chữ Ư, chưa tính dấu mũ và dấu sắc)',25,'#555','start',500)
def hang(ten,x,y,chu,box,goc):
    q=k*S; anh(ten,x,y,k,box)
    for ch,a,b,tp,bt,hg in chu:
        xa,xb=x+(a-box[0])*q,x+(b-box[0])*q; yy=y+(box[3]-box[1])*q+(12 if ch=='T' else 24); 
        ln(xa+2,yy,xb-2,yy,CAM); [ln(z,yy-8,z,yy+8,CAM) for z in(xa+2,xb-2)]
        yy=y+(box[3]-box[1])*q+24; t((xa+xb)/2-(18 if ch=='T' else 0),yy+32,f'R≈{r5((b-a)*S)}',25,CAM,w=700); s,c=so((bt-tp)*S,hg); t((xa+xb)/2-(18 if ch=='T' else 0),yy+62,'C'+(s if s[0]=='≈' else '='+s),25,c,w=700)
bx=(325.5,134.5,782.6,251); XT,YT=110,y2+75
hang('xanh',XT,YT,[('T',325.75,381.93,156.33,248.26,800),('A',373.79,449.67,156.33,248.26,800),('M',455,543,156.33,248.26,800),('D',569.43,638.46,156.33,248.26,800),('U',647,719.81,148.72,250,None),('C',718.8,782.2,155.73,250.76,None)],bx,800)
q=k*S
for a,b,h in((394.53,431.74,16.53),(666.85,694.47,16.59)): dn(XT+(a-bx[0])*q,XT+(b-bx[0])*q,YT-12,(b-a)*S,f=24); t(XT+(b-bx[0])*q+(12 if a<500 else 34),YT+26,f'cao ≈{r5(h*S)}',24,CAM,'start',700)
XN=1760; bn=(411.2,74.8,695.6,119.6); YN=YT+(251-134.5)*q-(119.6-74.8)*q
C=[('N',411.46,447.8),('H',454.85,487.7),('A',491.31,531.86),('K',545,580.59),('H',583.2,616.05),('O',620.45,652.99),('A',654.58,695.33)]
hang('do',XN,YN,[(c,a,b,*( (75.0,119.27,None) if c=='O' else (76,118.8,374))) for c,a,b in C],bn,374)
dn(XN,XN+(nr-nl)*q,YN-26,0,2474); 
A(f'<circle cx="{XN+120}" cy="{YN-160}" r="80" fill="#f7f7f4" stroke="#111" stroke-width="2.5"/>'); t(XN+120,YN-151,'Ø 800',27,XB,w=700); t(XN+225,YN-168,'LOGO tròn: 1 tấm mica trắng sữa',26,a='start'); t(XN+225,YN-132,'Hình trong logo chưa có.',24,'#555','start',500)
# 3 dong nho
y3=1810; k=.30; q=k*S; t(80,y3,'3. DÒNG CHỮ NHỎ (đỏ)',34,a='start',w=800)
ba=(139.5,270.5,661,291.2); bp=(782,270.5,932,291.2); Xa,Ya=170,y3+30; Xp=1960
anh('do',Xa,Ya,k,ba); anh('do',Xp,Ya,k,bp); yy=Ya+(291.2-270.5)*q+34
f=lambda X,b,x:X+(x-b[0])*q
dn(f(Xa,ba,140.05),f(Xa,ba,152.91),yy,112,f=25,up=False); dn(f(Xa,ba,157.31),f(Xa,ba,659.68),yy,(659.68-157.31)*S,up=False,f=25)
dn(f(Xp,bp,783),f(Xp,bp,800.47),yy,152,f=25,up=False); dn(f(Xp,bp,814),f(Xp,bp,931.39),yy,(931.39-814)*S,up=False,f=25)
dd(Ya+(278.3-270.5)*q,Ya+(288.4-270.5)*q,f(Xa,ba,661)+16,10.1*S,f=25,ben=1); dd(Ya+(275.6-270.5)*q,Ya+(288.4-270.5)*q,f(Xp,bp,932)+16,12.8*S,f=25,ben=1)
A(f'<rect x="80" y="1990" width="{W-160}" height="104" fill="#f3f6fa" stroke="#9db4cc"/>')
t(104,2030,'Vật liệu theo bản vẽ gốc: cắt mica xanh và đỏ, logo cắt mica trắng sữa. Chữ lớn: 6 chữ xanh + 1 dấu mũ + 1 dấu sắc, 7 chữ đỏ, 1 logo tròn.',27,a='start')
t(104,2070,'Chưa có: độ dày mica, kiểu chữ nổi, đèn. Khi cắt phải dùng file thiết kế gốc, hình chữ ở đây chỉ để xem kích thước. Đo lại mặt bằng trước khi làm khung.',27,'#a01818',a='start')
open('v.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial,Liberation Sans,sans-serif">'+''.join(o)+'</svg>')
