"""Trang Tram Bia Ba Mien - thap bia 3 lit, 900 x 1800 mm (don vi ban ve = mm)."""
import os
K,V,N,X='#FFF3CF','#FFD21C','#5A2E0C','#06341C'
F=lambda n:f"font-family='{n}'"
def noi(x,y,s,t,mau,sang,day,w,bong=(5,8),dai=None,neo='start'):   # chu tron, co do day phia sau
    a=f'x="{x}" y="{y}" font-size="{s}" font-family="Sr" text-anchor="{neo}" stroke-linejoin="round" stroke-linecap="round"'+(f' textLength="{dai}"' if dai else ''); o=''
    n=8
    for i in range(n,0,-1): o+=f'<text {a} transform="translate({bong[0]*i/n} {bong[1]*i/n})" fill="{day}" stroke="{day}" stroke-width="{w}">{t}</text>'
    return o+f'<text {a} fill="{sang}" stroke="{sang}" stroke-width="{w}">{t}</text><text {a} transform="translate(1 1.6)" fill="{mau}" stroke="{mau}" stroke-width="{w-5}">{t}</text>'
giot=lambda x,y,r,l,w,c=V:f'<path transform="translate({x} {y}) rotate({r})" d="M0 0Q{l*.45} {-w*.62} {l*.78} {-w*.5}A{w*.5} {w*.5} 0 0 1 {l*.78} {w*.5}Q{l*.45} {w*.42} 0 0Z" fill="{c}"/>'
sao=lambda x,y,r,c=V:f'<path transform="translate({x} {y})" d="M0 {-r}Q{r*.16} {-r*.16} {r*.72} 0Q{r*.16} {r*.16} 0 {r}Q{-r*.16} {r*.16} {-r*.72} 0Q{-r*.16} {-r*.16} 0 {-r}Z" fill="{c}"/>'
bot=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="{max(2.6,r*.13)}"/><path d="M{x-r*.58} {y-r*.1}A{r*.6} {r*.6} 0 0 1 {x+r*.05} {y-r*.6}" fill="none" stroke="{K}" stroke-width="{max(2.6,r*.2)}" stroke-linecap="round"/>'
o='<defs><filter id="b" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="9" stdDeviation="9" flood-color="#000" flood-opacity=".5"/></filter><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#FFF4CC"/><stop offset="1" stop-color="#EBCB86"/></linearGradient><linearGradient id="g" x2="0" y2="1"><stop offset="0" stop-color="#0B4527"/><stop offset="1" stop-color="#052B17"/></linearGradient></defs><image href="nen.jpg" width="900" height="1800" preserveAspectRatio="none"/>'
# bang ten treo day
def khung(w,h,c):
    a,b=w/2,h/2; return f'M{-a+c} {-b}H{a-c}Q{a-c} {-b+c*.62} {a-c*.38} {-b+c*.62}Q{a-c*.2} {-b+c} {a} {-b+c*1.25}V{b-c*1.25}Q{a-c*.2} {b-c} {a-c*.38} {b-c*.62}Q{a-c} {b-c*.62} {a-c} {b}H{-a+c}Q{-a+c} {b-c*.62} {-a+c*.38} {b-c*.62}Q{-a+c*.2} {b-c} {-a} {b-c*1.25}V{-b+c*1.25}Q{-a+c*.2} {-b+c} {-a+c*.38} {-b+c*.62}Q{-a+c} {-b+c*.62} {-a+c} {-b}Z'
o+='<g filter="url(#b)">'+''.join(f'<path d="M{x} -5V{y}" stroke="#A8671E" stroke-width="8"/><path d="M{x} -5V{y}" stroke="#D99A45" stroke-width="3" stroke-dasharray="7 5"/>' for x,y in((177.4,104),(632.8,80)))
o+=f'<g transform="translate(412 232) rotate(-3)"><path d="{khung(724,300,46)}" fill="url(#k)"/><path d="{khung(706,282,44)}" fill="url(#g)"/><path d="{khung(686,262,42)}" fill="none" stroke="#E9CB86" stroke-width="2.4"/>'
o+=''.join(f'<circle cx="{x}" cy="-131" r="11" fill="#06341C" stroke="#D99A45" stroke-width="6"/>' for x in(-228,228))
c=lambda y,s,t,w,f,k=2:f'<text x="0" y="{y}" font-size="{s}" font-family="Ba" text-anchor="middle" fill="{f}" stroke="{f}" stroke-width="{k}" stroke-linejoin="round" textLength="{w}" lengthAdjust="spacingAndGlyphs">{t}</text>'
o+=c(-50,88,'TRẠM BIA',372,'#FFF1C9',3)+c(88,122,'BA MIỀN',486,'#FFF1C9',4)+''.join(giot(sx*262,y,r if sx>0 else 180-r,58,15,V) for sx in(1,-1) for y,r in((-14,-28),(14,0),(42,28)))
o+=f'<g transform="translate(0 151)"><rect x="-262" y="-43" width="524" height="86" rx="43" fill="url(#k)"/><rect x="-255" y="-36" width="510" height="72" rx="36" fill="none" stroke="#B98A3C" stroke-width="1.8"/><circle cx="-232" cy="0" r="7" fill="{X}"/><circle cx="232" cy="0" r="7" fill="{X}"/>'+c(20,60,'BIA HƠI HÀ NỘI',410,X,1.5)+'</g></g></g>'
# cau chinh
o+='<g filter="url(#b)">'
moc='M582 1030Q628 1036 619 1001'   # dau moc chu o ve rieng cho ro
MOC=''.join(f'<path d="{moc}" transform="translate({8*i/8} {12*i/8})" fill="none" stroke="{N}" stroke-width="21" stroke-linecap="round"/>' for i in range(8,0,-1))+f'<path d="{moc}" fill="none" stroke="#FFF3A0" stroke-width="21" stroke-linecap="round"/><path d="{moc}" transform="translate(1 1.6)" fill="none" stroke="{V}" stroke-width="16" stroke-linecap="round"/><path d="M572 1037Q582 1031 597 1031" transform="translate(1 1.6)" fill="none" stroke="{V}" stroke-width="22" stroke-linecap="round"/>'
xoay=lambda y,t:f'<g transform="rotate(-7 640 {y})">{t}</g>'
o+=xoay(630,noi(646,690,160,'1 Tháp',K,'#FFFFFF','#A99663',13,(3,5),430,'middle'))+xoay(820,noi(398,892,205,'3',K,'#FFFFFF','#A99663',16,(3,5))+noi(522,872,130,'Lít thì',K,'#FFFFFF','#A99663',11,(3,5),346))
o+=xoay(1040,noi('394 494 617 710 710 786',1108,200,'hoi Ít',V,'#FFF3A0',N,15,(8,12))+MOC)
o+=''.join(giot(x,y,r,l,w) for x,y,r,l,w in((452,588,-150,46,15),(440,610,-180,46,15),(846,922,-70,42,15),(862,938,-38,34,14)))
o+=f'<path d="M432 1204Q610 1120 840 1140Q858 1144 856 1156Q853 1167 838 1165Q622 1150 446 1226Q430 1231 426 1219Q425 1209 432 1204Z" fill="{V}"/><path d="M540 1222Q650 1180 786 1186Q794 1189 786 1194Q660 1192 540 1222Z" fill="{V}"/>'
o+='</g>'+sao(848,1236,42)+sao(790,1284,27)+sao(150,476,34)+sao(112,520,20)
o+=bot(836,492,30)+bot(778,462,17)+bot(872,542,12)+bot(836,550,9)
A=os.path.abspath('node_modules/@fontsource'); U=(('latin','U+0-FF'),('vietnamese','U+102-103,U+110-111,U+128-129,U+168-169,U+1A0-1B0,U+1EA0-1EF9'))
ff=''.join(f'@font-face{{font-family:{n};src:url({A}/{d}/files/{d}-{s}-{w}-normal.woff2);unicode-range:{u}}}' for n,d,w in(('Sr','sriracha',400),('Ba','baloo-2',800)) for s,u in U)
open('x.html','w').write(f'<!doctype html><meta charset=utf8><style>{ff}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="900" height="1800">{o}</svg>')
