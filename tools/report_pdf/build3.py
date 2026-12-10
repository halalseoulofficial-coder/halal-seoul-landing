# -*- coding: utf-8 -*-
"""Vol.1 monthly format. Design system from build2 ('reading the label'). Data: data_2611.py (never printed)."""
import asyncio
from pathlib import Path
import build2 as B
import importlib, os
D = importlib.import_module(os.environ.get("REPORT_DATA", "data_2611"))
_C = importlib.import_module(os.environ.get("REPORT_CONTENT", "content3")); KR, EN = _C.KR, _C.EN

V, G, DEEP, MINT, INK, MUTE, LINE, NOD = B.V, B.G, B.DEEP, B.MINT, B.INK, B.MUTE, B.LINE, B.NOD
HERE = Path(__file__).parent
foot, strip, barcode = B.foot, B.strip, B.barcode
VS = B.VERDICT_STRIP

def qstep(v, step):
    return round(v / step) * step

# ---------- derived, quantized shapes ----------
def rel(series, step=10):
    m = max(series)
    return [max(step, qstep(100 * x / m, step)) for x in series]

ACT_H = rel(D.ACTIVE)
SCAN_H = rel(D.SCANS)
PER = [s / a for s, a in zip(D.SCANS, D.ACTIVE)]
PER_H = rel(PER)
NODATA = [100 * u / (u + r) for u, r in zip(D.LOOKUP_UNREG, D.LOOKUP_REG)]
NODATA_H = [qstep(v, 10) for v in NODATA]
TOUR = [100 * t / (t + r) for t, r in D.TOURIST_NEW]
TOUR_H = [qstep(v, 10) for v in TOUR]
TOUR_DOTS = [int(v / 10 + 0.5) for v in TOUR]
def nonhalal(i):
    tot = sum(D.VERDICT[k][i] for k in D.VERDICT)
    return 100 * (D.VERDICT["haram"][i] + D.VERDICT["mashbooh"][i]) / tot
NH_H = [qstep(nonhalal(i), 10) for i in range(len(D.MONTHS))]

def ranks():
    out = {}
    for i in range(len(D.MONTHS)):
        order = sorted(D.CAT_USERS, key=lambda k: -D.CAT_USERS[k][i])
        for r, k in enumerate(order):
            out.setdefault(k, []).append(r + 1)
    return out
RANKS = ranks()

def lang_mix():
    cols = []
    for i in range(len(D.MONTHS)):
        tot = D.ACTIVE[i]
        parts = [(k, 100 * D.LANG[k][i] / tot) for k in ("en", "ru", "uz", "id")]
        q = [(k, qstep(v, 2.5)) for k, v in parts]
        q.append(("other", 100 - sum(v for _, v in q)))
        cols.append(q)
    return cols
LANGMIX = lang_mix()

CSS = B.CSS + f"""
.dash-row {{ display:grid; grid-template-columns: 44mm 50mm 1fr; column-gap: 6mm; align-items:end; padding: 4mm 0; border-top: 0.5pt solid {LINE}; }}
.mini {{ display:flex; align-items:flex-end; gap: 2.2mm; height: 15mm; }}
.mini div {{ width: 10mm; background: {G}; }}
"""

def H(c, i):
    return f'<div class="rh">{c["heads"][i]}</div>'

# ---------- pages ----------
def cover(c):
    cv = c["cover"]
    stats = "".join(f'<div><div style="font-size:30pt;font-weight:800;letter-spacing:-0.03em">{n}</div><div style="font-size:9pt;color:#b9cdc5;margin-top:1.5mm">{l}</div></div>' for n, l in cv["stats"])
    return f'''<section class="page" style="background:{DEEP};color:#fff">
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-64mm;top:54mm;background:{G}"></div>
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-84mm;top:32mm;border:0.8pt solid {MINT}"></div>
<div style="position:absolute;width:8mm;height:8mm;border-radius:50%;right:50mm;top:66mm;background:{MINT}"></div>
<div class="col" style="top:20mm">
 <img src="data:image/png;base64,{B.LOGO_W}" style="height:12mm">
 <div style="margin-top:46mm;font-size:10pt;color:{MINT};font-weight:500">{cv["issue"]}</div>
 <div style="margin-top:4mm;font-size:36pt;line-height:1.08;font-weight:800;letter-spacing:-0.03em;position:relative">{cv["title_en"]}</div>
 <div style="margin-top:5mm;font-size:15pt;font-weight:600;color:{MINT};position:relative">{cv["title_local"]}</div>
 <div style="margin-top:10mm;font-size:12pt;color:#e3ece8;position:relative;max-width:120mm">{cv["sub"]}</div>
 <div style="margin-top:2mm;font-size:9pt;color:#b9cdc5;position:relative;max-width:120mm;line-height:1.5">{cv["period"]}</div>
</div>
<div style="position:absolute;left:20mm;right:20mm;bottom:30mm;display:grid;grid-template-columns:1fr 1fr 1.2fr">{stats}</div>
{foot(c, 1, "#86a89b")}
{strip(VS, "5mm", "position:absolute;left:0;right:0;bottom:0")}
</section>'''

def summary(c):
    s = c["summary"]
    col = {"HARAM": V["HARAM"], "G": G, "NA": NOD}
    items = "".join(f'''<div style="border-left:1.8mm solid {col[k]};padding-left:5mm">
<div style="font-size:19pt;font-weight:800;color:{DEEP};letter-spacing:-0.02em;line-height:1.15">{a}</div>
<div class="p" style="margin-top:2.5mm">{b}</div></div>''' for a, b, k in s["items"])
    return f'''<section class="page"><div class="col">{H(c,0)}
<h2 style="margin-top:20mm;font-size:28pt;line-height:1.25;max-width:165mm">{s["title"]}</h2>
<div style="margin-top:18mm;display:grid;grid-template-columns:1fr 1fr;column-gap:12mm;row-gap:15mm">{items}</div>
<div class="fine" style="margin-top:20mm;max-width:160mm">{s["baseline"]}</div>
</div>{foot(c, 2)}{strip(VS, "5mm", "position:absolute;left:0;right:0;bottom:0")}</section>'''

def dash(c):
    d = c["dash"]
    series = [ACT_H, SCAN_H, PER_H, NODATA_H, TOUR_H, NH_H]
    rows = ""
    for (name, words), hs in zip(d["rows"], series):
        bars = ""
        for i, h in enumerate(hs):
            st = f"height:{h}%"
            if name in ("할랄이 아닌 결과", "Non-halal results") and i == 3:
                st += f";background:repeating-linear-gradient(135deg,{G} 0 1.2mm,#fff 1.2mm 2mm);border:0.5pt solid {G}"
            bars += f'<div style="{st}"></div>'
        rows += f'<div class="dash-row"><div style="font-size:10.5pt;font-weight:700;color:{DEEP};align-self:center">{name}</div><div class="mini">{bars}</div><div style="font-size:9.6pt;line-height:1.55;color:#3d4643;align-self:center">{words}</div></div>'
    mlabels = "".join(f'<div style="width:10mm;text-align:center">{m}</div>' for m in d["months"])
    return f'''<section class="page"><div class="col">{H(c,1)}
<h2 style="margin-top:16mm;font-size:26pt">{d["title"]}</h2>
<p class="p" style="margin-top:5mm;max-width:150mm">{d["body"]}</p>
<div style="margin-top:12mm">
 <div style="display:grid;grid-template-columns:44mm 50mm 1fr;column-gap:6mm;font-size:8.5pt;color:{MUTE};padding-bottom:2mm"><div></div><div style="display:flex;gap:2.2mm">{mlabels}</div><div></div></div>
 {rows}<div style="border-top:0.5pt solid {LINE}"></div>
</div>
<div class="fine" style="margin-top:5mm">{d["note"]}</div>
</div>{foot(c, 3)}</section>'''

def rank(c):
    d = c["rank"]
    W, Hh = 172, 88
    x0, x1 = 34, 138
    xs = [x0 + (x1 - x0) * i / 3 for i in range(4)]
    y = lambda r: 6 + (r - 1) * (Hh - 12) / 7
    hl = {"bakery": V["HARAM"], "chocolate": V["HALAL"]}
    svg = ""
    for i, m in enumerate(c["dash"]["months"]):
        svg += f'<text x="{xs[i]}" y="2.5" font-size="2.9" fill="{MUTE}" text-anchor="middle">{m}</text>'
    for k in sorted(RANKS, key=lambda k: k in hl):
        rs = RANKS[k]; col = hl.get(k, "#c3ccc8"); sw = 1.1 if k in hl else 0.5
        pts = " ".join(f"{xs[i]},{y(r)}" for i, r in enumerate(rs))
        svg += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'
        for i, r in enumerate(rs):
            svg += f'<circle cx="{xs[i]}" cy="{y(r)}" r="{1.5 if k in hl else 1.0}" fill="{col}"/>'
        fw = 700 if k in hl else 500; tc = col if k in hl else "#4a5450"
        svg += f'<text x="{x0-4}" y="{y(rs[0])+1}" font-size="3.1" text-anchor="end" fill="{tc}" font-weight="{fw}">{rs[0]}  {d["cats"][k]}</text>'
        svg += f'<text x="{x1+4}" y="{y(rs[-1])+1}" font-size="3.1" fill="{tc}" font-weight="{fw}">{rs[-1]}  {d["cats"][k]}</text>'
    chart = f'<svg viewBox="0 0 {W} {Hh}" width="{W}mm" height="{Hh}mm" style="font-family:PW">{svg}</svg>'
    con = "".join(f'<div style="border-left:1.8mm solid {V[k]};padding-left:4mm"><div style="font-size:12pt;font-weight:700;color:{DEEP}">{a}</div><div style="font-size:11pt;color:{V[k]};font-weight:600;margin-top:1mm">{b}</div></div>' for a, b, k in d["contrast"])
    return f'''<section class="page"><div class="col">{H(c,2)}
<div class="fig" style="font-size:{'72pt' if c['lang']=='ko' else '76pt'};margin-top:13mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:8mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:155mm">{d["body"]}</p>
<div style="margin-top:8mm">{chart}</div>
<div class="t9" style="margin-top:6mm;margin-bottom:3mm">{d["contrast_title"]}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:10mm">{con}</div>
<p class="p" style="margin-top:5mm;font-size:9.6pt;max-width:160mm">{d["contrast_note"]}</p>
</div>{foot(c, 4)}</section>'''

def rise(c):
    d = c["rise"]
    track = 80
    rows = ""
    for name, words, mult in d["items"]:
        L = track * (qstep(mult, 0.25) - 1) / 2  # 1x -> 0, 3x -> full
        rows += f'''<div style="display:grid;grid-template-columns:52mm {track+8}mm 1fr;align-items:center;padding:3.2mm 0;border-top:0.5pt solid {LINE}">
<div style="font-size:10.5pt;font-weight:600;color:{DEEP}">{name}</div>
<div style="position:relative;height:6mm"><div style="position:absolute;left:0;top:2mm;width:2mm;height:2mm;border-radius:50%;border:0.7pt solid {G};background:#fff"></div>
<div style="position:absolute;left:2mm;top:2.7mm;width:{L}mm;height:0.7mm;background:{G}"></div>
<div style="position:absolute;left:{L+1.2}mm;top:1.3mm;width:0;height:0;border-left:2.8mm solid {G};border-top:1.7mm solid transparent;border-bottom:1.7mm solid transparent"></div></div>
<div style="font-size:10pt;color:{G};font-weight:700">{words}</div></div>'''
    axis = f'<div style="display:grid;grid-template-columns:52mm {track+8}mm 1fr;font-size:8.5pt;color:{MUTE};padding-bottom:1.5mm"><div></div><div style="display:flex;justify-content:space-between"><span>{d["axis_l"]}</span><span>{d["axis_r"]}</span></div><div></div></div>'
    return f'''<section class="page"><div class="col">{H(c,3)}
<div class="fig" style="font-size:100pt;margin-top:13mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:160mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:155mm">{d["body"]}</p>
<div style="margin-top:10mm">{axis}{rows}<div style="border-top:0.5pt solid {LINE}"></div></div>
<p style="margin-top:10mm;font-size:13pt;font-weight:600;line-height:1.5;color:{G};max-width:155mm">{d["takeaway"]}</p>
</div>{foot(c, 5)}</section>'''

def who(c):
    d = c["who"]
    shade = {"en": G, "ru": "#5b8678", "uz": "#8fb0a4", "id": V["HI"], "other": "#dfe7e3"}
    cols = ""
    for i, mix in enumerate(LANGMIX):
        segs = "".join(f'<div style="height:{v}%;background:{shade[k]}"></div>' for k, v in reversed(mix))
        cols += f'<div style="display:flex;flex-direction:column;align-items:center;gap:2mm"><div style="width:22mm;height:58mm;display:flex;flex-direction:column">{segs}</div><div style="font-size:8.5pt;color:#3d4643">{c["dash"]["months"][i]}</div></div>'
    leg = "".join(f'<div style="font-size:8.8pt;color:#2c3230;margin-bottom:1.6mm"><span class="sw" style="background:{shade[k]}"></span>{n}</div>' for k, n in d["langs"])
    dots = ""
    for i, n in enumerate(TOUR_DOTS):
        ds = "".join(f'<span style="display:inline-block;width:3.6mm;height:3.6mm;border-radius:50%;margin-right:1.3mm;background:{G if j < n else "#fff"};border:0.6pt solid {G}"></span>' for j in range(10))
        dots += f'<div style="display:grid;grid-template-columns:11mm 1fr;align-items:center;margin-bottom:2.6mm"><span style="font-size:8.5pt;color:#3d4643">{c["dash"]["months"][i]}</span><span>{ds}</span></div>'
    return f'''<section class="page"><div class="col">{H(c,4)}
<div class="fig" style="font-size:{'92pt' if c['lang']=='ko' else '100pt'};margin-top:13mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:160mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:155mm">{d["body"]}</p>
<div class="t9" style="margin-top:10mm;margin-bottom:3mm">{d["lang_title"]}</div>
<div style="display:flex;gap:5mm;align-items:flex-end">{cols}<div style="margin-left:4mm;align-self:flex-start">{leg}</div></div>
<div class="t9" style="margin-top:10mm;margin-bottom:3mm">{d["tour_title"]}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:10mm">{dots}</div>
</div>{foot(c, 6)}</section>'''

def gap(c):
    d = c["gap"]
    empty = {1, 5, 7, 10, 14, 16, 20, 23}
    cells = "".join(
        f'<div style="width:24mm;height:12mm;border:0.7pt dashed {NOD};display:flex;align-items:center;justify-content:center;font-size:7.5pt;color:{MUTE}">{d["grid_empty"]}</div>' if i in empty else f'<div>{barcode(i + 3)}</div>'
        for i in range(24))
    months = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.5mm"><div style="width:11mm;height:{h*0.5}mm;background:{G if i>1 else "#b7cbc3"}"></div><div style="font-size:8.5pt;color:#3d4643">{m}</div></div>' for i, (m, h) in enumerate(zip(c["dash"]["months"], NODATA_H)))
    return f'''<section class="page"><div class="col">{H(c,5)}
<div class="fig" style="font-size:{'84pt' if c['lang']=='ko' else '74pt'};margin-top:12mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:160mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:155mm">{d["body"]}</p>
<div class="t9" style="margin-top:9mm;margin-bottom:4mm">{d["grid_title"]}</div>
<div style="display:grid;grid-template-columns:repeat(6,24mm);column-gap:5.6mm;row-gap:4mm">{cells}</div>
<div style="display:grid;grid-template-columns:62mm 1fr;column-gap:10mm;margin-top:11mm;align-items:end">
 <div><div class="t9" style="margin-bottom:3mm">{d["month_title"]}</div><div style="display:flex;gap:4mm;align-items:flex-end;border-bottom:0.6pt solid {LINE}">{months}</div></div>
 <div><div class="t9">{d["search_lead"]}</div><div style="font-size:13pt;font-weight:600;color:{DEEP};margin-top:2mm;line-height:1.45">{d["search"]}</div></div>
</div>
</div>{foot(c, 7)}</section>'''

def verdict(c):
    d = c["verdict"]
    seg = "".join(f'<div style="height:{w}%;background:{V[k]};color:#fff;font-size:8.5pt;font-weight:700;padding:3mm 4mm;letter-spacing:0.02em">{ {"HI": "HALAL INGR."}.get(k, k)}</div>' for k, w in VS)
    def bar(parts):
        out = "".join(f'<div style="flex:0 0 {w}%;background:{V[k]};color:#fff;font-size:7.5pt;font-weight:700;padding:2mm">{k if (w >= 10 and k not in ("HI","NA")) else ""}</div>' for k, w in parts)
        return f'<div style="display:flex;height:13mm;width:132mm">{out}</div>'
    leg = '<div style="display:flex;gap:4mm;margin-top:2.5mm;font-size:8pt;color:#3d4643">' + "".join(f'<span><span class="sw" style="background:{V[k]}"></span>{n}</span>' for k, n in [("HALAL", "HALAL"), ("HI", "HALAL INGREDIENTS"), ("NA", d["na"])]) + '</div>'
    return f'''<section class="page">
<div style="position:absolute;right:0;top:0;width:40mm;height:297mm;display:flex;flex-direction:column">{seg}</div>
<div class="col" style="width:132mm">{H(c,6)}
<div class="fig" style="font-size:100pt;margin-top:13mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;font-size:20pt">{d["title"]}</h2>
<p class="p" style="margin-top:4mm">{d["body"]}</p>
<div class="t9" style="margin-top:10mm;margin-bottom:2mm">{d["row_scan"]}</div>{bar([("HARAM",40),("MASHBOOH",40),("HALAL",15),("HI",5)])}
<div class="t9" style="margin-top:5mm;margin-bottom:2mm">{d["row_buy"]}</div>{bar([("HARAM",10),("MASHBOOH",45),("HALAL",30),("HI",5),("NA",10)])}
{leg}
<div class="fine" style="margin-top:8mm">{d["note"]}</div>
</div>{foot(c, 8)}</section>'''

def act(c):
    d = c["act"]
    def mark(n):
        return f'<span style="display:inline-flex;width:5.2mm;height:5.2mm;border-radius:50%;background:{G};color:#fff;font-size:8pt;font-weight:700;align-items:center;justify-content:center">{n}</span>'
    pins = {1: [4], 2: [1, 2], 4: [3]}
    rows = "".join(f'<div style="display:grid;grid-template-columns:22mm 1fr 14mm;border-top:{"0" if i==0 else "0.5pt solid #555"}"><div style="background:#eef1ef;padding:2.2mm 2.5mm;font-size:8.6pt;font-weight:600;border-right:0.5pt solid #555">{k}</div><div style="padding:2.2mm 3mm;font-size:8.6pt;line-height:1.6">{v}</div><div style="padding-top:2mm;text-align:right;padding-right:1mm">{"".join(mark(n)+" " for n in pins.get(i, []))}</div></div>' for i, (k, v) in enumerate(d["label"]))
    items = "".join(f'<div style="display:grid;grid-template-columns:8mm 1fr"><div>{mark(i+1)}</div><div><div style="font-size:11pt;font-weight:700;color:{DEEP};line-height:1.35">{t}</div><div style="font-size:9.3pt;line-height:1.62;color:#3d4643;margin-top:1.5mm">{x}</div></div></div>' for i, (t, x) in enumerate(d["items"]))
    return f'''<section class="page"><div class="col">{H(c,7)}
<h2 style="margin-top:14mm;font-size:24pt;max-width:165mm">{d["title"]}</h2>
<div style="margin-top:12mm;border:0.9pt solid {INK}">{rows}</div>
<div class="fine" style="margin-top:2mm">{d["label_cap"]}</div>
<div style="margin-top:12mm;display:grid;grid-template-columns:1fr 1fr;column-gap:10mm;row-gap:9mm">{items}</div>
</div>{foot(c, 9)}</section>'''

def custom(c):
    d = c["custom"]
    units = "".join(f'<div style="display:grid;grid-template-columns:44mm 1fr;padding:3mm 0;border-top:0.6pt solid {LINE}"><div style="font-size:11pt;font-weight:700;color:{DEEP}">{t}</div><div style="font-size:9.6pt;line-height:1.55;color:#2c3230">{x}</div></div>' for t, x in d["units"])
    notes = "".join(f'<div style="display:grid;grid-template-columns:20mm 1fr;border-top:{"0" if i==0 else "0.5pt solid #555"}"><div style="background:#eef1ef;padding:2mm 2.5mm;font-size:8.2pt;font-weight:600;border-right:0.5pt solid #555">{k}</div><div style="padding:2mm 3mm;font-size:8.2pt;line-height:1.55">{v}</div></div>' for i, (k, v) in enumerate(d["notes"]))
    return f'''<section class="page"><div class="col">{H(c,8)}
<h2 style="margin-top:13mm;font-size:24pt;max-width:165mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:155mm">{d["body"]}</p>
<div style="margin-top:7mm">{units}<div style="border-top:0.6pt solid {LINE}"></div></div>
<div class="t9" style="margin-top:8mm;margin-bottom:2mm">{d["notes_title"]}</div>
<div style="border:0.9pt solid {INK}">{notes}</div>
<div style="margin-top:3.5mm;font-size:10pt;font-weight:600;color:{DEEP}">{d["cite"]}</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:72mm;background:{DEEP};color:#fff;overflow:hidden">
 <div style="position:absolute;width:120mm;height:120mm;border-radius:50%;right:-56mm;bottom:-54mm;background:{G}"></div>
 <div style="position:absolute;width:120mm;height:120mm;border-radius:50%;right:-72mm;bottom:-34mm;border:0.8pt solid {MINT}"></div>
 <div style="position:absolute;left:20mm;top:13mm;width:130mm">
  <div style="font-size:11pt;font-weight:600;color:{MINT}">{d["cta_title"]}</div>
  <div style="font-size:10pt;color:#d2e0da;margin-top:2.5mm;line-height:1.55">{d["cta_body"]}</div>
  <div style="font-size:26pt;font-weight:800;margin-top:7mm;letter-spacing:-0.02em">{d["email"]}</div>
  <div style="font-size:12pt;color:{MINT};margin-top:2mm;font-weight:600">{d["site"]}</div>
 </div>
 {foot(c, 10, "#86a89b")}
</div></section>'''

def build(c):
    pages = [cover(c), summary(c), dash(c), rank(c), rise(c), who(c), gap(c), verdict(c), act(c), custom(c)]
    return f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{c["lang"]}">' + "".join(pages) + "</body></html>"

if __name__ == "__main__":
    out = HERE / "out3"; out.mkdir(exist_ok=True)
    for c in (KR, EN):
        h = out / c["file"].replace(".pdf", ".html")
        h.write_text(build(c), encoding="utf-8")
        asyncio.run(B.render(h, out / c["file"]))
        print("built", c["file"])
    print("ranks", RANKS); print("lang", LANGMIX); print("dots", TOUR_DOTS, "nh", NH_H, "nodata", NODATA_H, "act", ACT_H, "scan", SCAN_H, "per", PER_H, "tour", TOUR_H)
