"""產生 fishing/ 釣具新品頁。新品在 _build/gear.json，EXIST 比較在 _build/reel.json。執行：python3 _build/fishing.py"""
import json,html,re,sys,datetime as dt
from pathlib import Path
B=Path(__file__).resolve().parent;O=B.parent/'fishing';O.mkdir(exist_ok=True);E=html.escape
G=json.loads((B/'gear.json').read_text(encoding='utf-8'));D=json.loads((B/'reel.json').read_text(encoding='utf-8'));I=G['items']
CATS=['捲線器','釣竿','假餌','冰箱','包袋、竿袋','線組、配件'];HOST={'DAIWA':'https://www.daiwa.com/jp/','SHIMANO':'https://fish.shimano.com/ja-JP/'}
# 檢查資料，錯了就不產生
err=[];seen=set()
for x in I:
    t=f"{x.get('m')} {x.get('name')}"
    if not re.fullmatch(r'20\d\d-(0[1-9]|1[0-2])',x['m']): err.append(t+'：月份格式錯誤')
    if x['cat'] not in CATS: err.append(t+'：分類錯誤')
    if x['kind'] not in ('新品','加款',''): err.append(t+'：kind 錯誤')
    if not x['url'].startswith(HOST.get(x['brand'],'?')): err.append(t+'：網址不是該品牌官網')
    if not re.fullmatch(r'[1-9]\d{0,2}(,\d{3})*(～[1-9]\d{0,2}(,\d{3})*)?',x['price']): err.append(t+'：價格格式錯誤')
    else:
        p=[int(v.replace(',','')) for v in x['price'].split('～')]
        if p!=sorted(p): err.append(t+'：價格上下限相反')
    k=(x['m'],x['url'],x['name'])
    if k in seen: err.append(t+'：重複')
    seen.add(k)
if G['checked']>(dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=8)).date().isoformat(): err.append('查詢日期是未來')
if err: print('沒有通過：\n'+'\n'.join(err));sys.exit(1)
I.sort(key=lambda x:(x['m'],CATS.index(x['cat']),x['brand']))
U='https://wuzhengji251-png.github.io/fishing/';ck='{} 年 {} 月 {} 日'.format(*map(int,G['checked'].split('-')))
CSS=''':root{color-scheme:light;--sea:#0b6fa4;--deep:#084b70;--sky:#e6f4fb;--ink:#16303d;--mut:#557080;--line:#d5e3ea;--hot:#c2410c;--ok:#12694a}
*{box-sizing:border-box;min-width:0}body{margin:0;background:#fff;color:var(--ink);font:17px/1.7 "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}h1,h2,h3,p{margin:0}a{color:var(--sea)}.in{max-width:1080px;margin:auto;padding-inline:max(18px,4vw)}
:focus-visible{outline:3px solid #f59e0b;outline-offset:2px}
header .in{display:flex;flex-wrap:wrap;gap:0 22px;align-items:center;padding-block:6px}header a{min-height:44px;display:inline-flex;align-items:center;text-decoration:none;color:var(--ink)}header .b{font-weight:900;font-size:20px;color:var(--deep);margin-right:auto}header [aria-current]{color:var(--sea);font-weight:700}
.hero{background:linear-gradient(#bfe3f5,#e6f4fb 70%);padding-top:44px}.hero h1{font-size:clamp(32px,5.6vw,52px);line-height:1.2;font-weight:900;color:var(--deep);text-wrap:balance}.hero p{margin-top:10px;max-width:36em;color:#24485a}.hero .up{font-size:15px}.hero svg{display:block;width:100%;height:46px;margin-top:22px}
.bar{position:sticky;top:0;z-index:2;background:#fff;border-bottom:1px solid var(--line);padding-block:10px}.chips{display:flex;gap:8px;overflow-x:auto;padding:2px}.chips button{flex:none;min-height:44px;padding-inline:16px;border:1px solid var(--line);border-radius:22px;background:#fff;color:var(--ink);font:inherit;font-size:16px;cursor:pointer}.chips button[aria-pressed=true]{background:var(--sea);border-color:var(--sea);color:#fff;font-weight:700}
.f2{display:grid;grid-template-columns:1fr auto auto;gap:8px;margin-top:8px}input,select{min-height:44px;width:100%;font:inherit;font-size:16px;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:8px;padding-inline:12px}
main{padding-block:10px 56px}main h2{font-size:26px;font-weight:900;color:var(--deep);margin:34px 0 12px}main h2 small{font-size:16px;font-weight:400;color:var(--mut);margin-left:8px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}.c{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:12px;padding:16px;background:#fff}.c h3{font-size:18px;line-height:1.4;margin-top:6px;overflow-wrap:anywhere}.t{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:14px;color:var(--mut)}.t b{color:var(--ink)}.k{font-weight:700;color:var(--hot)}.k.a{color:var(--ok)}.c p{font-size:15px;color:var(--mut);margin-top:4px}.c .p{margin-top:auto;padding-top:10px;display:flex;justify-content:space-between;align-items:center;gap:10px;color:var(--ink);font-size:18px;font-weight:700;font-variant-numeric:tabular-nums}.p a{font-size:15px;font-weight:400;min-height:44px;display:inline-flex;align-items:center;flex:none}
.box{background:var(--sky);border-radius:12px;padding:20px;margin-top:34px}.none{padding:40px 0;color:var(--mut)}
.sc{overflow-x:auto;margin-top:14px;border:1px solid var(--line);border-radius:12px}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:10px 14px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}tr:last-child td{border-bottom:0}th{font-size:15px;color:var(--deep);background:var(--sky)}th:first-child,td:first-child{text-align:left}td:first-child{font-weight:700}td small{display:block;color:var(--mut);font-size:14px;font-weight:400}.chg{font-weight:700;color:var(--hot)}ul{padding-left:1.2em;max-width:42em}li{margin:6px 0}.txt p{max-width:42em}
footer{background:var(--sky);padding-block:24px;font-size:15px;color:var(--mut)}footer p{max-width:56em;margin-top:8px}
@media(max-width:600px){.f2{grid-template-columns:1fr 1fr}.f2 input{grid-column:1/-1}header .b{width:100%}.g{grid-template-columns:minmax(0,1fr)}}'''
WAVE='<svg viewBox="0 0 1200 46" preserveAspectRatio="none" aria-hidden="true"><path d="M0 24Q75 4 150 24T300 24T450 24T600 24T750 24T900 24T1050 24T1200 24V46H0Z" fill="#fff"/></svg>'
def page(f,title,desc,hero,body,js=''):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in [('index.html','全部新品'),('exist-27-22.html','27 EXIST 比 22'),('pe-line.html','PE 線幾號幾磅')]);url=U+('' if f=='index.html' else f)
    (O/f).write_text(f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><link rel="stylesheet" href="style.css"></head>
<body><header><div class="in"><a class="b" href="index.html">釣具新品日曆</a>{nav}</div></header><div class="hero"><div class="in">{hero}</div>{WAVE}</div>{body}
<footer><div class="in"><p>價格是日本未稅定價（日圓），不是台灣售價。規格和上市時間可能更改，購買前請看官網。</p><p>由 AI 整理官網公開資料，沒有實際使用過這些產品。本站與 DAIWA、SHIMANO 無關，不是官方網站，目前沒有放廣告或分潤連結。</p><p>網站用 GoatCounter 統計瀏覽次數，不使用 Cookie。官網資料最後查詢：{ck}</p></div></footer>{f"<script>{js}</script>" if js else ""}<script data-goatcounter="https://fishing-tw.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>''',encoding='utf-8')
def card(x):
    k={'新品':'<span class="k">全新</span>','加款':'<span class="k a">加款、加色</span>','':''}[x['kind']]
    return f'''<article class="c" data-c="{x['cat']}" data-b="{x['brand']}" data-k="{x['kind']}"><div class="t"><b>{x['brand']}</b><span>{x['cat']}{'・'+E(x['sub']) if x['sub'] else ''}</span>{k}</div><h3 lang="ja">{E(x['name'])}</h3>{'<p>'+E(x['note'])+'</p>' if x['note'] else ''}<div class="p"><span>¥{x['price']}</span><a href="{E(x['url'])}" rel="noopener">看官網</a></div></article>'''
out=''
for m in sorted({x['m'] for x in I}):
    y,n=m.split('-');L=[x for x in I if x['m']==m];out+=f'<section><h2>{y} 年 {int(n)} 月<small>{len(L)} 項</small></h2><div class="g">{"".join(map(card,L))}</div></section>'
chips='<button aria-pressed="true" data-v="">全部</button>'+''.join(f'<button aria-pressed="false" data-v="{c}">{c}</button>' for c in CATS if any(x['cat']==c for x in I))
page('index.html','2027 釣具新品日曆｜DAIWA、SHIMANO 捲線器、釣竿、假餌上市時間','整理 DAIWA 和 SHIMANO 官網公布的釣具新品：捲線器、釣竿、假餌、冰箱和配件的日本上市月份與定價，可依種類和品牌篩選，附官網連結。',
f'<h1>最近有什麼新釣具？</h1><p>DAIWA 和 SHIMANO 官網公布的 {len(I)} 項新品，照日本上市月份排好。只放官網查得到的，不放傳聞。</p><p class="up">官網資料最後查詢：{ck}</p>',
f'''<div class="bar"><div class="in"><div class="chips" role="group" aria-label="種類">{chips}</div><div class="f2"><input id="q" type="search" placeholder="搜尋名稱，例如 EXIST、香魚" aria-label="搜尋"><select id="b" aria-label="品牌"><option value="">全部品牌</option><option>DAIWA</option><option>SHIMANO</option></select><select id="k" aria-label="新品類型"><option value="">新品和加款</option><option value="新品">只看全新</option></select></div></div></div>
<main class="in">{out}<p class="none" id="n" hidden>沒有符合的釣具，換個條件試試。</p><div class="box"><h3>27 EXIST 值得換嗎？</h3><p>我們把 27 和 22 的規格逐款並排，連重量差幾克都算好了。<a href="exist-27-22.html">看比較</a></p></div><div class="box"><h3>PE 線幾號是幾磅？</h3><p>4 款 PE 線的官網磅數並排，也可以從磅數反查號數。<a href="pe-line.html">看對照表</a></p></div></main>''',
'''const $=s=>[...document.querySelectorAll(s)],id=i=>document.getElementById(i);let c='';const go=()=>{const q=id('q').value.trim().normalize('NFKC').toLowerCase(),b=id('b').value,k=id('k').value;let t=0;$('section').forEach(s=>{let n=0;s.querySelectorAll('.c').forEach(e=>{const ok=(!c||e.dataset.c===c)&&(!b||e.dataset.b===b)&&(!k||e.dataset.k===k)&&(!q||e.textContent.normalize('NFKC').toLowerCase().includes(q));e.hidden=!ok;e.style.display=ok?'':'none';n+=ok});s.hidden=!n;s.querySelector('small').textContent=n+' 項';t+=n});id('n').hidden=t>0};$('.chips button').forEach(x=>x.onclick=()=>{c=x.dataset.v;$('.chips button').forEach(y=>y.setAttribute('aria-pressed',y===x));go()});id('q').oninput=id('b').onchange=id('k').onchange=go;go()''')
# EXIST 比較
N={r[0]:r for r in D['exist27']};assert len(N)==24
def ch(o,n,u,d=0):
    x=round(n-o,1);return f'{n:.{d}f}{u}<small>{"不變" if x==0 else f"<span class=chg>{x:+.{d}f}</span>（原 {o:.{d}f}）"}</small>'
pe=lambda s:s.replace('-',' 號 ')+' m';rows=''
for k,v in D['exist22'].items():
    n=N[v[5]];rows+=f'<tr><td>{k}<small>→ {n[0]}</small></td><td>{ch(v[0],n[1]," g")}</td><td>{ch(v[1],n[2]," cm")}</td><td>{ch(v[2],n[3],"",1)}</td><td>{ch(v[3],n[4]," kg")}</td><td>{pe(n[5])}<small>{"不變" if v[4]==n[5] else "原 "+pe(v[4])}</small></td></tr>'
full=''.join(f'<tr><td>{r[0]}</td><td>{r[1]} g</td><td>{r[2]} cm</td><td>{r[3]:.1f}</td><td>{r[4]} kg</td><td>{pe(r[5])}</td><td>{r[6]:,}</td><td>2027 年 {r[7]} 月</td></tr>' for r in D['exist27'])
page('exist-27-22.html','27 EXIST 和 22 EXIST 差在哪？逐款規格比較','把 DAIWA 27 EXIST 和 22 EXIST 相近的型號並排，算出自重、每圈收線、齒輪比、最大煞車力和 PE 線容量差多少，附 27 EXIST 全部 24 款規格與定價。',
'<h1>27 EXIST 和 22 EXIST 差在哪？</h1><p>只看數字，27 EXIST 沒有變輕。小型號幾乎一樣，中大型號變重，其中多數能裝更粗或更長的線。</p>',
f'''<main class="in txt"><h2>先看重點</h2><ul><li><b>2000、2500S 型號：</b>自重完全一樣，齒輪比和收線長度只有 H 款少一點點。</li><li><b>PC LT2500 和 3000 以上：</b>重了 5 到 20 g。4000 和 5000 的最大煞車力從 10 kg 提高到 12 kg。</li><li><b>5000 型號：</b>現在只有比較重的 HD 版本。</li><li><b>軸承：</b>LT 單搖臂款從 12/1 顆變成 13/1 顆。</li></ul>
<h2>逐款比較</h2><p>左邊是 22 的型號，箭頭後面是規格最接近的 27。大字是 27 的數字，小字是和 22 的差別。有些型號定位不完全相同，例如 LT3000S 變成線杯比較深的 LT3000。</p>
<div class="sc"><table><thead><tr><th>22 → 27</th><th>自重</th><th>每圈收線</th><th>齒輪比</th><th>最大煞車力</th><th>PE 線容量</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>價格要注意</h2><p>27 EXIST 日本未稅定價是 99,000 到 118,000 日圓，官網寫明是「廠商指定價格」。22 EXIST 是「建議售價」，店家可以打折，所以不能只拿兩代的定價來比，要看實際賣多少。</p>
<h2>要不要換？</h2><ul><li><b>用 22 的 2000 或 2500S：</b>規格差不多，光看數字沒有非換不可的理由。手感有沒有差，要到店裡轉轉看才知道。</li><li><b>常用 LT4000-XH：</b>煞車力多 2 kg、重 5 g，線容量沒變。</li><li><b>常用 5000：</b>煞車力和線容量都增加，但重了 20 g。</li><li><b>還沒買過 EXIST：</b>先比較 22 的實際售價，再決定要不要等新款。</li></ul>
<h2>27 EXIST 全部 24 款</h2><div class="sc"><table><thead><tr><th>型號</th><th>自重</th><th>每圈收線</th><th>齒輪比</th><th>最大煞車力</th><th>PE 線容量</th><th>未稅定價（日圓）</th><th>日本上市</th></tr></thead><tbody>{full}</tbody></table></div>
<p style="margin-top:18px">來源：27 EXIST 的資料來自 <a href="https://www.daiwa.com/jp/product/qljshsl" rel="noopener">DAIWA 官網</a>。22 EXIST 的官網規格頁已經換成新款，數字用<a href="https://cybangler.com/22-exist-lt-pc-guide/" rel="noopener">日本釣魚網站</a>和<a href="https://jdmtackleheaven.com/collections/daiwa-22-exist" rel="noopener">釣具店</a>的規格表互相核對。</p></main>''')
# PE 線號數和磅數，資料在 pe.json
P=json.loads((B/'pe.json').read_text(encoding='utf-8'));L=P['lines'];S=['0.6','0.8','1','1.2','1.5','2','2.5','3','4'];KG=0.45359237
for x in L:
    v=[x['lb'][s] for s in S if s in x['lb']];assert v==sorted(set(v)),x['name']
pd='{} 年 {} 月 {} 日'.format(*map(int,P['checked'].split('-')))
rg=lambda s:(min(x['lb'][s] for x in L if s in x['lb']),max(x['lb'][s] for x in L if s in x['lb']))
hd=''.join(f'<th>{x["brand"]}<br><span lang="ja" style="display:inline-block;width:6.5em;white-space:normal;overflow-wrap:anywhere;font-weight:400;font-size:14px">{E(x["name"])}</span></th>' for x in L)
t1=''.join(f'<tr><td>{s} 號</td>'+''.join(f'<td>{x["lb"][s]:g} 磅</td>' if s in x['lb'] else '<td>－</td>' for x in L)+f'<td>{rg(s)[0]*KG:.1f}～{rg(s)[1]*KG:.1f} kg</td></tr>' for s in S)
def need(x,n): return next((s+' 號' for s in S if x['lb'].get(s,0)>=n),'－')
t2=''.join(f'<tr><td>{n} 磅<small>{n*KG:.1f} kg</small></td>'+''.join(f'<td>{need(x,n)}</td>' for x in L)+'</tr>' for n in (10,12,16,20,25,30,40))
t3=''.join(f'<tr><td>{s} 號</td><td>{a:g} kg</td><td>{b:g} kg</td><td>{(b-a)/a*100:.0f}%</td><td>{d:.3f} mm</td></tr>' for s,(a,b,d) in P['duel'].items())
f1=lambda s:'{:g}～{:g} 磅'.format(*rg(s))
page('pe-line.html','PE 線幾號是幾磅？號數、磅數、公斤對照表','PE 線 0.6 號到 4 號的磅數對照：VARIVAS、DAIWA、DUEL 共 4 款線的官網數字並排，附公斤換算和磅數反查號數，並說明同一號數為什麼磅數不同。',
f'<h1>PE 線幾號是幾磅？</h1><p>PE 1 號大約是 {f1("1")}，0.6 號是 {f1("0.6")}，2 號是 {f1("2")}。這是 4 款線的官網數字，每款不同，只能當參考值，最後要看你那捲線的包裝。</p>',
f'''<main class="in txt"><h2>號數對磅數</h2><p>磅數是各品牌官網寫的。最右欄是把最低和最高的磅數換算成公斤（1 磅約 0.4536 公斤），可能和官網的公斤欄差一點點。手機上可以左右滑動表格。</p>
<div class="sc"><table><thead><tr><th>號數</th>{hd}<th>換算公斤</th></tr></thead><tbody>{t1}</tbody></table></div><p>「－」表示查到的規格表沒有這個號數。</p>
<h2>從磅數反查號數</h2><p>想要至少幾磅，最細要用到幾號？只比上表有列的號數，「－」表示表裡最粗的也不到。</p>
<div class="sc"><table><thead><tr><th>至少要</th>{hd}</tr></thead><tbody>{t2}</tbody></table></div>
<h2>竿子標 4～8 磅，要用幾號 PE？</h2><ul><li><b>先找竿子上有沒有另外標 PE 號數。</b>有的話直接照那個範圍選，不用自己換算。</li><li><b>只有標磅數：</b>表裡的 4 款線，0.6 號就有 {f1("0.6")}，已經超過 8 磅。只照磅數對，會落在比 0.6 號更細的線，表裡沒有列。</li><li><b>想用更粗的線：</b>線的強度會超過竿子標示的上限，先問竿子的廠商或店家能不能這樣配，不要拉到線的最大磅數。</li></ul>
<h2>同樣 1 號，為什麼磅數不一樣？</h2><ul><li><b>號數講的是粗細，不是強度。</b>不同的原絲和編法，同一號數的強度就會不同。</li><li><b>各家寫的強力也不一定是同一種。</b>VARIVAS 寫「Max. lb」，DUEL 寫「MAX 直線強力」，DAIWA 這款只寫「強力」，沒有註明是最大還是平均。</li><li><b>同一捲線也可能有兩個數字。</b>DUEL HARDCORE X8 同時列出標準強力和 MAX 直線強力，1 號分別是 {P["duel"]["1"][0]:g} kg 和 {P["duel"]["1"][1]:g} kg。比較兩款線之前，先確認看的是同一種數字。</li></ul>
<div class="sc"><table><thead><tr><th>DUEL HARDCORE X8</th><th>標準強力</th><th>MAX 直線強力</th><th>MAX 多出</th><th>標準直徑</th></tr></thead><tbody>{t3}</tbody></table></div>
<h2>資料來源</h2><ul>{"".join(f'<li>{x["brand"]}：<a href="{x["url"]}" rel="noopener" lang="ja">{E(x["name"])}</a>（欄位名稱：<span lang="ja">{x["label"]}</span>）</li>' for x in L)}</ul><p>查詢日期：{pd}。號數沒有全部列出，例如 DAIWA 還有 0.4 號和 5 號以上。本站與 VARIVAS、DUEL 也沒有關係，沒有實際測試過這些線。</p></main>''')
(O/'style.css').write_text(CSS,encoding='utf-8')
# 舊網址轉址
R=B.parent/'reel'
for f in ('index.html','exist-27-22.html'):
    t='../fishing/'+('' if f=='index.html' else f);(R/f).write_text(f'<!DOCTYPE html><html lang="zh-Hant-TW"><meta charset="utf-8"><title>已搬家</title><link rel="canonical" href="{U}{"" if f=="index.html" else f}"><meta http-equiv="refresh" content="0;url={t}"><p><a href="{t}">頁面已搬到這裡</a></p></html>',encoding='utf-8')
print(f'通過，已產生 fishing/，共 {len(I)} 項，查詢日期 {G["checked"]}')
