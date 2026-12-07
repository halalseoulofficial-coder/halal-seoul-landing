# Blog posts generated from Instagram/TikTok card news (Google Drive "마자이너" folder).
# Each post is one JSON file in content/posts/. Schema (all text in English unless noted):
# {
#   "slug": "new-korean-convenience-store-bread-nov-2026",   # URL: /blog/<slug>/
#   "date": "2026-11-29",                                   # publish date (YYYY-MM-DD)
#   "drive_folder": "<Drive folder id>",                    # source card set (for de-duplication)
#   "title": "long SEO title (<title>)", "h1": "short on-page headline", "card": "short card title", "kicker": "New in stores · CU & GS25",
#   "dek": "one line for cards", "desc": "meta description (≤160 chars)",
#   "short_answer": "HTML allowed (<strong>)",
#   "intro": ["paragraph", ...],
#   "items": [{"name": "Seoul Milk Sweet Potato Cream Bread", "ko": "서울우유 고구마크림빵",
#              "verdict": "h|hi|m|x", "note": "one line reason",
#              "body": ["paragraph", ...],
#              "ingredients": "원재료명 excerpt (Korean, as printed)", "contains": "밀, 우유", "facility": "제조시설 line (Korean) or null",
#              "photo": "p-<product>.jpg" (optional: pack cut-out in img/, cropped from the card-news image)}],
#   "gallery": {"files": ["img file in img/", ...], "caption": "..."} | null,   # photos (reel thumbnails link to Instagram)
#   "tip": {"color": "blue|amber|red", "title": "...", "text": "..."} | null,
#   "outro": ["paragraph", ...],
#   "checked": "Checked November 2026 at CU and GS25 in Seoul."
# }
import json, os, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
LAB = {'h': 'HALAL', 'hi': 'HALAL INGREDIENTS', 'm': 'MASHBOOH', 'x': 'HARAM'}

def load():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'posts', '*.json'))):
        if os.path.basename(f).startswith('_'):  # _skipped.json etc.
            continue
        out.append(json.load(open(f, encoding='utf-8')))
    return out

def render(d, P):
    """P: the posts module (helpers + VERDICTS + ab)."""
    items = d['items']
    t = [sum(1 for i in items if i['verdict'] == k) for k in ('h', 'hi', 'm', 'x')]
    parts = [
        P.hero(d['cover'], d.get('cover_alt', d['title'])),
        f'<div class="sa"><p><strong>The short answer</strong>{d["short_answer"]}</p></div>',
    ]
    if d.get('gallery'):
        parts.append(P.gallery(d['gallery']['files'], d['gallery']['caption']))
    if len(items) > 3:  # short sets: the product cards are the summary
        parts.append(P.h2('At a glance'))
        parts.append(P.vl([(i['verdict'], i['name'], i.get('note')) for i in items]))
    for n, i in enumerate(items, 1):
        lab = [('Ingredients 원재료명', i.get('ingredients')), ('Contains 함유', i.get('contains')),
               ('Same facility 제조시설', i.get('facility') or 'No factory line on the label we read.')]
        dl = ''.join(f'<dt>{a}</dt><dd>{html.escape(b)}</dd>' for a, b in lab if b)
        parts.append(
            f'<section class="pc"><div class="top"><div><div class="num">PRODUCT {n:02d}</div>'
            f'<h2>{html.escape(i["name"])}</h2><p class="ko">{html.escape(i["ko"])}</p></div>'
            f'<span class="v {i["verdict"]}">{LAB[i["verdict"]]}</span></div>'
            + (f'<div class="pk"><img src="/img/{i["photo"]}" alt="{html.escape(i["name"])} pack" loading="lazy"></div>' if i.get('photo') else '')
            + f'<div class="why"><i>{"✅" if i["verdict"] == "h" else "⚠️" if i["verdict"] in ("hi", "m") else "⛔"}</i><span>{html.escape(i.get("note", ""))}</span></div>'
            + ''.join(P.p(x) for x in i.get('body', [])[:1])
            + f'<details><summary>See the Korean label</summary><dl>{dl}</dl></details></section>')
    if d.get('tip'):
        parts.append(P.tip(d['tip']['color'], d['tip']['title'], d['tip']['text']))
    parts.append(P.ab('Check any Korean product in 3 seconds'))
    parts.append(P.fine(d['checked'] + ' Labels change, so always check the package in your hand. Halal Seoul checks ingredients; it is not a halal certification body. Not a fatwa.'))
    parts.append(P.VERDICTS)
    return ''.join(parts), tuple(t)
