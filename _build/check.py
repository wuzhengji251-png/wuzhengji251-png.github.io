"""檢查 news.json，通過後產生網頁。"""
import datetime as d, json, re, subprocess, sys
from pathlib import Path
B = Path(__file__).resolve().parent
N = json.loads((B / 'news.json').read_text(encoding='utf-8'))
err, dates = [], [x.get('date', '') for x in N]
today = (d.datetime.now(d.timezone.utc) + d.timedelta(hours=8)).date().isoformat()
if dates != sorted(set(dates), reverse=True): err.append('日期要由新到舊，不能重複')
if dates and dates[0] > today: err.append('最新日期是未來')
BAN = r'目標價|明牌|飆股|必漲|穩賺|保證獲利|建議買|建議賣|可以買進|可以賣出|加入群組'
for x in N:
    if not 1 <= len(x['items']) <= 5: err.append(f"{x['date']}：要 1～5 則")
    for i in x['items']:
        t = f"{x['date']}「{i.get('title', '')}」"
        for k, n in (('num', 16), ('title', 34), ('text', 110), ('src', 24), ('url', 400)):
            if not i.get(k): err.append(f'{t} 缺少 {k}')
            elif len(i[k]) > n: err.append(f'{t} {k} 太長（{len(i[k])}/{n}）')
        if not i.get('url', '').startswith('https://'): err.append(f'{t} 網址要用 https')
        if i.get('dir', 'up') not in ('up', 'down'): err.append(f'{t} dir 錯誤')
        if i.get('tool') and (not (B.parent / f"{i['tool']}.html").exists() or not i.get('tool_text')): err.append(f'{t} tool 錯誤')
        if re.search(BAN, i.get('title', '') + i.get('text', '')): err.append(f'{t} 有不能用的字')
if err: print('沒有通過：\n' + '\n'.join(err)); sys.exit(1)
subprocess.run([sys.executable, str(B / 'gen.py')], check=True)
print(f'通過，已產生網頁，最新日期 {dates[0]}')
