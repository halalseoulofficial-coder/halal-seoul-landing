# Product halal-check pages (/check/<slug>/) generated from the app DB export (products.json).
# Verdict scheme follows 할랄 서울 판정 룰북 v2.1: HALAL / HALAL INGREDIENTS / MASHBOOH / HARAM.
import json, os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(ROOT, 'products.json'), encoding='utf-8'))

LABEL = {'halal': ('HALAL', 'h'), 'halal_ingredients': ('HALAL INGREDIENTS', 'hi'), 'mashbooh': ('MASHBOOH', 'm'), 'haram': ('HARAM', 'x')}
CAT = {'noodle': 'Ramen &amp; cup noodles', 'snack': 'Snacks &amp; cookies', 'bakery': 'Bread &amp; cakes', 'dairy': 'Milk &amp; dairy drinks',
       'chocolate': 'Chocolate', 'meal': 'Quick meals'}
CAT_ORDER = ['noodle', 'snack', 'bakery', 'dairy', 'chocolate', 'meal']

def short(en):
    return re.sub(r'\s*\([^)]*\)', '', en).strip()

def slug(en):
    s = short(en).lower().replace('&', 'and').replace('é', 'e').replace("'", '')
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s

seen = set()
for p in P:
    sl = slug(p['en'])
    while sl in seen:
        sl += '-' + p['b'][-4:]
    seen.add(sl)
    p['slug'] = sl
    p['name'] = short(p['en'])

def answer(p):
    n, s, f = p['name'], p['s'], p['f']
    if s == 'halal':
        return f'Yes. {n} passed our ingredient check: no pork, alcohol, beef or chicken in the ingredients, and no shared-facility warning on the label.'
    if s == 'halal_ingredients':
        if f == 'pork':
            return f'The ingredients of {n} are halal, but the label says it is made in a facility that also handles pork.'
        if f == 'beef_chicken':
            return f'The ingredients of {n} are halal, but the label says it is made in a facility that also handles beef or chicken.'
        return f'The ingredients of {n} are halal, but we could not check the facility notice on the label.'
    if s == 'mashbooh':
        return f'Doubtful. By our ingredient check, {n} is mashbooh: the label lists something we can\'t confirm as halal.'
    return f'No. By our ingredient check, {n} is haram.'

def title(p):
    return f'Is {p["name"]} Halal? Ingredient Check | Halal Seoul'

def desc(p):
    lab = LABEL[p['s']][0]
    return f'{lab}: {answer(p)} Korean ingredient list ({p["ko"]}) checked by Halal Seoul.'[:300]

def badge(s):
    lab, c = LABEL[s]
    return f'<span class="vb {c}">{lab}</span>'

def ingredients(p):
    return ''.join(f'<li>{html.escape(x.strip())}</li>' for x in p['i'].split(',') if x.strip())

LEVELS = '''<div class="lv"><div><span class="vb h">HALAL</span><p>Ingredients and the facility notice were both checked. Nothing found.</p></div>
<div><span class="vb hi">HALAL INGREDIENTS</span><p>Ingredients are halal, but the label says it shares a facility with pork, beef or chicken, or the facility notice could not be checked.</p></div>
<div><span class="vb m">MASHBOOH</span><p>Doubtful. Contains beef or chicken (slaughter method unknown), meat-named flavoring, or added ethanol with no amount listed.</p></div>
<div><span class="vb x">HARAM</span><p>Pork or alcohol in the ingredients.</p></div></div>'''

def related(p):
    same = [q for q in P if q['cat'] == p['cat'] and q is not p][:6]
    return ''.join(f'<a href="/check/{q["slug"]}/">{badge(q["s"])}<b>{q["name"]}</b></a>' for q in same)

def page_body(p, stores):
    img = f'<div class="pimg"><img src="{p["img"]}" alt="{html.escape(p["name"])} package" loading="lazy"></div>' if p.get('img') else ''
    lab, c = LABEL[p['s']]
    return f'''<div class="hsm">
<article class="chk"><div class="w">
<p class="crumb"><a href="/check/">Halal checks</a> · {CAT.get(p['cat'], 'Food')}</p>
<h1>Is {p['name']} halal?</h1>
<p class="ko">{html.escape(p['ko'])}</p>
<div class="vcard {c}">{img}<div>
<div class="vl1">{badge(p['s'])}</div>
<p class="ans">{answer(p)}</p>
<p class="why"><b>Why:</b> {html.escape(p['why'])}</p>
<p class="fixed">Ingredient-based check · Not a halal certificate.</p>
</div></div>
<h2>Ingredients on the Korean label</h2>
<p class="sub">원재료명 as printed on the package. Barcode {p['b']}.</p>
<ul class="ing">{ingredients(p)}</ul>
<h2>What our verdicts mean</h2>
{LEVELS}
<div class="cta"><b>Check any Korean product in seconds</b><p>Scan the barcode or snap the ingredient label with the free Halal Seoul app.</p>{stores}</div>
<p class="fine">Label data checked November 2026. Recipes and factories change, so always check the package in your hand. Halal Seoul reads what is printed on the label; we are not a halal certification body. Not a fatwa.</p>
<h2>More {CAT.get(p['cat'], 'products').lower()}</h2>
<div class="rel">{related(p)}</div>
<p class="all"><a href="/check/">See all halal checks →</a></p>
</div></article>
'''

def index_body():
    groups = []
    for cat in CAT_ORDER:
        items = [q for q in P if q['cat'] == cat]
        if not items:
            continue
        rows = ''.join(f'<a class="row" data-s="{q["s"]}" data-q="{html.escape((q["name"] + " " + q["ko"]).lower())}" href="/check/{q["slug"]}/">{badge(q["s"])}<span><b>{q["name"]}</b><small>{html.escape(q["ko"])}</small></span></a>' for q in items)
        groups.append(f'<div class="grp"><h2>{CAT[cat]}<small>{len(items)}</small></h2>{rows}</div>')
    filt = '<div class="cfilt"><input type="search" placeholder="Search a product, e.g. buldak" aria-label="Search products">' + ''.join(
        f'<button data-f="{k}"{" class=on" if not k else ""}>{t}</button>' for k, t in [('', 'All'), ('halal', 'Halal'), ('halal_ingredients', 'Halal ingredients'), ('mashbooh', 'Mashbooh'), ('haram', 'Haram')]) + '</div>'
    js = """<script>(function(){var f='',q='',bs=document.querySelectorAll('.cfilt button'),inp=document.querySelector('.cfilt input');
function go(){var n=0;document.querySelectorAll('.clist .row').forEach(function(r){var ok=(!f||r.dataset.s===f)&&(!q||r.dataset.q.indexOf(q)>-1);r.hidden=!ok;if(ok)n++});
document.querySelectorAll('.clist .grp').forEach(function(g){g.hidden=!g.querySelector('.row:not([hidden])')});document.querySelector('.cnone').style.display=n?'none':'block'}
bs.forEach(function(b){b.onclick=function(){f=b.dataset.f;bs.forEach(function(x){x.classList.toggle('on',x===b)});go()}});inp.oninput=function(){q=inp.value.trim().toLowerCase();go()}})();</script>"""
    return f'''<div class="hsm">
<article class="chk"><div class="w">
<div class="eyebrow">Halal checks</div>
<h1>Is it halal? Popular Korean food, checked</h1>
<p class="lead2">The {len(P)} products Muslims in Korea scan most in the Halal Seoul app: ramen, snacks, bread and milk from Korean convenience stores, each with the verdict and the reason.</p>
<details class="lvd"><summary>What do the 4 verdicts mean?</summary>{LEVELS}</details>
<p class="fixed">Ingredient-based check · Not a halal certificate.</p>
{filt}
<div class="clist">{''.join(groups)}<p class="cnone">No product matches. Try another word, or scan it in the app.</p></div>
</div></article>
{js}
'''

def breadcrumb(p, site):
    return json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Halal checks', 'item': site + '/check/'},
        {'@type': 'ListItem', 'position': 2, 'name': p['name'], 'item': site + f'/check/{p["slug"]}/'}]}, ensure_ascii=False)
