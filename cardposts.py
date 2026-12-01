# Blog posts generated from Instagram/TikTok card news (Google Drive "마자이너" folder).
# Each post is one JSON file in content/posts/. Schema (all text in English unless noted):
# {
#   "slug": "new-korean-convenience-store-bread-nov-2026",   # URL: /blog/<slug>/
#   "date": "2026-11-29",                                   # publish date (YYYY-MM-DD)
#   "drive_folder": "<Drive folder id>",                    # source card set (for de-duplication)
#   "title": "...", "card": "short card title", "kicker": "New in stores · CU & GS25",
#   "dek": "one line for cards", "desc": "meta description (≤160 chars)",
#   "short_answer": "HTML allowed (<strong>)",
#   "intro": ["paragraph", ...],
#   "items": [{"name": "Seoul Milk Sweet Potato Cream Bread", "ko": "서울우유 고구마크림빵",
#              "verdict": "h|hi|m|x", "note": "one line reason",
#              "body": ["paragraph", ...],
#              "ingredients": "원재료명 excerpt (Korean, as printed)", "contains": "밀, 우유", "facility": "제조시설 line (Korean) or null"}],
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
        out.append(json.load(open(f, encoding='utf-8')))
    return out

def render(d, P):
    """P: the posts module (helpers + VERDICTS + ab)."""
    items = d['items']
    t = [sum(1 for i in items if i['verdict'] == k) for k in ('h', 'hi', 'm', 'x')]
    parts = [
        P.hero(d['cover'], d.get('cover_alt', d['title'])),
        f'<div class="sa"><p><strong>Short answer:</strong> {d["short_answer"]}</p></div>',
        P.src(d.get('src_line', d['checked'])),
        P.tally(*t),
    ]
    parts += [P.p(x) for x in d.get('intro', [])]
    parts.append(P.vl([(i['verdict'], i['name'], i.get('note')) for i in items]))
    for i in items:
        parts.append(P.h2(html.escape(i['name'])))
        parts.append(f'<p class="src">{html.escape(i["ko"])} · <span class="v {i["verdict"]}">{LAB[i["verdict"]]}</span></p>')
        parts += [P.p(x) for x in i.get('body', [])]
        rows = []
        if i.get('ingredients'):
            rows.append(('원재료명 · Ingredients', html.escape(i['ingredients'])))
        if i.get('contains'):
            rows.append(('함유 · Contains', html.escape(i['contains'])))
        rows.append(('제조시설 · Same facility', html.escape(i['facility']) if i.get('facility') else 'No factory line on the label we read.'))
        parts.append('<table class="wt lab"><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>')
    if d.get('tip'):
        parts.append(P.tip(d['tip']['color'], d['tip']['title'], d['tip']['text']))
    parts += [P.p(x) for x in d.get('outro', [])]
    parts.append(P.p('New to Korean labels? Read ' + P.link(P.S_LABELS, P.LABELS_LINK)))
    parts.append(P.VERDICTS)
    parts.append(P.ab('Check any Korean product in 3 seconds'))
    parts.append(P.fine(d['checked'] + ' Labels change, so always check the package in your hand. Halal Seoul is not an official halal certification body. Not a fatwa.'))
    return ''.join(parts), tuple(t)
