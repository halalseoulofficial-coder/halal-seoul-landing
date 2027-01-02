# -*- coding: utf-8 -*-
"""Vol.1 monthly report, typographic pass: one type scale, one spacing scale, balanced line breaks,
graphics anchored to the page foot so no page ends in a blank third."""
import asyncio
from pathlib import Path
import build2 as B
import build3 as T
import os
KR, EN = T.KR, T.EN

V, G, DEEP, MINT, INK, NOD = B.V, B.G, B.DEEP, B.MINT, B.INK, B.NOD
LINE = "#d3dad7"; TXT = "#252b29"; SUB = "#46514d"; NOTE = "#5a6561"
HERE = Path(__file__).parent
VS = B.VERDICT_STRIP

# type scale (pt): 8.4 note / 9 label / 10.2 small body / 11 body / 13 lead-in / 21 headline / 27 page title / 66 figure
CSS = B.ff() + f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ font-family: 'PW', sans-serif; color: {TXT}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body.ko {{ word-break: keep-all; line-break: strict; }}
.page {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; }}
.page:last-child {{ page-break-after: auto; }}
.col {{ position: absolute; left: 22mm; top: 16mm; width: 166mm; height: 252mm; display: flex; flex-direction: column; }}
.push {{ margin-top: auto; }}
.rh {{ font-size: 8.5pt; font-weight: 600; color: {G}; }}
.foot {{ position: absolute; left: 22mm; bottom: 11mm; font-size: 8pt; color: #6b7571; }}
.fig {{ font-size: 66pt; font-weight: 800; color: {G}; letter-spacing: -0.035em; line-height: 1; margin-top: 13mm; }}
.figcap {{ font-size: 10pt; color: {SUB}; margin-top: 3.5mm; line-height: 1.45; }}
h2 {{ font-size: 21pt; line-height: 1.42; font-weight: 700; color: {DEEP}; letter-spacing: -0.02em; margin-top: 11mm; max-width: 150mm; text-wrap: balance; }}
body.en h2 {{ line-height: 1.28; letter-spacing: -0.015em; }}
.lead {{ font-size: 11pt; line-height: 1.82; color: {TXT}; margin-top: 5mm; max-width: 134mm; text-wrap: pretty; }}
body.en .lead {{ line-height: 1.62; max-width: 138mm; }}
.lab {{ font-size: 9pt; font-weight: 600; color: #3c4743; margin-bottom: 3.5mm; }}
.note {{ font-size: 8.4pt; line-height: 1.6; color: {NOTE}; max-width: 150mm; text-wrap: pretty; }}
.sw {{ display: inline-block; width: 2.8mm; height: 2.8mm; vertical-align: -0.2mm; margin-right: 1.6mm; }}
u.m {{ text-decoration: none; border-bottom: 1.6pt solid {V['MASHBOOH']}; }}
u.h {{ text-decoration: none; border-bottom: 1.6pt solid {V['HI']}; }}
.kv {{ display: grid; grid-template-columns: 30mm 1fr; border-top: 0.5pt solid #5c6461; }}
.kv:first-child {{ border-top: 0; }}
.kv > div:first-child {{ background: #eef1ef; padding: 2.4mm 3mm; font-size: 8.8pt; font-weight: 600; border-right: 0.5pt solid #5c6461; }}
.kv > div:last-child {{ padding: 2.4mm 3.5mm; font-size: 8.8pt; line-height: 1.6; }}
"""

def foot(c, n, color="#6b7571"):
    return f'<div class="foot" style="color:{color}">{c["footer"]} · {n}</div>'

def head(c, i, d):
    cap = f'<div class="figcap">{d["cap"]}</div>' if d.get("cap") else ""
    return f'<div class="rh">{c["heads"][i]}</div><div class="fig">{d["big"]}</div>{cap}<h2>{d["title"]}</h2><p class="lead">{d["body"]}</p>'

def cover(c):
    cv = c["cover"]
    stats = "".join(f'<div><div style="font-size:24pt;font-weight:800;letter-spacing:-0.03em">{n}</div><div style="font-size:9.5pt;color:#c4d6cf;margin-top:2mm">{l}</div></div>' for n, l in cv["stats"])
    return f'''<section class="page" style="background:{DEEP};color:#fff">
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-64mm;top:54mm;background:{G}"></div>
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-84mm;top:32mm;border:0.8pt solid {MINT}"></div>
<div style="position:absolute;width:8mm;height:8mm;border-radius:50%;right:50mm;top:66mm;background:{MINT}"></div>
<div style="position:absolute;left:22mm;top:20mm;width:150mm">
 <img src="data:image/png;base64,{B.LOGO_W}" style="height:12mm">
 <div style="margin-top:46mm;font-size:10pt;color:{MINT};font-weight:500">{cv["issue"]}</div>
 <div style="margin-top:4mm;font-size:36pt;line-height:1.1;font-weight:800;letter-spacing:-0.03em;position:relative">{cv["title_en"]}</div>
 <div style="margin-top:5mm;font-size:15pt;font-weight:600;color:{MINT};position:relative">{cv["title_local"]}</div>
 <div style="margin-top:12mm;font-size:13pt;line-height:1.5;color:#eef4f1;position:relative;max-width:110mm">{cv["sub"]}</div>
 <div style="margin-top:4mm;font-size:11pt;font-weight:600;line-height:1.6;color:{MINT};position:relative">{cv["period"]}</div>
</div>
<div style="position:absolute;left:22mm;right:22mm;bottom:30mm;display:grid;grid-template-columns:1.15fr 0.95fr 1fr;column-gap:6mm">{stats}</div>
{foot(c, 1, "#8fb0a3")}
{B.strip(VS, "5mm", "position:absolute;left:0;right:0;bottom:0")}
</section>'''

def summary(c):
    s = c["summary"]
    tint = {"HARAM": V["HARAM"], "G": DEEP, "NA": DEEP}
    items = "".join(f'<div><div style="font-size:17pt;font-weight:800;color:{tint[k]};letter-spacing:-0.02em;line-height:1.25">{a}</div><div style="font-size:10.6pt;line-height:1.78;margin-top:3mm;color:{TXT};text-wrap:balance">{b}</div></div>' for a, b, k in s["items"])
    base = "".join(f'<div><div style="font-size:17pt;font-weight:800;color:{G};letter-spacing:-0.02em">{n}</div><div style="font-size:9pt;color:{SUB};margin-top:1.5mm">{l}</div></div>' for n, l in s["baseline"])
    return f'''<section class="page"><div class="col"><div class="rh">{c["heads"][0]}</div>
<h2 style="font-size:27pt;line-height:1.36;margin-top:24mm;max-width:160mm">{s["title"]}</h2>
<div style="margin-top:18mm;display:grid;grid-template-columns:1fr 1fr;column-gap:14mm;row-gap:14mm">{items}</div>
<div class="push"><div class="lab">{s["baseline_t"]}</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);column-gap:6mm;border-top:0.8pt solid {G};padding-top:4mm">{base}</div></div>
</div>{foot(c, 2)}{B.strip(VS, "5mm", "position:absolute;left:0;right:0;bottom:0")}</section>'''

def dash(c):
    d = c["dash"]
    series = [T.ACT_H, T.SCAN_H, T.PER_H, T.NODATA_H, T.TOUR_H, T.NH_H]
    rows = ""
    n = len(d["months"]); bw = min(9, round((46 - 2.4 * (n - 1)) / n, 2))
    rev = getattr(T.D, "REVISION_IDX", 3)
    for idx, ((name, words), hs) in enumerate(zip(d["rows"], series)):
        bars = ""
        for i, h in enumerate(hs):
            st = f"width:{bw}mm;height:{h}%;background:{G}"
            if idx == 5 and i >= rev:
                st = f"width:{bw}mm;height:{h}%;background:repeating-linear-gradient(135deg,{G} 0 1.1mm,#fff 1.1mm 1.9mm);outline:0.5pt solid {G};outline-offset:-0.5pt"
            bars += f'<div style="{st}"></div>'
        rows += f'''<div style="display:grid;grid-template-columns:40mm 46mm 1fr;column-gap:7mm;align-items:center;padding:4.2mm 0;border-top:0.5pt solid {LINE}">
<div style="font-size:10.6pt;font-weight:700;color:{DEEP};line-height:1.35">{name}</div>
<div style="display:flex;align-items:flex-end;gap:2.4mm;height:15mm">{bars}</div>
<div style="font-size:10pt;line-height:1.62;color:{TXT};text-wrap:pretty">{words}</div></div>'''
    ml = "".join(f'<div style="width:{bw}mm;text-align:center">{m}</div>' for m in d["months"])
    return f'''<section class="page"><div class="col"><div class="rh">{c["heads"][1]}</div>
<h2 style="font-size:27pt;line-height:1.36;margin-top:24mm">{d["title"]}</h2>
<p class="lead">{d["body"]}</p>
<div style="margin-top:12mm">
<div style="display:grid;grid-template-columns:40mm 46mm 1fr;column-gap:7mm;font-size:8.6pt;color:{SUB};padding-bottom:2mm"><div></div><div style="display:flex;gap:2.4mm">{ml}</div><div></div></div>
{rows}<div style="border-top:0.5pt solid {LINE}"></div>
<div class="note" style="margin-top:4mm">{d["note"]}</div></div>
</div>{foot(c, 3)}</section>'''

def rank(c):
    D = T.D
    d = c["rank"]
    keys = ["snack", "noodle", "drink", "meal", "chocolate", "bakery"]
    share = {k: [100 * D.FIXED_CAT_USERS[k][i] / D.MONTH_SCAN_USERS[i] for i in (0, -1)] for k in keys}
    W, Hh = 166, 80
    xa, xb = 44, 112
    top = 40.0
    y = lambda v: 4 + (Hh - 8) * (1 - round(v) / top)
    def spread(pos, gap=4.6):
        order = sorted(pos, key=lambda k: pos[k]); out = {}; last = -99
        for k in order:
            v = max(pos[k], last + gap); out[k] = v; last = v
        return out
    la = spread({k: y(share[k][0]) for k in keys}); lb = spread({k: y(share[k][1]) for k in keys})
    hl = {"bakery": V["HARAM"], "chocolate": V["HALAL"]}
    svg = f'<text x="{xa}" y="2.4" font-size="3" fill="{SUB}" text-anchor="middle">{c["dash"]["months"][0]}</text><text x="{xb}" y="2.4" font-size="3" fill="{SUB}" text-anchor="middle">{c["dash"]["months"][-1]}</text>'
    svg += f'<line x1="{xa}" y1="4" x2="{xa}" y2="{Hh-2}" stroke="{LINE}" stroke-width="0.3"/><line x1="{xb}" y1="4" x2="{xb}" y2="{Hh-2}" stroke="{LINE}" stroke-width="0.3"/>'
    for k in sorted(keys, key=lambda k: k in hl):
        on = k in hl; col = hl.get(k, "#bcc6c2"); name, mult = d["cats"][k]
        svg += f'<line x1="{xa}" y1="{y(share[k][0])}" x2="{xb}" y2="{y(share[k][1])}" stroke="{col}" stroke-width="{1.3 if on else 0.6}"/>'
        svg += f'<circle cx="{xa}" cy="{y(share[k][0])}" r="{1.6 if on else 1.1}" fill="{col}"/><circle cx="{xb}" cy="{y(share[k][1])}" r="{1.6 if on else 1.1}" fill="{col}"/>'
        tc = col if on else "#4d5753"; fw = 700 if on else 500
        svg += f'<text x="{xa-4}" y="{la[k]+1.1}" font-size="3.2" text-anchor="end" fill="{tc}" font-weight="{fw}">{name}</text>'
        svg += f'<text x="{xb+4}" y="{lb[k]+1.1}" font-size="3.2" fill="{tc}" font-weight="{fw}">{name}<tspan fill="{col if on else SUB}" font-weight="{fw}" dx="2.5">{mult}</tspan></text>'
    chart = f'<svg viewBox="0 0 {W} {Hh}" width="{W}mm" height="{Hh}mm" style="font-family:PW;overflow:visible">{svg}</svg>'
    con = "".join(f'<div><div style="font-size:11.5pt;font-weight:700;color:{DEEP}">{a}</div><div style="font-size:11.5pt;color:{V[k]};font-weight:700;margin-top:1mm">{b}</div></div>' for a, b, k in d["contrast"])
    return f'''<section class="page"><div class="col">{head(c, 2, d)}
<div class="push" style="padding-top:8mm"><div class="lab">{d["chart_title"]}</div><div>{chart}</div>
<div style="border-top:0.8pt solid {G};margin-top:6mm;padding-top:4mm">
<div class="lab">{d["contrast_title"]}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:12mm">{con}</div>
<p style="font-size:10pt;line-height:1.7;margin-top:3.5mm;max-width:150mm;text-wrap:pretty">{d["contrast_note"]}</p></div></div>
</div>{foot(c, 4)}</section>'''

def rise(c):
    d = c["rise"]
    track = 74
    rows = ""
    for name, words, mult in d["items"]:
        L = track * (T.qstep(mult, 0.25) - 1) / 2
        rows += f'''<div style="display:grid;grid-template-columns:54mm {track+8}mm 1fr;align-items:center;padding:3.6mm 0;border-top:0.5pt solid {LINE}">
<div style="font-size:10.6pt;font-weight:600;color:{DEEP}">{name}</div>
<div style="position:relative;height:6mm"><div style="position:absolute;left:0;top:2mm;width:2.2mm;height:2.2mm;border-radius:50%;border:0.8pt solid {G};background:#fff"></div>
<div style="position:absolute;left:2.2mm;top:2.8mm;width:{L}mm;height:0.75mm;background:{G}"></div>
<div style="position:absolute;left:{L+1.4}mm;top:1.35mm;border-left:3mm solid {G};border-top:1.8mm solid transparent;border-bottom:1.8mm solid transparent"></div></div>
<div style="font-size:10.2pt;color:{G};font-weight:700">{words}</div></div>'''
    axis = f'<div style="display:grid;grid-template-columns:54mm {track+8}mm 1fr;font-size:8.6pt;color:{SUB};padding-bottom:2mm"><div></div><div style="display:flex;justify-content:space-between"><span>{d["axis_l"]}</span><span>{d["axis_r"]}</span></div><div></div></div>'
    return f'''<section class="page"><div class="col">{head(c, 3, d)}
<div class="push">{axis}{rows}<div style="border-top:0.5pt solid {LINE}"></div>
<p style="margin-top:9mm;font-size:13pt;font-weight:600;line-height:1.6;color:{G};max-width:140mm;text-wrap:balance">{d["takeaway"]}</p></div>
</div>{foot(c, 5)}</section>'''

def who(c):
    d = c["who"]
    shade = {"en": G, "ru": "#5b8678", "uz": "#94b4a8", "id": V["HI"], "other": "#e1e8e5"}
    cols = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2.2mm"><div style="width:22mm;height:56mm;display:flex;flex-direction:column">{"".join(f"<div style=\'height:{v}%;background:{shade[k]}\'></div>" for k, v in reversed(mix))}</div><div style="font-size:8.8pt;color:{SUB}">{c["dash"]["months"][i]}</div></div>' for i, mix in enumerate(T.LANGMIX))
    leg = "".join(f'<div style="font-size:9pt;color:{TXT};margin-bottom:2mm"><span class="sw" style="background:{shade[k]};{"outline:0.4pt solid #b9c4bf;" if k=="other" else ""}"></span>{n}</div>' for k, n in d["langs"])
    dots = ""
    for i, n in enumerate(T.TOUR_DOTS):
        ds = "".join(f'<span style="display:inline-block;width:3.4mm;height:3.4mm;border-radius:50%;margin-right:1.2mm;background:{G if j < n else "#fff"};border:0.6pt solid {G}"></span>' for j in range(10))
        dots += f'<div style="display:flex;align-items:center;gap:3mm"><span style="font-size:8.8pt;color:{SUB};width:8mm">{c["dash"]["months"][i]}</span><span>{ds}</span></div>'
    return f'''<section class="page"><div class="col">{head(c, 4, d)}
<div class="push"><div class="lab">{d["lang_title"]}</div>
<div style="display:flex;gap:5mm;align-items:flex-end">{cols}<div style="margin-left:5mm;align-self:flex-start">{leg}</div></div>
<div style="border-top:0.8pt solid {G};margin-top:8mm;padding-top:4mm"><div class="lab">{d["tour_title"]}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;row-gap:3mm;column-gap:8mm">{dots}</div></div></div>
</div>{foot(c, 6)}</section>'''

def gap(c):
    d = c["gap"]
    empty = set(d.get("grid_empty_idx", [1, 5, 7, 10, 14, 16, 20, 23]))
    n = len(c["dash"]["months"]); mw = min(10, round((58 - 3 * (n - 1)) / n, 2))
    cells = "".join(
        f'<div style="width:23.5mm;height:12mm;border:0.7pt dashed {NOD};display:flex;align-items:center;justify-content:center;font-size:7.8pt;color:{NOTE}">{d["grid_empty"]}</div>' if i in empty else f'<div>{B.barcode(i + 3, 23.5, 12)}</div>'
        for i in range(24))
    months = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.8mm"><div style="width:{mw}mm;height:{h*0.48}mm;background:{G if i>1 else "#b7cbc3"}"></div><div style="font-size:8.8pt;color:{SUB}">{m}</div></div>' for i, (m, h) in enumerate(zip(c["dash"]["months"], T.NODATA_H)))
    return f'''<section class="page"><div class="col">{head(c, 5, d)}
<div class="push"><div class="lab">{d["grid_title"]}</div>
<div style="display:grid;grid-template-columns:repeat(6,23.5mm);column-gap:4.9mm;row-gap:4mm">{cells}</div>
<div style="display:grid;grid-template-columns:58mm 1fr;column-gap:12mm;margin-top:9mm;padding-top:4mm;border-top:0.8pt solid {G};align-items:end">
 <div><div class="lab">{d["month_title"]}</div><div style="display:flex;gap:3mm;align-items:flex-end">{months}</div></div>
 <div><div class="lab">{d["search_lead"]}</div><div style="font-size:12.5pt;font-weight:600;color:{DEEP};line-height:1.55;text-wrap:balance">{d["search"]}</div></div>
</div></div>
</div>{foot(c, 7)}</section>'''

def vbar(counts, step=10):
    """Cumulative verdict counts -> bar widths rounded to `step`% (largest remainder, sums to 100)."""
    if not counts:
        return None
    keys = [("HARAM", "haram"), ("MASHBOOH", "mashbooh"), ("HALAL", "halal"), ("HI", "hi"), ("NA", "unknown")]
    tot = sum(counts.values()); raw = [(k, 100 * counts.get(s, 0) / tot / step) for k, s in keys]
    base = {k: int(v) for k, v in raw}; left = 100 // step - sum(base.values())
    for k, v in sorted(raw, key=lambda kv: -(kv[1] - int(kv[1])))[:left]:
        base[k] += 1
    return [(k, base[k] * step) for k, _ in keys if base[k]]

def verdict(c):
    d = c["verdict"]
    seg = "".join(f'<div style="height:{w}%;background:{V[k]};color:#fff;font-size:8.4pt;font-weight:700;padding:3.5mm 4mm;letter-spacing:0.02em">{ {"HI": "HALAL INGR."}.get(k, k)}</div>' for k, w in VS)
    def bar(parts):
        out = "".join(f'<div style="flex:0 0 {w}%;background:{V[k]};color:#fff;font-size:7.6pt;font-weight:700;padding:2.2mm">{k if (w >= 10 and k not in ("HI","NA")) else ""}</div>' for k, w in parts)
        return f'<div style="display:flex;height:13mm;width:128mm">{out}</div>'
    leg = f'<div style="display:flex;gap:5mm;margin-top:3mm;font-size:8.6pt;color:{SUB}">' + "".join(f'<span><span class="sw" style="background:{V[k]}"></span>{n}</span>' for k, n in [("HALAL", "HALAL"), ("HI", "HALAL INGREDIENTS"), ("NA", d["na"])]) + '</div>'
    return f'''<section class="page">
<div style="position:absolute;right:0;top:0;width:38mm;height:297mm;display:flex;flex-direction:column">{seg}</div>
<div class="col" style="width:128mm">{head(c, 6, d)}
<div class="push"><div class="lab">{d["row_scan"]}</div>{bar(vbar(getattr(T.D, "CUM_SCAN_VERDICT", None)) or [("HARAM",40),("MASHBOOH",40),("HALAL",15),("HI",5)])}
<div class="lab" style="margin-top:6mm">{d["row_buy"]}</div>{bar(vbar(getattr(T.D, "CUM_BUY_VERDICT", None)) or [("HARAM",10),("MASHBOOH",45),("HALAL",30),("HI",5),("NA",10)])}
{leg}<div class="note" style="margin-top:7mm">{d["note"]}</div></div>
</div>{foot(c, 8)}</section>'''

def act(c):
    d = c["act"]
    def mark(n):
        return f'<span style="display:inline-flex;width:5.4mm;height:5.4mm;border-radius:50%;background:{G};color:#fff;font-size:8.2pt;font-weight:700;align-items:center;justify-content:center">{n}</span>'
    pins = {1: [4], 2: [1, 2], 4: [3]}
    rows = "".join(f'<div style="display:grid;grid-template-columns:22mm 1fr 14mm;border-top:{"0" if i==0 else "0.5pt solid #5c6461"}"><div style="background:#eef1ef;padding:2.4mm 2.6mm;font-size:8.8pt;font-weight:600;border-right:0.5pt solid #5c6461">{k}</div><div style="padding:2.4mm 3mm;font-size:8.8pt;line-height:1.65">{v}</div><div style="padding-top:2.1mm;text-align:right;padding-right:1.2mm">{"".join(mark(n)+" " for n in pins.get(i, []))}</div></div>' for i, (k, v) in enumerate(d["label"]))
    items = "".join(f'<div style="display:grid;grid-template-columns:8.5mm 1fr"><div>{mark(i+1)}</div><div><div style="font-size:11.2pt;font-weight:700;color:{DEEP};line-height:1.4">{t}</div><div style="font-size:10pt;line-height:1.72;color:{TXT};margin-top:2mm;text-wrap:pretty">{x}</div></div></div>' for i, (t, x) in enumerate(d["items"]))
    return f'''<section class="page"><div class="col"><div class="rh">{c["heads"][7]}</div>
<h2 style="font-size:27pt;line-height:1.36;margin-top:24mm;max-width:160mm">{d["title"]}</h2>
<div style="margin-top:12mm;border:0.9pt solid {INK}">{rows}</div>
<div class="note" style="margin-top:2.5mm">{d["label_cap"]}</div>
<div class="push" style="display:grid;grid-template-columns:1fr 1fr;column-gap:11mm;row-gap:10mm">{items}</div>
</div>{foot(c, 9)}</section>'''

def sample(c):
    d = c["sample"]
    vname = {"HI": "HALAL INGREDIENTS"}
    mine = [20, 45, 70, 100]; avg = [25, 45, 60, 75]
    bars = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.4mm"><div style="position:relative;width:9mm;height:22mm;display:flex;align-items:flex-end"><div style="width:100%;height:{m}%;background:{G}"></div><div style="position:absolute;left:-1.5mm;right:-1.5mm;bottom:{a}%;border-top:0.7pt dashed {V["MASHBOOH"]}"></div></div><div style="font-size:7.6pt;color:{SUB}">{mo}</div></div>' for m, a, mo in zip(mine, avg, c["dash"]["months"]))
    prods = "".join(f'<div style="display:grid;grid-template-columns:34mm 34mm 1fr;padding:2.2mm 0;border-top:0.5pt solid {LINE};font-size:8.6pt;align-items:baseline"><span style="font-weight:600;color:{DEEP}">{n}</span><span style="font-weight:700;color:{V[k]};font-size:8pt">{vname.get(k,k)}</span><span style="color:{TXT}">{r}</span></div>' for n, k, r in d["products"])
    sug = "".join(f'<div style="font-size:8.6pt;line-height:1.55;padding-left:3mm;text-indent:-3mm;margin-top:1.2mm">· {t}</div>' for t in d["s4_items"])
    sheet = f'''<div style="background:#fff;border:0.6pt solid #b9c4bf;padding:9mm 10mm;width:150mm">
 <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.2pt solid {DEEP};padding-bottom:3mm">
  <span style="font-size:13pt;font-weight:800;color:{DEEP}">{d["brand"]}</span><span style="font-size:8.4pt;color:{SUB}">{d["issue"]}</span></div>
 <div style="display:grid;grid-template-columns:52mm 1fr;column-gap:8mm;margin-top:5mm;align-items:end">
  <div><div style="font-size:9pt;font-weight:700;color:{DEEP};margin-bottom:2.5mm">{d["s1"]}</div><div style="display:flex;gap:3mm;align-items:flex-end">{bars}</div></div>
  <div style="font-size:8.8pt;line-height:1.6;color:{TXT}">{d["s1_note"]}<div style="font-size:7.8pt;color:{SUB};margin-top:2mm"><span style="display:inline-block;width:5mm;border-top:0.7pt dashed {V["MASHBOOH"]};vertical-align:middle;margin-right:1.5mm"></span>{d["s1_avg"]}</div></div>
 </div>
 <div style="font-size:9pt;font-weight:700;color:{DEEP};margin-top:6mm;margin-bottom:1mm">{d["s2"]}</div>{prods}
 <div style="display:grid;grid-template-columns:1fr 1fr;column-gap:8mm;margin-top:5mm;border-top:0.5pt solid {LINE};padding-top:3.5mm">
  <div><div style="font-size:9pt;font-weight:700;color:{DEEP}">{d["s3"]}</div><div style="font-size:8.6pt;line-height:1.55;margin-top:1.5mm">{d["s3_body"]}</div></div>
  <div><div style="font-size:9pt;font-weight:700;color:{DEEP}">{d["s4"]}</div>{sug}</div>
 </div>
</div>'''
    return f'''<section class="page"><div class="col" style="height:70mm"><div class="rh">{c["heads"][9]}</div>
<h2 style="font-size:27pt;line-height:1.36;margin-top:20mm">{d["title"]}</h2>
<p class="lead">{d["body"]}</p></div>
<div style="position:absolute;left:0;right:0;top:100mm;height:170mm;background:#e9eeec;display:flex;flex-direction:column;align-items:center;justify-content:center">
{sheet}
<div class="note" style="margin-top:4mm;width:150mm">{d["disclaimer"]}</div></div>
{foot(c, 10)}</section>'''

def custom(c):
    d = c["custom"]
    units = "".join(f'<div style="display:grid;grid-template-columns:42mm 1fr;padding:3.2mm 0;border-top:0.5pt solid {LINE}"><div style="font-size:11pt;font-weight:700;color:{DEEP}">{t}</div><div style="font-size:10pt;line-height:1.6">{x}</div></div>' for t, x in d["units"])
    notes = "".join(f'<div class="kv"><div>{k}</div><div>{v}</div></div>' for k, v in d["notes"])
    return f'''<section class="page"><div class="col" style="height:190mm"><div class="rh">{c["heads"][8]}</div>
<h2 style="font-size:24pt;line-height:1.38;margin-top:14mm;max-width:160mm">{d["title"]}</h2>
<p class="lead">{d["body"]}</p>
<div style="margin-top:7mm">{units}<div style="border-top:0.5pt solid {LINE}"></div></div>
<div class="push"><div class="lab">{d["notes_title"]}</div>
<div style="border:0.9pt solid {INK}">{notes}</div>
<div style="margin-top:4mm;font-size:8.8pt;color:{SUB}">{d["cite_lead"]}</div>
<div style="margin-top:1.2mm;font-size:11pt;font-weight:700;color:{DEEP}">{d["cite"]}</div></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:70mm;background:{DEEP};color:#fff;overflow:hidden">
 <div style="position:absolute;width:120mm;height:120mm;border-radius:50%;right:-56mm;bottom:-54mm;background:{G}"></div>
 <div style="position:absolute;width:120mm;height:120mm;border-radius:50%;right:-72mm;bottom:-34mm;border:0.8pt solid {MINT}"></div>
 <div style="position:absolute;left:22mm;top:10mm;width:125mm">
  <div style="font-size:11pt;font-weight:600;color:{MINT}">{d["cta_title"]}</div>
  <div style="font-size:10.2pt;color:#dbe6e1;margin-top:2.5mm;line-height:1.6">{d["cta_body"]}</div>
  <div style="font-size:24pt;font-weight:800;margin-top:5mm;letter-spacing:-0.02em">{d["email"]}</div>
  <div style="font-size:12pt;color:{MINT};margin-top:2mm;font-weight:600">{d["site"]}</div>
 </div>
 {foot(c, 10, "#8fb0a3")}
</div></section>'''

def build(c):
    pages = [cover(c), summary(c), dash(c), rank(c), rise(c), who(c), gap(c), verdict(c), act(c), custom(c)]
    return f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{c["lang"]}">' + "".join(pages) + "</body></html>"

if __name__ == "__main__":
    out = Path(os.environ.get("REPORT_OUT", str(HERE / "out"))); out.mkdir(exist_ok=True)
    for c in (KR, EN):
        h = out / c["file"].replace(".pdf", ".html")
        h.write_text(build(c), encoding="utf-8")
        asyncio.run(B.render(h, out / c["file"]))
        print("built", c["file"])
