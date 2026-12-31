# Builds the static Halal Seoul site (migrated from Imweb) into ./dist
import os, shutil, json, urllib.parse
import hashlib as _h, os as _os
CSSV = _h.md5(b''.join(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'assets/css', f), 'rb').read() for f in ('base.css', 'pages.css'))).hexdigest()[:8]

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
SITE = 'https://halalseoul.co.kr'

AS = 'https://apps.apple.com/kr/app/halal-seoul/id6782542645?ct=website'
GP = 'https://play.google.com/store/apps/details?id=com.halalseoul.app'
AS_BADGE = 'https://developer.apple.com/assets/elements/badges/download-on-the-app-store.svg'
GP_BADGE = 'https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png'
IG = 'https://www.instagram.com/halalseoul/'
TT = 'https://www.tiktok.com/@halalseoul'
MAIL = 'contact@halalseoul.kr'
INDEXNOW_KEY = 'b700d510ce11566c95968140e09fe965'  # public by design: served at /<key>.txt
SBS = 'https://news.sbs.co.kr/news/endPage.do?news_id=N1008814181'

def mailto(subject=None):
    if not subject:
        return f'mailto:{MAIL}'
    return f'mailto:{MAIL}?subject=' + urllib.parse.quote(subject)

KIT = mailto('[광고 소개서 요청] 가게/브랜드 이름')
ASK = mailto('[광고 문의] 가게/브랜드 이름')

def img(name):
    return f'/img/{name}'

# ---------------------------------------------------------------- shell
def head(title, desc, path, og='1a3d6bcf9c686.png', lang='en', extra='', noindex=False):
    url = SITE + path
    canon = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WNXDSNVG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.href||'';var s=h.indexOf('apps.apple.com')>-1?'ios':h.indexOf('play.google.com')>-1?'android':h.indexOf('mailto:')===0?'email':null;if(s)gtag('event',s==='email'?'contact_email_click':'app_store_click',{{store:s,page:location.pathname}});if(a.dataset.report)gtag('event','report_download',{{report:a.dataset.report,lang:a.dataset.lang}});}});</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canon}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Halal Seoul">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{img(og)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/img/26402b5aed187.png">
<link rel="apple-touch-icon" href="/img/26402b5aed187.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap">
<link rel="stylesheet" href="/assets/css/base.css?v={CSSV}">
<link rel="stylesheet" href="/assets/css/pages.css?v={CSSV}">
{extra}</head>
'''

# Reports tab taken down 2026-12-31 (Seungmin). Set REPORTS_ON = True to bring back the tab, pages, PDFs and sitemap lines.
REPORTS_ON = False
NAV = [('/about', 'ABOUT'), ('/#app', 'GET THE APP'), ('/check/', 'HALAL CHECK'), ('/blog/', 'BLOG')] + ([('/reports/', 'REPORTS')] if REPORTS_ON else [])
# /check/ pages are built on the main branch by tools/check/build.py (weekly refresh PR); deploy.sh keeps them.

SHORT = {'GET THE APP': '<span class="nl">GET&nbsp;THE&nbsp;</span>APP', 'HALAL CHECK': '<span class="nl">HALAL&nbsp;</span>CHECK'}

def header(active=None, overlay=False):
    links = ''.join(
        f'<a href="{h}"{" class=\"on\"" if active == h else ""}>{SHORT.get(t, t)}</a>' for h, t in NAV)
    cls = 'hs-hd ov' if overlay else 'hs-hd'
    return f'''<header class="{cls}" id="hd"><div class="in">
<a class="lg" href="/" aria-label="Halal Seoul home"><img class="d l-g" src="/img/85eeb83c3976b.png" alt="HALAL SEOUL"><img class="d l-w" src="/img/9a0db31b631a1.png" alt="HALAL SEOUL"><img class="m l-g" src="/img/5757c2a1d29ca.png" alt="HALAL SEOUL"><img class="m l-w" src="/img/ab24146ab9fc9.png" alt="HALAL SEOUL"></a>
<nav>{links}</nav>
</div></header>
'''

OV_JS = '''<script>(function(){var h=document.getElementById('hd');function f(){h.classList.toggle('sc',window.scrollY>40)}f();window.addEventListener('scroll',f,{passive:true})})();</script>
'''

BIZ = '''<div class="biz">
<p><span>상호명: 할랄 서울(Halal Seoul)</span><span>대표자: 손승민</span><span>사업장주소: 서울 동대문구 이문로9가길 14 (이문동)</span><span>사업자등록번호: 421-25-02149</span></p>
<p><span>통신판매업신고번호: 2026-서울동대문-0039</span><span>대표자 이메일: contact@halalseoul.kr</span></p>
<p class="copy">Copyright ⓒ 2026 Halal Seoul All rights reserved.</p>
</div>'''

def foot(privacy_label='Privacy Policy · 개인정보처리방침'):
    return f'''<div class="foot"><div class="w">
<div class="bot"><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="/check/">Halal checks</a></li></ul><ul><li><a href="/privacy">{privacy_label}</a></li><li><a href="/terms">Terms of Use · 이용약관</a></li><li><a href="/refund-policy">Refund Policy · 환불 정책</a></li></ul></div>
{BIZ}
</div></div>'''

def page(path, body_cls, title, desc, content, active=None, overlay=False, lang='en', og='1a3d6bcf9c686.png', extra_head='', after=''):
    html = head(title, desc, path, og=og, lang=lang, extra=extra_head)
    html += f'<body class="{body_cls}{" has-ov" if overlay else ""}">\n'
    html += header(active, overlay)
    html += content
    if overlay:
        html += OV_JS
    html += after
    html += '</body>\n</html>\n'
    out = os.path.join(DIST, path.strip('/'), 'index.html') if path != '/' else os.path.join(DIST, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)

# ---------------------------------------------------------------- pieces
def stores():
    return f'''<div class="stores"><a class="store as" href="{AS}" target="_blank" rel="noopener"><img src="{AS_BADGE}" alt="Download on the App Store"></a><a class="store gp" href="{GP}" target="_blank" rel="noopener"><img src="{GP_BADGE}" alt="Get it on Google Play"></a></div>'''

ICONS = [
    '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 7V4h3M21 7V4h-3M3 17v3h3M21 17v3h-3M7 8v8M10 8v8M13 8v8M17 8v8"/></svg>',
    '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/></svg>',
    '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
]

def reels(items, label='▶ Watch'):
    return '<div class="reels">' + ''.join(
        f'<a class="reel" href="https://www.instagram.com/reel/{rid}/" target="_blank" rel="noopener"><img src="{img(f)}" alt="Halal Seoul reel" loading="lazy"><span class="cap">{label}</span></a>'
        for rid, f in items) + '</div>'

def social_btns():
    return f'<div class="btns" style="margin-top:0"><a class="hbtn ghost" href="{IG}" target="_blank" rel="noopener">Instagram</a><a class="hbtn ghost" href="{TT}" target="_blank" rel="noopener">TikTok</a></div>'

def maparea(card_b, card_s):
    return f'''<div class="maparea"><span class="road r1"></span><span class="road r2"></span><span class="road r3"></span><span class="pin" style="left:22%;top:26%"></span><span class="pin" style="left:62%;top:18%"></span><span class="pin" style="left:72%;top:52%"></span><span class="pin" style="left:34%;top:60%"></span><span class="me" style="left:50%;top:44%"></span><div class="mapcard"><b>{card_b}</b><span>{card_s}</span></div></div>'''

# ---------------------------------------------------------------- home (en + id share a template)
def home(t):
    TICK = [('Binggrae Banana Milk', 'h'), ('Shin Ramyun', 'x'), ('Carbo Buldak', 'm'), ('Honey Butter Chip', 'h'), ('Pringles Original', 'hi'),
            ('Chapagetti', 'x'), ('Choco Songi', 'hi'), ('Snickers', 'h'), ('Cheese Buldak', 'm'), ('Jin Jjamppong', 'x'),
            ('Saeukkang', 'hi'), ('Melona Milk', 'h'), ('Market O Brownie', 'm'), ('Doritos Nacho Cheese', 'hi')]
    LAB = {'h': 'HALAL', 'hi': 'HALAL ING.', 'm': 'MASHBOOH', 'x': 'HARAM'}
    tk = ''.join(f'<span>{n}<i class="{k}">{LAB[k]}</i></span>' for n, k in TICK)
    ticker = f'<a class="ticker" href="/check/" aria-label="Recent halal checks"><div class="tk">{tk}{tk}</div></a>'
    arrows = ['M10 40 C 40 10, 80 10, 110 30', 'M10 20 C 40 50, 80 50, 110 22', 'M10 36 C 30 6, 90 4, 108 34', 'M8 22 C 50 46, 86 40, 110 14']
    steps = ''.join(
        f'<figure class="st s{i+1}"><figcaption><b>{i+1}</b>{c}<svg viewBox="0 0 120 56" aria-hidden="true"><path d="{arrows[i]}"/><path d="M98 {22 if i%2 else 30} l12 {2 if i%2 else 0} l-6 10"/></svg></figcaption><img src="{img(f)}" alt="{a}" loading="lazy"></figure>'
        for i, (f, a, c) in enumerate(zip(['mock-scan.webp', 'mock-result.webp', 'mock-ingredients.webp', 'mock-mashbooh.webp'],
                                       ['Scanning a Korean barcode with the Halal Seoul app', 'Halal Seoul result showing HALAL with the reason', 'Scanning a Korean ingredient label', 'Halal Seoul result showing MASHBOOH with the doubtful ingredient'],
                                       t['shots'])))
    feats = ' · '.join(f'<b class="nw">{b}</b>' for b, p, s_ in t['feats'])
    chips = ''.join(f'<li>{c}</li>' for c in t['mapchips'])
    bstrip = ''
    if t.get('bstrip'):
        bstrip = f'''<section class="bstrip"><div class="w"><div class="bs-t"><b>Own a shop or brand in Korea?</b><span>한국 가게·브랜드 사장님이라면, 무슬림 고객을 할랄 서울로 만나세요.</span></div><a class="bs-a" href="{ASK}">광고 문의 · contact@halalseoul.kr →</a></div></section>'''
    return f'''<div class="hsm">
<section class="dark hero hero2"><div class="w hgrid"><div class="htxt">
<nav class="lang">{t['lang']}</nav>
<span class="pill">{t['pill']}</span>
<h1>{t['h1a']}<br><em>{t['h1b']}</em></h1>
<p class="hsub">{t['hsub']}</p>
{f'<p class="idl">{t["idl"]}</p>' if t.get('idl') else ''}
<p class="lead">{t['lead']}</p>
{stores()}
<p class="proof">{t['proof']}</p>
</div>
<div class="hvis v3"><div class="bgc"><img src="{img('e1de0cd545347.jpg')}" alt=""></div><img class="phone" src="{img('mock-result.webp')}" alt="Halal Seoul app showing a HALAL result for banana milk"><span class="chip h">✓ Halal</span><span class="chip m">! Mashbooh</span><span class="chip x">✕ Haram</span></div>
</div></section>
<section id="app" class="appst"><div class="w">
<div class="apphead"><div><div class="eyebrow">{t['app_eb']}</div><h2>{t['app_h2a']}<br>{t['app_h2b']}<span class="en">{t['app_en']}</span></h2><p class="lead">{t['app_lead']}</p><p class="flist">{feats}</p></div><div class="ah-r"><p class="hand">{t['hand']}</p>{stores()}</div></div>
<div class="story">{steps}</div>
<p class="fnote">{t['fnote']}</p>
</div>
</section>
<section class="dark mapsec" id="map"><div class="w split"><div>
<div class="eyebrow">{t['map_eb']}</div><h2>{t['map_h2a']}<br>{t['map_h2b']}<span class="en">{t['map_en']}</span></h2>
<p class="lead">{t['map_lead']}</p>
<ul class="mapchips">{chips}</ul>
{stores()}
</div><div class="mapvis"><img class="a" src="{img('mock-map.webp')}" alt="Halal Seoul halal restaurant map" loading="lazy"><img class="b" src="{img('mock-restaurant.webp')}" alt="Restaurant details in the Halal Seoul map" loading="lazy"></div></div></section>
<section class="soft"><div class="w">
<div class="head"><div><div class="eyebrow">{t['w_eb']}</div><h2>{t['w_h2a']}<br>{t['w_h2b']}<span class="en">{t['w_en']}</span></h2></div>{social_btns()}</div>
{reels(t['reels'], t['watch'])}
<p class="note">{t['w_note']}</p>
</div></section>
<section class="dark appcta"><div class="w"><div>
<h2>{t['cta_a']}<br><em>{t['cta_b']}</em></h2>
{stores()}
<p class="note">{t['cta_note']}</p>
</div><div class="fan"><img class="l" src="{img('mock-products.webp')}" alt="Halal Seoul product list with verdicts" loading="lazy"><img class="c" src="{img('mock-result.webp')}" alt="Halal Seoul HALAL result" loading="lazy"><img class="r" src="{img('mock-route.webp')}" alt="Halal Seoul map" loading="lazy"></div></div></section>
{bstrip}
{foot(t.get('privacy_label', 'Privacy Policy · 개인정보처리방침'))}
</div>
'''

EN = dict(
    lang='<b>English</b><a href="/id">Bahasa Indonesia</a>',
    pill='Free app · Halal scanner for Korea', h1a='Halal or not?', h1b='Know before <span class="nw">you eat</span>',
    hsub='For Muslims visiting or living in Korea', idl=None,
    lead='A free app and weekly reels for Muslims in Korea — Korean food labels, Muslim-friendly snacks, shopping, beauty and places to go.',
    proof='Nearly 30K Muslims follow us on Instagram &amp; TikTok',
    app_eb='The app', app_h2a='Is it halal?', app_h2b='Scan it', app_en='',
    app_lead='Scan the barcode or snap the ingredient label of any Korean food. Halal Seoul reads the Korean and shows you what is inside — free.',
    feats=[('Read any Korean label', 'Scan the barcode or snap the ingredient list. No Korean needed.', None),
           ('Know in seconds', 'Halal, Mashbooh or Haram, with every ingredient explained.', None),
           ('Eat &amp; pray nearby', 'Halal restaurants and prayer rooms around you on the map.', None),
           ('Free for you', 'Made for the Muslim community, free to use.', None)],
    fnote='Ingredient-based information, not a halal certification or a fatwa.',
    shots=['point it at the barcode', 'answer + the reason why', 'no barcode? snap the label', 'doubtful stuff gets flagged'],
    hand='free on iPhone &amp; Android ↓',
    map_eb='Halal map', map_h2a='Hungry?', map_h2b='Find halal food and <span class="nw">a place to pray</span>', map_en='',
    map_lead='Open the map in the Halal Seoul app to see halal and Muslim-friendly restaurants, and prayer rooms, around you. No more searching in Korean.',
    mapchips=['Halal restaurants', 'Prayer rooms', 'Near you'],
    map_card_b='Halal restaurants near you', map_card_s='Open the map in the Halal Seoul app',
    w_eb='Watch', w_h2a='Halal or Haram?', w_h2b='Quick checks every week', w_en='',
    reels=[('DfKAWQKEsor', 'b78a57117ed7b.jpg'), ('DfEnWOYzSI6', '9eb2c18b1a702.jpg'), ('De_leMIAWev', 'c49161c140528.jpg'), ('DeY8W8YIMO_', '2224d6aacc9ad.jpg'),
           ('DeRda5vpZdZ', '99eb22b3d7bd0.jpg'), ('DeMTwU7k7cB', 'dfe0dff6d6184.jpg'), ('DeB50WFE9qT', '3a2b52c333ec4.jpg'), ('Dd30XAxkdoi', '924393516386d.jpg')],
    watch='▶ Watch', w_note='Nearly 30K followers across Instagram and TikTok',
    cta_a='Shopping in Korea?', cta_b='Scan before you buy', cta_note='Free · iOS &amp; Android', bstrip=False,
)

ID = dict(
    lang='<a href="/">English</a><b>Bahasa Indonesia</b>',
    pill='Aplikasi gratis · Scanner halal untuk Korea', h1a='Halal atau tidak?', h1b='Cek sebelum makan',
    hsub='Panduan halal untuk traveler Muslim di Korea', idl=None,
    lead='Aplikasi gratis dan reels mingguan untuk traveler Muslim di Korea — label makanan Korea, camilan ramah Muslim, belanja, kecantikan, dan tempat wisata.',
    proof='Diikuti hampir 30K Muslim di Instagram &amp; TikTok',
    app_eb='Aplikasi', app_h2a='Halal atau bukan?', app_h2b='Scan saja', app_en='',
    app_lead='Scan barcode atau foto label komposisi makanan Korea. Halal Seoul membaca tulisan Korea dan menunjukkan isinya — gratis.',
    feats=[('Baca label Korea', 'Scan barcode atau foto daftar komposisi. Tidak perlu bisa bahasa Korea.', None),
           ('Tahu dalam hitungan detik', 'Halal, Syubhat (Mashbooh) atau Haram, lengkap dengan penjelasan tiap bahan.', None),
           ('Makan &amp; salat di dekatmu', 'Restoran halal dan musala di sekitarmu, langsung di peta.', None),
           ('Gratis untukmu', 'Dibuat untuk komunitas Muslim, gratis digunakan.', None)],
    fnote='Informasi berbasis komposisi, bukan sertifikasi halal atau fatwa.',
    shots=['arahkan ke barcode', 'hasil + alasannya', 'tanpa barcode? foto labelnya', 'bahan syubhat ditandai'],
    hand='gratis di iPhone &amp; Android ↓',
    map_eb='Peta halal', map_h2a='Lapar?', map_h2b='Cari makanan halal <span class="nw">dan tempat salat</span>', map_en='',
    map_lead='Buka peta di aplikasi Halal Seoul untuk melihat restoran halal, restoran ramah Muslim, dan musala di sekitarmu. Tidak perlu lagi mencari dalam bahasa Korea.',
    mapchips=['Restoran halal', 'Musala', 'Di dekatmu'],
    map_card_b='Restoran halal di dekatmu', map_card_s='Buka peta di aplikasi Halal Seoul',
    w_eb='Tonton', w_h2a='Halal atau Haram?', w_h2b='Cek cepat setiap minggu', w_en='',
    reels=[('Db8LIcWIP2e', 'd1c986df11e52.jpg'), ('DdWIPghkY6j', 'b3923d44c9d0a.jpg'), ('Dc8jYxsTvOd', '2227a4355437f.jpg'), ('DcI_QQTEV01', 'e135de5904de4.jpg'),
           ('DcVphVhkQ_p', 'e1de0cd545347.jpg'), ('DcQf4f8Dry7', '9a52b332e1a31.jpg'), ('DcyL_dHkUM4', '117d6b13b95b9.jpg'), ('Ddyqx4jkcwc', '85a4ce3dc587b.jpg')],
    watch='▶ Tonton', w_note='Hampir 30K pengikut di Instagram dan TikTok',
    cta_a='Belanja di Korea?', cta_b='Scan sebelum beli', cta_note='Gratis · iOS &amp; Android', bstrip=False,
    privacy_label='Kebijakan Privasi',
)

DESC_EN = 'Visiting Korea? Halal Seoul checks Korean snacks, ramen and convenience store food for Muslims. Free halal scanner app and a map of halal restaurants.'

JSONLD = '''<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":"https://halalseoul.co.kr/#org","name":"Halal Seoul","url":"https://halalseoul.co.kr","logo":"https://halalseoul.co.kr/img/c3f76491e520e.png","email":"contact@halalseoul.kr","sameAs":["https://www.instagram.com/halalseoul/","https://www.tiktok.com/@halalseoul","https://apps.apple.com/kr/app/halal-seoul/id6782542645","https://play.google.com/store/apps/details?id=com.halalseoul.app"]},{"@type":"MobileApplication","name":"Halal Seoul","operatingSystem":"iOS, Android","applicationCategory":"LifestyleApplication","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@id":"https://halalseoul.co.kr/#org"}}]}</script>
<link rel="alternate" hreflang="en" href="https://halalseoul.co.kr/">
<link rel="alternate" hreflang="id" href="https://halalseoul.co.kr/id">
<link rel="alternate" hreflang="x-default" href="https://halalseoul.co.kr/">
'''

# ---------------------------------------------------------------- about
ABOUT_DESC = 'Halal Seoul is a Seoul-based app for Muslims in Korea. It reads Korean food labels and gives a verdict: HALAL, HALAL INGREDIENTS, MASHBOOH or HARAM.'
ABOUT_LD = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [
    {'@type': 'AboutPage', '@id': SITE + '/about#page', 'url': SITE + '/about', 'name': 'About Halal Seoul', 'about': {'@id': SITE + '/#org'}},
    {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'Halal Seoul', 'alternateName': '할랄 서울', 'url': SITE, 'logo': SITE + '/img/c3f76491e520e.png', 'email': MAIL,
     'description': 'Seoul-based guide and mobile app that checks Korean food labels for Muslims visiting or living in South Korea. Ingredient-based information, not a halal certification.',
     'address': {'@type': 'PostalAddress', 'addressLocality': 'Dongdaemun-gu, Seoul', 'addressCountry': 'KR'},
     'areaServed': {'@type': 'Country', 'name': 'South Korea'},
     'knowsAbout': ['Halal food in Korea', 'Korean food ingredient labels', 'Muslim-friendly travel in Seoul'],
     'sameAs': [IG, TT, 'https://apps.apple.com/kr/app/halal-seoul/id6782542645', GP]}]}, ensure_ascii=False) + '</script>\n'

def about():
    mosaic = ''.join(f'<div class="mt t{i+1}"><img src="{img(f)}" alt="" loading="lazy"><span>▶</span></div>'
                     for i, f in enumerate(['5ccd937167e29.jpg', '19007315f0e89.jpg', '117d6b13b95b9.jpg', 'c2c2f657170c9.jpg', 'b3eab214ad5cf.jpg', '9a52b332e1a31.jpg']))
    return f'''<div class="hsm">
<section class="dark phero abhero"><div class="w abgrid"><div>
<div class="eyebrow">About</div>
<h1>Korea, made easier<br><em>for Muslims</em></h1>
<p class="hsub">A Seoul-based guide for Muslims in Korea</p>
<p class="lead">Halal Seoul shares what to eat, buy and see in Korea — and a free app that checks Korean food labels for you.</p>
<div class="abchips"><span>Based in Seoul</span><span>Weekly reels</span><span>Free scanner app</span></div>
</div><div class="mosaic">{mosaic}</div></div></section>
<section class="abnums"><div class="w"><div class="angrid">
<div><b>30K</b><span>followers on Instagram &amp; TikTok</span></div>
<div><b>100K+</b><span>Korean food labels scanned in the app</span></div>
<div><b>40+</b><span>countries in our community</span></div>
<div><b>Free</b><span>halal scanner app</span></div>
</div></div></section>
<section class="facts"><div class="w">
<div class="eyebrow">Quick facts</div>
<h2 id="what">What is Halal Seoul?</h2>
<p>Halal Seoul is a Seoul-based guide and mobile app for Muslims visiting or living in South Korea. The app reads the barcode or the Korean ingredient label of a food product and shows whether it is HALAL, HALAL INGREDIENTS, MASHBOOH or HARAM, with the reason. It also maps halal and Muslim-friendly restaurants and prayer rooms.</p>
<h2 id="verdicts">How does Halal Seoul check Korean food?</h2>
<p>We read what is printed on the Korean label, the ingredient list and the facility notice, and give one of four verdicts:</p>
<ul class="vl">
<li><b>HALAL</b> Ingredients and the facility notice were both checked. Nothing found.</li>
<li><b>HALAL INGREDIENTS</b> Ingredients are halal, but the label says it shares a facility with pork, beef or chicken, or the facility notice could not be checked.</li>
<li><b>MASHBOOH</b> Doubtful. Contains beef or chicken (slaughter method unknown), meat-named flavoring, insect-based color or coating, or added ethanol with no amount listed.</li>
<li><b>HARAM</b> Pork or alcohol in the ingredients.</li>
</ul>
<p>Read the full method in <a href="/blog/{S_LABELS}/">How to check if Korean food is halal</a>, or browse <a href="/check/">the most-scanned Korean products, checked</a>.</p>
<h2 id="certification">Is Halal Seoul a halal certification body?</h2>
<p>No. Halal Seoul gives ingredient-based information from the label. It is not a halal certificate and not a fatwa. Recipes and factories change, so always check the package in your hand.</p>
<h2 id="who">Who uses Halal Seoul?</h2>
<p>Muslim travelers and residents in Korea, mostly from Southeast Asia. About 30K people follow Halal Seoul on Instagram and TikTok, from 40+ countries, and the app has scanned 100K+ Korean food labels.</p>
<h2 id="get">Where can I get the app?</h2>
<p>Halal Seoul is free to download on the <a href="{AS}" target="_blank" rel="noopener">App Store</a> and <a href="{GP}" target="_blank" rel="noopener">Google Play</a>. Contact: <a href="mailto:{MAIL}">{MAIL}</a>.</p>
</div></section>
<section class="soft"><div class="w">
<div class="eyebrow">Our work</div><h2>What we do</h2>
<div class="wgrid">
<a class="wc" href="{IG}" target="_blank" rel="noopener"><div class="wimg"><img src="{img('e1de0cd545347.jpg')}" alt="" loading="lazy"></div><b>Content</b><p>Weekly reels on Instagram and TikTok about Korean food, shops and places.</p><em>Watch on Instagram →</em></a>
<a class="wc" href="/#app"><div class="wimg app"><img src="{img('mock-result.webp')}" alt="" loading="lazy"></div><b>App</b><p>Scan a barcode or a Korean ingredient label. Ingredient-based info, not a halal certification.</p><em>Get the app →</em></a>
<a class="wc" href="{ASK}"><div class="wimg"><img src="{img('08567c9f20417.jpg')}" alt="Halal Seoul x Bricksand" loading="lazy"></div><b>Brands</b><p>We team up with Korean shops and brands like Bricksand. Sponsored content is always labeled.</p><em>Work with us →</em></a>
</div></div></section>
<section><div class="w">
<div class="head"><div><div class="eyebrow">Latest</div><h2>Watch our reels</h2></div>{social_btns()}</div>
{reels([('DdoNMdJEdKG', '0d67820c05234.jpg'), ('DdllBhnkVOr', '9ac18344bf23c.jpg'), ('DdgIcTCokZ-', '5d87f1535b7ce.jpg'), ('DdthMHokztl', '19cff6068b1c2.jpg')])}
</div></section>
{foot()}
</div>
'''

# ---------------------------------------------------------------- advertise
def advertise():
    return f'''<div class="hsm">
<section class="phero"><div class="w adhero"><div class="adtxt">
<div class="eyebrow">For brands</div>
<h1>무슬림 고객,<br>할랄 서울로 만나세요<span class="en">Reach Muslims in Korea</span></h1>
<p class="lead">인스타그램·틱톡·할랄 스캐너 앱으로, 무슬림이 먹을 곳과 살 것을 고르는 순간에 닿습니다.</p>
<div class="btns"><a class="hbtn" href="{KIT}">광고 소개서 받기</a><a class="hbtn ghost" href="/contact">광고 문의</a></div>
</div><div class="collage"><img class="c1" src="{img('2224d6aacc9ad.jpg')}" alt=""><img class="c2" src="{img('85a4ce3dc587b.jpg')}" alt=""><img class="c3" src="{img('96dab9db5a5ed.jpg')}" alt=""></div></div></section>
<section class="nums2"><div class="w"><div class="ngrid">
<div class="sc"><span class="sl">인스타·틱톡 팔로워</span><b>2만+</b><span class="ss">한국에 관심 있는 무슬림 중심</span></div>
<div class="sc"><span class="sl">월 조회수</span><b>40만+</b><span class="ss">매주 올라가는 릴스 기준</span></div>
<div class="sc"><span class="sl">주간 앱 사용자</span><b>3,000명+</b><span class="ss">편의점·마트에서 직접 스캔</span></div>
<div class="sc"><span class="sl">개국</span><b>40+</b><span class="ss">인도네시아·말레이시아 등</span></div>
</div><p class="nnote2">2026년 기준 · 자세한 수치는 소개서에 담아 보내드려요</p></div></section>
<section class="prods"><div class="w">
<div class="eyebrow">Ad products</div><h2>광고는 세 가지<span class="en">Three ways to reach them</span></h2>
<div class="pgrid">
<div class="pc"><div class="cimg"><img src="{img('08567c9f20417.jpg')}" alt="Halal Seoul x Bricksand reel" loading="lazy"></div><b>릴스 광고</b><span>기획·촬영·편집·게시까지 할랄 서울이 맡습니다.</span></div>
<div class="pc"><div class="cimg"><div class="maparea mini"><span class="road r1"></span><span class="road r2"></span><span class="pin" style="left:28%;top:34%"></span><span class="pin" style="left:72%;top:30%"></span><span class="pin" style="left:18%;top:72%"></span><span class="pin" style="left:84%;top:70%"></span><span class="pin pp" style="left:50%;top:66%"></span><span class="ptag" style="left:50%;top:66%">Partner</span></div></div><b>할랄 지도 Partner</b><span>할랄 식당을 찾는 사람만 여는 영어 지도에 매장을 올립니다.</span></div>
<div class="pc"><div class="cimg"><div class="appmock"><div class="scr"><div class="ph-h"><div class="bk"></div>Products</div><div class="ph-s">Try banana milk, buldak, pepero</div><div class="ph-ad"><div class="t-ad">Ad</div><div class="t1">Your brand here</div><div class="t-pg">2 / 3</div></div><div class="ph-dots"><div></div><div class="on"></div><div></div></div><div class="ph-chips"><div class="on">All</div><div>Halal</div><div>Mashbooh</div><div>Haram</div></div><div class="ph-row"><div class="th"></div><div class="tx"><div class="n">Ediya Special Gold Blend</div><div class="c">8809388466086</div></div><div class="hl">HALAL</div></div><div class="ph-row"><div class="th"></div><div class="tx"><div class="n">Jongga Stir-Fried Kimchi</div><div class="c">8801024053667</div></div><div class="hl">HALAL</div></div></div></div></div><b>앱 내 노출</b><span>스캐너 앱 배너·추천 영역에 브랜드를 보여줍니다.</span></div>
</div>
<p class="disc">모든 광고에는 Partner·Sponsored 표시를 붙이며, 앱의 성분 분석 결과에는 영향을 주지 않습니다. 돼지고기·술 중심 업소 광고는 받지 않습니다.</p>
</div></section>
<section class="soft reelrow"><div class="w">
<div class="head"><div><div class="eyebrow">Our content</div><h2>이런 톤으로 소개합니다<span class="en">Reels they watch every week</span></h2></div>{social_btns()}</div>
{reels([('Db8LIcWIP2e', 'd1c986df11e52.jpg'), ('DdWIPghkY6j', 'b3923d44c9d0a.jpg'), ('Dc8jYxsTvOd', '2227a4355437f.jpg'), ('DcI_QQTEV01', 'e135de5904de4.jpg')])}
<div class="press"><b>SBS 뉴스</b>편의점에서 할랄 서울 앱으로 제품을 스캔하는 영상이 화제가 되며 보도됐습니다. <a href="{SBS}" target="_blank" rel="noopener">기사 보기 →</a></div>
</div></section>
<section class="dark cta" id="kit"><div class="w">
<div class="eyebrow">Let's talk</div>
<h2>우리 가게에 맞는 광고,<br>같이 찾아볼까요?<span class="en">Let's find the right fit for your shop</span></h2>
<p class="lead">가게 이름과 알리고 싶은 내용만 보내주세요. 광고 소개서와 진행 방법을 안내해 드리고, 영업일 3일 안에 연락드릴게요.</p>
<div class="btns"><a class="hbtn" href="{KIT}">광고 소개서 받기</a><a class="hbtn ghost" href="/contact">편하게 문의하기</a></div>
<p style="margin-top:28px"><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p>
</div></section>
{foot()}
</div>
'''

# ---------------------------------------------------------------- contact
def contact():
    rows = [('성함', '어떻게 불러드리면 될까요?'), ('가게·브랜드 이름', '어떤 곳인지 궁금해요.'), ('연락처', '전화든 이메일이든 편한 방법으로 남겨주세요.'),
            ('알리고 싶은 것', '매장 방문, 신메뉴·신제품, 브랜드 소개 등 무엇이든요.'), ('생각 중인 일정·예산', '아직 정하지 않으셨다면 비워두셔도 괜찮아요.')]
    dl = ''.join(f'<div class="hrow"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'''<div class="hsm">
<section class="dark phero"><div class="w cgrid"><div>
<div class="eyebrow">Contact</div>
<h1>편하게 연락 주세요<span class="en">We'd love to hear from you</span></h1>
<p class="lead">광고가 처음이셔도 괜찮아요. 어떤 가게인지 간단히 알려주시면 맞는 방법을 함께 고민해 드릴게요. 보통 영업일 3일 안에 답장드려요.</p>
<a class="mail" href="mailto:{MAIL}" style="margin-top:40px">{MAIL}</a>
<div class="btns"><a class="hbtn" href="{ASK}">메일로 문의하기</a><a class="hbtn ghost" href="{IG}" target="_blank" rel="noopener">Instagram DM</a><a class="hbtn ghost" href="{KIT}">광고 소개서 받기</a></div>
</div><div class="cvis"><img class="r1" src="{img('85a4ce3dc587b.jpg')}" alt=""><img class="r2" src="{img('117d6b13b95b9.jpg')}" alt=""><div class="ctag"><b>다음 릴스의 주인공,</b><span>사장님 가게일 수도 있어요</span></div></div></div></section>
<section><div class="w split"><div>
<div class="eyebrow">Tips</div>
<h2>이런 내용이 있으면<br>더 빨리 도와드릴 수 있어요<span class="en">Helpful to include — all optional</span></h2>
<p class="lead" style="margin-top:20px">다 적지 않으셔도 괜찮아요. 한 줄만 보내주셔도 저희가 먼저 연락드릴게요.</p>
</div><dl class="rows">{dl}</dl></div></section>
{foot()}
</div>
'''

# ---------------------------------------------------------------- privacy (content reused from the original landing repo, identical text)
def privacy():
    # privacy_page.html is the legal team's current version (v2.x, EN+KO), kept verbatim
    src = open(os.path.join(ROOT, 'privacy_page.html'), encoding='utf-8').read()
    return src + f'''<div class="hsm">{foot()}</div>
'''

# ---------------------------------------------------------------- blog
from posts import POSTS, S_LABELS  # noqa: E402
import checks  # noqa: E402

def _cat(p):
    return p['kicker'].split('·')[0].strip()

def _mins(p):
    import re as _re
    words = len(_re.sub(r'<[^>]+>', ' ', p['body']).split())
    return max(2, round(words / 220))

def nice_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime('%-d %b %Y')

def _dm(p):
    return f'{nice_date(p["date"])} · {_mins(p)} min read'

FILTER_JS = """<script>document.querySelectorAll('.chips button').forEach(function(b){b.onclick=function(){var c=b.dataset.c;document.querySelectorAll('.chips button').forEach(function(x){x.classList.toggle('on',x===b)});document.querySelectorAll('.card[data-c],.feat[data-c]').forEach(function(el){el.hidden=!!c&&el.dataset.c!==c})}});</script>"""
PROG_JS = """<script>addEventListener('scroll',function(){var a=document.querySelector('.post'),b=document.querySelector('.prog');if(!a||!b)return;var r=a.getBoundingClientRect(),t=r.height-innerHeight;b.style.width=Math.min(100,Math.max(0,-r.top/t*100))+'%'},{passive:true});</script>"""

def blog_index():
    feat = next((p for p in POSTS if p.get('pinned')), POSTS[0])  # pinned: how we check
    cats = []
    for p in POSTS:
        if _cat(p) not in cats:
            cats.append(_cat(p))
    chips = '<button class="on" data-c="">All</button>' + ''.join(f'<button data-c="{c}">{c}</button>' for c in cats)
    cards = ''.join(f'<a class="card" data-c="{_cat(p)}" href="/blog/{p["slug"]}/"><div class="im"><img src="{img(p["cover"])}" alt="{p["alt"]}" loading="lazy"></div><span class="cat">{_cat(p)}</span><b>{p["card"]}</b><p>{p["dek"]}</p><span class="dm">{_dm(p)}</span></a>' for p in POSTS if p is not feat)
    redirect = 'var m={' + ','.join(f'"{p["idx"]}":"{p["slug"]}"' for p in POSTS if p.get('idx')) + '};'
    js = "<script>(function(){" + redirect + "var q=new URLSearchParams(location.search).get('idx');if(q&&m[q])location.replace('/blog/'+m[q]+'/');})();</script>\n"
    content = f'''<div class="hsm">
<section class="bl-top"><div class="w">
<h1>Is it halal?</h1>
<p>Honest, label-by-label checks of Korean ramen, snacks and drinks, written for Muslims visiting or living in Korea.</p>
<div class="chips">{chips}</div>
</div></section>
<section class="bl-main"><div class="w">
<a class="feat" data-c="{_cat(feat)}" href="/blog/{feat['slug']}/"><span class="im"><img src="{img(feat['cover'])}" alt="{feat['alt']}"></span><span>
<span class="cat">{'Start here' if feat.get('pinned') else _cat(feat) + ' · Latest'}</span><h2>{feat.get('feat_card', feat['card'])}</h2><p>{feat.get('feat_dek', feat['dek'])}</p><span class="dm">{_dm(feat)}</span>
</span></a>
<div class="grid">{cards}</div>
</div></section>
{foot()}
</div>
{FILTER_JS}
'''
    page('/blog/', 'pg-blog', 'Halal Seoul Blog: Is It Halal? Korean Food Checked', 'Visiting Korea? Halal checks for Korean ramen, snacks and convenience store food, plus Muslim-friendly travel tips for Seoul.',
         content, active='/blog/', extra_head=js)

def _kr_html(slugs):
    by = {q['slug']: q for q in POSTS}
    out = ''.join(f'<a href="/blog/{s}/"><img src="{img(by[s]["cover"])}" alt="" loading="lazy"><span><small>{_cat(by[s])}</small>{by[s]["card"]}</span></a>' for s in slugs if s in by)
    return f'<div class="kr"><p class="t">Keep reading</p>{out}</div>'

def _fill_kr(p):
    import re as _re
    body = _re.sub(r'<div class="kr" data-s="([^"]*)"></div>', lambda m: _kr_html(m.group(1).split(',')), p['body'])
    if 'class="kr"' not in body:
        body += _kr_html([q['slug'] for q in POSTS if q['slug'] != p['slug']][:3])
    return body

def _seo_title(p):
    # Very long product-list titles get cut in search results: fall back to the shorter H1 or card title.
    # Titles up to 100 chars stay as they are (some already rank; don't churn them).
    import re as _re
    plain = lambda x: _re.sub(r'<[^>]+>', '', x)
    if len(plain(p['title'])) <= 100:
        return p['title']
    return next((x for x in (p['h1'], p['card']) if len(plain(x)) <= 70), p['card'])

def blog_post(p):
    art = {
        '@context': 'https://schema.org', '@type': 'Article', 'headline': p['h1'], 'datePublished': p['date'],
        'dateModified': p['date'], 'image': SITE + img(p['cover']), 'author': {'@type': 'Organization', 'name': 'Halal Seoul'},
        'publisher': {'@type': 'Organization', 'name': 'Halal Seoul', 'logo': {'@type': 'ImageObject', 'url': SITE + img('c3f76491e520e.png')}},
        'mainEntityOfPage': SITE + f"/blog/{p['slug']}/"}
    extra = f'<script type="application/ld+json">{json.dumps(art, ensure_ascii=False)}</script>\n'
    content = f'''<div class="hsm">
<div class="prog"></div>
<article class="post"><div class="w">
<div class="phd">
<a class="cat" href="/blog/">{_cat(p)}</a>
<h1>{p['h1']}</h1>
<p class="dek">{p['dek']}</p>
<div class="meta"><img src="{img('26402b5aed187.png')}" alt=""><span><b>Halal Seoul</b> · {_dm(p)}</span></div>
</div>
<div class="bp">{_fill_kr(p)}</div>
</div></article>
{foot()}
</div>
{PROG_JS}
'''
    page(f"/blog/{p['slug']}/", 'pg-post', _seo_title(p) + ' | Halal Seoul', p['desc'], content, active='/blog/', og=p['cover'], extra_head=extra)

# ---------------------------------------------------------------- llms.txt (summary for AI assistants, llmstxt.org)
def llms_txt():
    import re as _re
    txt = lambda h: _re.sub(r'<[^>]+>', '', h).replace('&amp;', '&')
    posts = ''.join(f"- [{txt(p['h1'])}]({SITE}/blog/{p['slug']}/): {txt(p['dek'])}\n" for p in POSTS)
    return f'''# Halal Seoul

> Halal Seoul is a Seoul-based guide and mobile app for Muslims visiting or living in South Korea. The app reads the barcode or the Korean ingredient label of a food product and gives one of four verdicts with the reason. Ingredient-based information, not a halal certification and not a fatwa.

## Verdicts
- HALAL: ingredients and the facility notice were both checked; nothing found.
- HALAL INGREDIENTS: ingredients are halal, but the label says it shares a facility with pork, beef or chicken, or the facility notice could not be checked.
- MASHBOOH: doubtful. Beef or chicken with unknown slaughter method, meat-named flavoring, insect-based color or coating, or added ethanol with no amount listed.
- HARAM: pork or alcohol in the ingredients.

## Key pages
- [Halal checks]({SITE}/check/): the Korean ramen, snacks, bread and milk Muslims scan most in the app, each with its verdict and reason. Updated weekly.
- [About Halal Seoul]({SITE}/about): what Halal Seoul is, how it checks food, who uses it.
- [Blog]({SITE}/blog/): label-by-label halal checks of Korean convenience store food.
- [Get the app (iOS)](https://apps.apple.com/kr/app/halal-seoul/id6782542645), [Get the app (Android)]({GP}): free to download. Also a map of halal restaurants and prayer rooms.
- [Bahasa Indonesia]({SITE}/id)

## Blog posts
{posts}
## Contact
- Email: {MAIL}
- Instagram: {IG}
- TikTok: {TT}
'''

# ---------------------------------------------------------------- build
def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(ROOT, 'img'), os.path.join(DIST, 'img'))
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(DIST, 'assets'))

    page('/', 'pg-home', 'Halal Seoul: Halal Food Scanner App for Korea', DESC_EN, home(EN), active=None, overlay=True, extra_head=JSONLD)
    page('/id', 'pg-home', 'Halal Seoul — Cek halal makanan Korea',
         'Aplikasi gratis untuk traveler Muslim di Korea: scan label makanan Korea dan temukan restoran halal terdekat.',
         home(ID), overlay=True, lang='id', extra_head=JSONLD)
    page('/about', 'pg-about', 'About Halal Seoul: Halal Food Checks for Muslims in Korea', ABOUT_DESC, about(), active='/about', extra_head=ABOUT_LD)
    if False: page('/advertise', 'pg-adv', 'Advertise | Halal Seoul',
         '무슬림 고객, 할랄 서울로 만나세요. 인스타그램·틱톡·할랄 스캐너 앱으로 한국을 찾는 무슬림에게 닿는 광고 — 릴스 광고, 할랄 지도 Partner, 앱 내 노출.',
         advertise(), active='/advertise', lang='ko')
    if False: page('/contact', 'pg-contact', 'Contact | Halal Seoul', '할랄 서울 광고·제휴 문의 — contact@halalseoul.kr', contact(), active='/contact', lang='ko')
    page('/privacy', 'pg-privacy', 'Privacy Policy · 개인정보처리방침 — Halal Seoul', 'Halal Seoul privacy policy (English and Korean). 할랄 서울 개인정보처리방침.', privacy(), extra_head=open(os.path.join(ROOT, 'privacy_head.html'), encoding='utf-8').read())
    blog_index()
    for p in POSTS:
        blog_post(p)
    if False: page('/check/', 'pg-check', 'Is It Halal? Korean Ramen, Snacks &amp; Drinks Checked | Halal Seoul',
         'Halal checks for the Korean ramen, snacks, bread and milk Muslims scan most: verdict and Korean ingredient list for each. Ingredient-based check, not a halal certificate.',
         checks.index_body() + foot() + '</div>\n', active='/check/')
    for cp in []:  # Halal Checks pages retired 2026-12-03
        ld = f'<script type="application/ld+json">{checks.breadcrumb(cp, SITE)}</script>\n'
        page(f"/check/{cp['slug']}/", 'pg-check', checks.title(cp), checks.desc(cp).replace('"', '&quot;'),
             checks.page_body(cp, stores()) + foot() + '</div>\n', active='/check/', extra_head=ld)

    # Reports (Korean, for brands and institutions)
    import reports as _rp
    RP = _rp.load() if REPORTS_ON else []
    if not REPORTS_ON:  # old links (/reports/, /reports/<slug>/) go to the home page, not a 404
        for u in ['/reports/'] + [f"/reports/{r['slug']}/" for r in _rp.load()]:
            os.makedirs(os.path.join(DIST, u.strip('/')), exist_ok=True)
            open(os.path.join(DIST, u.strip('/'), 'index.html'), 'w').write(
                f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                f'<meta http-equiv="refresh" content="0; url=/"><link rel="canonical" href="{SITE}/"><title>Halal Seoul</title></head>'
                f'<body><a href="/">Halal Seoul</a></body></html>\n')
    if REPORTS_ON:
        shutil.copytree(os.path.join(ROOT, 'reports', 'files'), os.path.join(DIST, 'reports', 'files'))
    for r in RP:
        shutil.copy(os.path.join(ROOT, 'reports', 'files', 'cover-' + r['slug'] + '.jpg'), os.path.join(DIST, 'img', 'report-' + r['slug'] + '.jpg'))
    if RP:
        page('/reports/', 'pg-reports', '할랄 서울 리포트 — 방한 무슬림 소비자 데이터 | Halal Seoul Reports',
             '할랄 서울 앱에서 방한 무슬림이 실제로 스캔하고 고른 한국 제품 데이터를 정기적으로 무료 공개합니다. 회원가입 없이 PDF 다운로드.',
             _rp.index_body(RP, foot()), active='/reports/', lang='ko', og='report-' + RP[0]['slug'] + '.jpg')
        for r in RP:
            page(f"/reports/{r['slug']}/", 'pg-reports', f"{r['title_ko']} {r['issue']} | Halal Seoul Reports",
                 r['dek'], _rp.report_body(r, foot()), active='/reports/', lang='ko', og='report-' + r['slug'] + '.jpg')

    # GitHub Pages extras
    open(os.path.join(DIST, 'CNAME'), 'w').write('halalseoul.co.kr\n')
    open(os.path.join(DIST, '.nojekyll'), 'w').write('')
    urls = ['/', '/id', '/about', '/privacy', '/blog/'] + [f"/blog/{p['slug']}/" for p in POSTS] + (['/reports/'] + [f"/reports/{r['slug']}/" for r in RP] if RP else [])
    # lastmod: a page's real last content change, not the build date
    LASTMOD = {'/': '2026-12-21', '/id': '2026-12-01', '/about': '2026-12-21', '/blog/': max(p['date'] for p in POSTS)}
    LASTMOD.update({f"/blog/{p['slug']}/": p['date'] for p in POSTS})
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, "2026-12-01")}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    open(os.path.join(DIST, 'llms.txt'), 'w', encoding='utf-8').write(llms_txt())
    # IndexNow (Bing): key file at the root + workflow on main that submits changed URLs after each push
    open(os.path.join(DIST, INDEXNOW_KEY + '.txt'), 'w').write(INDEXNOW_KEY)
    os.makedirs(os.path.join(DIST, '.github', 'workflows'))
    shutil.copy(os.path.join(ROOT, 'github', 'indexnow.yml'), os.path.join(DIST, '.github', 'workflows', 'indexnow.yml'))
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n\n# Bulk scrapers and SEO crawlers: stay out of the product checks\n' + ''.join(f'User-agent: {b}\n' for b in ('CCBot', 'Bytespider', 'AhrefsBot', 'SemrushBot', 'MJ12bot', 'DotBot', 'DataForSeoBot', 'PetalBot')) + 'Disallow: /check/\n')
    # 404 page: send old Imweb-style paths home
    nf = head('Page not found | Halal Seoul', DESC_EN, '/404', noindex=True) + '<body class="pg-404">' + header() + f'''<div class="hsm"><section><div class="w"><div class="eyebrow">404</div><h2>Page not found<span class="en">찾으시는 페이지가 없어요</span></h2><div class="btns"><a class="hbtn" href="/">Go home</a><a class="hbtn ghost" href="/blog/">Blog</a></div></div></section>{foot()}</div></body></html>'''
    open(os.path.join(DIST, '404.html'), 'w', encoding='utf-8').write(nf)
    print('built', len(urls), 'pages')

if __name__ == '__main__':
    main()
