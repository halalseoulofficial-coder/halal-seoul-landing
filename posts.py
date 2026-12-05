# Blog posts migrated from the Imweb board (/blog, 4 Nov 2026). Text is unchanged.
AS = 'https://apps.apple.com/kr/app/halal-seoul/id6782542645?ct=website'
GP = 'https://play.google.com/store/apps/details?id=com.halalseoul.app'
IG = 'https://www.instagram.com/halalseoul/'

S_BULDAK = 'is-buldak-halal-in-korea'
S_DRINKS = 'korean-convenience-store-drinks-halal-or-haram'
S_SNACKS = 'halal-korean-snacks-gs25-cu'
S_LABELS = 'how-to-check-if-korean-food-is-halal'

K = {'h': ('h', 'HALAL'), 'hi': ('hi', 'HALAL INGREDIENTS'), 'm': ('m', 'MASHBOOH'), 'x': ('x', 'HARAM')}

def kw(s):
    return f'<span class="kw">{s}</span>'

def vl(items):
    out = []
    for it in items:
        k, name = it[0], it[1]
        sub = it[2] if len(it) > 2 else None
        c, t = K[k]
        out.append(f'<div><p><span class="v {c}">{t}</span><strong>{name}</strong></p>' + (f'<p class="s">{sub}</p>' if sub else '') + '</div>')
    return '<div class="vl">' + ''.join(out) + '</div>'

def tip(color, title, text):
    return f'<div class="tip {color}"><p class="t">{title}</p><p>{text}</p></div>'

def wt(rows):
    return '<table class="wt"><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>'

def tally(h, hi, m, x):
    z = lambda n: ' z' if not n else ''
    return f'<div class="tally"><div class="h{z(h)}"><b>{h}</b><span>HALAL</span></div><div class="hi{z(hi)}"><b>{hi}</b><span>HALAL INGREDIENTS</span></div><div class="m{z(m)}"><b>{m}</b><span>MASHBOOH</span></div><div class="x{z(x)}"><b>{x}</b><span>HARAM</span></div></div>'

def hero(f, alt):
    return f'<p class="hero"><img src="/img/{f}" alt="{alt}"></p>'

def sa(html):
    return f'<div class="sa"><p><strong>The short answer</strong>{html}</p></div>'

def src(t):
    return f'<p class="src">📍 {t}</p>'

def h2(t):
    return f'<h2>{t}</h2>'

def p(t):
    return f'<p>{t}</p>'

def link(slug, text):
    return f'<a class="il" href="/blog/{slug}/">{text}</a>'

VERDICTS = '<div class="legend"><details><summary>What do HALAL, HALAL INGREDIENTS, MASHBOOH and HARAM mean?</summary><div class="vl">' + ''.join(
    f'<div><p class="vt"><span class="v {c}">{t}</span></p><p class="d">{d}</p></div>' for c, t, d in [
        ('h', 'HALAL', 'Nothing haram or doubtful in the ingredients, and the facility notice was checked too. An ingredient check, not a certification.'),
        ('hi', 'HALAL INGREDIENTS', 'The ingredients are halal, but the label says it is made in a facility that also handles pork, beef or chicken, or the facility notice could not be checked.'),
        ('m', 'MASHBOOH', "Doubtful. Contains beef or chicken a label can't confirm as halal-slaughtered, meat-named flavoring, or added ethanol (주정) with no amount listed."),
        ('x', 'HARAM', 'Pork or alcohol in the ingredients.')]) + '</div></details></div>'

UPDATED = '<div class="tip blue"><p class="t">Updated December 2026</p><p>We moved to a clearer 4-level standard. A shared-facility warning alone no longer makes a product haram: it now shows as HALAL INGREDIENTS with a warning, so you can decide by the view you follow. Verdicts below follow the new standard.</p></div>'


def ab(title):
    return f'''<aside class="ab"><div class="ab-t"><span class="ab-k">Halal Seoul app · Free</span><p class="ab-h">{title}</p>
<ul><li>Scan any Korean barcode or label</li><li>See the verdict and the exact ingredient behind it</li><li>Find halal restaurants and prayer rooms nearby</li></ul>
<div class="ab-b"><a class="sb" href="{AS}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M16.37 12.6c-.02-2.3 1.88-3.4 1.96-3.46-1.07-1.56-2.73-1.78-3.32-1.8-1.41-.14-2.76.83-3.47.83-.72 0-1.82-.81-2.99-.79-1.54.02-2.96.9-3.75 2.27-1.6 2.78-.41 6.9 1.15 9.15.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.58-.74 2.97-.74 1.38 0 1.77.74 2.98.72 1.23-.02 2.01-1.12 2.76-2.23.87-1.28 1.23-2.52 1.25-2.58-.03-.01-2.39-.92-2.4-3.67zM14.1 5.85c.63-.77 1.06-1.83.94-2.9-.91.04-2.02.61-2.67 1.37-.58.68-1.1 1.77-.96 2.81 1.02.08 2.06-.52 2.69-1.28z"/></svg><span><small>Download on the</small>App Store</span></a><a class="sb" href="{GP}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="#00D7FE" d="M3.6 2.2c-.3.3-.4.7-.4 1.3v17c0 .6.1 1 .4 1.3l9.4-9.8z"/><path fill="#FFCE00" d="M16.2 15.2 13 12l3.2-3.2 3.9 2.2c1.1.6 1.1 1.7 0 2.3z"/><path fill="#FF3A44" d="M16.2 15.2 13 12l-9.4 9.8c.4.4 1 .4 1.6.1z"/><path fill="#00F076" d="M16.2 8.8 5.2 2.1c-.6-.4-1.2-.3-1.6.1L13 12z"/></svg><span><small>Get it on</small>Google Play</span></a></div>
<a class="ab-ig" href="{IG}" target="_blank" rel="noopener">Daily halal checks on Instagram @halalseoul →</a></div>
<div class="ab-p"><img src="/img/mock-result.webp" alt="Halal Seoul app showing a HALAL verdict with the reason" loading="lazy"></div></aside>'''

def fine(t):
    return f'<p class="fine">{t}</p>'

TITLES = {
    S_BULDAK: 'Is Buldak Halal in Korea? Buldak &amp; Ramen Cups Checked →',
    S_SNACKS: 'Halal Korean Snacks at GS25 &amp; CU →',
    S_DRINKS: 'Korean Convenience Store Drinks: Halal or Haram? →',
    S_LABELS: 'How to Check if Korean Food Is Halal: Reading Korean Labels →',
}

def kr(*slugs):
    return f'<div class="kr" data-s="{",".join(slugs)}"></div>'

LABELS_LINK = 'How to Check if Korean Food Is Halal: Reading Korean Labels'


REEL = {'b78a57117ed7b.jpg': 'DfKAWQKEsor', '2224d6aacc9ad.jpg': 'DeY8W8YIMO_', '99eb22b3d7bd0.jpg': 'DeRda5vpZdZ', 'dfe0dff6d6184.jpg': 'DeMTwU7k7cB',
        'd1c986df11e52.jpg': 'Db8LIcWIP2e', 'b3923d44c9d0a.jpg': 'DdWIPghkY6j', '2227a4355437f.jpg': 'Dc8jYxsTvOd', 'e135de5904de4.jpg': 'DcI_QQTEV01',
        'e1de0cd545347.jpg': 'DcVphVhkQ_p', '9a52b332e1a31.jpg': 'DcQf4f8Dry7', '117d6b13b95b9.jpg': 'DcyL_dHkUM4', '85a4ce3dc587b.jpg': 'Ddyqx4jkcwc',
        '9ac18344bf23c.jpg': 'DdllBhnkVOr', '5d87f1535b7ce.jpg': 'DdgIcTCokZ-', '19cff6068b1c2.jpg': 'DdthMHokztl'}

def _shot(f, alt):
    r = REEL.get(f)
    inner = f'<img src="/img/{f}" alt="{alt}" loading="lazy">' + ('<span class="play">▶</span>' if r else '')
    return f'<a class="sh" href="https://www.instagram.com/reel/{r}/" target="_blank" rel="noopener">{inner}</a>' if r else f'<span class="sh">{inner}</span>'

def gallery(files, caption, alt='Halal Seoul check at a Korean convenience store'):
    return f'<figure class="gal n{len(files)}"><div>' + ''.join(_shot(f, alt) for f in files) + f'</div><figcaption>{caption}</figcaption></figure>'

def reelcard(f, title, text, alt='Halal Seoul check at a Korean convenience store'):
    r = REEL.get(f)
    tag = 'a' if r else 'div'
    href = f' href="https://www.instagram.com/reel/{r}/" target="_blank" rel="noopener"' if r else ''
    more = '<span class="go">Watch on Instagram →</span>' if r else ''
    return f'<{tag} class="rc"{href}><img src="/img/{f}" alt="{alt}" loading="lazy"><span><b>{title}</b><span class="tx">{text}</span>{more}</span></{tag}>'

# ------------------------------------------------------------------ posts
buldak = ''.join([
    hero('cover-buldak-v3.jpg', 'Is Buldak halal in Korea - halal check for Muslim travelers'),
    sa('Visiting Korea and craving Buldak? None of the <strong>4 Buldak products</strong> we checked at Korean convenience stores is halal by our check: they list chicken, meat-named flavoring and added ethanol (주정), so they are <strong>mashbooh (doubtful)</strong>. Of 5 new ramen cups, none was fully halal; <strong>2 Ari cups</strong> have halal ingredients but share a facility with pork.'),
    tip('blue', 'But my Buldak back home has a halal logo?', 'Samyang makes separate halal-certified versions, mostly for export, with the green KMF (Korea Muslim Federation) halal logo on the pack. Most Buldak sold in Korean convenience stores is the domestic version without that logo, and that is what we checked here. Look for the logo: if it is there, that pack is certified; if not, go by the label.'),
    p("Buldak is the first thing many Muslim travelers want to try in Korea. But the pack on a Korean convenience store shelf is not always the same product you buy back home. Here's what we found when we read the actual Korean labels, so you can decide before you buy."),
    h2('Is Buldak halal in Korea?'),
    p('We checked 4 Buldak products sold at CU and GS25. All 4 are mashbooh (doubtful) by our standard: chicken with an unknown slaughter method, meat-named flavoring and added ethanol with no amount listed.'),
    reelcard('9a52b332e1a31.jpg', '4 Buldak, zero halal?', 'Our quick check of the Buldak tteokbokki range at a Seoul convenience store.'),
    vl([('m', 'Buldak Tteokbokki Original'), ('m', 'Carbo Buldak Tteokbokki'), ('m', 'Carbo Buldak Napjak Dangmyeon'), ('m', 'Rose Buldak Tteokbokki')]),
    tip('amber', '💡 Bought Buldak back home?', "Many Muslims know Buldak from halal-labelled packs sold in their own countries. Those aren't always the same product as the Korean domestic pack. Always check the label of the exact pack in your hand."),
    h2('5 new Korean ramen cups: halal or haram?'),
    vl([('hi', 'Ari Vongole', 'Made in a facility that also handles pork'), ('hi', 'Ari Pepper Rapokki', 'Made in a facility that also handles pork'),
        ('m', 'Ari Truffle Bulgogi', 'Contains beef (slaughter method unknown)'), ('m', 'Tangle Garlic Shrimp Pasta', 'Contains beef / chicken and meat-named flavoring'),
        ('m', 'Tangle Tomato Pasta', 'Contains chicken and meat-named flavoring')]),
    p('None of the 5 is fully halal. The two Ari cups were the closest: their ingredients are halal, but the label says they are made in a facility that also handles pork. Whether that is acceptable depends on the view you follow.'),
    tip('blue', '✈️ Eating on the go in Korea', 'Most Korean convenience stores have a hot water dispenser and a microwave you can use right after paying. Grab a cup, add water at the counter and eat in the store, just like locals do.'),
    h2('How to check a ramen label yourself'),
    f'<div class="step"><p class="t"><i>1</i>Read the ingredients {kw("원재료명")}</p><p>Look for {kw("돼지고기")} pork, {kw("돼지")} pig, meat extracts like {kw("소고기")} beef or {kw("닭고기")} chicken, and {kw("주정")} ethanol. Soup bases often hide them in the seasoning packet.</p></div>',
    f'<div class="step"><p class="t"><i>2</i>Find the same-facility notice</p><p>A line like {kw("돼지고기를 사용한 제품과 같은 제조시설에서 제조")} means it was made in the same facility as pork products. We don\'t call that haram on its own, but we flag it as HALAL INGREDIENTS so you can decide.</p></div>',
    p('Full walkthrough: ' + link(S_LABELS, LABELS_LINK)),
    VERDICTS,
    ab('Traveling in Korea? Check any product in 3 seconds'),
    fine("Checked in August 2026 at CU and GS25 in Seoul; verdicts updated December 2026 to our 4-level standard. Ingredients can change without notice, so always double-check the label before you buy. Halal Seoul is not an official halal certification body. We read what's printed on the package to help you decide. Not a fatwa."),
    kr(S_SNACKS, S_DRINKS, S_LABELS),
])

drinks = ''.join([
    hero('cover-drinks-v3.jpg', 'Korean convenience store drinks halal or haram - for Muslim travelers'),
    sa('Visiting Korea? Many convenience store drinks are fine. <strong>Sikhye, Powerade, pear juice and canned coffees</strong> passed our halal check. <strong>Milkis</strong> is doubtful because it lists added ethanol (주정), and <strong>4 of 6 protein drinks</strong> are made in a facility that also handles pork.'),
    p("You'll pass a CU or GS25 on almost every street in Korea. We scanned their most popular drinks and read the Korean labels for you, so you can grab one without guessing."),
    gallery(['e1de0cd545347.jpg', '85a4ce3dc587b.jpg', '19cff6068b1c2.jpg'], 'Drinks, coffee and flavored milk we checked at CU and GS25. Tap a photo to watch the reel.'),
    h2('Soft drinks and iced tea'),
    vl([('h', 'Boseong Black Tea Iced Tea, Peach'), ('h', 'Vilac Sikhye', 'Traditional Korean rice punch'), ('h', 'Powerade'),
        ('h', 'Galamandeun Bae', 'Crushed pear juice'), ('hi', 'Jeju Green Citrus Tealog Iced Tea', 'Made in a facility that also handles pork'),
        ('m', 'Milkis', 'Contains added ethanol (주정), amount not listed')]),
    tip('blue', '✈️ Try something local', "Sikhye is a traditional sweet rice drink you won't easily find back home, and it passed our check. A nice local drink to try on your trip."),
    h2('Canned and bottled coffee'),
    vl([('h', 'Maxim Espresso T.O.P The Black'), ('h', 'Cantata Caramel Macchiato'), ('h', 'Starbucks Doubleshot Espresso &amp; Cream')]),
    h2('Protein drinks'),
    tip('red', '⚠️ The biggest surprise', '4 out of 6 protein drinks we checked carried a pork same-facility warning on the back label. The front of the pack looks harmless, but the small print on the back is what matters.'),
    vl([('h', 'LABNOSH Protein Drink Perfect 27g'), ('hi', 'ALTIVE Protein Chocolate', 'Made in a facility that also handles beef / chicken'),
        ('hi', 'The Danbaek Strawberry', 'Made in a facility that also handles pork'), ('hi', 'TAKE FIT MAX Chocolate', 'Made in a facility that also handles pork'),
        ('hi', 'Selex Pro-fit Banana', 'Made in a facility that also handles pork'), ('hi', 'Dr.You Pro Protein 40', 'Made in a facility that also handles pork')]),
    h2('Yogurt and drinking yogurt'),
    vl([('h', 'Maeil Bio Probiotic Strawberry Yogurt'), ('h', 'Pulmuone Danone YoPro'), ('hi', 'Yoplait Probiotics Strawberry', 'Made in a facility that also handles beef / chicken'),
        ('hi', 'Denmark Drinking Yogurt Apple', 'Made in a facility that also handles pork'), ('hi', 'Biyott Choco Ring', 'Made in a facility that also handles pork')]),
    tip('amber', '💡 How to spot it yourself', f"Look for {kw('혼입가능성')} (possibility of mixing) on the back label. That's where cross-contamination warnings usually appear."),
    VERDICTS,
    ab('Traveling in Korea? Check any drink in 3 seconds'),
    fine('Checked August–September 2026 at CU and GS25 in Seoul; verdicts updated December 2026 to our 4-level standard. Ingredients can change without notice, so always double-check the label before you buy. Halal Seoul is not an official halal certification body. Not a fatwa.'),
    kr(S_BULDAK, S_SNACKS, S_LABELS),
])

snacks = ''.join([
    hero('cover-snacks-v3.jpg', 'Halal Korean snacks at GS25 and CU - for Muslim travelers'),
    sa('Shopping for Korean snacks on your trip? <strong>Con-Cho</strong> and <strong>Honey Butter Chip</strong> passed our halal check. Chicken-flavored chips and meat-filled kimbap are doubtful, and some protein breads are made in a facility that also handles pork.'),
    p("Korean convenience store snacks are one of the best parts of a trip to Korea. Here's what we found after reading the labels of popular snacks, protein breads and sandwiches at GS25 and CU."),
    gallery(['b3923d44c9d0a.jpg', '99eb22b3d7bd0.jpg', '2224d6aacc9ad.jpg'], 'Snack aisles at GS25 and 7-Eleven. Tap a photo to watch the reel.'),
    h2('Snacks and chips'),
    vl([('h', 'CON-CHO'), ('h', 'CON-PEACHO Pistachio'), ('h', 'Honey Butter Chip'), ('m', 'Crown C Corn Chips', 'Contains beef (slaughter method unknown)'),
        ('m', 'Potato Chips Kyochon Ganjang Chicken Flavor', 'Contains chicken (slaughter method unknown)')]),
    tip('blue', '✈️ Souvenir idea', 'Looking for snacks to bring home? Con-Cho and Honey Butter Chip passed our check and are easy to find at CU, GS25 and supermarkets across Korea.'),
    h2('Protein bread at GS25 (Nuldam)'),
    p('All four come from the same brand, but the results split down the middle.'),
    vl([('h', 'Chewy Dark Chocolate Bread', 'Nuldam high-protein, low-sugar'), ('h', 'Belly Button Bagel, Onion', 'Nuldam high-protein, low-sugar'),
        ('hi', 'Chocolate Castella', 'Made in a facility that also handles pork'), ('hi', 'Almond Hazelnut Donut Cake', 'Made in a facility that also handles pork')]),
    tip('red', '⚠️ Same brand, different factory', f'Two of the breads say {kw("돼지고기를 사용한 제품과 같은 제조시설에서 제조")} on the back: "made in the same facility as products that use pork." Same brand doesn\'t mean same factory, so check every pack.'),
    h2('Sandwiches and triangle kimbap at CU'),
    vl([('h', 'Delicious Gonyak Jelly – Lychee'), ('m', 'Jeonju-style Bibim Gochujang Triangle Kimbap', 'Contains non-halal-slaughtered meat'),
        ('x', 'Ham and Cheese Toast', 'Contains pork (ham)')]),
    tip('amber', '💡 Need a quick meal?', 'Most convenience store sandwiches contain ham or are made near pork products. For a quick meal between sightseeing, triangle kimbap with seafood or vegetable fillings is worth checking first, but read the label every time.'),
    fine('Three products from our first check (Dr.You Protein Chip, Mini Choco Pretzel and a Taiwanese-style condensed milk cream sandwich) are being re-checked under the new standard and will be added back.'),
    VERDICTS,
    ab('Traveling in Korea? Check any snack in 3 seconds'),
    fine('Checked August–September 2026 at GS25 and CU in Seoul; verdicts updated December 2026 to our 4-level standard. Labels change all the time, so always double-check before you buy. Halal Seoul is not an official halal certification body. Not a fatwa.'),
    kr(S_BULDAK, S_DRINKS, S_LABELS),
])

labels = ''.join([
    hero('cover-labels-v3.jpg', 'How to check if Korean food is halal - guide for Muslims visiting Korea'),
    sa(f'Visiting Korea? Check two places on every food label: the <strong>ingredient list</strong> {kw("원재료명")} and the <strong>same-facility notice</strong>. Pork or alcohol in the ingredients means skip it; beef, chicken or ethanol means doubtful; a shared-facility warning means the ingredients are halal but the factory is shared.'),
    p('Outside a few areas like Itaewon, halal-certified food is hard to find in Korea. So most Muslim travelers end up flipping packages over and trying to read Korean. This guide shows you exactly what to look for, in 3 steps.'),
    h2('How Halal Seoul decides'),
    p('Every product in the Halal Seoul app and on this blog gets one of four verdicts. We read the Korean ingredient list and the same-facility notice on the pack, and nothing else: no guesses from the brand or the country it came from.'),
    vl([('h', 'Good to go', 'Nothing haram or doubtful in the ingredients, and the facility notice was checked too.'),
        ('hi', 'Clean recipe, shared factory', 'The ingredients are fine, but the pack says it is made in a facility that also handles pork, beef or chicken, or there is no facility notice to check.'),
        ('m', 'Doubtful', 'Beef or chicken a label can\'t confirm as halal-slaughtered, meat-named flavoring, or added ethanol (주정) with no amount listed.'),
        ('x', 'Not halal', 'Pork or alcohol in the ingredients.')]),
    p('This is an ingredient check, not a halal certificate and not a fatwa. If a pack carries an official halal logo, that logo is the stronger signal. Below is how to read the same two places on a label yourself.'),
    tip('blue', '✈️ Save this before your trip', 'Screenshot the word list below before your flight. It works offline, so you can check labels even without data or Wi-Fi.'),
    h2('Step 1. Read the ingredient list'),
    p(f'Find the box labelled {kw("원재료명")}. These are the Korean words that matter most:'),
    wt([('돼지고기', 'Pork'), ('돼지', 'Pig (as in 돼지기름, pork fat)'), ('라드', 'Lard'), ('주정 · 알코올', 'Ethanol · alcohol'), ('맛술 · 미림', 'Cooking wine · mirin'),
        ('쇠고기 · 소고기', 'Beef'), ('닭고기', 'Chicken'), ('젤라틴', 'Gelatin (source matters)')]),
    tip('amber', '💡 Shortcut', f"Korean labels also have an allergen box {kw('알레르기 유발물질')} that lists {kw('돼지고기')}, {kw('쇠고기')} and {kw('닭고기')} when they're used. It's the fastest way to spot animal ingredients."),
    h2('Step 2. Find the same-facility notice'),
    p("This is the part most people miss. It's usually in small print near the customer service phone number, not in the ingredient list. Look for lines like:"),
    wt([('돼지고기를 사용한 제품과 같은 제조시설에서 제조', 'Made in the same facility as products using pork'), ('혼입될 수 있습니다', 'May be mixed in'), ('혼입가능성', 'Possibility of mixing')]),
    tip('red', '⚠️ More common than you think', "We found this warning on 4 out of 6 protein drinks we checked, and on half of one brand's protein breads."),
    h2('Step 3. Decide using a clear standard'),
    vl([('x', 'Pork or alcohol (including cooking wine) in the ingredients'),
        ('m', "Beef or chicken (a label can't confirm halal slaughter), meat-named flavoring, or added ethanol (주정) with no amount listed"),
        ('hi', 'Ingredients are halal, but the label says the factory also handles pork, beef or chicken'),
        ('h', 'None of the above, in the ingredients or the facility notice')]),
    h2('Why a shared-facility warning is not haram on its own'),
    p("Scholars differ on this. Some accept shared production lines with proper cleaning; others avoid any product made near pork. A shared-facility line on the label tells you the factory is shared, not that pork is in the product. So we don't call it haram. We mark it HALAL INGREDIENTS with a warning, so you can decide by the view you follow."),
    gallery(['cap-ingredients.webp', 'cap-mashbooh.webp', 'cap-halal.webp'], 'Or skip the reading: point the Halal Seoul app at the label, and it shows the verdict with the reason.', alt='Halal Seoul app scanning a Korean food label'),
    h2("What a label can't tell you"),
    p("A label can't show what happens inside the factory. We only read what's printed on the package. For full assurance, look for an official halal certification logo, and remember that the same product can have different ingredients in different countries."),
    ab('Skip the translating on your trip'),
    fine('Halal Seoul is not an official halal certification body. We are an ingredient-checking helper for Muslims visiting Korea who find Korean labels difficult. Not a fatwa.'),
    kr(S_BULDAK, S_SNACKS, S_DRINKS),
])

POSTS = [
    dict(idx='175418850', date='2026-11-04', slug=S_BULDAK, cover='cover-buldak-v3.jpg', alt='Is Buldak halal in Korea - halal check for Muslim travelers',
         title='Is Buldak Halal in Korea? Buldak &amp; 5 New Korean Ramen Cups Checked at CU and GS25',
         h1='Is Buldak Halal in Korea? 4 Buldak &amp; 5 New Ramen Cups Checked',
         card='Is Buldak Halal in Korea?', kicker='Ramen · CU &amp; GS25', dek='All 4 Buldak products are mashbooh, and none of 5 new ramen cups is fully halal.',
         desc='None of the 4 Buldak products we checked at Korean convenience stores is halal: they are mashbooh (chicken, meat-named flavoring, added ethanol). Of 5 new ramen cups, none was fully halal.',
         tally=(0, 2, 7, 0), body=buldak),
    dict(idx='175418831', date='2026-11-04', slug=S_DRINKS, cover='cover-drinks-v3.jpg', alt='Korean convenience store drinks halal or haram - for Muslim travelers',
         title='Korean Convenience Store Drinks: Halal or Haram? Milkis, Iced Tea, Protein Drinks &amp; Yogurt',
         h1='Korean Convenience Store Drinks: Halal or Haram? Milkis, Iced Tea, Protein Drinks &amp; Yogurt',
         card='Korean Convenience Store Drinks: Halal or Haram?', kicker='Drinks · CU &amp; GS25',
         dek='Sikhye, Powerade and canned coffees passed. Milkis is doubtful; most protein drinks share a pork facility.',
         desc='Sikhye, Powerade, pear juice and canned coffees passed our halal check. Milkis is doubtful (added ethanol), and 4 of 6 protein drinks are made in a facility that also handles pork.',
         tally=(10, 9, 1, 0), body=drinks),
    dict(idx='175418817', date='2026-11-04', slug=S_SNACKS, cover='cover-snacks-v3.jpg', alt='Halal Korean snacks at GS25 and CU - for Muslim travelers',
         title='Halal Korean Snacks at GS25 &amp; CU: Chips, Protein Bread, Sandwiches &amp; Kimbap Checked',
         h1='Halal Korean Snacks at GS25 &amp; CU: Chips, Protein Bread, Sandwiches &amp; Kimbap Checked',
         card='Halal Korean Snacks at GS25 &amp; CU', kicker='Snacks · GS25 &amp; CU',
         dek='Con-Cho and Honey Butter Chip passed. Chicken chips and meat kimbap are doubtful.',
         desc='Con-Cho and Honey Butter Chip passed our halal check. Chicken-flavored chips and meat-filled kimbap are doubtful, and some protein breads share a facility with pork.',
         tally=(6, 2, 3, 1), body=snacks),
    dict(idx='175418803', date='2026-11-04', pinned=True, feat_card='How we check Korean food for halal', feat_dek='The four verdicts we use, HALAL, HALAL INGREDIENTS, MASHBOOH and HARAM, and how to read the same Korean label yourself.', slug=S_LABELS, cover='cover-labels-v3.jpg', alt='How to check if Korean food is halal - guide for Muslims visiting Korea',
         title='How to Check if Korean Food Is Halal: Reading Korean Ingredient Labels',
         h1='How to Check if Korean Food Is Halal: Reading Korean Ingredient Labels',
         card='How to Check if Korean Food Is Halal', kicker='Guide · Korean labels',
         dek='Two places to check on every Korean food label, and the words that matter.',
         desc='Visiting Korea? Check two places on every food label: the ingredient list 원재료명 and the same-facility notice. Here is what each Korean word means and how we decide halal, halal ingredients, mashbooh or haram.',
         tally=None, body=labels),
]


# ---- card-news posts (content/posts/*.json), newest first
import sys as _sys
import cardposts as _cp
for _d in _cp.load():
    _body, _t = _cp.render(_d, _sys.modules[__name__])
    POSTS.append(dict(idx=None, date=_d['date'], slug=_d['slug'], cover=_d['cover'], alt=_d.get('cover_alt', _d['title']),
                      title=_d['title'], h1=_d.get('h1', _d['title']), card=_d['card'], kicker=_d['kicker'], dek=_d['dek'], desc=_d['desc'],
                      tally=_t, body=_body, auto_kr=True))
POSTS.sort(key=lambda x: x['date'], reverse=True)
