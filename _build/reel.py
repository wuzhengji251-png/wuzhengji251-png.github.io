"""產生 reel/ 捲線器頁面。資料在 _build/reel.json，只放官網公布的規格。執行：python3 _build/reel.py"""
import json,html
from pathlib import Path
B=Path(__file__).resolve().parent;O=B.parent/'reel';O.mkdir(exist_ok=True);D=json.loads((B/'reel.json').read_text(encoding='utf-8'));E=html.escape
U='https://wuzhengji251-png.github.io/reel/';ck='{} 年 {} 月 {} 日'.format(*map(int,D['checked'].split('-')))
N27={r[0]:r for r in D['exist27']};assert len(N27)==24
for k,v in D['exist22'].items(): assert v[5] in N27,k
for c in D['calendar']: assert c['url'].startswith(('https://www.daiwa.com/','https://fish.shimano.com/'))
CSS='''.sc{overflow-x:auto;margin-top:16px}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}th{font-size:15px;color:var(--mut);font-weight:600;border-bottom:2px solid var(--ink)}th:first-child,td:first-child{text-align:left}td:first-child{font-weight:600}td small{display:block;color:var(--mut);font-size:14px}.chg{font-weight:700}.it h3 a{color:inherit}.pt{padding-left:1.2em;margin:8px 0 0}.pt li{margin:6px 0}'''
def page(f,title,desc,body):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in [('index.html','新品日曆'),('exist-27-22.html','27 EXIST 比 22')])
    url=U+('' if f=='index.html' else f)
    (O/f).write_text(f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><link rel="stylesheet" href="../style.css"><style>{CSS}</style></head>
<body><header><div class="in"><a class="b" href="index.html">捲線器規格整理</a>{nav}</div></header><main class="in">{body}</main>
<footer><div class="in">由 AI 整理官網公開規格，沒有實際使用過這些產品。本站與 DAIWA、SHIMANO 無關，不是官方網站，目前也沒有放分潤連結。價格是日本未稅定價（日圓），不是台灣售價。規格和上市時間可能更改，購買前請看官網。最後查詢：{ck}。</div></footer></body></html>''',encoding='utf-8')
out='';last=''
for c in D['calendar']:
    if c['m']!=last: y,m=c['m'].split('-');out+=f'<h2>{y} 年 {int(m)} 月</h2>';last=c['m']
    out+=f'<div class="it"><b class="num">{c["price"]}<span class="note"> 日圓</span></b><div><h3>{c["brand"]} {E(c["name"])}</h3><p>{E(c["zh"])}{"。"+E(c["note"]) if c["note"] else ""}</p><p class="note"><a href="{c["url"]}" rel="noopener">看官網規格</a></p></div></div>'
page('index.html','2027 捲線器新品日曆｜DAIWA、SHIMANO 上市月份與日本定價','整理 DAIWA 和 SHIMANO 官網已公布的捲線器新品：2026 年 12 月到 2027 年 4 月的上市月份、款數和日本未稅定價，附官網連結。',f'''
<h1>2027 捲線器新品日曆</h1><p class="lead">DAIWA 和 SHIMANO 官網已經公布的捲線器，照日本上市月份排。還沒公布的不猜，也不放傳聞。</p>{out}
<h2>還沒看到想等的那一款？</h2><p>這裡只列官網查得到的。到 {ck}為止，SHIMANO 官網的捲線器頁面裡，寫明 2027 年上市的只有 27 SAHARA 和 27 METANIUM。</p><p><a href="exist-27-22.html">27 EXIST 和 22 EXIST 差在哪？看逐款比較</a></p>''')
def ch(o,n,u,d=0):
    x=round(n-o,1)
    return f'{n:.{d}f}{u}<small>{"不變" if x==0 else f"<span class=chg>{x:+.{d}f}</span>（原 {o:.{d}f}）"}</small>'
rows=''
for k,v in D['exist22'].items():
    n=N27[v[5]];rows+=f'<tr><td>{k}<small>→ {n[0]}</small></td><td>{ch(v[0],n[1]," g")}</td><td>{ch(v[1],n[2]," cm")}</td><td>{ch(v[2],n[3],"",1)}</td><td>{ch(v[3],n[4]," kg")}</td><td>{n[5].replace("-"," 號 ")} m<small>{"不變" if v[4]==n[5] else "原 "+v[4].replace("-"," 號 ")+" m"}</small></td></tr>'
full=''.join(f'<tr><td>{r[0]}</td><td>{r[1]} g</td><td>{r[2]} cm</td><td>{r[3]:.1f}</td><td>{r[4]} kg</td><td>{r[5].replace("-"," 號 ")} m</td><td>{r[6]:,}</td><td>2027 年 {r[7]} 月</td></tr>' for r in D['exist27'])
page('exist-27-22.html','27 EXIST 和 22 EXIST 差在哪？逐款規格比較','把 DAIWA 27 EXIST 和 22 EXIST 相近的型號並排，算出自重、每圈收線、齒輪比、最大煞車力和 PE 線容量差多少，附 27 EXIST 全部 24 款規格與定價。',f'''
<h1>27 EXIST 和 22 EXIST 差在哪？</h1><p class="lead">只看數字，27 EXIST 沒有變輕。小型號幾乎一樣，中大型號變重，其中多數能裝更粗或更長的線。</p>
<ul class="pt"><li><b>2000、2500S 型號：</b>自重完全一樣，齒輪比和收線長度只有 H 款少一點點。</li><li><b>PC LT2500 和 3000 以上：</b>重了 5 到 20 g。4000 和 5000 的最大煞車力從 10 kg 提高到 12 kg。</li><li><b>5000 型號：</b>現在只有比較重的 HD 版本。</li><li><b>軸承：</b>LT 單搖臂款從 12/1 顆變成 13/1 顆。</li></ul>
<h2>逐款比較</h2><p>左邊是 22 的型號，箭頭後面是規格最接近的 27。大字是 27 的數字，小字是和 22 的差別。有些型號定位不完全相同，例如 LT3000S 變成線杯比較深的 LT3000。</p>
<div class="sc"><table><thead><tr><th>22 → 27</th><th>自重</th><th>每圈收線</th><th>齒輪比</th><th>最大煞車力</th><th>PE 線容量</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>價格要注意</h2><p>27 EXIST 日本未稅定價是 99,000 到 118,000 日圓，官網寫明是「廠商指定價格」。22 EXIST 是「建議售價」，店家可以打折，所以不能只拿兩代的定價來比，要看實際賣多少。</p>
<h2>要不要換？</h2><ul class="pt"><li><b>用 22 的 2000 或 2500S：</b>規格差不多，光看數字沒有非換不可的理由。手感有沒有差，要到店裡轉轉看才知道。</li><li><b>常用 LT4000-XH：</b>煞車力多 2 kg、重 5 g，線容量沒變。</li><li><b>常用 5000：</b>煞車力和線容量都增加，但重了 20 g。</li><li><b>還沒買過 EXIST：</b>先比較 22 的實際售價，再決定要不要等新款。</li></ul>
<h2>27 EXIST 全部 24 款</h2><div class="sc"><table><thead><tr><th>型號</th><th>自重</th><th>每圈收線</th><th>齒輪比</th><th>最大煞車力</th><th>PE 線容量</th><th>未稅定價（日圓）</th><th>日本上市</th></tr></thead><tbody>{full}</tbody></table></div>
<p class="note" style="margin-top:20px">來源：27 EXIST 規格、定價和上市月份來自 <a href="https://www.daiwa.com/jp/product/qljshsl" rel="noopener">DAIWA 官網</a>。22 EXIST 的官網規格頁已經換成新款，數字用<a href="https://cybangler.com/22-exist-lt-pc-guide/" rel="noopener">日本釣魚網站</a>和<a href="https://jdmtackleheaven.com/collections/daiwa-22-exist" rel="noopener">釣具店</a>的規格表互相核對。</p>''')
print('已產生 reel/')
