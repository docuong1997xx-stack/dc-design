const{chromium}=require('playwright');const F='file:///tmp/claude-0/s/706593541384/scratchpad/logotd/node_modules/@fontsource';
const g=(s,sz,ls=4)=>`<div class="r" style="font-size:${sz}px;letter-spacing:${ls}px"><i></i><span>${s}</span><i></i></div>`;
const P=(s,sz,x='')=>`<div class="p" style="font-size:${sz}px;${x}">${s}</div>`, B=(s,sz,x='')=>`<div class="b" style="font-size:${sz}px;${x}">${s}</div>`;
const arcs=`<svg viewBox="-8 -8 716 716" width="700" style="position:absolute;left:110px;top:150px"><g fill="none" stroke="#000" stroke-width="15" stroke-linecap="round"><circle cx="350" cy="350" r="342"/></g></svg>`;
const M={a:[1.3,P('DC',470)],b:[2.35,P('DC DESIGN',345)+g('XƯỞNG QUẢNG CÁO PHÚ QUỐC',84,7)],c:[2.0,P('DC DESIGN',300)+g('BIỂN HIỆU | HỘP ĐÈN | MENU',78,3)],
d:[1.35,B('ZALO',150,'letter-spacing:14px;margin-bottom:6px')+B('0373',235,'letter-spacing:6px')+B('93.24.27',235)],
e:[1.0,P('DC',400,'line-height:.98')+P('DESIGN',212,'line-height:1;letter-spacing:6px')+g('QUẢNG CÁO',72,12)],f:[.92,arcs+P('DC',345)],
g:[1.75,`<div style="width:470px;height:470px;border:19px solid #000;border-radius:50%;box-sizing:border-box;display:grid;place-items:center">${B('DC',236,'letter-spacing:-4px;margin-top:-10px')}</div>`+`<div class="r t" style="font-size:225px;letter-spacing:8px;margin-top:2px"><i></i><span>DESIGN</span><i></i></div>`+B('ZALO 0373.93.24.27',112,'letter-spacing:5px;margin-top:8px')]};
(async()=>{const b=await chromium.launch();for(const k in M){const[r,h]=M[k],W=Math.round(1000*r),p=await b.newPage({viewport:{width:W,height:1000}});
await p.setContent(`<style>@import url(${F}/playfair-display/700.css);</style>`);
require('fs').writeFileSync('t.html',`<meta charset=utf8><style>@import url("${F}/playfair-display/700.css");@import url("${F}/playfair-display/700-italic.css");@import url("${F}/be-vietnam-pro/700.css");@import url("${F}/be-vietnam-pro/600.css");
body{margin:0;width:${W}px;height:1000px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#000;position:relative}.p{font-family:"Playfair Display";font-weight:700;line-height:1.12;white-space:nowrap}.b,.r{font-family:"Be Vietnam Pro";font-weight:700;line-height:1.12;white-space:nowrap}.r{display:flex;align-items:center;gap:34px;font-weight:600;margin-top:26px}.t{font-weight:700}.r i{display:block;width:110px;height:9px;background:#000}.t i{height:18px;width:130px}</style>${h}`);
await p.goto('file://'+process.cwd()+'/t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:`t-${k}.png`,omitBackground:true});
console.log(k,W,await p.evaluate(()=>[...document.body.children].map(e=>Math.round(e.getBoundingClientRect().width))));await p.close()}await b.close()})()
