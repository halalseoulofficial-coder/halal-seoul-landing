#!/usr/bin/env python3
"""Build the /check/ product verdict pages from tools/check/products.json.

Usage (from the repo root):  python3 tools/check/build.py

The pages are generated, never hand-edited: when a verdict changes in the app
database, refresh products.json and run this again so the site and the app
always say the same thing. Pages for products that dropped out of the data are
deleted. Ingredient lists and barcodes are deliberately not published.
"""
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).with_name("products.json")
OUT = ROOT / "check"
SITE = "https://halalseoul.co.kr"

APPSTORE = "https://apps.apple.com/kr/app/halal-seoul/id6782542645?ct=check_page"
PLAY = ("https://play.google.com/store/apps/details?id=com.halalseoul.app"
        "&referrer=utm_source%3Dhalalseoul_web%26utm_medium%3Dcheck_page")

LABEL = {"halal": ("h", "HALAL"), "halal_ingredients": ("hi", "HALAL INGREDIENTS"),
         "mashbooh": ("m", "MASHBOOH"), "haram": ("x", "HARAM")}

CATS = ["Ramen & cup noodles", "Snacks & cookies", "Chocolate & sticks",
        "Bread & cakes", "Milk & drinks"]

LEGEND = (
    '<div class="lv"><div><span class="vb h">HALAL</span><p>Ingredients and the facility notice were both checked. Nothing found.</p></div>'
    '<div><span class="vb hi">HALAL INGREDIENTS</span><p>Ingredients are halal, but the label says it shares a facility with pork, beef or chicken, or the facility notice could not be checked.</p></div>'
    '<div><span class="vb m">MASHBOOH</span><p>Doubtful. Contains beef or chicken (slaughter method unknown), meat-named flavoring, or added ethanol with no amount listed.</p></div>'
    '<div><span class="vb x">HARAM</span><p>Pork or alcohol in the ingredients.</p></div></div>')

FOOT = '''<div class="foot"><div class="w">
<div class="bot"><ul><li><a href="mailto:contact@halalseoul.kr">contact@halalseoul.kr</a></li><li><a href="/check/">Halal checks</a></li></ul><ul><li><a href="/privacy">Privacy Policy · 개인정보처리방침</a></li><li><a href="/terms">Terms of Use · 이용약관</a></li><li><a href="/refund-policy">Refund Policy · 환불 정책</a></li></ul></div>
<div class="biz">
<p><span>상호명: 할랄 서울(Halal Seoul)</span><span>대표자: 손승민</span><span>사업장주소: 서울 동대문구 이문로9가길 14 (이문동) 506호</span><span>연락처: 07080955734</span><span>사업자등록번호: 421-25-02149</span></p>
<p><span>통신판매업신고번호: 2026-서울동대문-0039</span><span>대표자 이메일: contact@halalseoul.kr</span></p>
<p class="copy">Copyright ⓒ 2026 Halal Seoul All rights reserved.</p>
</div>
</div></div></div>
</body>
</html>
'''

# Extra styles for the generated pages (kept here so the pages restyle together).
STYLE = '''<style>
.pg-check .hsm .ckh{margin-top:6px}
.pg-check .hsm .ckimg{background:#eef3ef;border-radius:24px;padding:32px 28px;display:flex;justify-content:center;margin-bottom:20px}
.pg-check .hsm .ckimg img{width:100%;max-width:300px;max-height:240px;object-fit:contain}
.pg-check .hsm .ckh .vb{font-size:13px;padding:6px 14px;margin-bottom:12px}
.pg-check .hsm .ckh .ans{margin-top:16px}
.pg-check .hsm .facts{display:grid;gap:10px;margin-top:24px}
.pg-check .hsm .fact{display:flex;gap:12px;align-items:flex-start;padding:15px 16px;border-radius:14px;border:1px solid var(--line);background:#fff}
.pg-check .hsm .fact i{font-style:normal;font-weight:800;width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;color:#fff;font-size:14px}
.pg-check .hsm .fact.ok i{background:#2fa36b}.pg-check .hsm .fact.warn i{background:#e3982f}.pg-check .hsm .fact.bad i{background:#d64f4a}
.pg-check .hsm .fact b{display:block;font-size:16px;line-height:1.45}
.pg-check .hsm .fact span{display:block;margin-top:2px;font-size:14px;color:#5b6660;line-height:1.55}
.pg-check .hsm .cta{margin:28px 0 14px}
.pg-check .hsm .lvd{margin:0 0 14px}
</style>'''


def esc(s):
    return html.escape(s, quote=True)


def short_name(name):
    """Drop parenthetical glosses: 'X Cup (Spicy Noodles)' -> 'X Cup'."""
    return re.sub(r"\s{2,}", " ", re.sub(r"\s*\([^)]*\)", "", name)).strip()


def slugify(name):
    s = short_name(name).lower().replace("é", "e").replace("&", "and").replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def category(p):
    n, t = p["name_en"].lower(), p.get("product_type") or ""
    if "면" in t or "라면" in t or re.search(r"ramyun|ramen|ramyeon|noodle|myeon|bokki|tangmyun|jjamppong|dangmyeon", n):
        return CATS[0]
    if "우유" in t or "가공유" in t or re.search(r"\bmilk\b(?! classic)|drink", n) and "milk classic" not in n:
        return CATS[4]
    if "빵" in t or re.search(r"bread|castella|hotteok|cream sandwich|bungeoppang|\bpie\b", n):
        return CATS[3]
    if re.search(r"pepero|pocky|snickers|kit kat|brownie|chocolate balls", n):
        return CATS[2]
    return CATS[1]


def facts(p):
    """Turn the app's reason text into (kind, title, detail) cards."""
    r, st, out = p["reason"], p["status"], []
    hi = st in ("halal", "halal_ingredients")
    if "No pork, beef, chicken, or alcohol was found" in r:
        out.append(("ok", "No pork, beef, chicken or alcohol", "The ingredients and the facility notice on the label were both checked."))
    if hi and "Ingredients are halal" in r:
        out.append(("ok", "No pork or alcohol in the ingredients", "Nothing haram or doubtful was found in the ingredient list."))
    if re.search(r"Contains pork\b", r):
        out.append(("bad", "Contains pork", "Pork or a pork-derived ingredient is listed on the Korean label."))
    m = re.search(r"The label says this product may contain pork[^.]*\.", r)
    if m:
        out.append(("bad", "Label says it may contain pork", m.group(0)))
    m = re.search(r"Contains (beef / chicken|beef|chicken) \(slaughter method unknown\)", r)
    if m:
        out.append(("warn", "Contains " + m.group(1), "The label does not say how the animal was slaughtered."))
    if "pork-named flavoring" in r:
        out.append(("bad", "Pork-named flavoring", "A flavoring named after pork, such as bacon flavor, is listed on the Korean label."))
    if "meat-named flavoring" in r:
        out.append(("warn", "Meat-named flavoring", "The source of the flavoring is not stated on the label."))
    if "added ethanol" in r:
        out.append(("warn", "Added ethanol (주정)", "The amount is not listed. Many halal bodies allow under 0.5% if it is not from alcoholic drinks."))
    m = re.search(r"Made in a facility that also handles ([^.]+)\.", r)
    if hi and m:
        out.append(("warn", "Shared facility", "Made in a facility that also handles " + m.group(1).replace(" / ", " and ") + "."))
    elif hi and "Facility info not checked" in r:
        out.append(("warn", "Facility not confirmed", "The shared-facility notice on the label could not be checked."))
    return out


def answer(p):
    st, r = p["status"], p["reason"]
    if st == "halal":
        return "Yes. Nothing haram or doubtful was found on the label."
    if st == "halal_ingredients":
        m = re.search(r"Made in a facility that also handles ([^.]+)\.", r)
        if m:
            return "The ingredients are halal. The label says it is made in a facility that also handles " + m.group(1).replace(" / ", " and ") + "."
        return "The ingredients are halal. The facility notice could not be checked."
    if st == "mashbooh":
        return "Doubtful. The label lists something we can't confirm as halal."
    if "may contain pork" in r:
        return "No. The label says this product may contain pork."
    return "No. By our ingredient check, this is haram."


def head(title, desc, path, ld):
    t, d, u = esc(title), esc(desc), SITE + path
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WNXDSNVG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.href||'';var s=h.indexOf('apps.apple.com')>-1?'ios':h.indexOf('play.google.com')>-1?'android':h.indexOf('mailto:')===0?'email':null;if(s)gtag('event',s==='email'?'contact_email_click':'app_store_click',{{store:s,page:location.pathname}});if(a.dataset.report)gtag('event','report_download',{{report:a.dataset.report,lang:a.dataset.lang}});}});</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Halal Seoul">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}/img/1a3d6bcf9c686.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/img/26402b5aed187.png">
<link rel="apple-touch-icon" href="/img/26402b5aed187.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/base.css?v={CSSV}">
<link rel="stylesheet" href="/assets/css/pages.css?v={CSSV}">
{STYLE}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="pg-check">
<header class="hs-hd" id="hd"><div class="in">
<a class="lg" href="/" aria-label="Halal Seoul home"><img class="d l-g" src="/img/85eeb83c3976b.png" alt="HALAL SEOUL"><img class="d l-w" src="/img/9a0db31b631a1.png" alt="HALAL SEOUL"><img class="m l-g" src="/img/5757c2a1d29ca.png" alt="HALAL SEOUL"><img class="m l-w" src="/img/ab24146ab9fc9.png" alt="HALAL SEOUL"></a>
<nav><a href="/about">ABOUT</a><a href="/#app"><span class="nl">GET&nbsp;THE&nbsp;</span>APP</a><a href="/check/" class="on"><span class="nl">HALAL&nbsp;</span>CHECK</a><a href="/blog/">BLOG</a><a href="/reports/">REPORTS</a></nav>
</div></header>
<div class="hsm">
'''


STORES = (f'<div class="stores"><a class="store as" href="{esc(APPSTORE)}" target="_blank" rel="noopener"><img src="https://developer.apple.com/assets/elements/badges/download-on-the-app-store.svg" alt="Download on the App Store"></a>'
          f'<a class="store gp" href="{esc(PLAY)}" target="_blank" rel="noopener"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Google Play"></a></div>')


def product_page(p, related, month):
    cls, lab = LABEL[p["status"]]
    name, ans = p["short"], answer(p)
    path = f"/check/{p['slug']}/"
    cards = "".join(f'<div class="fact {k}"><i>{ {"ok":"✓","warn":"!","bad":"✕"}[k] }</i><div><b>{esc(t)}</b><span>{esc(d)}</span></div></div>' for k, t, d in p["facts"])
    img = f'<div class="ckimg"><img src="{esc(p["image"])}" alt="{esc(name)} package"></div>' if p.get("image") else ""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Halal checks", "item": SITE + "/check/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f"Is {name} halal?",
            "acceptedAnswer": {"@type": "Answer", "text": f"{lab.title()}. {ans} This is an ingredient-based check by Halal Seoul, not a halal certificate."}}]}]}
    rel = "".join(f'<a href="/check/{q["slug"]}/"><span class="vb {LABEL[q["status"]][0]}">{LABEL[q["status"]][1]}</span><b>{esc(q["short"])}</b></a>' for q in related)
    body = f'''<article class="chk"><div class="w">
<p class="crumb"><a href="/check/">Halal checks</a> · {esc(p["cat"])}</p>
<div class="ckh">{img}
<span class="vb {cls}">{lab}</span>
<h1>Is {esc(name)} halal?</h1>
<p class="ko">{esc(p["name_ko"])}</p>
<p class="ans">{esc(ans)}</p>
</div>
<div class="facts">{cards}</div>
<p class="fixed">Ingredient-based check · Not a halal certificate.</p>
<div class="cta"><b>Check any Korean product in seconds</b><p>Scan the barcode or snap the ingredient label with the free Halal Seoul app.</p>{STORES}</div>
<details class="lvd"><summary>What do the 4 verdicts mean?</summary>{LEGEND}</details>
<p class="fine">Label data checked {month}. Recipes and factories change, so always check the package in your hand. Halal Seoul reads what is printed on the label; we are not a halal certification body. Not a fatwa.</p>
<h2>More {esc(p["cat"][0].lower() + p["cat"][1:])}</h2>
<div class="rel">{rel}</div>
<p class="all"><a href="/check/">See all halal checks →</a></p>
</div></article>
'''
    title = f"Is {name} Halal? Ingredient Check | Halal Seoul"
    if len(title) > 60:  # search engines cut titles past ~60 chars
        title = f"Is {name} Halal? | Halal Seoul"
    desc = f"{lab}: {ans} {name} ({p['name_ko']}) checked from the Korean label by Halal Seoul."
    if len(desc) > 150:
        desc = f"{lab}: {ans} Checked from the Korean label by Halal Seoul."
    if len(desc) > 155:
        desc = desc[:152].rsplit(' ', 1)[0].rstrip(',.;:') + '…'
    return head(title, desc, path, ld) + body + FOOT


def index_page(products, month):
    groups = ""
    for c in CATS:
        items = [p for p in products if p["cat"] == c]
        if not items:
            continue
        rows = "".join(
            f'<a class="row" data-s="{p["status"]}" data-q="{esc((p["short"] + " " + p["name_ko"]).lower())}" href="/check/{p["slug"]}/">'
            f'<span class="vb {LABEL[p["status"]][0]}">{LABEL[p["status"]][1]}</span><span><b>{esc(p["short"])}</b><small>{esc(p["name_ko"])}</small></span></a>'
            for p in items)
        groups += f'<div class="grp"><h2>{esc(c)}<small>{len(items)}</small></h2>{rows}</div>'
    n = len(products)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Halal checks", "url": SITE + "/check/"}
    body = f'''<article class="chk"><div class="w">
<div class="eyebrow">Halal checks</div>
<h1>Is it halal? Popular Korean food, checked</h1>
<p class="lead2">The {n} products Muslims in Korea scan most in the Halal Seoul app: ramen, snacks, bread and milk from Korean convenience stores, each with the verdict and the reason.</p>
<details class="lvd"><summary>What do the 4 verdicts mean?</summary>{LEGEND}</details>
<p class="fixed">Ingredient-based check · Not a halal certificate. Checked {month}.</p>
<div class="cfilt"><input type="search" placeholder="Search a product, e.g. buldak" aria-label="Search products"><button data-f="" class=on>All</button><button data-f="halal">Halal</button><button data-f="halal_ingredients">Halal ingredients</button><button data-f="mashbooh">Mashbooh</button><button data-f="haram">Haram</button></div>
<div class="clist">{groups}<p class="cnone">No product matches. Try another word, or scan it in the app.</p></div>
<div class="cta"><b>Not on the list? Scan it</b><p>Scan the barcode or snap the ingredient label with the free Halal Seoul app.</p>{STORES}</div>
</div></article>
<script>(function(){{var f='',q='',bs=document.querySelectorAll('.cfilt button'),inp=document.querySelector('.cfilt input');
function go(){{var n=0;document.querySelectorAll('.clist .row').forEach(function(r){{var ok=(!f||r.dataset.s===f)&&(!q||r.dataset.q.indexOf(q)>-1);r.hidden=!ok;if(ok)n++}});
document.querySelectorAll('.clist .grp').forEach(function(g){{g.hidden=!g.querySelector('.row:not([hidden])')}});document.querySelector('.cnone').style.display=n?'none':'block'}}
bs.forEach(function(b){{b.onclick=function(){{f=b.dataset.f;bs.forEach(function(x){{x.classList.toggle('on',x===b)}});go()}}}});inp.oninput=function(){{q=inp.value.trim().toLowerCase();go()}}}})();</script>
'''
    title = "Is It Halal? Korean Ramen, Snacks & Drinks Checked | Halal Seoul"
    desc = "The Korean ramen, snacks, bread and milk Muslims scan most, each with its halal verdict and the reason. Ingredient-based check, not a halal certificate."
    return head(title, desc, "/check/", ld) + body + FOOT


def update_sitemap(products, day):
    sm = ROOT / "sitemap.xml"
    s = re.sub(r"\s*<url><loc>" + re.escape(SITE) + r"/check/[^<]*</loc>.*?</url>", "", sm.read_text(encoding="utf-8"))
    urls = [f"  <url><loc>{SITE}/check/</loc><lastmod>{day}</lastmod></url>"]
    urls += [f"  <url><loc>{SITE}/check/{p['slug']}/</loc><lastmod>{day}</lastmod></url>" for p in products]
    sm.write_text(s.replace("</urlset>", "\n".join(urls) + "\n</urlset>"), encoding="utf-8")


def main():
    global CSSV
    m = re.search(r"pages\.css\?v=([0-9a-f]+)", (ROOT / "index.html").read_text(encoding="utf-8"))
    CSSV = m.group(1) if m else "1"
    data = json.loads(DATA.read_text(encoding="utf-8"))
    day = data["checked"]
    month = __import__("datetime").date.fromisoformat(day).strftime("%B %Y")
    products, seen, skipped = [], set(), []
    for p in data["products"]:
        p["short"], p["slug"], p["cat"], p["facts"] = short_name(p["name_en"]), slugify(p["name_en"]), category(p), facts(p)
        if p["status"] not in LABEL or not p["facts"] or p["slug"] in seen:
            skipped.append(p["name_en"])  # no clear reason to show, or a duplicate name
            continue
        seen.add(p["slug"])
        products.append(p)
    if OUT.exists():
        shutil.rmtree(OUT)
    for p in products:
        same = [q for q in products if q["cat"] == p["cat"] and q is not p][:6]
        d = OUT / p["slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(product_page(p, same, month), encoding="utf-8")
    (OUT / "index.html").write_text(index_page(products, month), encoding="utf-8")
    update_sitemap(products, day)
    print(f"built {len(products)} pages; skipped {len(skipped)}: {skipped}", file=sys.stderr)


if __name__ == "__main__":
    main()
