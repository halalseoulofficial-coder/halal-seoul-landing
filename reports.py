# Reports tab (/reports/) — free data reports for Korean brands and institutions (lead magnet).
# One JSON per issue in content/reports/. PDFs go in reports/files/ (copied to /reports/files/).
# {
#   "slug": "2026-11", "date": "2026-11-27", "issue": "Vol.1 · 2026.11",
#   "title": "Korea Muslim Consumer Intelligence Report", "title_ko": "한국 무슬림 소비자 인텔리전스 리포트",
#   "dek": "한 줄 요약 (국문)", "period": "분석 기간 문구",
#   "stats": [["세 배", "설명"], ...],                 # 4 rounded headline figures (never exact values)
#   "findings": [["제목", "설명"], ...],               # key findings shown on the page
#   "contents": ["리포트에 담긴 내용", ...],            # what the PDF covers
#   "pdf_ko": "file.pdf" | null, "pdf_en": "file.pdf" | null, "pages": 11
# }
import json, os, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
MAIL = 'contact@halalseoul.kr'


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


def cover(r):
    return f'/reports/files/cover-{r["slug"]}.jpg'


def index_body(reports, foot):
    latest, rest = reports[0], reports[1:]
    stats = ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in latest['stats'][:4])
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
<div class="rbtns">{_dl(latest)}<a class="rlink" href="/reports/{latest['slug']}/">요약 먼저 보기 →</a></div>
<p class="rmeta">{latest['period']} · PDF {latest.get('pages', '')}쪽 · 회원가입 없이 바로 다운로드</p>
</div></div>
{f'<h3 class="rold">지난 리포트</h3><div class="rgrid">{older}</div>' if older else ''}
</div></section>
<section class="rcta"><div class="w"><div class="rbox">
<div><h2>우리 제품·매장 기준으로 보고 싶다면</h2>
<p>특정 제품군, 브랜드, 상권 기준으로 다시 뽑은 맞춤 리포트도 매달 만들어 드려요. 원하는 내용을 한 줄만 보내주세요.</p></div>
<a class="rbtn big" href="{_ask()}">맞춤 리포트 문의</a>
</div></div></section>
{foot}
</div>
'''


def report_body(r, foot):
    stats = ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in r['stats'])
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
<p class="rmeta">{r['period']} · PDF {r.get('pages', '')}쪽 · 회원가입 없이 바로 다운로드</p>
</div></div>
<h2 class="rh">숫자로 보면</h2>
<div class="rstats wide">{stats}</div>
<h2 class="rh">주요 발견</h2>
<ol class="rfind">{finds}</ol>
{f'<h2 class="rh">리포트에 담긴 내용</h2><ul class="rtoc">{toc}</ul>' if toc else ''}
<p class="rsrc">데이터: 할랄 서울 앱 이용 기록(익명 집계). 개인을 식별할 수 있는 정보는 담지 않았습니다. 성분 기반 확인이며 할랄 인증이 아닙니다. 인용 시 &lsquo;출처: 할랄 서울(Halal Seoul) 리포트 {r['issue']}&rsquo;로 표기해 주세요.</p>
<div class="rbox"><div><h2>이 데이터를 우리 제품 기준으로 보고 싶다면</h2>
<p>제품군·브랜드·상권 단위 맞춤 리포트를 만들어 드려요.</p></div>
<a class="rbtn big" href="{_ask(r)}">맞춤 리포트 문의</a></div>
</div></article>
{foot}
</div>
'''
