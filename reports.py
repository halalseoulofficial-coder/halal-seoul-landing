# Reports tab (/reports/) — free data reports for Korean brands and institutions (lead magnet).
# One JSON per issue in content/reports/. PDFs go in reports/files/ (copied to /reports/files/).
# {
#   "slug": "2026-11", "date": "2026-11-27", "issue": "Vol.1 · 2026.11",
#   "title": "Korea Muslim Consumer Intelligence Report", "title_ko": "한국 무슬림 소비자 인텔리전스 리포트",
#   "dek": "한 줄 요약 (국문)", "period": "분석 기간 문구",
#   "stats": [["세 배", "설명"], ...],                 # 4 rounded headline figures (never exact values)
#   "scale": [["1만 명+", "앱 누적 이용자"], ...],      # overall data size, bucketed (never exact); "scale_asof": "2026년 11월 말 기준"
#   "findings": [["제목", "설명"], ...],               # key findings shown on the page
#   "contents": ["리포트에 담긴 내용", ...],            # what the PDF covers
#   "pdf_ko": "file.pdf" | null, "pdf_en": "file.pdf" | null, "pages": 11
# }
import json, os, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
MAIL = 'contact@halalseoul.kr'
# Google Apps Script web app that appends a row to the sheet
# "할랄 서울 리포트 다운로드 신청 (이메일 수집)" (Drive, halalseoul.official@gmail.com).
# Empty = no form, PDFs download directly.
FORM_URL = 'https://script.google.com/macros/s/AKfycbwr8lFA4JFWnXjIF2asNjc_CnWat5-K1_50ZVM1jFywJs-je2kZe-h8MJIeqhuDogLaag/exec'


def load():
    out = [json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT, 'content', 'reports', '*.json'))]
    return sorted(out, key=lambda r: r['date'], reverse=True)


def _dl(r, big=False):
    cls = 'rbtn big' if big else 'rbtn'
    b = []
    for key, lab in (('pdf_ko', '국문 PDF 받기'), ('pdf_en', 'English PDF')):
        f = r.get(key)
        if f:
            b.append(f'<a class="{cls}{" alt" if key == "pdf_en" else ""}" href="/reports/files/{f}" download data-report="{r["slug"]}" data-lang="{key[-2:]}">{lab} <span>↓</span></a>')
        else:
            b.append(f'<span class="{cls} soon{" alt" if key == "pdf_en" else ""}">{lab.replace(" 받기", "")} · 곧 공개</span>')
    return ''.join(b)


def _ask(r=None):
    subj = f'[할랄 서울 리포트] {r["issue"]} 관련 문의' if r else '[할랄 서울 리포트] 맞춤 리포트 문의'
    return f'mailto:{MAIL}?subject={html.escape(subj)}'


def gate():
    """Email form shown before a PDF download (only when FORM_URL is set)."""
    if not FORM_URL:
        return ''
    return """<dialog class="rgate" id="rgate"><form method="dialog" id="rgf">
<h3>리포트를 받을 이메일을 알려주세요</h3>
<p class="rg-s">다운로드는 바로 시작됩니다. 새 리포트가 나오면 이 주소로 알려 드려요.</p>
<label><b>이메일</b><input type="email" name="email" required autocomplete="email" placeholder="name@company.com"></label>
<label><b>회사·기관명 <i>(선택)</i></b><input type="text" name="company" autocomplete="organization"></label>
<input type="text" name="website" tabindex="-1" autocomplete="off" class="rg-hp" aria-hidden="true">
<label class="rg-ck"><input type="checkbox" name="consent" required> <span>이메일·회사명 수집에 동의합니다. 리포트 제공과 새 리포트·맞춤 리포트 안내에만 쓰며, 2년간 보관 후 파기합니다. <a href="/privacy" target="_blank">개인정보처리방침</a></span></label>
<div class="rg-b"><button type="button" class="rbtn alt" id="rgx">닫기</button><button type="submit" class="rbtn">PDF 받기</button></div>
</form></dialog>
<style>.rgate{border:0;border-radius:18px;padding:0;max-width:440px;width:calc(100% - 32px);margin:auto;position:fixed;inset:0;height:fit-content}.rgate::backdrop{background:rgba(18,51,41,.45)}
.rgate form{padding:28px 26px 22px;display:flex;flex-direction:column;gap:14px}.rgate h3{font-size:20px;line-height:1.4;letter-spacing:-.02em;color:#123329}
.rg-s{font-size:14px;color:#6b7684;line-height:1.6;margin-top:-6px}.rgate label{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600;color:#333d4b}
.rgate label b{font-weight:600}.rgate label i{font-style:normal;font-weight:400;color:#8b95a1}.rgate input[type=email],.rgate input[type=text]{height:46px;border:1px solid #d6ddd8;border-radius:10px;padding:0 12px;font:inherit;font-size:15px}
.rg-ck{flex-direction:row!important;align-items:flex-start;gap:8px!important;font-weight:400!important}.rg-ck span{font-size:12.5px;line-height:1.6;color:#4e5968!important}
.rg-ck input{margin-top:3px}.rg-hp{position:absolute;left:-9999px;height:1px;width:1px}.rg-b{display:flex;gap:8px;justify-content:flex-end;margin-top:4px}</style>
<script>(function(){var U='""" + FORM_URL + """',d=document.getElementById('rgate'),f=document.getElementById('rgf'),cur=null;
function go(a){var x=document.createElement('a');x.href=a.href;x.download='';document.body.appendChild(x);x.click();x.remove();}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-report]');if(!a)return;
var ok=false;try{ok=localStorage.getItem('hs_report_lead')==='1'}catch(_){}
if(ok||!d.showModal)return;e.preventDefault();e.stopImmediatePropagation();cur=a;d.showModal();f.email.focus();},true);
document.getElementById('rgx').onclick=function(){d.close()};
f.addEventListener('submit',function(e){e.preventDefault();if(f.website.value)return d.close();
var b=new URLSearchParams({email:f.email.value.trim(),company:f.company.value.trim(),report:cur.dataset.report,lang:cur.dataset.lang,consent:'Y',page:location.pathname});
try{fetch(U,{method:'POST',mode:'no-cors',body:b})}catch(_){}
try{localStorage.setItem('hs_report_lead','1')}catch(_){}
if(window.gtag)gtag('event','report_lead',{report:cur.dataset.report,lang:cur.dataset.lang});
if(window.gtag)gtag('event','report_download',{report:cur.dataset.report,lang:cur.dataset.lang});
d.close();go(cur);});})();</script>"""


def cover(r):
    return f'/reports/files/cover-{r["slug"]}.jpg'


def index_body(reports, foot):
    latest, rest = reports[0], reports[1:]
    stats = ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in latest.get('scale', latest['stats'])[:4])
    older = ''.join(
        f'<a class="rcard" href="/reports/{r["slug"]}/"><img src="{cover(r)}" alt="" loading="lazy"><span class="ri">{r["issue"]}</span><b>{r["title_ko"]}</b><p>{r["dek"]}</p></a>'
        for r in rest)
    return f'''<div class="hsm">
<section class="rhead"><div class="w">
<div class="eyebrow">Halal Seoul Reports</div>
<h1>방한 무슬림은 한국에서<br><span class="nw">무엇을 사고 먹을까</span></h1>
<p class="lead">할랄 서울 앱에서 무슬림 여행자가 실제로 스캔하고 고른 한국 제품 데이터를 매달 정리해 무료로 공개합니다. 출처만 밝히면 내부 보고서나 기획서에 그대로 쓰셔도 됩니다.</p>
</div></section>
<section class="rlatest"><div class="w">
<div class="rl">
<a class="rcov" href="/reports/{latest['slug']}/"><img src="{cover(latest)}" alt="{latest['title']} 표지"></a>
<div class="rinfo">
<span class="ri">최신 · {latest['issue']}</span>
<h2><a href="/reports/{latest['slug']}/">{latest['title_ko']}</a></h2>
<p class="ren">{latest['title']}</p>
<p class="rdek">{latest['dek']}</p>
<div class="rstats">{stats}</div>
{f'<p class="rasof">{latest["scale_asof"]} 할랄 서울 앱 데이터 규모</p>' if latest.get('scale_asof') else ''}
<div class="rbtns">{_dl(latest)}<a class="rlink" href="/reports/{latest['slug']}/">요약 먼저 보기 →</a></div>
<p class="rmeta">{latest['period']} · PDF {latest.get('pages', '')}쪽 · {'이메일만 입력하면 바로 다운로드' if FORM_URL else '회원가입 없이 바로 다운로드'}</p>
</div></div>
{f'<h3 class="rold">지난 리포트</h3><div class="rgrid">{older}</div>' if older else ''}
</div></section>
<section class="rcta"><div class="w"><div class="rbox">
<div><h2>우리 제품·매장 기준으로 보고 싶다면</h2>
<p>특정 제품군, 브랜드, 상권 기준으로 다시 뽑은 맞춤 리포트도 매달 만들어 드려요. 원하는 내용을 한 줄만 보내주세요.</p></div>
<a class="rbtn big" href="{_ask()}">맞춤 리포트 문의</a>
</div></div></section>
{gate()}
{foot}
</div>
'''


def report_body(r, foot):
    stats = ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in r['stats'])
    scale = ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in r.get('scale', []))
    finds = ''.join(f'<li><b>{t}</b><p>{d}</p></li>' for t, d in r['findings'])
    toc = ''.join(f'<li>{c}</li>' for c in r.get('contents', []))
    return f'''<div class="hsm">
<article class="rpage"><div class="w">
<a class="rback" href="/reports/">← 전체 리포트</a>
<div class="rl">
<div class="rcov"><img src="{cover(r)}" alt="{r['title']} 표지"></div>
<div class="rinfo">
<span class="ri">{r['issue']}</span>
<h1>{r['title_ko']}</h1>
<p class="ren">{r['title']}</p>
<p class="rdek">{r['dek']}</p>
<div class="rbtns">{_dl(r, True)}</div>
<p class="rmeta">{r['period']} · PDF {r.get('pages', '')}쪽 · {'이메일만 입력하면 바로 다운로드' if FORM_URL else '회원가입 없이 바로 다운로드'}</p>
</div></div>
{f'<h2 class="rh">데이터 규모</h2><div class="rstats wide">{scale}</div><p class="rasof">{r.get("scale_asof", "")} · 할랄 서울 앱 익명 집계</p>' if scale else ''}
<h2 class="rh">이달의 숫자</h2>
<div class="rstats wide">{stats}</div>
<h2 class="rh">주요 발견</h2>
<ol class="rfind">{finds}</ol>
{f'<h2 class="rh">리포트에 담긴 내용</h2><ul class="rtoc">{toc}</ul>' if toc else ''}
<p class="rsrc">데이터: 할랄 서울 앱 이용 기록(익명 집계). 개인을 식별할 수 있는 정보는 담지 않았습니다. 성분 기반 확인이며 할랄 인증이 아닙니다. 인용 시 &lsquo;출처: 할랄 서울(Halal Seoul) 리포트 {r['issue']}&rsquo;로 표기해 주세요.</p>
<div class="rbox"><div><h2>이 데이터를 우리 제품 기준으로 보고 싶다면</h2>
<p>제품군·브랜드·상권 단위 맞춤 리포트를 만들어 드려요.</p></div>
<a class="rbtn big" href="{_ask(r)}">맞춤 리포트 문의</a></div>
</div></article>
{gate()}
{foot}
</div>
'''
