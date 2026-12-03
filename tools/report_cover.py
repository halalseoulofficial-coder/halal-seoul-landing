import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cover import _font
from playwright.sync_api import sync_playwright
F='/tmp/pf/node_modules/pretendard/dist/public/static/Pretendard-'
r=json.load(open(sys.argv[1])); out=sys.argv[2]
st=''.join(f'<div><b>{v}</b><span>{k.split(" (")[0]}</span></div>' for v,k in r['stats'][:3])
html=f'''<html><head><style>
{_font(400,'Pretendard-Regular.otf')}{_font(700,'Pretendard-Bold.otf')}{_font(800,'Pretendard-ExtraBold.otf')}
*{{margin:0;box-sizing:border-box}}body{{width:840px;height:1188px;font-family:P;background:#123329;color:#fff;padding:70px 64px;display:flex;flex-direction:column;position:relative;overflow:hidden}}
.bg{{position:absolute;right:-180px;top:330px;width:620px;height:620px;border-radius:50%;border:2px solid rgba(159,227,196,.18)}}
.bg2{{position:absolute;right:-60px;top:450px;width:380px;height:380px;border-radius:50%;background:rgba(159,227,196,.07)}}
.top{{display:flex;justify-content:space-between;font-size:20px;font-weight:700;letter-spacing:.12em;color:#9fe3c4}}
h1{{margin-top:150px;font-size:76px;line-height:1.06;font-weight:800;letter-spacing:-.035em}}
h2{{margin-top:30px;font-size:30px;font-weight:700;color:rgba(255,255,255,.82);letter-spacing:-.02em}}
.st{{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:22px;border-top:1px solid rgba(255,255,255,.2);padding-top:34px}}
.st b{{display:block;font-size:46px;font-weight:800;letter-spacing:-.03em}}.st span{{display:block;margin-top:8px;font-size:18px;color:rgba(255,255,255,.7);line-height:1.4}}
.ft{{margin-top:40px;font-size:18px;color:rgba(255,255,255,.55);display:flex;justify-content:space-between}}
</style></head><body><div class="bg"></div><div class="bg2"></div>
<div class="top"><span>HALAL SEOUL REPORT</span><span>{r['issue']}</span></div>
<h1>Korea Muslim<br>Consumer<br>Intelligence<br>Report</h1><h2>{r['title_ko']}</h2>
<div class="st">{st}</div><div class="ft"><span>{r['period']}</span><span>halalseoul.co.kr</span></div></body></html>'''
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':840,'height':1188}); pg.set_content(html); pg.wait_for_timeout(300)
    pg.screenshot(path='/tmp/rc.png'); b.close()
from PIL import Image
Image.open('/tmp/rc.png').convert('RGB').resize((600,849)).save(out,quality=86)
