from pathlib import Path
import json,html,datetime
O=Path(__file__).resolve().parent.parent;U='https://wuzhengji251-png.github.io/'
NAV=[('overtime','加班費'),('stock','股票損益'),('dca','定期定額'),('loan','貸款月付'),('irr','儲蓄險利率'),('card','卡費還款'),('goal','存錢目標'),('news','每日財金')]
CSS=''':root{color-scheme:light;--bg:#fff;--ink:#1b2528;--mut:#566469;--line:#cdd7d5;--book:#e3f0ea;--deep:#14543f;--up:#b8231f;--down:#0f6b3f}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}
.in{max-width:1000px;margin:auto;padding-inline:max(18px,4vw)}a{color:var(--deep)}h1,h2,p{margin:0}h1{font-size:clamp(28px,5vw,42px);line-height:1.25;font-weight:800;text-wrap:balance}h2{font-size:22px;line-height:1.4;margin:36px 0 8px}
header{border-bottom:1px solid var(--line)}header .in{display:flex;flex-wrap:wrap;align-items:center;gap:0 22px;padding-block:6px}header a{min-height:44px;display:inline-flex;align-items:center;text-decoration:none;color:var(--ink)}header .b{font-weight:800;color:var(--deep);margin-right:auto}header [aria-current]{box-shadow:inset 0 -3px var(--deep)}
main{padding-block:36px 56px}.lead{color:var(--mut);margin-top:10px;max-width:38em}main p+p{margin-top:12px}main>p,main li{max-width:40em}
.tool{display:grid;grid-template-columns:1fr 1fr;margin-top:26px;border:1px solid var(--line);border-radius:6px;overflow:hidden}form{padding:22px;display:grid;gap:14px;align-content:start}label{display:block;font-size:15px;color:var(--mut)}
input,select{display:block;width:100%;min-height:46px;margin-top:4px;font:inherit;font-variant-numeric:tabular-nums;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:4px;padding-inline:12px}:focus-visible{outline:3px solid var(--deep);outline-offset:2px}
details{border-block:1px solid var(--line)}summary{min-height:46px;display:flex;align-items:center;cursor:pointer;font-weight:600;color:var(--deep)}summary::before{content:'＋';margin-right:6px}[open]>summary::before{content:'－'}details .two{margin-bottom:14px}details .note{margin-bottom:12px}.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:end}.res{background:var(--book);padding:22px}.big{font-size:clamp(34px,6vw,50px);font-weight:800;line-height:1.2;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}.up{color:var(--up)}.down{color:var(--down)}dl{margin:16px 0 0}dl div{display:flex;justify-content:space-between;gap:16px;padding:7px 0;border-top:1px solid var(--line)}dt{color:var(--mut)}dd{margin:0;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.note{font-size:15px;color:var(--mut)}.rows{margin-top:28px;border-top:2px solid var(--ink)}.rows a{display:grid;grid-template-columns:minmax(0,13em) 1fr;gap:4px 24px;padding:18px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}.rows b{font-size:20px;color:var(--deep)}.rows a:hover b{text-decoration:underline}.rows span{color:var(--mut)}
.eg{background:var(--book);border-radius:6px;padding:22px;margin-top:26px;display:grid;grid-template-columns:1fr auto;gap:6px 24px;align-items:end}
footer{border-top:1px solid var(--line);padding-block:22px;font-size:15px;color:var(--mut)}.it{padding:20px 0;border-top:1px solid var(--line);display:grid;grid-template-columns:minmax(0,11em) 1fr;gap:4px 24px}.it b.num{font-size:24px;line-height:1.3;font-variant-numeric:tabular-nums}.it h3{margin:0;font-size:19px;line-height:1.45}.it p{margin-top:6px}@media(max-width:700px){.it{grid-template-columns:minmax(0,1fr)}.tool{grid-template-columns:minmax(0,1fr)}.rows a,.eg{grid-template-columns:minmax(0,1fr)}header .b{width:100%}header .in{gap:0 18px}}
'''
JS='''const $=i=>document.getElementById(i),v=i=>{const x=parseFloat($(i).value);return isFinite(x)?x:0},nf=(n,d=0)=>(n==0?0:n).toLocaleString('zh-TW',{minimumFractionDigits:d,maximumFractionDigits:d});
const show=(cls,big,rows)=>{$('big').className='big '+cls;$('big').textContent=big;$('dl').innerHTML=rows.map(r=>`<div><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join('')};
const solve=(f,a,b)=>{for(let i=0;i<200;i++){const m=(a+b)/2;f(m)>0?a=m:b=m}return(a+b)/2};
const bad=()=>show('','請填寫數字',[]);
function start(f){const go=()=>f();document.querySelector('form').addEventListener('input',go);document.querySelector('form').addEventListener('submit',e=>e.preventDefault());go()}
'''
def page(slug,title,desc,body,js=''):
    nav=''.join(f'<a href="{s}.html"{" aria-current=page" if s==slug else ""}>{n}</a>' for s,n in NAV)
    url=U+('' if slug=='index' else slug+'.html')
    (O/f'{slug}.html').write_text(f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><link rel="stylesheet" href="style.css"></head>
<body><header><div class="in"><a class="b" href="index.html">算清楚財經工具</a>{nav}</div></header><main class="in">{body}</main>
<footer><div class="in">試算結果只供參考，不是投資建議，也不推薦任何股票或金融商品。<a href="about.html">關於與資料來源</a></div></footer>{f'<script src="common.js"></script><script>{js}</script>' if js else ''}<script data-goatcounter="https://fishing-tw.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>''',encoding='utf-8')
def fld(i,l,val,step='any',mn=0): return f'<label>{l}<input id="{i}" type="number" inputmode="decimal" step="{step}" min="{mn}" value="{val}"></label>'
# 分潤連結：分潤 ID 在 shop.json（和釣具站共用），id 空白就不顯示
from urllib.parse import quote
SID=json.loads((Path(__file__).resolve().parent/'shop.json').read_text(encoding='utf-8'))['id'];assert SID.isdigit() or not SID
def shop(title,qs,sub):
    if not SID: return ''
    u=lambda q:'https://s.shopee.tw/an_redir?origin_link='+quote('https://shopee.tw/search?keyword='+quote(q),safe='')+'&amp;affiliate_id='+SID+'&amp;sub_id='+sub
    return f'<h2>{title}</h2><p>以下是蝦皮分潤連結。你從這裡購買，本站可能會收到佣金，和試算結果無關。</p><ul>'+''.join(f'<li><a href="{u(q)}" rel="sponsored noopener">在蝦皮搜尋「{q}」</a></li>' for q in qs)+f'<li><a href="https://s.shopee.tw/an_redir?origin_link={quote("https://shopee.tw/tiger_tw",safe="")}&amp;affiliate_id={SID}&amp;sub_id={sub}" rel="sponsored noopener">虎牌保溫瓶官方旗艦店（蝦皮）</a></li><li><a href="https://s.shopee.tw/an_redir?origin_link={quote("https://shopee.tw/alex955162",safe="")}&amp;affiliate_id={SID}&amp;sub_id={sub}" rel="sponsored noopener">耳根清靜：耳塞、眼罩專賣店（蝦皮）</a></li></ul>'
def tool(f,lab): return f'<div class="tool"><form>{f}</form><div class="res" aria-live="polite"><p>{lab}</p><p class="big" id="big"></p><dl id="dl"></dl></div></div>'

page('index','算清楚財經工具｜股票損益、定期定額、貸款試算','免費的財經小工具：扣掉手續費和稅的股票損益、定期定額複利、貸款月付金、儲蓄險真實年利率。不用註冊，資料不會上傳。','''
<h1>投資和貸款，先把錢算清楚</h1><p class="lead">免費、不用註冊。你輸入的數字只在自己的手機或電腦上計算，不會上傳。</p>
<div class="eg"><div><p>股票 100 元買、101 元賣，一張好像賺 1,000 元</p><p class="note">扣掉手續費和證交稅（手續費沒有折扣），實際只賺</p></div><p class="big up">412 元</p></div>
<div class="rows"><a href="overtime.html"><b>輪班加班費試算</b><span>平日、休息日、國定假日一次算，看看津貼沒算進去會少領多少</span></a><a href="shift-sleep.html"><b>大夜班白天怎麼睡</b><span>眼罩、耳塞、遮光窗簾怎麼挑，先買哪一樣</span></a><a href="stock.html"><b>股票損益試算</b><span>扣掉手續費和證交稅後賺多少，要漲到幾元才不賠</span></a><a href="dca.html"><b>定期定額試算</b><span>每月存一筆，幾年後有多少，扣掉通膨又剩多少</span></a><a href="loan.html"><b>貸款月付試算</b><span>每月要還多少、總共付多少利息，把開辦費也算進去</span></a><a href="irr.html"><b>儲蓄險真實年利率</b><span>繳幾年、領回多少，換算成一年到底幾 %</span></a><a href="card.html"><b>卡費還款試算</b><span>卡費沒繳完，多久還得完、多付多少利息</span></a><a href="goal.html"><b>存錢目標試算</b><span>想存到一筆錢，每個月要存多少</span></a><a href="news.html"><b>每日財金重點</b><span>台股收盤、利率和經濟數據，附來源</span></a><a href="order-merge/"><b>網拍訂單合併</b><span>把兩個賣場的訂單檔合成一份 Excel，算出營業額</span></a></div>''')
page('stock','股票損益試算｜含手續費、證交稅與損益兩平價','輸入買賣價格和股數，算出扣掉手續費、證交稅後的實際損益與損益兩平價。支援股票、當沖和 ETF。','''
<h1>股票損益試算</h1><p class="lead">算出扣掉手續費和證交稅後真正賺多少，以及要賣幾元才不賠。</p>'''+tool(fld('b','買進價格（元）',100)+fld('s','賣出價格（元）',101)+fld('q','股數（一張是 1,000 股）',1000,'1')+'<label>種類<select id="t"><option value="3">股票</option><option value="1.5">股票當沖</option><option value="1">股票型 ETF</option></select></label>'+fld('d','手續費折扣（沒有折扣填 10，6 折填 6）',10)+fld('m','單筆最低手續費（元）',20,'1'),'實際損益')+'''
<h2>怎麼算的</h2><p>買進和賣出各收一次手續費，上限是成交金額的 0.1425%，很多券商有折扣。賣出時再收證券交易稅：股票 0.3%，股票型 ETF 0.1%。</p><p>現股當沖的證交稅目前減半為 0.15%，實施到 2027 年 12 月 31 日。</p>
<h2>為什麼和券商的數字差幾元</h2><p>這裡的手續費和稅都是無條件捨去到整數。每家券商的捨去方式、折扣和最低手續費不同，零股的最低手續費也常常比較低，請以你的對帳單為準。損益兩平價沒有對應到股票的升降單位。</p>''',
'''start(()=>{const b=v('b'),s=v('s'),q=v('q'),t=v('t')/1000,r=.001425*v('d')/10,m=v('m');if(!(b>0&&s>0&&q>0))return bad();const fl=x=>Math.floor(x+1e-6),fee=a=>Math.max(m,fl(a*r)),B=b*q,fb=fee(B),net=p=>{const S=p*q;return S-fee(S)-fl(S*t)-B-fb},S=s*q,n=net(s);
const e=Math.ceil(solve(p=>-net(p),0,b*3+m*4/q)*100-1e-6)/100;show(n>0?'up':n<0?'down':'',(n>0?'賺 ':n<0?'賠 ':'')+nf(Math.abs(n))+' 元',[['報酬率',nf(n/(B+fb)*100,2)+'%'],['買進手續費',nf(fb)+' 元'],['賣出手續費',nf(fee(S))+' 元'],['證券交易稅',nf(fl(S*t))+' 元'],['不賠的賣價（約）',nf(e,2)+' 元']])})''')
rate=lambda i,l,ph:f'<label>{l}<input id="{i}" type="number" inputmode="decimal" step="any" min="0" placeholder="法定 {ph}"></label>'
two=lambda a,b:f'<div class="two">{a}{b}</div>'
page('overtime','輪班加班費試算｜平日、休息日、國定假日與夜班津貼','輸入月薪、夜班津貼和加班時數，算出平日、休息日、國定假日的加班費，並檢查公司有沒有少給。適用月薪制。','''
<h1>輪班加班費試算</h1><p class="lead">算出這個月該領多少加班費，倍數可以照公司的規定調整，也看看公司沒把夜班津貼算進去時，你會少領多少。</p>'''+tool(two(fld('w','本薪（元／月）',36000,'1'),fld('a','固定津貼（元／月）',3000,'1'))+two(fld('d1','平日加班幾天',6,'1'),fld('h1','每天加班幾小時',2,'0.5'))+two(fld('d2','休息日上班幾天',1,'1'),fld('h2','每天上班幾小時',8,'0.5'))+two(fld('d3','國定假日上班幾天',0,'1'),fld('h3','每天上班幾小時',8,'0.5'))+'<details><summary>公司的加班倍數不一樣？自己調整</summary><p class="note">只填和法定不同的，沒填的用法定最低倍數計算。</p>'+two(rate('r1','平日前 2 小時','1.34'),rate('r2','平日第 3 小時起','1.67'))+two(rate('r3','休息日前 2 小時','1.34'),rate('r4','休息日第 3～8 小時','1.67'))+two(rate('r5','休息日第 9 小時起','2.67'),rate('r6','國定假日加發幾倍','1'))+'</details>'+fld('g','薪資單上的加班費（元，可以不填）','','1'),'這個月加班費')+'''
<h2>哪些津貼要填進去</h2><p>夜班津貼、輪班津貼、全勤獎金這類因為工作而拿到的錢，勞動部說明應該算進加班費的基礎。只給你買點心的夜點費，可能不算工資。</p>
<h2>休息日不一定是星期六</h2><p>輪班的人要看班表。每 7 天至少有 1 天「例假」和 1 天「休息日」，兩種的加班費不同，不確定時請問公司哪一天是哪一種。例假原則上不能上班，只有天災、突發事件等情況例外，所以這裡不計算。</p>
<h2>怎麼算的</h2><p>每小時工資是（本薪＋固定津貼）÷ 240，再乘上倍數。沒有自己填倍數時，用法定最低倍數：</p><ul><li>平日加班：前 2 小時 4/3 倍，第 3、4 小時 5/3 倍。</li><li>休息日：前 2 小時 4/3 倍，第 3 到 8 小時 5/3 倍，第 9 小時起 8/3 倍。</li><li>國定假日：8 小時以內多給一天工資，超過 8 小時的部分照平日加班計算。</li></ul>
<h2>這些情況不能直接用</h2><p>這裡假設月薪制，每天正常上班 8 小時。時薪制、一天 10 或 12 小時的變形工時、做二休二，或你選擇把加班換成補休，算法會不同。同一種加班每天時數不一樣時，請分次計算再相加。超過法定工時上限的部分，公司一樣要付加班費，這裡沒有計算。</p>
<p>公司可以給得比法定多，不能比法定少。1.34、1.67、2.67 是 4/3、5/3、8/3 進位後的寫法，這裡沒填時用分數計算，可能和公司差幾元。算出來和薪資單差很多時，先請公司說明算法，也可以打勞動部 1955 專線詢問。</p>
<p class="note">依據：<a href="https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0030001">勞動基準法</a>第 24、30、32、36、39 條，也可以用<a href="https://calcr2.mol.gov.tw/Monthly">勞動部試算系統</a>核對。最後檢查日期：2026 年 12 月 24 日。</p>'''+'<p><a href="shift-sleep.html">大夜班白天睡不著？眼罩、耳塞、遮光窗簾怎麼挑</a></p>'+shop('輪班的人常找的東西',['遮光窗簾','保溫便當盒'],'overtime'),
'''start(()=>{const w=v('w'),a=v('a'),D=[1,2,3].map(i=>v('d'+i)),T=[1,2,3].map(i=>v('h'+i)),g=v('g');if(!(w>0&&a>=0&&[...D,...T,g].every(x=>x>=0)))return bad();
if(D[0]&&T[0]>4)return show('','平日最多加班 4 小時',[]);if((D[1]&&T[1]>12)||(D[2]&&T[2]>12))return show('','一天最多上班 12 小時',[]);if(D[0]+D[1]+D[2]>31)return show('','天數超過一個月',[]);
const m=Math.min,M=Math.max,Z=[4/3,5/3,4/3,5/3,8/3,1],C=Z.map((z,i)=>$('r'+(i+1)).value.trim()===''?z:v('r'+(i+1)));if(C.some(x=>x<0||x>20))return show('','倍數請填 0 到 20',[]);
const calc=r=>{const wk=h=>m(h,2)*r[0]+M(0,h-2)*r[1],rest=h=>m(h,2)*r[2]+M(0,m(h,8)-2)*r[3]+M(0,h-8)*r[4],hol=h=>h>0?8*r[5]+wk(M(0,h-8)):0;return[D[0]*wk(T[0]),D[1]*rest(T[1]),D[2]*hol(T[2])]},sum=x=>x[0]+x[1]+x[2],U=calc(C),u=sum(U),H=(w+a)/240,t=H*u,law=H*sum(calc(Z)),ot=D[0]*T[0]+D[1]*T[1]+D[2]*M(0,T[2]-8),own=C.some((x,i)=>x!==Z[i]),low=C.some((x,i)=>x<Z[i]-.005);
const R=[['每小時工資',nf(H,2)+' 元'],['平日加班',nf(H*U[0])+' 元'],['休息日',nf(H*U[1])+' 元'],['國定假日',nf(H*U[2])+' 元']];if(own)R.push(['法定最低',nf(law)+' 元']);if(low)R.push(['提醒','有倍數低於法定最低']);if(a>0&&u>0)R.push(['公司只用本薪算，會少給',nf(a/240*u)+' 元']);if(g>0){const x=Math.round(t)-g;R.push([x>0?'薪資單比試算少':'薪資單比試算多',nf(Math.abs(x))+' 元'])}
R.push(['加班時數',nf(ot,ot%1?1:0)+' 小時'+(ot>54?'，超過每月 54 小時上限':ot>46?'，超過一般每月 46 小時上限':'')]);show('',nf(t)+' 元',R)})''')
def store(name,acct,sub): return f'<a href="https://s.shopee.tw/an_redir?origin_link={quote("https://shopee.tw/"+acct,safe="")}&amp;affiliate_id={SID}&amp;sub_id={sub}" rel="sponsored noopener">{name}</a>' if SID else ''
EAR=lambda sub:store('耳根清靜：耳塞、眼罩專賣店（蝦皮）','alex955162',sub)
def buy(*qs):
    if not SID: return ''
    return '<p>'+'　'.join('<a href="https://s.shopee.tw/an_redir?origin_link='+quote('https://shopee.tw/search?keyword='+quote(q),safe='')+f'&amp;affiliate_id={SID}&amp;sub_id=shiftsleep" rel="sponsored noopener">蝦皮找「{q}」</a>' for q in qs)+'</p>'
page('shift-sleep','大夜班白天睡不著？眼罩、耳塞、遮光窗簾怎麼挑','輪班、大夜班白天補眠用品怎麼挑：遮光窗簾 1、2、3 級差多少、耳塞 NRR 幾分貝才夠、眼罩看哪裡，以及先買哪一樣最划算。',f'''<h1>大夜班白天睡不著？先買這三樣</h1><p class="lead">重點是房間要暗、要安靜。最便宜的做法是先買眼罩和耳塞，有用再換遮光窗簾，窗簾挑「1 級」或遮光率 99.99% 以上。</p>
<p><img src="owl-sleep.png" width="222" height="192" alt="穿反光背心的貓頭鷹在太陽旁邊閉眼，寫著「早安，我要睡了」"></p>
<p class="note">美國國家職業安全衛生研究所（NIOSH）給夜班人員的建議，就是睡覺的地方要很暗、安靜、涼爽。{'文中的蝦皮連結是分潤連結，你從那裡購買，本站可能會收到佣金。' if SID else ''}</p>
<h2>1. 眼罩：最便宜，先試這個</h2><ul><li><b>看鼻子旁邊：</b>漏光多半從這裡來。有鼻翼擋片，或可以調整的比較好。</li><li><b>立體款：</b>眼睛前面是空的，不會壓到眼皮。</li><li><b>側睡：</b>選薄一點、扣環不在耳朵旁邊的。</li><li><b>能洗：</b>天天貼著臉，可以水洗比較實際。</li></ul><p>{EAR('shiftsleep-mask')}</p>
<h2>2. 耳塞：看 NRR，但不要全信</h2><p>NRR 是美國用的降噪標示，單位是分貝，數字越大擋越多。歐洲用的是 SNR，測法不同，數字通常比較高，兩種不能直接比。</p><ul><li><b>泡棉耳塞：</b>便宜，標示常在 NRR 30 上下。要先搓細，再塞進耳道等它膨脹。</li><li><b>矽膠耳塞：</b>可以洗，有些標示的數字比較低。</li><li><b>實際效果會打折：</b>標示是在實驗室由專人幫忙戴好測的，自己戴通常沒那麼多。</li></ul><p><b>先確認聽得到鬧鐘和火災警報。</b>耳朵會痛、流膿或聽力變差就不要再塞，去看醫生。</p><p>{EAR('shiftsleep-plug')}</p>
<h2>3. 遮光窗簾：看級數</h2><p>日本室內裝飾協會（NIF）把遮光窗簾分成三級。台灣賣場的寫法不一定相同，沒寫級數就看遮光率。</p>
<div class="scroll"><table><thead><tr><th style="white-space:nowrap">等級</th><th>遮光率</th><th>房間裡看得到什麼</th></tr></thead><tbody><tr><td style="white-space:nowrap">1 級</td><td>99.99% 以上</td><td>看不清楚人的表情</td></tr><tr><td style="white-space:nowrap">2 級</td><td>99.80% 以上，不到 99.99%</td><td>看得出臉或表情</td></tr><tr><td style="white-space:nowrap">3 級</td><td>99.40% 以上，不到 99.80%</td><td>看得到表情，但做文書工作太暗</td></tr></tbody></table></div>
<ul><li><b>差一點點，其實差很多：</b>3 級最多漏 0.6% 的光，1 級最多漏 0.01%，差了 60 倍。</li><li><b>邊緣漏光更明顯：</b>窗簾要比窗戶寬、比窗戶長，兩側盡量貼牆。門縫也會漏光。</li><li><b>租房子不能鑽洞：</b>可以找免打孔的伸縮桿，先看能不能撐住窗簾的重量。</li></ul>{buy('遮光窗簾 99.99%','免打孔 窗簾桿')}
<h2>不花錢的先做</h2><ul><li>下班到家盡快睡，不要先辦雜事。NIOSH 提到，下午 2 點前睡得越多，休息得越好。</li><li>手機關靜音，只留重要的人打得進來。</li><li>遮住電子鐘和螢幕的白光、藍光。</li></ul><p><b>下班很睏時不要為了擋光戴深色墨鏡開車或騎車。</b>有些研究人員擔心會更想睡，NIOSH 認為有人載你時再戴比較安全。</p><p>這些都試了還是長期睡不好，或上班、開車時會不小心睡著，請去看睡眠門診。</p>
<h2>順便看看加班費有沒有少算</h2><p>夜班津貼沒算進去，加班費可能會少領。<a href="overtime.html">用輪班加班費試算檢查</a>。</p>
<h2>資料來源</h2><ul><li><a href="https://archive.cdc.gov/www_cdc_gov/niosh/emres/longhourstraining/environment.html" rel="noopener">NIOSH：打造好的睡眠環境</a></li><li><a href="https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod9/05.html" rel="noopener">NIOSH：夜班後的睡眠</a>、<a href="https://www.cdc.gov/niosh/work-hour-training-for-nurses/longhours/mod6/07.html" rel="noopener">避開光線與墨鏡</a></li><li><a href="https://aswan.co.jp/content/files/brandcollection_code_list.pdf" rel="noopener">ASWAN：遮光等級說明（NIF 標準）</a></li><li><a href="https://explore.honeywell.com/rs/510-REI-219/images/HON-SoundSource-Ratings-Labels.pdf" rel="noopener">Honeywell：NRR 標示說明</a></li></ul><p class="note">查詢日期：2027 年 1 月 1 日。眼罩和窗簾的挑法是照用途整理的，我們沒有實際測試商品。本頁不是醫療建議。</p>''')
page('dca','定期定額試算｜每月投資幾年後有多少','輸入每月投資金額、年化報酬率和年數，算出期末金額、總投入、獲利，以及扣掉通膨後的購買力。','''
<h1>定期定額試算</h1><p class="lead">每月存一筆，看看幾年後可能有多少，以及那筆錢換成今天的購買力是多少。</p>'''+tool(fld('p','一開始先投入（元）',0,'1')+fld('c','每月投入（元）',5000,'1')+fld('r','假設年化報酬率（%）',5,'any',-50)+fld('y','投資幾年',20,'1')+fld('i','假設每年通膨（%）',2),'期末金額')+'''
<h2>報酬率要填多少</h2><p>沒有人知道未來的報酬率。建議填三次看看：一次保守、一次普通、一次填負數，三個結果都能接受，再決定要不要投入。</p>
<h2>怎麼算的</h2><p>假設每個月初投入，報酬每月平均複利，沒有扣掉手續費、基金費用和稅。真實市場會上下波動，結果會和這裡不同，也可能虧損。</p>''',
'''start(()=>{const p=v('p'),c=v('c'),r=v('r')/100,n=Math.min(1200,Math.round(v('y')*12)),i=v('i')/100;if(!(n>0&&p+c>0&&r>-1&&i>-1))return bad();const m=Math.pow(1+r,1/12);let x=p;for(let k=0;k<n;k++)x=(x+c)*m;const inp=p+c*n,g=x-inp;
show('',nf(x)+' 元',[['總共投入',nf(inp)+' 元'],[g<0?'虧損':'獲利',nf(Math.abs(g))+' 元'],['期末是投入的',nf(x/inp,2)+' 倍'],['換成今天的購買力',nf(x/Math.pow(1+i,n/12))+' 元']])})''')
page('loan','貸款月付試算｜本息平均攤還、總利息與含費用年利率','輸入貸款金額、年利率、年數和開辦費，算出每月月付金、總利息，以及把費用算進去的年利率。適用房貸、信貸、車貸。','''
<h1>貸款月付試算</h1><p class="lead">房貸、信貸、車貸都可以用。把開辦費算進去，才看得出哪一家比較便宜。</p>'''+tool(fld('a','貸款金額（元）',500000,'1')+fld('r','年利率（%）',3)+fld('y','還款年數',5)+fld('f','開辦費等費用（元）',5000,'1'),'每月要還')+'''
<h2>為什麼要看含費用的年利率</h2><p>有些貸款利率低，但開辦費高。把費用當成一開始就先扣掉的錢，再換算成年利率，兩個方案才能放在一起比。</p>
<h2>怎麼算的</h2><p>採用本息平均攤還，每個月還一樣的金額，整段期間利率不變，沒有寬限期。銀行會處理尾數，實際金額可能差幾元，請以契約為準。</p>''',
'''start(()=>{const a=v('a'),r=v('r')/1200,n=Math.round(v('y')*12),f=v('f');if(!(a>0&&n>0&&f<a))return bad();const M=r?a*r/(1-Math.pow(1+r,-n)):a/n,pv=x=>x<1e-12?M*n:M*(1-Math.pow(1+x,-n))/x,e=solve(x=>pv(x)-(a-f),0,1)*1200;
show('',nf(M)+' 元',[['還款期數',nf(n)+' 個月'],['總利息',nf(M*n-a)+' 元'],['利息加費用',nf(M*n-a+f)+' 元'],['總共要還',nf(M*n)+' 元'],['含費用的年利率（約）',nf(e,2)+'%']])})''')
page('irr','儲蓄險真實年利率試算｜IRR 計算','輸入每年繳多少、繳幾年、第幾年領回多少，算出儲蓄險換算後的真實年利率（IRR），方便和定存比較。','''
<h1>儲蓄險真實年利率</h1><p class="lead">保單寫的「宣告利率」不等於你實際賺到的利率。填保單上的數字，換算成一年幾 %。</p>'''+tool(fld('p','每年繳多少（元）',100000,'1')+fld('n','繳幾年',6,'1',1)+fld('m','第幾年底領回',10,'1',1)+fld('l','領回多少（解約金或滿期金，元）',660000,'1'),'真實年利率')+'''
<h2>怎麼看結果</h2><p>拿這個數字和同樣期間的定存利率比。提早解約通常會領得比較少，可以把「第幾年底領回」改成較早的年份，填保單上那一年的解約金，看看會不會虧。</p>
<h2>怎麼算的</h2><p>這是內部報酬率（IRR）。假設每年年初繳費，領回那一年的年底一次拿到錢，中間沒有領回。分紅和宣告利率可能會變，填「保證」的金額會比較保守。保險的保障價值沒有算在裡面。</p>''',
'''start(()=>{const p=v('p'),n=Math.round(v('n')),m=Math.round(v('m')),l=v('l');if(!(p>0&&n>0&&n<=100&&m<=120&&l>0))return bad();if(m<n)return show('','領回要在繳完之後',[]);const e=Math.round(1e4*solve(r=>{let s=0;for(let i=0;i<n;i++)s+=p*Math.pow(1+r,m-i);return l-s},-.99,10))/100,g=l-p*n;
show(e>0?'up':e<0?'down':'',nf(e,2)+'%',[['總共繳',nf(p*n)+' 元'],[g<0?'少拿回':'多拿回',nf(Math.abs(g))+' 元'],['期間',m+' 年']])})''')
page('card','信用卡循環利息試算｜每月還多少、多久還完','輸入未繳卡費、循環年利率和每月還款金額，算出幾個月還完、總共付多少利息。','<h1>卡費還款試算</h1><p class="lead">卡費沒有全部繳完時，看看多久才還得完，要多付多少利息。</p>'+tool(fld('a','還沒繳的卡費（元）',50000,'1')+fld('r','循環年利率（%，看帳單）',15)+fld('m','每月還多少（元）',3000,'1'),'還完要多久')+"""
<h2>怎麼看結果</h2><p>把每月還款多加 1,000 元試試看，通常會少付不少利息。如果每月還的錢比利息還少，欠款會越來越多。</p><p>還不出來時，先打電話給發卡銀行談分期或協商，不要再借另一筆高利率的錢來還。</p>
<h2>怎麼算的</h2><p>假設不再刷新的消費，每月計息一次，沒有加上違約金。銀行是逐日計息，實際金額請看帳單。</p>""","""start(()=>{const a=v('a'),r=v('r')/1200,m=v('m');if(!(a>0&&m>0))return bad();if(m<=a*r)return show('up','還不完',[['第一個月利息',nf(a*r)+' 元'],['每月至少要還超過',nf(a*r)+' 元']]);let b=a,n=0,t=0;while(b>.005&&n<1200){const i=b*r;t+=i;b=Math.max(0,b+i-m);n++}
if(b>.005)return show('up','超過 100 年',[]);show('',n+' 個月',[['總利息',nf(t)+' 元'],['總共要還',nf(a+t)+' 元'],['第一個月利息',nf(a*r)+' 元']])})""")
page('goal','存錢目標試算｜每月要存多少才夠','輸入目標金額、年數、已有存款和年利率，算出每個月要存多少。','<h1>存錢目標試算</h1><p class="lead">想存到一筆錢，換算成每個月要存多少。</p>'+tool(fld('g','目標金額（元）',300000,'1')+fld('p','現在已經有（元）',30000,'1')+fld('y','幾年後要用',3)+fld('r','假設年利率（%）',1.5),'每月要存')+"""
<h2>利率要填多少</h2><p>三年內要用的錢，填定存利率比較實際。填太高的報酬率，算出來的金額會太少，到時候可能不夠。</p><h2>怎麼算的</h2><p>假設每個月初存入，利息每月複利，沒有扣稅。</p>""","""start(()=>{const g=v('g'),p=v('p'),n=Math.round(v('y')*12),r=v('r')/100;if(!(g>0&&n>0&&r>-1))return bad();const m=Math.pow(1+r,1/12),A=p*Math.pow(m,n),f=m==1?n:m*(Math.pow(m,n)-1)/(m-1),c=Math.max(0,Math.ceil((g-A)/f-1e-6));
show('',nf(c)+' 元',[['要存',n+' 個月'],['自己存的錢',nf(p+c*n)+' 元'],['利息約',nf(A+c*f-p-c*n)+' 元']])})""")
# 每日財金：資料在 _build/news.json，最新的放最前面，網頁只顯示最近 14 天
E=html.escape;N=json.loads((Path(__file__).parent/'news.json').read_text(encoding='utf-8'))
W='一二三四五六日';out=''
for k,d in enumerate(N[:14]):
    t=datetime.date.fromisoformat(d['date']);out+=f"<h2>{t.year} 年 {t.month} 月 {t.day} 日（{W[t.weekday()]}）</h2>"
    for i in d['items']:
        for u in [i['url']]: assert u.startswith('https://')
        go=f' <a href="{i["tool"]}.html">{E(i["tool_text"])}</a>' if i.get('tool') else ''
        out+=f'<div class="it"><b class="num {i.get("dir","")}">{E(i["num"])}</b><div><h3>{E(i["title"])}</h3><p>{E(i["text"])}{go}</p><p class="note">來源：<a href="{E(i["url"])}" rel="noopener">{E(i["src"])}</a></p></div></div>'
    if d.get('next'): out+='<p class="note">接下來：'+E(d['next'])+'</p>'
page('news','每日財金重點｜台股、利率與經濟數據','每天整理台股收盤、利率和重要經濟數據，附上原始來源，用白話說明和你的錢有什麼關係。','<h1>每日財金重點</h1><p class="lead">只整理已經公布的數字，附上來源。不預測漲跌，不推薦股票。</p>'+out+'<p class="note">內容由 AI 協助整理，可能有錯，重要決定前請點來源確認。</p>')
page('about','關於與資料來源｜算清楚財經工具','算清楚財經工具的製作者、計算方式、資料來源與隱私說明。','''
<h1>關於這個網站</h1><p class="lead">由「報表小幫手」製作，使用 AI 協助開發。工具都是免費的。</p>
<h2>這裡不做的事</h2><p>不推薦股票，不報明牌，不帶群組，也不代操。如果有人用這個網站的名義找你投資，請不要相信。</p>
<h2>隱私</h2><p>你輸入的數字只在你的瀏覽器裡計算，網站不會收到。網站用 GoatCounter 統計每頁的瀏覽次數、從哪個網站來、瀏覽器和大概的國家地區，不使用 Cookie，也不會記錄你輸入的內容。網站放在 GitHub Pages，GitHub 可能會記錄訪客的 IP 位址。</p>
<h2>資料來源</h2><p>當沖證交稅 0.15% 實施到 2027 年底：<a href="https://www.ctee.com.tw/news/20250101700052-430104">工商時報報導</a>。稅率和費率可能會改，最後檢查日期：2026 年 12 月 23 日。</p><p>加班費倍率和工時上限：<a href="https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=N0030001">勞動基準法</a>第 24、30、32、36、39 條。最後檢查日期：2026 年 12 月 24 日。</p>''')
(O/'style.css').write_text(CSS,encoding='utf-8');(O/'common.js').write_text(JS,encoding='utf-8')
(O/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {U}sitemap.xml\n')
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{x}</loc></url>' for x in ['']+[s+'.html' for s,_ in NAV]+['about.html','shift-sleep.html','order-merge/','fishing/','fishing/game.html','fishing/ultegra-stradic.html','fishing/exist-27-22.html','fishing/pe-line.html','fishing/rod-power.html','fishing/reel-oil.html'])+'</urlset>\n')
