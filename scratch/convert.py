import re, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / 'project'
ORDER = ['Entry','Main','Login','Home','HomeCalendar','Notify','PreTour','Contract','HandoverLocked','HandoverPartial','HandoverDone','HandoverOverview','HdRecv','HdTicket','HdPnr','HdIns','HdAgr','HdBrief','HdQ','HdRoom','HdList','HdContact','HdOther','RoomExt','RoomExtPreview','PreTourDev','Mine','TourEmpty','Tour','TourDialog','PostTour','Consent','ConsentOffline','ConsentView','ConsentForm','ConsentDrop','ConsentNoMed','ConsentNoRep','ConsentCash','ConsentQR','Roster','RosterRollcall','Daily1','Daily2','DailyAdd','SpotSet','Daily3','WakeTime','Qbox','Transport','Guide','Hotel','Spot','Restaurant','SmsList','SmsEdit','SmsSend','SmsResult','Itinerary','Meeting']
FLUID = {'Entry','Itinerary','Meeting','RoomExtPreview'}

def scope_css(css, sid):
    out = []
    for rule in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        sel, body = rule[0].strip(), rule[1]
        if not sel or sel.startswith('@'): continue
        if sel == 'body': continue
        sels = [f'#{sid} {x.strip()}' for x in sel.split(',')]
        out.append(','.join(sels) + '{' + body + '}')
    return '\n'.join(out)

screens, css_all, logic = [], [], {}
for name in ORDER:
    f = P / f'{name}.dc.html'
    if not f.exists(): continue
    src = f.read_text(encoding='utf-8')
    sid = 's-' + name
    helmet = re.search(r'<helmet>(.*?)</helmet>', src, re.S).group(1)
    for st in re.findall(r'<style>(.*?)</style>', helmet, re.S):
        css_all.append(scope_css(st, sid))
    markup = re.search(r'</helmet>\s*(.*?)\s*</x-dc>', src, re.S).group(1)
    # links
    markup = re.sub(r'href="([A-Za-z0-9]+)\.dc\.html"', lambda m: f'href="#{m.group(1)}"', markup)
    markup = markup.replace('href="#top"', 'href="#noop"')
    # network icon hook
    markup = markup.replace('aria-label="離線模式"', 'aria-label="離線模式" data-net="1"')
    # logic
    m = re.search(r'class Component extends DCLogic \{(.*)\}\s*</script>', src, re.S)
    body = m.group(1).strip() if m else 'renderVals(){return {};}'
    body = re.sub(r'^\s*renderVals\(\)\s*\{\s*return \{\};\s*\}\s*$', '', body)
    body = re.sub(r"'([A-Za-z0-9]+)\.dc\.html'", lambda m: "'#" + m.group(1) + "'", body)
    logic[name] = body
    cls = 'fluid' if name in FLUID else 'fixed'
    screens.append(f'<section class="screen {cls}" id="{sid}" data-name="{name}"><template>{markup}</template><div class="mount"></div></section>')

logic_js = ',\n'.join(f'{k}: class extends DCLogic {{ {v} }}' for k, v in logic.items() if v.strip())
html = ((ROOT / 'scratch/sim_shell.html').read_text(encoding='utf-8')
        .replace('/*SCREEN_CSS*/', '\n'.join(css_all))
        .replace('<!--SCREENS-->', '\n'.join(screens))
        .replace('/*LOGIC*/', logic_js))
# 模擬器用本地圖檔取代畫布的 /_blob 資產
html = (html.replace('/_blob/2d1a352066225910e77963930d4bbb98', 'splash.png')
            .replace('/_blob/28cc5208405c081ca4eaf1cc7f53e26d', 'appicon.png')
            .replace('/_blob/ded9e556750bd49e79cc013301aa5e1a', 'login-bg.jpg'))
import shutil
shutil.copy(str(ROOT) + '/assets/splash.png', str(ROOT) + '/sim/splash.png')
shutil.copy(str(ROOT) + '/assets/appicon.png', str(ROOT) + '/sim/appicon.png')
shutil.copy(str(ROOT) + '/scratch/login-bg.jpg', str(ROOT) + '/sim/login-bg.jpg')
shutil.copy(str(ROOT) + '/assets/lionlead-logo.jpg', str(ROOT) + '/sim/lionlead-logo.jpg')
(ROOT / 'sim/index.html').write_text(html, encoding='utf-8')
shutil.copy(str(ROOT / 'sim/index.html'), str(ROOT / 'index.html'))  # GitHub Pages 由 repo 根目錄發佈
print(len(screens), 'screens', len(html)//1024, 'KB')

# ── 功能目錄：每個畫面一個獨立連結（…/lion-lead/#畫面名稱）──
GROUPS = [
  ('開始', [('Entry','入口網頁'),('Main','啟動頁'),('Login','登入')]),
  ('01 首頁・02 通知', [('Home','首頁－出團日期'),('HomeCalendar','首頁－出團月曆'),('Notify','通知')]),
  ('03 常用簡訊管理', [('SmsList','列表'),('SmsEdit','編輯')]),
  ('04 出團前', [('PreTour','出團前'),('Contract','委任契約書'),('PreTourDev','功能開發中（連回 WEB）')]),
  ('線上交班', [('HandoverDone','交班文件清單'),('HandoverOverview','交班總覽'),('HdRecv','收件一覽表'),('HdTicket','開票名單'),('HdPnr','PNR'),('HdIns','保單'),('HdAgr','合約書／手配書'),('HdBrief','說明會資料'),('HdQ','Q 信箱'),('HdRoom','分房表'),('HdList','團體名單'),('HdContact','旅客及同行聯絡資料表'),('HdOther','其他交班文件')]),
  ('分房表', [('RoomExt','分房表'),('RoomExtPreview','輸出預覽')]),
  ('05 帶團中', [('TourEmpty','帶團中－無團'),('Tour','帶團中－團卡'),('TourDialog','重新下載'),('Qbox','Q 信箱'),('SmsSend','發送簡訊'),('SmsResult','發送結果'),('Itinerary','行程表（網頁）'),('Meeting','說明會資料（網頁）')]),
  ('06 團體大表', [('Roster','團體大表'),('RosterRollcall','點名模式')]),
  ('同意書', [('Consent','同意書設定'),('ConsentOffline','離線模式'),('ConsentView','同意書檢視'),('ConsentForm','行程變更同意書'),('ConsentDrop','脫隊確認書'),('ConsentNoMed','不就醫同意書'),('ConsentNoRep','不報案同意書'),('ConsentCash','代金領取同意書'),('ConsentQR','開啟 QR-CODE')]),
  ('07 行程項目・08 日報表', [('Daily1','日報表－第 1 天'),('Daily2','日報表－第 2 天'),('Daily3','日報表－第 3 天'),('DailyAdd','新增項目'),('SpotSet','設定景點'),('WakeTime','起床及出發時間'),('Transport','交通'),('Guide','導遊'),('Hotel','飯店'),('Spot','景點'),('Restaurant','餐廳')]),
  ('回團後・09 我的', [('PostTour','回團後'),('Mine','我的')]),
]
listed = [n for _, items in GROUPS for n, _ in items]
missing = [n for n in listed if n not in ORDER]
assert not missing, missing
unlisted = [n for n in ORDER if n not in listed and n not in ('HandoverLocked','HandoverPartial')]
if unlisted: print('⚠ 尚未放進功能目錄：', unlisted)
import html as H
sections = []
for title, items in GROUPS:
    rows = ''.join(
        f'<li><a class="open" href="index.html#{n}"><span class="t">{H.escape(t)}</span><span class="h">#{n}</span></a>'
        f'<button type="button" class="cp" data-n="{n}" aria-label="複製 {H.escape(t)} 連結">複製連結</button></li>'
        for n, t in items)
    sections.append(f'<section><h2>{H.escape(title)}</h2><ul>{rows}</ul></section>')
links = f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>LION LEAD 功能目錄</title><link rel="icon" href="appicon.png">
<style>
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;font-family:'Noto Sans TC',system-ui,-apple-system,sans-serif;background:#F5F5F5;color:#222}}
header{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e5e5e5;padding:14px 16px}}
header .row{{max-width:720px;margin:0 auto;display:flex;align-items:center;gap:12px}}
header img{{width:36px;height:36px;border-radius:9px}}
h1{{font-size:18px;margin:0}} header p{{margin:2px 0 0;font-size:13px;color:#777}}
#q{{display:block;max-width:720px;width:100%;margin:10px auto 0;height:40px;border:1px solid #ddd;border-radius:10px;padding:0 12px;font-size:16px;font-family:inherit}}
main{{max-width:720px;margin:0 auto;padding:8px 12px 40px}}
h2{{font-size:14px;color:#E8363D;margin:18px 4px 8px}}
ul{{list-style:none;margin:0;padding:0;background:#fff;border-radius:12px;overflow:hidden}}
li{{display:flex;align-items:center;border-top:1px solid #f0f0f0}} li:first-child{{border-top:0}}
a.open{{flex:1;min-width:0;display:flex;flex-direction:column;padding:12px 14px;color:inherit;text-decoration:none}}
a.open:active{{background:#fafafa}}
.t{{font-size:16px}} .h{{font-size:12px;color:#999;margin-top:2px}}
.cp{{flex:none;margin-right:10px;height:32px;padding:0 12px;border-radius:8px;border:1px solid #E8363D;background:#fff;color:#E8363D;font-size:13px;font-weight:700;font-family:inherit;cursor:pointer}}
.cp.ok{{background:#E8363D;color:#fff}}
.hide{{display:none!important}}
</style></head><body>
<header><div class="row"><img src="appicon.png" alt=""><div><h1>LION LEAD 功能目錄</h1><p>每個功能都是獨立連結，點開直接進到該畫面；複製後可貼給同仁或放進簡報。</p></div></div>
<input id="q" type="search" placeholder="搜尋功能（例如：日報表、同意書、分房）"></header>
<main>{"".join(sections)}</main>
<script>
document.addEventListener('click',async e=>{{const b=e.target.closest('.cp');if(!b)return;
  const url=new URL('./#'+b.dataset.n,location.href).href;
  try{{await navigator.clipboard.writeText(url);}}catch(_){{const t=document.createElement('textarea');t.value=url;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();}}
  b.textContent='已複製';b.classList.add('ok');setTimeout(()=>{{b.textContent='複製連結';b.classList.remove('ok');}},1400);}});
document.getElementById('q').addEventListener('input',e=>{{const k=e.target.value.trim().toLowerCase();
  document.querySelectorAll('section').forEach(s=>{{let any=false;const gt=s.querySelector('h2').textContent.toLowerCase();
    s.querySelectorAll('li').forEach(li=>{{const hit=!k||gt.includes(k)||li.textContent.toLowerCase().includes(k);li.classList.toggle('hide',!hit);any=any||hit;}});
    s.classList.toggle('hide',!any);}});}});
</script></body></html>'''
for dst in ('sim/links.html', 'links.html'):
    (ROOT / dst).write_text(links, encoding='utf-8')
print('links.html', len(listed), 'links')
