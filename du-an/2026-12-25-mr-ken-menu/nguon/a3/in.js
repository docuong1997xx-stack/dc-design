const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1300,height:1800}});
await p.setContent('<style>@page{margin:0}html,body{margin:0;background:#F5821F}svg{position:absolute;left:6mm;top:3mm;width:301mm;height:430mm}</style>'+fs.readFileSync('../menu/m53-net.svg','utf8'));await p.waitForTimeout(600);
fs.writeFileSync('o.json',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('image')].map(e=>{const r=e.getBoundingClientRect(),k=25.4/96;return[r.left*k-5,r.top*k-5,r.right*k-5,r.bottom*k-5].map(v=>v*72/25.4)}))));
await p.pdf({path:'a.pdf',width:'313mm',height:'436mm',printBackground:true,pageRanges:'1',preferCSSPageSize:false});await b.close()})()
