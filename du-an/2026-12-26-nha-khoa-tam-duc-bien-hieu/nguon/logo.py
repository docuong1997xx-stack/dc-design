G='#00A651'; R='#ED1C24'; W='#FDFDFB'
TOOTH='M0-78C-22-92-48-104-72-98C-108-90-118-52-108-14C-100 16-88 36-82 70C-77 100-72 128-52 128C-30 128-34 88-24 58C-18 40-8 34 0 34C8 34 18 40 24 58C34 88 30 128 52 128C72 128 77 100 82 70C88 36 100 16 108-14C118-52 108-90 72-98C48-104 22-92 0-78Z'
HEART='M0 52C-58 8-72-16-62-42C-50-68-14-66 0-36C14-66 50-68 62-42C72-16 58 8 0 52Z'
def p(d,f,x,y,s,e=''): return f'<path d="{d}" fill="{f}" transform="translate({x} {y}) scale({s})" {e}/>'
def t(s,x,y,z,f,ff='Be Vietnam Pro',w=800,e=''): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" font-family="{ff}" font-weight="{w}" text-anchor="middle" {e}>{s}</text>'
dia=f'<circle cx="400" cy="400" r="398" fill="{W}" stroke="#c9c9c4" stroke-width="3"/>'
def vong(i,r): return f'<path id="u{i}" d="M{400-r} 400A{r} {r} 0 0 1 {400+r} 400" fill="none"/><path id="d{i}" d="M{400-r} 400A{r} {r} 0 0 0 {400+r} 400" fill="none"/>'
def cung(i,k,s,z,f,ls): return f'<text font-family="Be Vietnam Pro" font-weight="800" font-size="{z}" fill="{f}" letter-spacing="{ls}" text-anchor="middle"><textPath href="#{k}{i}" startOffset="50%">{s}</textPath></text>'
la='M0 0C-150 6-268-70-292-232C-172-222-46-150 0 0Z'
nut='M0-36C-24-84-86-88-104-44C-122 4-72 48 0 104'
L={
1: dia+f'<circle cx="400" cy="400" r="362" fill="{G}"/>'+p(TOOTH,W,400,385,2.3)+p(HEART,R,400,335,1.45),
2: dia+f'<circle cx="400" cy="400" r="378" fill="{G}"/><circle cx="400" cy="400" r="232" fill="{W}"/>'+vong(2,276)+cung(2,'u','NHA KHOA',92,W,14)+vong('2b',352)+cung('2b','d','TÂM ĐỨC',82,W,16)+p(TOOTH,G,400,388,1.5)+p(HEART,W,400,358,.9)+f'<circle cx="95" cy="400" r="20" fill="{W}"/><circle cx="705" cy="400" r="20" fill="{W}"/>',
3: dia+f'<clipPath id="tr"><rect x="0" y="0" width="391" height="800"/></clipPath><clipPath id="ph"><rect x="409" y="0" width="391" height="800"/></clipPath><g clip-path="url(#tr)">{p(HEART,G,400,425,5.0)}</g><g clip-path="url(#ph)">{p(HEART,R,400,425,5.0)}</g>'+p(HEART,W,400,410,3.95)+p(TOOTH,G,400,368,1.12),
4: dia+p(TOOTH,G,400,338,2.35)+t('TĐ',400,372,215,W,'Anton',400)+f'<path d="M122 560Q400 800 678 560C650 690 540 752 400 752C260 752 150 690 122 560Z" fill="{R}"/>',
5: dia+p(la,G,390,765,1.12)+p(la,G,410,765,1.12).replace('scale(1.12)','scale(-1.12 1.12)')+p(HEART,R,400,335,4.1)+p(TOOTH,W,400,292,1.12),
}
if __name__=='__main__':
    F=''.join(f'@import url("node_modules/@fontsource/{f}.css");' for f in('be-vietnam-pro/800','anton/400'))
    s=''.join(f'<svg viewBox="0 0 800 800" width="600" height="600">{L[i]}</svg>' for i in L)
    open('l.html','w').write(f'<!doctype html><meta charset=utf8><style>{F}body{{margin:0;width:3000px;background:#e9ecef;display:flex}}</style>{s}')
