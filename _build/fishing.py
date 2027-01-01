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
# 分潤連結在 shop.json：id 是蝦皮分潤 ID（本來就會出現在公開連結裡），pages 是每頁要放的搜尋字 q，或現成的分潤短連結 url。id 空白時 q 不會顯示，網頁不變
# 連結格式照蝦皮官方說明 https://help.shopee.tw/portal/10/article/172901 ：s.shopee.tw/an_redir?origin_link=…&affiliate_id=…&sub_id=…
from urllib.parse import quote
SJ=json.loads((B/'shop.json').read_text(encoding='utf-8'));SH={};PG=('index.html','ultegra-stradic.html','exist-27-22.html','pe-line.html','rod-power.html','reel-oil.html')
if not re.fullmatch(r'\d*',SJ['id']): err.append('shop.json：id 只能是數字')
def shop(q,sub): return 'https://s.shopee.tw/an_redir?origin_link='+quote('https://shopee.tw/search?keyword='+quote(q),safe='')+'&affiliate_id='+SJ['id']+'&sub_id=fishing-'+sub
# 新品卡片的搜尋字：捲線器用品牌加型號，其他用品牌加中文種類（日文商品名在蝦皮多半搜不到）
def term(x):
    b,c,t,n=x['brand'],x['cat'],x['sub'],x['name']
    has=lambda *k:any(i in t for i in k)
    if c=='捲線器':
        w=re.sub(r'^\d\d |（.*?）','',n).split();return b+' '+' '.join(w[:2] if w[0] in ('OCEA','TOURNAMENT') else w[:1])
    if c=='釣竿': return b+' '+('溪流竿' if t=='溪流' else '香魚竿' if t=='香魚' else '磯釣竿' if has('磯釣') else '池釣竿' if has('池釣') else '路亞竿' if has('路亞','鱸魚','鱒魚','岸拋') else '船釣竿')
    if c=='假餌': return b+' '+('木蝦' if t=='軟絲' else '透抽 假餌' if has('透抽') else '鐵板' if has('鐵板') else '路亞 假餌')
    if c=='冰箱': return b+' 釣魚冰箱'
    if c=='包袋、竿袋': return b+' '+('竿袋' if t=='竿袋' else '餌桶' if has('餌桶') else '釣魚包')
    return {'撈網':b+' 撈網','魚群探測器':'魚群探測器','釣線（碳纖線）':b+' 碳纖線','船釣釣組':'船釣 釣組','電池':'電動捲線器 電池'}.get(t,b+' 釣魚 配件')
for f,v in SJ['pages'].items():
    if f not in PG: err.append(f+'：shop.json 沒有這個頁面')
    for x in v:
        if x.get('shop'):
            if not re.fullmatch(r'[\w.]+',x['shop']) or not x.get('name'): err.append(f+'：shop 要填蝦皮賣場帳號，還要有 name')
            elif SJ['id']: SH.setdefault(f,[]).append({'name':x['name'],'url':'https://s.shopee.tw/an_redir?origin_link='+quote('https://shopee.tw/'+x['shop'],safe='')+'&affiliate_id='+SJ['id']+'&sub_id=fishing-shop'})
        elif x.get('q'):
            if SJ['id']: SH.setdefault(f,[]).append({'name':'在蝦皮搜尋「'+x['q']+'」','url':shop(x['q'],re.sub(r'\W','',f[:-5]))})
        elif x.get('name') and re.match(r'https://(s\.shopee\.tw|shope\.ee)/\w',x.get('url','')): SH.setdefault(f,[]).append(x)
        else: err.append(f+'：要有 q，或名稱加蝦皮分潤短連結')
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
.c .s{font-size:15px;min-height:44px;display:flex;align-items:center;border-top:1px solid var(--line);margin-top:6px}
.box{background:var(--sky);border-radius:12px;padding:20px;margin-top:34px}.none{padding:40px 0;color:var(--mut)}
.sc{overflow-x:auto;margin-top:14px;border:1px solid var(--line);border-radius:12px}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:10px 14px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}tr:last-child td{border-bottom:0}th{font-size:15px;color:var(--deep);background:var(--sky)}th:first-child,td:first-child{text-align:left}td:first-child{font-weight:700}td small{display:block;color:var(--mut);font-size:14px;font-weight:400}.chg{font-weight:700;color:var(--hot)}ul{padding-left:1.2em;max-width:42em}li{margin:6px 0}.txt p{max-width:42em}
footer{background:var(--sky);padding-block:24px;font-size:15px;color:var(--mut)}footer p{max-width:56em;margin-top:8px}
@media(max-width:600px){.f2{grid-template-columns:1fr 1fr}.f2 input{grid-column:1/-1}header .b{width:100%}.g{grid-template-columns:minmax(0,1fr)}}'''
WAVE='<svg viewBox="0 0 1200 46" preserveAspectRatio="none" aria-hidden="true"><path d="M0 24Q75 4 150 24T300 24T450 24T600 24T750 24T900 24T1050 24T1200 24V46H0Z" fill="#fff"/></svg>'
def page(f,title,desc,hero,body,js=''):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in [('index.html','全部新品'),('ultegra-stradic.html','ULTEGRA 比 STRADIC'),('exist-27-22.html','27 EXIST 比 22'),('pe-line.html','PE 線幾號幾磅'),('rod-power.html','ML、M 竿差在哪'),('reel-oil.html','捲線器上什麼油')]);url=U+('' if f=='index.html' else f);sh=SH.get(f,[])
    if sh:
        a,m,b=body.rpartition('</main>') if f=='index.html' else body.partition('</table></div>');assert m
        if f!='index.html': a,m=a+m,''
        body=a+'<div class="box"><h3>到蝦皮看價格</h3><p>以下是分潤連結。你從這裡購買，本站可能會收到佣金。</p><ul>'+''.join(f'<li><a href="{E(x["url"])}" rel="sponsored noopener">{E(x["name"])}</a></li>' for x in sh)+'</ul></div>'+m+b
    (O/f).write_text(f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="style.css"></head>
<body><header><div class="in"><a class="b" href="index.html">釣具新品日曆</a>{nav}</div></header><div class="hero"><div class="in">{hero}</div>{WAVE}</div>{body}
<footer><div class="in"><p>價格是日本未稅定價（日圓），不是台灣售價。規格和上市時間可能更改，購買前請看官網。</p><p>由 AI 整理官網公開資料，沒有實際使用過這些產品。本站與 DAIWA、SHIMANO 無關，不是官方網站，{'本頁有蝦皮分潤連結，沒有放廣告' if sh else '本頁沒有放廣告或分潤連結' if any(SH.values()) else '目前沒有放廣告或分潤連結'}。</p><p>網站用 GoatCounter 統計瀏覽次數，不使用 Cookie。官網資料最後查詢：{ck}</p></div></footer>{f"<script>{js}</script>" if js else ""}<script data-goatcounter="https://fishing-tw.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>''',encoding='utf-8')
def card(x):
    k={'新品':'<span class="k">全新</span>','加款':'<span class="k a">加款、加色</span>','':''}[x['kind']]
    return f'''<article class="c" data-c="{x['cat']}" data-b="{x['brand']}" data-k="{x['kind']}"><div class="t"><b>{x['brand']}</b><span>{x['cat']}{'・'+E(x['sub']) if x['sub'] else ''}</span>{k}</div><h3 lang="ja">{E(x['name'])}</h3>{'<p>'+E(x['note'])+'</p>' if x['note'] else ''}<div class="p"><span>¥{x['price']}</span><a href="{E(x['url'])}" rel="noopener">看官網</a></div>{f'<a class="s" href="{E(shop(term(x),"card"))}" rel="sponsored noopener">蝦皮找「{E(term(x))}」</a>' if SJ['id'] else ''}</article>'''
out=''
for m in sorted({x['m'] for x in I}):
    y,n=m.split('-');L=[x for x in I if x['m']==m];out+=f'<section><h2>{y} 年 {int(n)} 月<small>{len(L)} 項</small></h2><div class="g">{"".join(map(card,L))}</div></section>'
chips='<button aria-pressed="true" data-v="">全部</button>'+''.join(f'<button aria-pressed="false" data-v="{c}">{c}</button>' for c in CATS if any(x['cat']==c for x in I))
page('index.html','2027 釣具新品日曆｜DAIWA、SHIMANO 捲線器、釣竿、假餌上市時間','整理 DAIWA 和 SHIMANO 官網公布的釣具新品：捲線器、釣竿、假餌、冰箱和配件的日本上市月份與定價，可依種類和品牌篩選，附官網連結。',
f'<h1>最近有什麼新釣具？</h1><p>DAIWA 和 SHIMANO 官網公布的 {len(I)} 項新品，照日本上市月份排好。只放官網查得到的，不放傳聞。</p><p class="up">官網資料最後查詢：{ck}{"。「蝦皮找」是分潤連結，你從那裡購買，本站可能會收到佣金；搜尋結果是同類商品，不一定有這一款。" if SJ["id"] else ""}</p>',
f'''<div class="bar"><div class="in"><div class="chips" role="group" aria-label="種類">{chips}</div><div class="f2"><input id="q" type="search" placeholder="搜尋名稱，例如 EXIST、香魚" aria-label="搜尋"><select id="b" aria-label="品牌"><option value="">全部品牌</option><option>DAIWA</option><option>SHIMANO</option></select><select id="k" aria-label="新品類型"><option value="">新品和加款</option><option value="新品">只看全新</option></select></div></div></div>
<main class="in">{out}<p class="none" id="n" hidden>沒有符合的釣具，換個條件試試。</p><div class="box"><h3>ULTEGRA 和 STRADIC 怎麼選？</h3><p>同型號的線容量、收線速度和煞車力都一樣，差在重量、價格和用料。<a href="ultegra-stradic.html">看比較</a></p></div><div class="box"><h3>27 EXIST 值得換嗎？</h3><p>我們把 27 和 22 的規格逐款並排，連重量差幾克都算好了。<a href="exist-27-22.html">看比較</a></p></div><div class="box"><h3>PE 線幾號是幾磅？</h3><p>4 款 PE 線的官網磅數並排，也可以從磅數反查號數。<a href="pe-line.html">看對照表</a></p></div><div class="box"><h3>路亞竿的 ML、M 差在哪？</h3><p>同樣寫 ML，不同種類的竿子能丟的餌重差很多。把官網規格並排給你看。<a href="rod-power.html">看比較</a></p></div><div class="box"><h3>捲線器該上油還是上脂？</h3><p>SHIMANO 和 DAIWA 對同一個部位的說法不一樣，照部位並排給你看。<a href="reel-oil.html">看對照表</a></p></div></main>''',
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
# 路亞竿硬度和餌重，資料在 rod.json
from fractions import Fraction as Fr
W=json.loads((B/'rod.json').read_text(encoding='utf-8'));Q=W['src'];OZ=28.349523125;PW=['XUL','UL','L','ML','M','MH','H']
gm=lambda r:[float(Fr(v))*OZ if r[4]=='oz' else float(v) for v in r[3]]
for r in W['lure']: assert gm(r)[0]<gm(r)[1] and r[1] in PW and r[0] in Q,r
gs=lambda r:'{}～{} g'.format(*(f'{v:.1f}' if r[4]=='oz' else f'{v:g}' for v in gm(r)))
oz=lambda v:{'3/2':'1 1/2'}.get(v,v)
wd='{} 年 {} 月 {} 日'.format(*map(int,W['checked'].split('-')))
get=lambda k,p:next((r for r in W['lure'] if r[0]==k and r[1]==p),None)
K=['fcbass','lurenist','fcsea'];hk=''.join(f'<th>{Q[k]["type"]}<br><span style="font-weight:400;font-size:14px">{Q[k]["brand"]}</span></th>' for k in K)
cell=lambda r:'<td>－</td>' if not r else f'<td>{gs(r)}'+(f'<small>{oz(r[3][0])}～{oz(r[3][1])} oz</small>' if r[4]=='oz' else '')+'</td>'
w1=''.join(f'<tr><td>{p}</td>'+''.join(cell(get(k,p)) for k in K)+'</tr>' for p in PW)
def fit(k,g): return '、'.join(r[1] for r in W['lure'] if r[0]==k and gm(r)[0]<=g<=gm(r)[1]) or '－'
w2=''.join(f'<tr><td>{g} g</td>'+''.join(f'<td>{fit(k,g)}</td>' for k in K)+'</tr>' for g in (3,5,10,15,20,30,40))
w3=''.join(f'<tr><td>{r[1]}<small>{Q[r[0]]["brand"]}</small></td><td>{r[3][0]}～{r[3][1]} 號</td><td>{r[4][0]}～{r[4][1]} 號</td><td style="white-space:normal;min-width:11em">{r[2]}</td></tr>' for r in sorted(W['egi'],key=lambda r:PW.index(r[1])))
w4=''.join(f'<tr><td>{r[1]}<small>{Q[r[0]]["type"]}</small></td><td>{gs(r)}</td><td>{f"{r[5][0]}～{r[5][1]} 磅" if r[5] else "－"}</td><td>{f"{r[6][0]}～{r[6][1]} 號" if r[6] else "－"}{f"<small>{r[6][2]}</small>" if r[6] and r[6][2] else ""}</td><td style="white-space:normal;min-width:11em">{r[2]}</td></tr>' for k in K for r in W['lure'] if r[0]==k)
ml=[gs(get(k,'ML')) for k in K];mm=gs(get('lurenist','M'));assert get('lurenist','M')[3]==get('fcsea','ML')[3]
tm=gm(get('fcsea','ML'))[1]/gm(get('fcbass','ML'))[1]
page('rod-power.html','路亞竿 ML 和 M 差在哪？硬度、餌重、線號對照表','路亞竿的 L、ML、M、MH 能丟幾克？把 DAIWA 和 Major Craft 官網的黑鱸竿、泛用竿、海鱸竿、軟絲竿規格並排，附餌重反查硬度和適合線號。',
f'<h1>路亞竿 ML 和 M 差在哪？</h1><p>M 比 ML 硬一級，能丟的餌也比較重。以 DAIWA 一款泛用竿來說，ML 是 {ml[1]}，M 是 {mm}。但字母不是統一標準，不同種類的竿子不能只比字母，要看竿子上標的餌重。</p>',
f"""<main class="in txt"><h2>同一個字母，能丟幾克？</h2><p>由軟到硬是 XUL、UL、L、ML、M、MH、H。下面是 3 個系列的官網餌重。黑鱸竿官網只寫盎司，公克是換算的（1 oz 約 28.35 g）。手機上可以左右滑動表格。</p>
<div class="sc"><table><thead><tr><th>硬度</th>{hk}</tr></thead><tbody>{w1}</tbody></table></div><p>「－」表示這個系列沒有這個硬度。</p>
<ul><li><b>同樣是 ML：</b>黑鱸竿最重到 {gm(get("fcbass","ML"))[1]:.1f} g，海鱸竿到 {gm(get("fcsea","ML"))[1]:g} g，上限差 {tm:.1f} 倍。</li><li><b>字母不同，範圍也可能一樣：</b>這款海鱸竿的 ML 和泛用竿的 M，都是 {mm}。</li><li><b>這是參考值：</b>只比了這幾款，其他廠牌和系列會不一樣。</li></ul>
<h2>從餌重反查硬度</h2><p>先想好最常丟幾克的餌，再看哪些硬度的標示範圍有包含它。</p>
<div class="sc"><table><thead><tr><th>餌重</th>{hk}</tr></thead><tbody>{w2}</tbody></table></div><p>同一格有好幾個硬度時，可以看常用的餌落在範圍的哪裡，不要剛好貼著上限或下限。用鉛頭鉤加軟蟲時，兩個的重量要加起來算。</p>
<h2>軟絲竿看的是木蝦號數</h2><p>這兩款軟絲竿的官網規格表標的是木蝦（餌木）號數，沒有寫公克，所以不能直接和上面的表比。</p>
<div class="sc"><table><thead><tr><th>硬度</th><th>木蝦</th><th>PE 線</th><th>型號</th></tr></thead><tbody>{w3}</tbody></table></div>
<p>兩個牌子的 ML 都到 3.5 號，M 都到 4 號。所以用 3.5 號木蝦，兩種硬度都在範圍內；要用到 4 號，這兩款就要選 M。</p>
<h2>第一支竿子，規格照這個順序看</h2><ul><li><b>1. 餌重：</b>標示 g 或 oz，先確定包含你要用的餌。</li><li><b>2. 線：</b>標示 lb 的通常是尼龍線或碳纖線，PE 線看號數。兩種不要混著看，PE 的磅數可以查<a href="pe-line.html">PE 線對照表</a>。</li><li><b>3. 硬度字母：</b>只拿來比同一個系列裡哪支比較硬。</li><li><b>4. 調性：</b>和硬度是兩回事，講的是竿子從哪裡開始彎。Major Craft 標 R、RF、F，分別是 Regular、Regular Fast、Fast；越偏 Fast，彎的位置越靠近竿尖。</li><li><b>5. 長度：</b>DAIWA 這款的型號 86ML，86 就是 8 呎 6 吋，後面才是硬度。</li></ul>
<h2>完整規格</h2><div class="sc"><table><thead><tr><th>硬度</th><th>餌重</th><th>線（磅）</th><th>PE 線</th><th>型號</th></tr></thead><tbody>{w4}</tbody></table></div><p>「－」表示官網規格表沒有寫。DAIWA 的磅數欄寫明是尼龍線；Major Craft 只寫「線」。</p>
<h2>資料來源</h2><ul>{"".join(f'<li>{x["brand"]}：<a href="{x["url"]}" rel="noopener" lang="ja">{E(x["name"])}</a>（{x["type"]}，{x["note"]}）</li>' for x in Q.values())}</ul><p>查詢日期：{wd}。都是日本官網的規格，台灣賣的版本請以竿身標示為準。本站與 Major Craft 也沒有關係，沒有實際使用過這些竿子。</p></main>""")
# 捲線器油和潤滑脂，資料在 oil.json
Z=json.loads((B/'oil.json').read_text(encoding='utf-8'));zd='{} 年 {} 月 {} 日'.format(*map(int,Z['checked'].split('-')))
assert all(len(r)==3 and all(r) for r in Z['spinning']+Z['daiwa']) and all(v[2].startswith('https://') for v in Z['src'].values())
wr='style="white-space:normal;min-width:11em;text-align:left"'
def oc(t):
    a,c,b=t.partition('：');return f'<td {wr}>'+(f'<b>{ {"油":"油","脂":"潤滑脂","不要上":"不要上"}[a]}</b><small>{E(b)}</small>' if c and a in ('油','脂','不要上') else E(t))+'</td>'
o1=''.join(f'<tr><td style="white-space:normal;min-width:6em">{E(a)}</td>{oc(b)}{oc(c)}</tr>' for a,b,c in Z['spinning'])
o2=''.join(f'<tr><td style="white-space:normal;min-width:9em"><span lang="ja">{E(a)}</span><small>{b}</small></td><td {wr}>{E(c)}</td></tr>' for a,b,c in Z['daiwa'])
o3=''.join(f'<li>{v[0]}：<a href="{v[2]}" rel="noopener" lang="{"en" if k=="d2" else "ja"}">{E(v[1])}</a>（{v[3]}）</li>' for k,v in Z['src'].items())
page('reel-oil.html','捲線器保養油怎麼選？油和潤滑脂各上哪裡','紡車捲線器的握把、導線輪、主軸、煞車該上油還是潤滑脂？把 SHIMANO 和 DAIWA 官網的說法照部位並排，並標出不能自己上油的地方。',
'<h1>捲線器該上油還是上脂？</h1><p>沒有一種油能用在全部的地方，而且兩個牌子的說法不同。差最多的是紡車的主軸：SHIMANO 教你在軸承處噴一點油，DAIWA 則說不要上。先看牌子，再看部位。</p>',
f'''<main class="in txt"><h2>紡車捲線器：照部位看</h2><p>油比較稀，潤滑脂（グリス，常叫牛油）比較稠。下表是兩家官網寫的做法。每個機種可以上油的地方不同，和你的說明書不一樣時，以說明書為準。手機上可以左右滑動表格。</p>
<div class="sc"><table><thead><tr><th>部位</th><th {wr}>SHIMANO</th><th {wr}>DAIWA</th></tr></thead><tbody>{o1}</tbody></table></div>
<p>DAIWA 的握把和導線輪做法來自英文網站，以澳洲氣候為例；日本官網的油品表沒有提到導線輪。</p>
<h2>這些地方不要自己上</h2><ul><li><b>DAIWA 的磁封和單向離合器：</b>官網寫明油和潤滑脂都不能加。英文網站說，磁封部位要送回服務中心保養。</li><li><b>DAIWA 的排水孔：</b>不要從這裡灌油。</li><li><b>DAIWA 紡車的主軸：</b>英文網站說，從主軸滴油是單向離合器打滑最常見的原因。</li><li><b>SHIMANO 的單向離合器：</b>絕對不能用指定以外的油或脂。</li><li><b>SHIMANO 做過撥水處理的零件：</b>沾到油會變得不撥水，所以有些不能上油。</li></ul>
<h2>DAIWA 的 5 種油品，不能用在哪裡？</h2><p>由稠到稀排列。官網列的是「不建議使用的地方」，不是建議清單。</p>
<div class="sc"><table><thead><tr><th>油品</th><th {wr}>不建議用在</th></tr></thead><tbody>{o2}</tbody></table></div>
<h2>可以兩個牌子混著用嗎？</h2><p>SHIMANO 的保養教學要求用自家的油品；DAIWA 說，用了建議以外的油品而損壞，不在保證範圍。最保險的做法是照捲線器的牌子買。DAIWA 英文網站也不建議把噴霧式的滲透潤滑劑直接噴在捲線器上。</p>
<h2>上油之前，先洗乾淨</h2><p>這是 SHIMANO 紡車教學的順序，其他牌子請看說明書。</p><ul><li><b>1. 洗：</b>線杯不要拆，煞車輕輕鎖緊，用自來水沖。不要泡水，不要用溫水，沖的時候不要轉握把。</li><li><b>2. 乾：</b>擦乾後放在陰涼通風的地方。不要曬太陽、吹熱風，也不要用噴氣罐吹水。</li><li><b>3. 上油：</b>只上看得到的地方，不要拆開機身，多的擦掉。</li></ul>
<h2>多久要送修保養？</h2><ul><li><b>DAIWA：</b>建議一年一次。</li><li><b>SHIMANO：</b>教學寫一般一年一次，常釣的人大約半年一次；油品表那頁則寫以半年一次為準。</li><li><b>掉進海裡：</b>SHIMANO 建議直接送去拆洗。</li></ul>
<h2>資料來源</h2><ul>{o3}</ul><p>查詢日期：{zd}。以上用自己的話整理，沒有實際測試過這些油品。台灣賣的油品和送修方式，請問代理商或店家。</p></main>''')
# ULTEGRA 和 STRADIC，資料在 ultegra.json
T=json.loads((B/'ultegra.json').read_text(encoding='utf-8'));A={x[0]:x for x in T['ultegra']};S2={x[0]:x for x in T['stradic']};C2=[k for k in A if k in S2]
assert all(A[k][i]==S2[k][i] for k in C2 for i in (1,2,4,5)) and len(C2)==9
td='、'.join
dj=lambda d:'{} 年 {} 月 {} 日'.format(*map(int,d.split('-')))
dw=[S2[k][3]-A[k][3] for k in C2];dp=[S2[k][7]-A[k][7] for k in C2]
u1=''.join(f'<tr><td>{k}</td><td>{A[k][3]} g</td><td>{S2[k][3]} g<small>重 {S2[k][3]-A[k][3]} g</small></td><td>{A[k][7]:,}</td><td>{S2[k][7]:,}<small>多 {S2[k][7]-A[k][7]:,}</small></td></tr>' for k in C2)
u2=''.join(f'<tr><td>{n} {x[0]}</td><td>{x[1]}</td><td>{x[5]} cm</td><td>{x[2]} kg</td><td>{x[3]} g</td><td>{x[4]}</td><td>{x[7]:,}</td></tr>' for n,L3 in (('ULTEGRA',T['ultegra']),('STRADIC',T['stradic'])) for x in L3)
page('ultegra-stradic.html','ULTEGRA 和 STRADIC 差在哪？路亞捲線器怎麼選','SHIMANO 25 ULTEGRA 和 23 STRADIC 同型號並排：重量差幾克、定價差多少、哪些規格一樣，以及 2500、C3000、4000 和 HG、XG 怎麼選。',
f'<h1>ULTEGRA 和 STRADIC 差在哪？</h1><p>同一個型號，兩顆的線容量、收線長度、齒輪比和最大煞車力都一樣。STRADIC 多了金屬機身、耐磨的煞車墊片和 1 顆軸承，但比較重，日本定價也多 {min(dp):,} 到 {max(dp):,} 日圓。預算有限先看 ULTEGRA；常釣、常用煞車再考慮 STRADIC。</p>',
f'''<main class="in txt"><h2>同型號直接比</h2><p>這是兩個系列都有的 {len(C2)} 個型號。價格是日本未稅定價（日圓），不是台灣售價。手機上可以左右滑動表格。</p>
<div class="sc"><table><thead><tr><th>型號</th><th>25 ULTEGRA<br>自重</th><th>23 STRADIC<br>自重</th><th>ULTEGRA<br>定價</th><th>STRADIC<br>定價</th></tr></thead><tbody>{u1}</tbody></table></div>
<h2>多花的錢買到什麼？</h2><ul><li><b>機身材料：</b>STRADIC 官網列出 HAGANE 機身，也就是金屬機身，主打不容易變形。ULTEGRA 沒有列這一項，列的是 CI4+ 這種輕量材料，自重也比較輕。</li><li><b>煞車墊片：</b>STRADIC 有 DURACROSS。官網說耐磨程度是以前墊片的 10 倍以上，這是 SHIMANO 自己的測試。ULTEGRA 沒有列。</li><li><b>軸承：</b>STRADIC 是 6/1 顆，ULTEGRA 是 5/1 顆。</li><li><b>一樣都有的：</b>INFINITYCROSS 齒輪、INFINITYDRIVE、防纏線的 ANTI-TWIST FIN 和 X-PROTECT 防水。</li></ul>
<h2>你適合哪一顆？</h2><ul><li><b>第一顆路亞捲線器、一個月釣一兩次：</b>先看 ULTEGRA。基本規格一樣，省下的錢可以買線和餌。</li><li><b>在意重量：</b>ULTEGRA 每個型號都輕 {min(dw)} 到 {max(dw)} g。</li><li><b>常釣、常讓魚拉線出去：</b>STRADIC 的耐磨墊片和金屬機身比較有意義。</li><li><b>想要中間速度的 MHG：</b>這兩個系列只有 STRADIC 有 3000MHG 和 4000MHG。</li></ul><p>這是照規格推論的，我們沒有實際用過這兩顆。轉起來的手感，要到店裡試了才知道。</p>
<h2>2500、C3000、4000 怎麼選？</h2><ul><li><b>2500SHG：</b>PE 0.8 號可以捲 150 m，適合用細線。最大煞車力只有 4 kg。</li><li><b>C3000 系列：</b>PE 1.5 號可以捲 270 m，最大煞車力 9 kg，線的選擇比較廣。官網說 STRADIC 選不出尺寸時，先看 C3000HG。</li><li><b>4000 系列：</b>PE 1.5 號可以捲 320 m，最大煞車力 11 kg，但重了 45 到 50 g，適合岸拋較重的餌。</li></ul><p>不確定要捲幾號線，可以先查<a href="pe-line.html">PE 線號數和磅數</a>；竿子的餌重看<a href="rod-power.html">ML、M 差在哪</a>。</p>
<h2>HG、XG、S 是什麼意思？</h2><ul><li><b>沒有字母：</b>收線最慢。C3000 轉一圈收 {A['C3000'][5]} cm。</li><li><b>HG：</b>比較快，C3000HG 一圈 {A['C3000HG'][5]} cm。</li><li><b>XG：</b>最快，C3000XG 一圈 {A['C3000XG'][5]} cm，但轉起來也比較重。</li><li><b>S：</b>線杯比較淺，給細線用。</li><li><b>前面的 C：</b>機身用小一號的，例如 C3000 是比較小的機身配 3000 的線杯。</li></ul>
<h2>全部型號</h2><div class="sc"><table><thead><tr><th>型號</th><th>齒輪比</th><th>每圈收線</th><th>最大煞車力</th><th>自重</th><th>PE 線容量（號-m）</th><th>未稅定價</th></tr></thead><tbody>{u2}</tbody></table></div>
<h2>資料來源</h2><ul><li>SHIMANO 日本官網：<a href="https://fish.shimano.com/ja-JP/product/reel/hanyouspinning/a075f00003slwxfqas.html" rel="noopener">25 ULTEGRA</a>（{dj(T["checked"]["ultegra"])}的內容）</li><li>SHIMANO 日本官網：<a href="https://fish.shimano.com/ja-JP/product/reel/hanyouspinning/a075f00003slvodqas.html" rel="noopener">23 STRADIC</a>（{dj(T["checked"]["stradic"])}查詢）</li></ul><p>台灣賣的型號和價格可能不同，購買前請再確認。買之後怎麼保養，看<a href="reel-oil.html">捲線器上什麼油</a>。</p></main>''')
(O/'style.css').write_text(CSS,encoding='utf-8')
# 舊網址轉址
R=B.parent/'reel'
for f in ('index.html','exist-27-22.html'):
    t='../fishing/'+('' if f=='index.html' else f);(R/f).write_text(f'<!DOCTYPE html><html lang="zh-Hant-TW"><meta charset="utf-8"><title>已搬家</title><link rel="canonical" href="{U}{"" if f=="index.html" else f}"><meta http-equiv="refresh" content="0;url={t}"><p><a href="{t}">頁面已搬到這裡</a></p></html>',encoding='utf-8')
print(f'通過，已產生 fishing/，共 {len(I)} 項，查詢日期 {G["checked"]}')
