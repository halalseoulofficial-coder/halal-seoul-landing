#!/usr/bin/env python3
"""Rebuild /reports/ pages from reports/reports.json.

Usage: python3 scripts/build_reports.py
Each issue in reports.json gets /reports/<ym>/index.html; the last issue is shown as the
latest on /reports/, earlier ones as a grid below it. sitemap.xml gets an entry per issue.
Only public, rounded figures belong in reports.json.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "reports" / "reports.json"
E = html.escape

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WNXDSNVG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.href||'';var s=h.indexOf('apps.apple.com')>-1?'ios':h.indexOf('play.google.com')>-1?'android':h.indexOf('mailto:')===0?'email':null;if(s)gtag('event',s==='email'?'contact_email_click':'app_store_click',{store:s,page:location.pathname});if(a.dataset.report)gtag('event','report_download',{report:a.dataset.report,lang:a.dataset.lang});});</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="https://halalseoul.co.kr__PATH__">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Halal Seoul">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:url" content="https://halalseoul.co.kr__PATH__">
<meta property="og:image" content="https://halalseoul.co.kr__OGIMG__">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/img/26402b5aed187.png">
<link rel="apple-touch-icon" href="/img/26402b5aed187.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap">
<link rel="stylesheet" href="/assets/css/base.css?v=4b7fcdbc">
<link rel="stylesheet" href="/assets/css/pages.css?v=4b7fcdbc">
</head>
<body class="pg-reports">
<header class="hs-hd" id="hd"><div class="in">
<a class="lg" href="/" aria-label="Halal Seoul home"><img class="d l-g" src="/img/85eeb83c3976b.png" alt="HALAL SEOUL"><img class="d l-w" src="/img/9a0db31b631a1.png" alt="HALAL SEOUL"><img class="m l-g" src="/img/5757c2a1d29ca.png" alt="HALAL SEOUL"><img class="m l-w" src="/img/ab24146ab9fc9.png" alt="HALAL SEOUL"></a>
<nav><a href="/about">ABOUT</a><a href="/#app">GET<span class="nl">&nbsp;THE</span>&nbsp;APP</a><a href="/blog/">BLOG</a><a href="/reports/" class="on">REPORTS</a></nav>
</div></header>
<div class="hsm">
"""

FOOT = """<div class="foot"><div class="w">
<div class="bot"><ul><li><a href="mailto:contact@halalseoul.kr">contact@halalseoul.kr</a></li></ul><ul><li><a href="/privacy">Privacy Policy · 개인정보처리방침</a></li><li><a href="/terms">Terms of Use · 이용약관</a></li><li><a href="/refund-policy">Refund Policy · 환불 정책</a></li></ul></div>
<div class="biz">
<p><span>상호명: 할랄 서울(Halal Seoul)</span><span>대표자: 손승민</span><span>사업장주소: 서울 동대문구 이문로9가길 14 (이문동)</span><span>사업자등록번호: 421-25-02149</span></p>
<p><span>통신판매업신고번호: 2026-서울동대문-0039</span><span>대표자 이메일: contact@halalseoul.kr</span></p>
<p class="copy">Copyright ⓒ 2026 Halal Seoul All rights reserved.</p>
</div>
</div></div>
</div>
</body>
</html>
"""


def head(title, desc, path, ogimg):
    return (HEAD.replace("__TITLE__", E(title)).replace("__DESC__", E(desc))
            .replace("__PATH__", path).replace("__OGIMG__", ogimg))


def tag(r):
    return f"Vol.{r['vol']} · {r['ym'].replace('-', '.')}"


def buttons(r, big=False):
    b = " big" if big else ""
    return (f'<a class="rbtn{b}" href="{r["pdf_ko"]}" download data-report="{r["ym"]}" data-lang="ko">국문 PDF 받기</a>'
            f'<a class="rbtn{b} alt" href="{r["pdf_en"]}" download data-report="{r["ym"]}" data-lang="en">English PDF</a>')


def stats(r, wide=False):
    cls = "rstats wide" if wide else "rstats"
    return f'<div class="{cls}">' + "".join(f"<div><b>{E(b)}</b><span>{E(s)}</span></div>" for b, s in r["stats"]) + "</div>"


def meta(r):
    return f'<p class="rmeta">{E(r["label"])} · PDF {r["pages"]}쪽 · 회원가입 없이 바로 다운로드</p>'


def issue_page(r):
    path = f"/reports/{r['ym']}/"
    finds = "".join(f"<li><b>{E(b)}</b><p>{E(p)}</p></li>" for b, p in r["findings"])
    body = f"""<article class="rpage"><div class="w">
<a class="rback" href="/reports/">← 전체 리포트</a>
<div class="rl">
<div class="rcov"><img src="{r['cover']}" alt="{E(r['title_en'])} {tag(r)} 표지"></div>
<div class="rinfo">
<span class="ri">{tag(r)}</span>
<h1>{E(r['title_ko'])}</h1>
<p class="ren">{E(r['title_en'])}</p>
<p class="rdek">{E(r['dek'])}</p>
<div class="rbtns">{buttons(r, True)}</div>
{meta(r)}
</div></div>
<h2 class="rh">숫자로 보면</h2>
{stats(r, True)}
<h2 class="rh">주요 발견</h2>
<ol class="rfind">{finds}</ol>

<p class="rsrc">데이터: 할랄 서울 앱 이용 기록(익명 집계). 개인을 식별할 수 있는 정보는 담지 않았습니다. 성분 기반 확인이며 할랄 인증이 아닙니다. 인용 시 &lsquo;출처: 할랄 서울(Halal Seoul) 리포트 {tag(r)}&rsquo;로 표기해 주세요.</p>
<div class="rbox"><div><h2>이 데이터를 우리 제품 기준으로 보고 싶다면</h2>
<p>제품군·브랜드·상권 단위 맞춤 리포트를 만들어 드려요.</p></div>
<a class="rbtn big" href="mailto:contact@halalseoul.kr?subject=[할랄 서울 리포트] {tag(r)} 관련 문의">맞춤 리포트 문의</a></div>
</div></article>
"""
    title = f"{r['title_ko']} {tag(r)} | Halal Seoul Reports"
    return head(title, r["dek"], path, r["og"]) + body + FOOT


def index_page(regs):
    r = regs[-1]
    older = regs[:-1][::-1]
    grid = ""
    if older:
        cards = "".join(f'<a class="rcard" href="/reports/{o["ym"]}/"><img src="{o["cover"]}" alt="{E(o["title_en"])} {tag(o)} 표지"><span class="ri">{tag(o)}</span><b>{E(o["headline"])}</b></a>' for o in older)
        grid = f'<h2 class="rold">지난 리포트</h2><div class="rgrid">{cards}</div>'
    body = f"""<section class="rhead"><div class="w">
<div class="eyebrow">Halal Seoul Reports</div>
<h1>방한 무슬림은 한국에서<br><span class="nw">무엇을 사고 먹을까</span></h1>
<p class="lead">할랄 서울 앱에서 무슬림 여행자가 실제로 스캔하고 고른 한국 제품 데이터를 매달 정리해 무료로 공개합니다. 출처만 밝히면 내부 보고서나 기획서에 그대로 쓰셔도 됩니다.</p>
</div></section>
<section class="rlatest"><div class="w">
<div class="rl">
<a class="rcov" href="/reports/{r['ym']}/"><img src="{r['cover']}" alt="{E(r['title_en'])} 표지"></a>
<div class="rinfo">
<span class="ri">최신 · {tag(r)}</span>
<h2><a href="/reports/{r['ym']}/">{E(r['title_ko'])}</a></h2>
<p class="ren">{E(r['title_en'])}</p>
<p class="rdek">{E(r['dek'])}</p>
{stats(r)}
<div class="rbtns">{buttons(r)}<a class="rlink" href="/reports/{r['ym']}/">요약 먼저 보기 →</a></div>
{meta(r)}
</div></div>
{grid}
</div></section>
<section class="rcta"><div class="w"><div class="rbox">
<div><h2>우리 제품·매장 기준으로 보고 싶다면</h2>
<p>특정 제품군, 브랜드, 상권 기준으로 다시 뽑은 맞춤 리포트도 매달 만들어 드려요. 원하는 내용을 한 줄만 보내주세요.</p></div>
<a class="rbtn big" href="mailto:contact@halalseoul.kr?subject=[할랄 서울 리포트] 맞춤 리포트 문의">맞춤 리포트 문의</a>
</div></div></section>
"""
    desc = "할랄 서울 앱에서 방한 무슬림이 실제로 스캔하고 고른 한국 제품 데이터를 매달 무료 공개합니다. 회원가입 없이 PDF 다운로드."
    return head("할랄 서울 리포트 — 방한 무슬림 소비자 데이터 | Halal Seoul Reports", desc, "/reports/", r["og"]) + body + FOOT


def sitemap(regs):
    p = ROOT / "sitemap.xml"
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"\s*<url><loc>https://halalseoul\.co\.kr/reports/[^<]*</loc><lastmod>[^<]*</lastmod></url>", "", s)
    last = regs[-1]["published"]
    add = f'\n  <url><loc>https://halalseoul.co.kr/reports/</loc><lastmod>{last}</lastmod></url>'
    add += "".join(f'\n  <url><loc>https://halalseoul.co.kr/reports/{r["ym"]}/</loc><lastmod>{r["published"]}</lastmod></url>' for r in regs)
    s = s.replace("</urlset>", add + "\n</urlset>")
    s = re.sub(r"\n\s*\n", "\n", s)
    p.write_text(s, encoding="utf-8")


def main():
    regs = json.loads(REG.read_text(encoding="utf-8"))
    for r in regs:
        d = ROOT / "reports" / r["ym"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(issue_page(r), encoding="utf-8")
    (ROOT / "reports" / "index.html").write_text(index_page(regs), encoding="utf-8")
    sitemap(regs)
    print("built", len(regs), "issue(s); latest", regs[-1]["ym"])


if __name__ == "__main__":
    main()
