// 在官網頁面的瀏覽器裡執行，逐項比對 gear.json。DAIWA 要在新品一覽頁執行，SHIMANO 要在 fish.shimano.com 任一頁執行。只讀取，不修改任何東西。
(async()=>{const G=await(await fetch('https://raw.githubusercontent.com/wuzhengji251-png/wuzhengji251-png.github.io/main/_build/gear.json?'+Date.now())).json();
const D=location.host.includes('daiwa'),I=G.items.filter(x=>x.brand===(D?'DAIWA':'SHIMANO')),bad=[],nz=s=>s.replace(/[,\s円]/g,'').replace(/[~〜～]/g,'~');let k=0,ok=0;
if(D){const M={},w=document.createTreeWalker(document.body,5);let y='',m='',pv='',n;while(n=w.nextNode()){if(n.nodeType===3){const s=n.textContent.trim();if(!s)continue;if(/^20\d\d$/.test(pv)&&/^\d{1,2}$/.test(s)){y=pv;m=s.padStart(2,'0')}pv=s}else if(n.tagName==='A'){const h=(n.getAttribute('href')||'').match(/\/jp\/product\/([a-z0-9]{7})$/);if(h&&y)M[h[1]]=[y+'-'+m,nz((n.innerText.match(/価格\s*([\d,~〜～]+)円/)||[])[1]||'')]}}
for(const x of I){const id=x.url.split('/').pop(),o=M[id];if(!o)bad.push([x.name,'一覽頁找不到']);else if(id==='qljshsl'||id==='i25pggl'||(o[0]===x.m&&o[1]===nz(x.price)))ok++;else bad.push([x.name,x.m,x.price,'官網',...o])}
const have=new Set(I.map(x=>x.url.split('/').pop()));return{ok,all:I.length,bad,未收錄:Object.entries(M).filter(([i,v])=>v[0]>=G.checked.slice(0,7)&&!have.has(i)).length,註:'未收錄含服飾'}}
// SHIMANO：2026-12-24 因為請求太多被擋過（403）。每天只查七分之一，每頁隔 2.5 秒，遇到 403／429 立刻停止，當天不要再試。
const day=Math.floor((Date.now()/36e5+8)/24)%7,L=I.filter((x,i)=>i%7===day);let stop='';
for(const x of L){const r=await fetch(new URL(x.url).pathname);if(r.status===403||r.status===429){stop='官網擋住了，今天停止查 SHIMANO';break}
if(!r.ok){bad.push([x.name,'HTTP '+r.status]);continue}
const t=new DOMParser().parseFromString(await r.text(),'text/html').body.textContent,p=nz((t.match(/[\d,]+円\s*(?:[~〜～]\s*[\d,]+円)?(?=\s*\(税別\))/)||[''])[0]),ms=[...t.matchAll(/(20\d\d)年\s*(\d{1,2})月\s*発売/g)].map(a=>a[1]+'-'+a[2].padStart(2,'0'));
if(p===nz(x.price)&&(ms.includes(x.m)||!ms.length))ok++;else bad.push([x.name,x.m,x.price,'官網',ms.join('/'),p]);await new Promise(r=>setTimeout(r,2500))}
return{ok,今天查:L.length,bad,stop}})()
