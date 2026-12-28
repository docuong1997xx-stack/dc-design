import re
src=open('ve.py').read().split('W,H=2800,2130')[0]; exec(src)
W,H=3000,3330; DEN,XB,CAM='#111','#0b57b0','#b8430a'
A(f'<rect width="{W}" height="{H}" fill="#fff"/>')
def T(x,y,s,f=40,c=DEN,a='middle',w=800,rot=0):
    A(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{f}" fill="{c}" text-anchor="{a}" font-weight="{w}" stroke="#fff" stroke-width="{f*.28:.0f}" paint-order="stroke" stroke-linejoin="round"'+(f' transform="rotate(-90 {x:.1f} {y:.1f})"' if rot else '')+f'>{s}</text>')
def mt(x,y,dx,dy,c,z=20):  # mui ten
    A(f'<path fill="{c}" d="M{x:.1f} {y:.1f}L{x-dx*z-dy*z*.32:.1f} {y-dy*z-dx*z*.32:.1f}L{x-dx*z+dy*z*.32:.1f} {y-dy*z+dx*z*.32:.1f}Z"/>')
def gio(x1,y1,x2,y2): ln(x1,y1,x2,y2,'#777',2)
def val(mm,goc): return (str(goc),XB) if goc else (f'≈{r5(mm)}',CAM)
def ng(x1,x2,y,mm,goc=None,ten='',f=40,tu=None,duoi=False):
    s,c=val(mm,goc); 
    if tu is not None:
        for x in(x1,x2): gio(x,tu,x,y+(14 if y>tu else -14))
    if x2-x1>60: ln(x1,y,x2,y,c,5); mt(x1,y,-1,0,c); mt(x2,y,1,0,c)
    else: ln(x1-46,y,x1,y,c,5); ln(x2,y,x2+46,y,c,5); mt(x1,y,1,0,c); mt(x2,y,-1,0,c)
    T((x1+x2)/2,y+f+14 if duoi else y-16,(ten+' ' if ten else '')+s,f,c)
def do(y1,y2,x,mm,goc=None,ten='',f=40,tu=None,xoay=False,tr=None):
    s,c=val(mm,goc)
    if tu is not None:
        for y in(y1,y2): gio(tu,y,x+(14 if x>tu else -14),y)
    if y2-y1>52: ln(x,y1,x,y2,c,5); mt(x,y1,0,-1,c); mt(x,y2,0,1,c)
    else: ln(x,y1,x,y2,c,5); [ln(x-11,y,x+11,y,c,5) for y in(y1,y2)]
    if xoay: T(x-18,(y1+y2)/2,(ten+' ' if ten else '')+s,f,c,rot=1)
    else: T(x+26,(y1+y2)/2+f*.36,s+(' '+ten if ten else ''),f,c,'start')
def muc(y,s): A(f'<rect x="70" y="{y-52}" width="{W-140}" height="70" fill="#eef2f7"/>'); T(94,y,s,44,a='start')
T(70,92,'BIỂN NHA KHOA TÂM ĐỨC: KÍCH THƯỚC CHO THỢ',66,a='start')
A('<rect x="2560" y="36" width="370" height="76" rx="8" fill="#c8102e"/>'); A('<text x="2745" y="89" font-size="42" fill="#fff" text-anchor="middle" font-weight="800">BẢN DUYỆT</text>')
T(70,160,'Đơn vị: mm.',38,a='start'); T(300,160,'Số xanh: có sẵn trên bản vẽ gốc.',38,XB,'start'); T(935,160,'Số cam (≈): em đo theo hình, phải đo lại trước khi cắt.',38,CAM,'start')
nl,nr,tl,tr=411.46,695.33,325.75,782.2
# 1
muc(250,'1. CẢ BIỂN'); q=2060/(R_-L); k=q/S; X0,Y0=190,520; px=lambda x:X0+(x-L)*q; py=lambda y:Y0+(y-T0)*q
T0=F['T']
A(f'<rect x="{X0}" y="{Y0}" width="{px(R_)-X0:.1f}" height="{py(B)-Y0:.1f}" fill="#fff" stroke="#111" stroke-width="4"/>')
anh('do',X0,Y0,k,(L,T0,R_,B)); anh('xanh',X0,Y0,k,(L,T0,R_,B))
A(f'<circle cx="{px(cx):.1f}" cy="{py(cy):.1f}" r="{cr*q:.1f}" fill="#f7f7f4" stroke="#111" stroke-width="3"/>'); T(px(cx),py(cy)-6,'LOGO',38); T(px(cx),py(cy)+42,'tròn 800',38,XB)
ng(X0,px(R_),Y0-170,(R_-L)*S,ten='NGANG CẢ BIỂN',f=48,tu=Y0-6)
ng(px(L),px(nl),Y0-62,(nl-L)*S,tu=None); ng(px(nl),px(nr),Y0-62,0,2474,'NHA KHOA',tu=py(76)-6); ng(px(nr),px(R_),Y0-62,(R_-nr)*S)
yb=py(B)+84
ng(px(L),px(tl),yb,(tl-L)*S,ten='vào chữ T',f=42,tu=py(B)+6); ng(px(tl),px(tr),yb,0,3977,'TÂM ĐỨC',tu=py(293)); [(gio(px(x),py(y),px(x),py(268))) for x,y in((tl,250),(tr,252),(cx-cr,cy),(cx+cr,cy))]; ng(px(tr),px(R_),yb,(R_-tr)*S,ten='vào chữ C',f=42,tu=py(B)+6)
y5=yb+88
ng(px(L),px(cx-cr),y5,(cx-cr-L)*S,ten='vào logo',f=34); ng(px(cx-cr),px(cx+cr),y5,0,800,'LOGO',tu=py(293),f=34); (ln(px(cx+cr),y5,px(tl),y5,CAM,5),T(px(tl)+16,y5+12,'hở ≈105',34,CAM,'start')); gio(px(L),yb,px(L),y5+14); gio(px(tl),yb,px(tl),y5+14)
yb=y5
do(Y0,py(B),X0-50,(B-T0)*S,ten='CAO',f=48,tu=X0-6,xoay=True)
xr=px(R_)+44
for a,b,z,s,x in((T0,76,None,'',R_),(76,118.8,374,'NHA KHOA',nr),(118.8,135.47,None,'',nr),(135.47,156.33,None,'dấu',700),(156.33,248.26,800,'TÂM ĐỨC',tr),(248.26,278.3,None,'',tr),(278.3,288.4,None,'địa chỉ',935),(288.4,B,None,'',935)):
    do(py(a),py(b),xr,(b-a)*S,z,s,34)
    if a!=T0: gio(px(x)+8,py(a),xr+12,py(a))
gio(px(R_)+6,Y0,xr+12,Y0); gio(px(R_)+6,py(B),xr+12,py(B))
def chu(ten,x0,y0,q,bx,C,hc,ngang,ngten,xh):
    anh(ten,x0,y0,q/S,bx); X=lambda x:x0+(x-bx[0])*q; Y=lambda y:y0+(y-bx[1])*q; day=Y(bx[3])
    for i,(c,a,b) in enumerate(C):
        ng(X(a),X(b),day+(72 if i%2==0 else 158),(b-a)*S,ten='chữ '+c if (b-a)*q>300 else c,f=40,tu=Y(hc[1])+8)
    for i in range(len(C)-1):
        g=C[i+1][1]-C[i][2]
        if g*S>8: ng(X(C[i][2]),X(C[i+1][1]),day+236,g*S,f=36,duoi=True); [gio(X(z),day+160,X(z),day+250) for z in(C[i][2],C[i+1][1])]
    ng(X(C[0][1]),X(C[-1][2]),day+358,0,ngang,ngten+' NGANG',f=48,tu=day+172)
    do(Y(hc[0]),Y(hc[1]),x0-52,0,hc[2],'CAO',46,tu=x0-6,xoay=True); T(xh,day+276,'khe hở:',34,CAM,'end'); return X,Y,day
xo=xr+335
for a,b,z,nn in((T0,156.33,None,'trên xuống'),(156.33,248.26,800,'chữ TÂM'),(248.26,B,None,'từ đáy lên')): do(py(a),py(b),xo,(b-a)*S,z,nn,36)
for y in(T0,156.33,248.26,B): gio(xr+12,py(y),xo+14,py(y))
# 2
y2=yb+150; muc(y2,'2. CHỮ TÂM ĐỨC (mica xanh, nổi 50)')
C=[('T',325.75,381.93),('A',373.79,449.67),('M',455,543),('Đ',569.43,638.46),('Ư',647,719.81),('C',718.8,782.2)]
X,Y,d=chu('xanh',240,y2+110,5.55,(325.5,134.5,782.6,251),C,(156.33,248.26,800),3977,'TÂM ĐỨC',225)
for a,b,h,s in((394.53,431.74,16.53,'dấu mũ'),(666.85,694.47,16.59,'dấu sắc')): ng(X(a),X(b),Y(134.5)-20,(b-a)*S,ten=s,f=36,tu=None); do(Y(135.2),Y(135.2+h),X(b)+34,h*S,ten='cao',f=34) if a<500 else (do(Y(135.2),Y(135.2+h),X(a)-34,h*S,ten='',f=1),T(X(a)-60,Y(135.2+h/2)+12,f'cao ≈{r5(h*S)}',34,CAM,'end'))
# 3
y3=d+460; muc(y3,'3. CHỮ NHA KHOA (mica đỏ, nổi 50)')
C=[('N',411.46,447.8),('H',454.85,487.7),('A',491.31,531.86),('K',545,580.59),('H',583.2,616.05),('O',620.45,652.99),('A',654.58,695.33)]
X,Y,d=chu('do',240,y3+60,6.1,(411.2,74.8,695.6,119.6),C,(76,118.8,374),2474,'NHA KHOA',225)
# mat cat noi 5cm
xs=2220; ys=y3+90; T(xs,ys,'CHỮ NỔI, NHÌN NGANG:',40,a='start')
A(f'<rect x="{xs}" y="{ys+50}" width="34" height="300" fill="#cfd6de" stroke="#111" stroke-width="3"/>'); A(f'<rect x="{xs+34}" y="{ys+100}" width="130" height="200" fill="#00a651" stroke="#111" stroke-width="3"/>')
s50=lambda:None
for x in(xs+34,xs+164): gio(x,ys+300,x,ys+372)
ln(xs+34,ys+356,xs+164,ys+356,XB,5); mt(xs+34,ys+356,-1,0,XB); mt(xs+164,ys+356,1,0,XB); T(xs+99,ys+412,'nổi 50',44,XB)
T(xs+200,ys+130,'Mặt chữ: mica',36,a='start',w=600); T(xs+200,ys+180,'xanh và đỏ',36,a='start',w=600); T(xs+200,ys+250,'Logo: mica trắng',36,a='start',w=600); T(xs+200,ys+300,'sữa, tròn 800',36,a='start',w=600)
# 4
y4=d+460; muc(y4,'4. ĐỊA CHỈ VÀ SỐ ĐIỆN THOẠI (chữ đỏ, phóng to phần đáy biển)')
q=3.86; k=q/S; x0=190
def dai(ya,a0,a1,box,chuoi,tong,trai,phai):
    X=lambda x:x0+(x-a0)*q; Y=lambda y:ya+(y-262)*q; yb_=Y(B)
    if trai: ln(X(a0),ya,X(a0),yb_,DEN,6)
    if phai: ln(X(a1),ya,X(a1),yb_,DEN,6)
    ln(X(a0),yb_,X(a1),yb_,DEN,6); anh('do',X(box[0]),Y(box[1]),k,box)
    y1=yb_+84; y2_=y1+120
    for a,b,n,duoi in chuoi:
        w=(b-a)*q
        for x in(a,b): gio(X(x),Y(291),X(x),y1+14)
        if w>90: ln(X(a),y1,X(b),y1,CAM,5); mt(X(a),y1,-1,0,CAM); mt(X(b),y1,1,0,CAM)
        else: ln(X(a),y1,X(b),y1,CAM,5); [ln(X(z),y1-12,X(z),y1+12,CAM,5) for z in(a,b)]
        T((X(a)+X(b))/2,y1+52 if duoi else y1-18,(n+' ' if n else '')+f'≈{r5((b-a)*S)}',42 if w>300 else 36,CAM)
    a,b,n=tong; ng(X(a),X(b),y2_,(b-a)*S,ten=n,f=42,tu=y1+18); return X,Y,y2_
T(x0,y4+76,'ĐỊA CHỈ',42,a='start')
X,Y,ye=dai(y4+100,L,783,(139.5,270.5,661,291.6),[(L,140.05,'',0),(140.05,152.91,'hình',1),(152.91,157.31,'',0),(157.31,659.68,'CHỮ ĐỊA CHỈ NGANG',0),(659.68,783,'tới điện thoại',0)],(140.05,659.68,'CẢ HÌNH VÀ CHỮ'),1,0)
xv=X(783)+30
for a,b,nn in((278.3,288.4,'cao chữ'),(288.4,B,'tới đáy')): do(Y(a),Y(b),xv,(b-a)*S,ten='',f=36)
gio(X(661),Y(278.3),xv+12,Y(278.3)); gio(X(661),Y(288.4),xv+12,Y(288.4)); gio(X(783),Y(B),xv+12,Y(B))
T(xv-20,Y(278.3)-18,'cao chữ / tới đáy:',30,CAM,'end',600)
yd=ye+70; T(x0,yd,'SỐ ĐIỆN THOẠI',42,a='start')
X,Y,yy=dai(yd+24,659.68,R_,(782,270.5,932,291.6),[(659.68,783,'từ địa chỉ',0),(783,800.47,'hình',1),(800.47,814,'',0),(814,931.39,'CHỮ SỐ',0),(931.39,R_,'mép phải',1)],(783,931.39,'CẢ HÌNH VÀ SỐ'),0,1)
xv=X(R_)+50; do(Y(275.6),Y(288.4),xv,12.8*S,ten='cao số',f=36); do(Y(288.4),Y(B),xv,(B-288.4)*S,ten='tới đáy',f=36)
gio(X(933),Y(275.6),xv+12,Y(275.6)); gio(X(933),Y(288.4),xv+12,Y(288.4)); gio(X(R_),Y(B),xv+12,Y(B))
xb=2010; T(xb,yd+60,'Chân chữ TÂM ĐỨC xuống tới:',38,a='start'); T(xb,yd+120,f'đầu chữ địa chỉ ≈{r5((278.3-248.26)*S)}',38,CAM,'start'); T(xb,yd+176,f'đáy biển ≈{r5((B-248.26)*S)}',38,CAM,'start')
yc=yy+110; H=int(yc+130)
A(f'<rect x="70" y="{yc}" width="{W-140}" height="90" fill="#fdecec"/>'); T(94,yc+58,'CHƯA CẮT THEO HÌNH NÀY. Còn thiếu: đèn, độ dày mica, hình logo, cỡ khung thật.',42,'#a01818','start')
s=''.join(o); s=s.replace('width="3000" height="3330"',f'width="3000" height="{H}"',1)
open('v2.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial,Liberation Sans,sans-serif">'+s+'</svg>'); print(W,H)
