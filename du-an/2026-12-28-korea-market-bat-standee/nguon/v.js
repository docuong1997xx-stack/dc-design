const NS='http://www.w3.org/2000/svg';let sv,df,gid=0;
const el=(t,a={},p=sv)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e};
let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const rr=(a,b)=>a+(b-a)*R();
function ctx(id){sv=document.getElementById(id);df=el('defs');sd=7}
function grad(st,h=0){const id='g'+(++gid),g=el('linearGradient',{id,x1:0,y1:0,x2:h,y2:h?0:1},df);st.forEach(([o,c])=>el('stop',{offset:o,'stop-color':c},g));return `url(#${id})`}
const VANG=()=>grad([[0,'#fffbe0'],[.25,'#ffe08a'],[.5,'#f3b63c'],[.56,'#d98f1b'],[.75,'#ffd76b'],[1,'#fff2b8']]);
const TRANG=()=>grad([[0,'#ffffff'],[.55,'#fffaf0'],[1,'#f3dfc4']]);
const DO=()=>grad([[0,'#d9232b'],[.5,'#b8101c'],[1,'#8f0a14']]);
// chu vua khung: x,y = goc trai tren cua chu that; w hoac h
function chu(t,o,p=sv){const g=el('g',{},p);const mk=(a)=>{const e=el('text',{'font-size':100,style:o.s,...a},g);e.textContent=t;return e};
 const cv=document.createElement('canvas').getContext('2d');cv.font=o.f;if(o.ls)cv.letterSpacing=o.ls+'px';if(o.st)cv.fontStretch=o.st;if(o.ws)cv.wordSpacing=o.ws+'px';const m=cv.measureText(t);
 const L=-m.actualBoundingBoxLeft,W=m.actualBoundingBoxRight-L,A=m.actualBoundingBoxAscent,D=m.actualBoundingBoxDescent;
 let k=o.w?o.w/W:o.h/(A+D);if(o.w&&o.h)k=Math.min(o.w/W,o.h/(A+D));const w=W*k,h=(A+D)*k;let x=o.x;if(o.a=='m')x-=w/2;if(o.a=='e')x-=w;
 const id=(window.GH??=[]).length;const C=document.createElement('canvas').getContext('2d');C.font=o.f;if(o.st)C.fontStretch=o.st;const fm=C.measureText('H');GH.push({t,f:o.f,st:o.st||'',ls:o.ls||0,ws:o.ws||0,k,ox:x-L*k,oy:o.y+A*k,x,y:o.y,w,h,d:o.d||0,vien:o.vien||0,bong:o.bong?1:0});
 if(window.P){const q=P[id];const y1=o.y+A*k-fm.fontBoundingBoxAscent*k,y2=o.y+A*k+fm.fontBoundingBoxDescent*k;if(q.bong)el('image',{href:q.bong[0],x:q.bong[1],y:q.bong[2],width:q.bong[3],height:q.bong[4],opacity:.55},g);if(q.ext)el('path',{d:q.ext,fill:o.canh||'#8a4a08'},g);if(q.vien)el('path',{d:q.vien,fill:o.mv||'#fff3c4'},g);const m=/#(g\d+)/.exec(o.fill);if(m){const G=document.getElementById(m[1]).cloneNode(true);G.id='z'+id;G.setAttribute('gradientUnits','userSpaceOnUse');G.setAttribute('x1',0);G.setAttribute('x2',0);G.setAttribute('y1',y1);G.setAttribute('y2',y2);df.appendChild(G)}el('path',{d:q.mat,fill:m?`url(#z${id})`:o.fill},g);return{x,y:o.y,w,h,r:x+w,b:o.y+h,g}}
 const tr=(dx,dy)=>`translate(${x-L*k+dx},${o.y+A*k+dy}) scale(${k})`;
 if(o.bong)mk({transform:tr(o.d*.6,o.d*1.6),fill:'#3a0004',opacity:.55,filter:'url(#mo)'});
 if(o.d){for(let i=o.d;i>0;i-=1)mk({transform:tr(i*(o.dx??0),i),fill:o.canh||'#8a4a08',stroke:o.canh||'#8a4a08','stroke-width':(o.vien||0)/k,'stroke-linejoin':'round'})}
 if(o.vien)mk({transform:tr(0,0),fill:o.mv||'#fff3c4',stroke:o.mv||'#fff3c4','stroke-width':o.vien/k,'stroke-linejoin':'round'});
 mk({transform:tr(0,0),fill:o.fill});return{x,y:o.y,w,h,r:x+w,b:o.y+h,g}}
const F={big:{f:'900 100px Arv',s:"font:900 100px Arv;font-stretch:62.5%",st:"extra-condensed"},b2:{f:"900 100px Arv",s:"font:900 100px Arv;font-stretch:87.5%;word-spacing:14px",st:"semi-condensed",ws:14},m8:{f:'800 100px Mont',s:'font:800 100px Mont'},m7:{f:'700 100px Mont',s:'font:700 100px Mont'},m6:{f:'600 100px Mont',s:'font:600 100px Mont'},sc:{f:'400 100px Pac',s:'font:400 100px Pac'},k7:{f:'700 100px "Noto Sans KR"',s:'font:700 100px "Noto Sans KR"'},k9:{f:'900 100px "Noto Sans KR"',s:'font:900 100px "Noto Sans KR"'}};
const ls=(o,n)=>({...o,ls:n,s:o.s+`;letter-spacing:${n}px`});
const anh=(h,x,y,w,ex={},p=sv)=>{const r={qua:1346/1977,khan:1480/1420,hoa:1629/2001,den:1971/630}[h];const e=el('image',{href:h+'.png',x,y,width:w,height:w*r,...ex},p);return w*r};
function giay(n,W,H,tranh,mau){for(let i=0;i<n;i++){const x=rr(0,W),y=rr(0,H);if(tranh(x,y))continue;const s=rr(7,17);el('path',{d:`M0 0l${s} ${s*.35}l${-s*.3} ${s*.8}l${-s} ${-s*.35}z`,transform:`translate(${x},${y}) rotate(${rr(0,360)})`,fill:mau[Math.floor(R()*mau.length)],opacity:rr(.7,1)})}}
function phao(x,y,r,c){for(let i=0;i<28;i++){const a=i*Math.PI/14,q=r*(i%2?.72:1);el('line',{x1:x+Math.cos(a)*r*.22,y1:y+Math.sin(a)*r*.22,x2:x+Math.cos(a)*q,y2:y+Math.sin(a)*q,stroke:c,'stroke-width':r*.022,'stroke-linecap':'round',opacity:.8});el('circle',{cx:x+Math.cos(a)*q*1.08,cy:y+Math.sin(a)*q*1.08,r:r*.022,fill:c})}}
function nen(W,H,cx,cy,c){const id='r'+(++gid),g=el('radialGradient',{id,gradientUnits:'userSpaceOnUse',cx,cy,r:Math.max(W,H)*.62},df);c.forEach(([o,k])=>el('stop',{offset:o,'stop-color':k},g));el('rect',{width:W,height:H,fill:`url(#${id})`});}
function loc(){const f=el('filter',{id:'mo',x:'-20%',y:'-20%',width:'140%',height:'140%'},df);el('feGaussianBlur',{stdDeviation:5},f)}

function BAT(){ctx('bat');loc();const W=3000,H=650,cx=1500;
 nen(W,H,cx,320,[[0,'#ff3b32'],[.35,'#dc1620'],[.75,'#a90a15'],[1,'#7d050e']]);
 const g=el('g',{opacity:.10});for(let i=0;i<48;i+=2){const a=i*Math.PI/24,b=(i+1)*Math.PI/24;el('path',{d:`M${cx} 325L${cx+2200*Math.cos(a)} ${325+2200*Math.sin(a)}L${cx+2200*Math.cos(b)} ${325+2200*Math.sin(b)}Z`,fill:'#ffd9a0'},g)}
 phao(330,140,95,'#ffd98a');phao(2790,120,82,'#ffd98a');phao(120,170,75,'#ffc766');phao(2920,235,52,'#ffc766');
 giay(230,W,H,(x,y)=>x>410&&x<2640&&y>62&&y<585,['#ffe39a','#f6bd4b','#fff4cf','#e79c26']);
 // chu
 const v=VANG();
 const a=chu('New',{...F.sc,x:415,y:70,w:345,fill:TRANG(),d:13,canh:'#6d0009',vien:8,mv:'#8d0510',bong:1});
 const b=chu('Year',{...F.sc,x:440,y:285,w:375,fill:TRANG(),d:13,canh:'#6d0009',vien:8,mv:'#8d0510',bong:1});
 const c=chu('BIG',{...F.big,x:868,y:104,h:415,fill:v,d:26,canh:'#8a4a08',vien:9,mv:'#fff6d2',bong:1});
 const d=chu('SALE',{...F.big,x:c.r+58,y:104,h:415,fill:TRANG(),d:26,canh:'#9a5a10',vien:9,mv:'#ffd77a',bong:1});
 anh('qua',-150,275,570);anh('qua',2650,275,570,{transform:`translate(${5300+570},0) scale(-1,1)`});
 el('rect',{x:0,y:0,width:W,height:8,fill:'#f6c55a'});el('rect',{x:0,y:H-8,width:W,height:8,fill:'#f6c55a'});
 window.kq=[a,b,c,d].map(q=>[q.x,q.y,q.r,q.b].map(Math.round));}

function STAND(){ctx('st');loc();const W=800,H=1800,cx=400;
 nen(W,H,cx,800,[[0,'#d3161f'],[.6,'#b00c17'],[1,'#7c050d']]);
 // van song
 const s=el('g',{opacity:.5});const vay=(x,y,r)=>{for(const q of[1,.78,.56,.34])el('circle',{cx:x,cy:y,r:r*q,fill:q==1?'#a00b15':'none',stroke:'#f1bd58','stroke-width':2.4},s)};
 for(let j=0;j<7;j++)for(let i=-1;i<9;i++)vay(i*104+(j%2?52:0),1530+j*42,56);
 // khung vom
 const k=(m,y,r,b)=>`M${m} ${b}V${y+r}A${W/2-m} ${r} 0 0 1 ${W-m} ${y+r}V${b}Z`;
 el('path',{d:k(30,34,300,1690),fill:'#6d040c',opacity:.35,transform:'translate(0,12)',...(window.P?{}:{filter:'url(#mo)'})});
 el('path',{d:k(30,34,300,1690),fill:VANG()});el('path',{d:k(37,41,296,1683),fill:'#fff8ec'});el('path',{d:k(47,51,290,1673),fill:'none',stroke:'#e2ad4a','stroke-width':2});
 anh('hoa',604,-8,215);anh('den',34,-46,122);
 // logo dung lai theo hinh
 const N='#10233c';const Ko=chu('K',{...F.m8,x:262,y:98,h:86,fill:N});const oR=33;const ox=Ko.r+oR-3,oy=184-oR+1;
 el('circle',{cx:ox,cy:oy,r:oR,fill:N});const cp=el('clipPath',{id:'oc'},df);el('circle',{cx:ox,cy:oy,r:oR},cp);
 el('path',{d:`M${ox-oR-2} ${oy+2}h22c4 10 10 14 18 15c-8 4-14 9-19 20h-24z`,fill:'#8fb5de','clip-path':'url(#oc)'});
 const q=14.5;el('circle',{cx:ox,cy:oy-3,r:q,fill:'#1d4fa3'});el('path',{d:`M${ox-q} ${oy-3}a${q} ${q} 0 0 1 ${2*q} 0a${q/2} ${q/2} 0 0 0 ${-q} 0a${q/2} ${q/2} 0 0 1 ${-q} 0z`,fill:'#d4242c',transform:`rotate(-12 ${ox} ${oy-3})`});
 const re=chu('rea',{...F.m8,x:ox+oR+7,y:119.5,h:67,fill:N});
 const mk=chu('Market',{...F.m7,x:(262+re.r)/2,y:199,w:220,a:'m',fill:N});
 const lx=(262+re.r)/2;const t1=chu('KOREAN LIFESTYLE SHOP',{...ls(F.m6,14),x:lx,y:264,w:330,a:'m',fill:N});
 el('path',{d:`M${t1.x-44} ${t1.y+8}h32M${t1.r+12} ${t1.y+8}h32`,stroke:N,'stroke-width':2.5});
 chu('GOOD THINGS FOR A BRIGHTER YOU',{...ls(F.m6,10),x:400,y:300,w:500,a:'m',fill:N});
 // tieu de
 const ny=chu('NEW YEAR',{...F.b2,x:400,y:350,w:580,a:'m',fill:DO()});
 const bg=chu('BIG',{...F.b2,x:400,y:ny.b+24,w:470,a:'m',fill:VANG(),d:15,canh:'#8a4a08',vien:5,mv:'#fff0bd'});
 for(const m of[-1,1])for(const a of[-28,0,28]){const X=400+m*292,Y=(bg.y+bg.b)/2;el('path',{d:'M0 0L46 -9V9Z',fill:'#e3a53a',transform:`translate(${X-m*20},${Y}) rotate(${m>0?a:180+a}) translate(8,0)`})}
 const sl=chu('SALE',{...F.b2,x:400,y:bg.b+38,w:650,a:'m',fill:DO(),d:12,canh:'#5e030a'});
 const y1=sl.b+34;el('path',{d:`M70 ${y1}H730M70 ${y1+48}H730`,stroke:'#b8101c','stroke-width':3});
 chu('NEW YEAR • NEW FINDS • A BRIGHTER YOU',{...ls(F.m7,8),x:400,y:y1+14,w:630,a:'m',fill:N});
 // o qua tang
 const y0=y1+78,hh=524;el('rect',{x:62,y:y0,width:676,height:hh,rx:26,fill:'#fffdf8',stroke:'#e2ad4a','stroke-width':5});
 const X=86;let y=y0+26;const T=(t,f,h,c,gap,w)=>{const r=chu(t,{...f,x:X,y,...(w?{w}:{h}),fill:c});y=r.b+gap;return r};const D='#b8101c';
 T('Spend over $100 & Get a',F.m7,0,N,13,372);T('FREE Silk Scarf',F.m8,0,D,12,385);T('Worth $10!',F.m8,0,D,17,258);
 el('path',{d:`M${X} ${y}H460`,stroke:'#e2ad4a','stroke-width':2.5});y+=17;
 T('При покупке свыше $100 —',F.m7,0,N,10,372);T('Шёлковый платок',F.m8,0,D,9,340);T('в подарок!',F.m8,0,D,8,214);T('Стоимостью $10!',F.m8,0,D,17,318);
 el('path',{d:`M${X} ${y}H460`,stroke:'#e2ad4a','stroke-width':2.5});y+=17;
 T('$100 이상 구매 시,',F.k7,0,N,11,250);T('$10 상당의',F.k9,0,D,10,172);T('실크 스카프 증정!',F.k9,0,D,0,272);window.day=[y,y0+hh];
 anh('khan',482,y0+178,286);
 const bx=632,by=y0+100;for(let i=0;i<20;i++){}
 el('circle',{cx:bx,cy:by,r:78,fill:VANG()});el('circle',{cx:bx,cy:by,r:70,fill:'#a50c17'});el('circle',{cx:bx,cy:by,r:63,fill:'none',stroke:'#ffdf8f','stroke-width':1.8});
 chu('FREE',{...F.m8,x:bx,y:by-33,w:92,a:'m',fill:'#fff3cf'});chu('GIFT',{...F.m8,x:bx,y:by+7,w:88,a:'m',fill:'#fff3cf'});
 // 3 bieu tuong
 const yi=y0+hh+22;const ic=[['M-17 -8H17L20 24H-20ZM-9 -8V-14A9 9 0 0 1 9 -14V-8','TRENDY','KOREAN ITEMS'],['M0 24C-44 -4 -20 -30 0 -11C20 -30 44 -4 0 24Z','BETTER','EVERYDAY LIFE'],['M0 -24L7 -7L25 -6L11 6L16 24L0 14L-16 24L-11 6L-25 -6L-7 -7Z','MORE','TO DISCOVER']];
 ic.forEach(([d,a,b],i)=>{const x=176+i*224;el('path',{d,transform:`translate(${x},${yi+26})`,fill:'none',stroke:D,'stroke-width':4,'stroke-linejoin':'round'});chu(a,{...ls(F.m7,4),x,y:yi+64,h:15,a:'m',fill:N});chu(b,{...ls(F.m7,4),x,y:yi+88,h:15,a:'m',fill:N});if(i)el('path',{d:`M${x-112} ${yi+4}V${yi+100}`,stroke:'#d8b98a','stroke-width':2})});
 window.ic=yi+104;
 giay(260,W,1450,(x,y)=>x>14&&x<770,['#f6bd4b']);
 chu('Shop Happier Today',{...F.sc,x:400,y:1708,h:66,a:'m',fill:'#fff3cf',d:4,canh:'#5e030a'});
 window.ks=[ny,bg,sl].map(q=>[q.x,q.y,q.r,q.b].map(Math.round));}
