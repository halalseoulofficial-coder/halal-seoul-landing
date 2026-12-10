# -*- coding: utf-8 -*-
"""v2 design: 'reading the label'. One hero graphic per page, verdict strip as signature."""
import base64, asyncio, random
from pathlib import Path
import os
V = {"HARAM": "#B42318", "MASHBOOH": "#8A5A00", "HI": "#3F6B12", "HALAL": "#11683A", "NA": "#B9C2BE"}

HERE = Path(__file__).parent
LOGO_W = base64.b64encode((HERE / "logo_white.png").read_bytes()).decode()
LOGO_G = base64.b64encode((HERE / "logo_green.png").read_bytes()).decode()
FONT = os.environ.get("REPORT_FONT_DIR", "/home/claude/fonts_dl/package/dist/web/static/woff2")

G = "#1E4C40"; DEEP = "#123329"; MINT = "#9fe3c4"; INK = "#1c1f1e"; MUTE = "#66706c"; LINE = "#c9d1cd"
NOD = "#a7b0ac"  # no data / not judged

EXTRA = {
 "ko": {
  "heads": ["한 장 요약", "누가 쓰나", "무엇을 스캔하나", "판정 결과", "할랄이면 산다", "정보 공백", "브랜드·유통사가 할 수 있는 것", "맞춤 리포트", "데이터 출처·방법·고지"],
  "lang_title": "이용자 기기 언어 (많은 순)",
  "flow_title": "매장에서의 사용 흐름",
  "cat_title": "제품군별 스캔 이용자 (많은 순)",
  "split": "스캔 방식은 바코드가 열 중 일곱, 성분표 촬영이 열 중 셋입니다.",
  "why_title": "자주 걸리는 원료 유형",
  "grid_title": "바코드 조회 스물네 번 중 여덟 번은 정보가 없는 제품",
  "grid_empty": "정보 없음",
  "month_title": "정보 없는 제품 비중의 변화",
  "search_lead": "이름으로 검색했지만 결과가 없었던 말들:",
  "label_cap": "예시 라벨이며 실제 제품이 아닙니다",
  "label": [("제품명", "매운 볶음면 (예시)"),
            ("식품유형", "유탕면"),
            ("원재료명", "면[소맥분(밀), 팜유, 감자전분, 정제염], 액상스프[물엿, 간장, 고춧가루, 정백당, <u class='m'>비프향분말</u>, <u class='m'>닭고기추출물</u>, <u class='m'>주정</u>], 후레이크[건조양배추]"),
            ("알레르기", "밀, 대두, 쇠고기, 닭고기 함유"),
            ("제조시설", "<u class='h'>이 제품은 돼지고기, 우유, 새우를 사용한 제품과 같은 제조시설에서 제조하고 있습니다.</u>")],
  "cert": "인증 마크 자리",
  "buy_legend_na": "판정 불가·기타",
 },
 "en": {
  "heads": ["Summary", "Who uses it", "What they scan", "Verdicts", "Halal sells", "Information gap", "What brands and retailers can do", "Custom reports", "Sources, method and notes"],
  "lang_title": "Users' device language, most common first",
  "flow_title": "How it is used in store",
  "cat_title": "Scanning users by category, most first",
  "split": "About seven in ten scans use the barcode; about three in ten use a photo of the ingredient label.",
  "why_title": "Common ingredient types behind non-halal verdicts",
  "grid_title": "Eight of every twenty-four barcode lookups found no data",
  "grid_empty": "no data",
  "month_title": "Share of lookups with no data, by month",
  "search_lead": "Name searches that returned nothing:",
  "label_cap": "Sample label in Korean, as printed. Not a real product.",
  "label": [("제품명", "매운 볶음면 (예시)"),
            ("식품유형", "유탕면"),
            ("원재료명", "면[소맥분(밀), 팜유, 감자전분, 정제염], 액상스프[물엿, 간장, 고춧가루, 정백당, <u class='m'>비프향분말</u>, <u class='m'>닭고기추출물</u>, <u class='m'>주정</u>], 후레이크[건조양배추]"),
            ("알레르기", "밀, 대두, 쇠고기, 닭고기 함유"),
            ("제조시설", "<u class='h'>이 제품은 돼지고기, 우유, 새우를 사용한 제품과 같은 제조시설에서 제조하고 있습니다.</u>")],
  "cert": "space for a certification mark",
  "buy_legend_na": "Not judged / other",
 },
}

def ff():
    return "".join(f"@font-face{{font-family:'PW';font-weight:{w};src:url('file://{FONT}/Pretendard-{n}.woff2') format('woff2');}}\n"
                   for w, n in [(400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold'), (800, 'ExtraBold'), (900, 'Black')])

CSS = ff() + f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ font-family: 'PW', sans-serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body.ko {{ word-break: keep-all; }}
.page {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; }}
.page:last-child {{ page-break-after: auto; }}
.col {{ position: absolute; left: 20mm; top: 15mm; width: 172mm; }}
.rh {{ font-size: 9pt; font-weight: 600; color: {G}; }}
.foot {{ position: absolute; left: 20mm; bottom: 10mm; font-size: 7.5pt; color: {MUTE}; }}
.fig {{ font-weight: 900; color: {G}; letter-spacing: -0.045em; line-height: 0.86; }}
.figcap {{ font-size: 9pt; color: {MUTE}; margin-top: 3mm; }}
h2 {{ font-size: 23pt; line-height: 1.28; font-weight: 700; color: {DEEP}; letter-spacing: -0.025em; }}
body.en h2 {{ letter-spacing: -0.02em; }}
.p {{ font-size: 10.5pt; line-height: 1.7; color: #2c3230; }}
.fine {{ font-size: 8pt; line-height: 1.55; color: {MUTE}; }}
.t9 {{ font-size: 9pt; color: {MUTE}; }}
.sw {{ display: inline-block; width: 2.6mm; height: 2.6mm; vertical-align: -0.1mm; margin-right: 1.5mm; }}
u.m {{ text-decoration: none; border-bottom: 1.6pt solid {V['MASHBOOH']}; }}
u.h {{ text-decoration: none; border-bottom: 1.6pt solid {V['HI']}; }}
"""

def strip(parts, h, extra=""):
    return f'<div style="display:flex;height:{h};{extra}">' + "".join(f'<div style="flex:0 0 {w}%;background:{V.get(k,k)}"></div>' for k, w in parts) + '</div>'

VERDICT_STRIP = [("HARAM", 40), ("MASHBOOH", 40), ("HALAL", 15), ("HI", 5)]

def foot(c, n, color=MUTE):
    return f'<div class="foot" style="color:{color}">{c["footer"]} · {n}</div>'

# ---------------- pages ----------------
def cover(c, x):
    cv = c["cover"]
    stats = "".join(f'<div><div style="font-size:30pt;font-weight:800;letter-spacing:-0.03em">{n}</div><div style="font-size:9pt;color:#b9cdc5;margin-top:1.5mm">{l}</div></div>' for n, l in cv["stats"])
    return f'''<section class="page" style="background:{DEEP};color:#fff">
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-64mm;top:54mm;background:{G}"></div>
<div style="position:absolute;width:150mm;height:150mm;border-radius:50%;right:-84mm;top:32mm;border:0.8pt solid {MINT}"></div>
<div style="position:absolute;width:8mm;height:8mm;border-radius:50%;right:50mm;top:66mm;background:{MINT}"></div>
<div class="col" style="top:20mm">
 <img src="data:image/png;base64,{LOGO_W}" style="height:12mm">
 <div style="margin-top:46mm;font-size:10pt;color:{MINT};font-weight:500">Vol.1 · 2026.11</div>
 <div style="margin-top:4mm;font-size:36pt;line-height:1.08;font-weight:800;letter-spacing:-0.03em;position:relative">{cv["title_en"]}</div>
 <div style="margin-top:5mm;font-size:15pt;font-weight:600;color:{MINT};position:relative">{cv["title_local"]}</div>
 <div style="margin-top:10mm;font-size:11pt;color:#d2e0da;position:relative">{cv["sub"]}</div>
 <div style="margin-top:1.5mm;font-size:9.5pt;color:#b9cdc5;position:relative">{cv["period"]}</div>
</div>
<div style="position:absolute;left:20mm;right:20mm;bottom:30mm;display:grid;grid-template-columns:1fr 1fr 1.2fr">{stats}</div>
{foot(c, 1, "#86a89b")}
{strip(VERDICT_STRIP, "5mm", "position:absolute;left:0;right:0;bottom:0")}
</section>'''

def summary(c, x):
    s = c["summary"]
    colors = [G, V["HARAM"], V["HALAL"], NOD]
    items = "".join(f'''<div style="border-left:1.8mm solid {colors[i]};padding-left:5mm">
<div style="font-size:22pt;font-weight:800;color:{DEEP};letter-spacing:-0.025em;line-height:1.1">{a}</div>
<div class="p" style="margin-top:2.5mm">{b}</div></div>''' for i, (a, b) in enumerate(s["items"]))
    title = s["title"].replace("<br>", " ")
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][0]}</div>
<h2 style="margin-top:22mm;font-size:27pt;max-width:160mm">{title}</h2>
<div style="margin-top:20mm;display:grid;grid-template-columns:1fr 1fr;column-gap:12mm;row-gap:16mm">{items}</div>
<div class="fine" style="margin-top:22mm;max-width:150mm">{s["scope"].replace(" — ", ": ")}</div>
</div>
{foot(c, 2)}
{strip(VERDICT_STRIP, "5mm", "position:absolute;left:0;right:0;bottom:0")}
</section>'''

def who(c, x):
    d = c["who"]
    shades = [G, "#4f7a6d", "#76998d", "#9db8ae", "#c0d3cc", "#dde8e4"]
    widths = [65, 10, 10, 5, 5, 5]
    band = '<div style="display:flex;height:24mm;margin-left:-20mm;width:210mm">' + "".join(f'<div style="flex:0 0 {w}%;background:{shades[i]}"></div>' for i, w in enumerate(widths)) + '</div>'
    leg = '<div style="display:flex;flex-wrap:wrap;gap:2mm 6mm;margin-top:3mm;font-size:9pt;color:#2c3230">' + "".join(f'<span><span class="sw" style="background:{shades[i]}"></span>{l}</span>' for i, (l, _) in enumerate(d["langs"])) + '</div>'
    steps = "".join(f'''<div style="position:relative;padding-top:6mm">
<div style="position:absolute;top:-1.6mm;left:0;width:3.4mm;height:3.4mm;border-radius:50%;background:{G}"></div>
<div style="font-size:11pt;font-weight:700;color:{DEEP}">{t}</div><div style="font-size:9.2pt;line-height:1.55;color:#4a5450;margin-top:1.5mm">{dsc}</div></div>''' for t, dsc in d["flow"])
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][1]}</div>
<div style="display:grid;grid-template-columns:78mm 1fr;column-gap:8mm;margin-top:14mm;align-items:end">
 <div><div class="fig" style="font-size:96pt">{d["big"]}</div><div class="figcap">{d["cap"]}</div></div>
 <h2 style="font-size:21pt">{d["title"]}</h2>
</div>
<p class="p" style="margin-top:10mm;max-width:150mm">{d["body"]}</p>
<div style="margin-top:12mm" class="t9">{x["lang_title"]}</div>
<div style="margin-top:2.5mm">{band}</div>{leg}
<div style="margin-top:16mm" class="t9">{x["flow_title"]}</div>
<div style="margin-top:5mm;border-top:0.8pt solid {G};display:grid;grid-template-columns:1fr 1fr 1fr;column-gap:8mm">{steps}</div>
<p class="p" style="margin-top:10mm;max-width:150mm">{d["flow_note"]}</p>
</div>{foot(c, 3)}</section>'''

def qz(v, top, step=5):
    return max(8, round(100 * v / top / step) * step)

def what(c, x):
    d = c["what"]
    top = d["cats"][0][1]
    rows = ""
    for i, (l, v) in enumerate(d["cats"]):
        w = qz(v, top)
        dark = i < 6
        bg = G if dark else "#b7cbc3"
        fg = "#fff" if dark else DEEP
        rows += f'<div style="height:10mm;width:{20 + 1.55 * w}mm;background:{bg};color:{fg};font-size:9.5pt;font-weight:600;display:flex;align-items:center;padding-left:20mm;margin-bottom:2.2mm;white-space:nowrap">{l}</div>'
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][2]}</div>
<div class="fig" style="font-size:104pt;margin-top:12mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:150mm">{d["title"]}</h2>
<p class="p" style="margin-top:5mm;max-width:150mm">{d["body"]}</p>
<div class="t9" style="margin-top:10mm;margin-bottom:3mm">{x["cat_title"]}</div>
<div style="margin-left:-20mm">{rows}</div>
<p class="p" style="margin-top:7mm;max-width:150mm">{x["split"]}</p></div>
{foot(c, 4)}</section>'''

def verdict(c, x):
    d = c["verdict"]
    seg = ""
    for k, w in VERDICT_STRIP:
        lab = {"HI": "HALAL INGR."}.get(k, k)
        seg += f'<div style="height:{w}%;background:{V[k]};color:#fff;font-size:8.5pt;font-weight:700;padding:3mm 4mm;letter-spacing:0.02em">{lab}</div>'
    tone = {"HARAM": V["HARAM"], "HALAL": V["HALAL"]}
    cats = "".join(f'<div style="display:grid;grid-template-columns:32mm 1fr;padding:1.8mm 0;border-top:0.5pt solid {LINE};font-size:9.5pt"><span style="font-weight:600;color:{DEEP}">{a}</span><span style="color:{tone[k]};font-weight:600">{b}</span></div>' for a, b, k in d["cat_rows"])
    why = "".join(f'<div style="display:grid;grid-template-columns:5mm 40mm 1fr;padding:2.4mm 0;border-top:0.5pt solid {LINE};align-items:baseline"><span class="sw" style="background:{V[k]}"></span><span style="font-size:9.5pt;font-weight:700;color:{DEEP}">{t}</span><span style="font-size:9pt;line-height:1.5;color:#3d4643">{dsc}</span></div>' for k, t, dsc in d["why"])
    return f'''<section class="page">
<div style="position:absolute;right:0;top:0;width:46mm;height:297mm;display:flex;flex-direction:column">{seg}</div>
<div class="col" style="width:132mm">
<div class="rh">{x["heads"][3]}</div>
<div class="fig" style="font-size:100pt;margin-top:14mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;font-size:21pt">{d["title"]}</h2>
<p class="p" style="margin-top:4mm">{d["body"]}</p>
<div style="margin-top:9mm">{cats}</div>
<div class="t9" style="margin-top:9mm;margin-bottom:1mm">{x["why_title"]}</div>{why}
<div class="fine" style="margin-top:4mm">{d["bar_note"]}</div>
</div>{foot(c, 5)}</section>'''

def buy(c, x):
    d = c["buy"]
    def bar(parts):
        out = ""
        for k, w in parts:
            lab = {"HI": "", "NA": ""}.get(k, k if w >= 10 else "")
            out += f'<div style="flex:0 0 {w}%;background:{V[k]};color:#fff;font-size:8pt;font-weight:700;padding:2.5mm 2.5mm;letter-spacing:0.02em">{lab}</div>'
        return f'<div style="display:flex;height:22mm;width:210mm;margin-left:-20mm">{out}</div>'
    leg = '<div style="display:flex;gap:5mm;margin-top:3mm;font-size:8.5pt;color:#3d4643">' + "".join(f'<span><span class="sw" style="background:{V[k]}"></span>{n}</span>' for k, n in [("HALAL", "HALAL"), ("HI", "HALAL INGREDIENTS"), ("NA", x["buy_legend_na"])]) + '</div>'
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][4]}</div>
<div class="fig" style="font-size:{'92pt' if c['lang']=='ko' else '110pt'};margin-top:14mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:150mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:150mm">{d["body"]}</p>
<div class="t9" style="margin-top:11mm;margin-bottom:2.5mm">{d["row_scan"]}</div>{bar([("HARAM",40),("MASHBOOH",40),("HALAL",15),("HI",5)])}
<div class="t9" style="margin-top:6mm;margin-bottom:2.5mm">{d["row_buy"]}</div>{bar([("HARAM",10),("MASHBOOH",45),("HALAL",30),("HI",5),("NA",10)])}
{leg}
<p class="p" style="margin-top:11mm;max-width:150mm">{d["body2"]}</p>
<div class="fine" style="margin-top:6mm;max-width:150mm">{d["note"]}</div>
</div>{foot(c, 6)}</section>'''

def barcode(seed, w=24, h=12):
    r = random.Random(seed); xx = 0.0; bars = ""
    while xx < w - 1:
        bw = r.choice([0.25, 0.25, 0.5, 0.75]); gap = r.choice([0.25, 0.5, 0.5, 0.75])
        bars += f'<rect x="{xx:.2f}" y="0" width="{bw}" height="{h}" fill="{INK}"/>'
        xx += bw + gap
    return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm">{bars}</svg>'

def gap(c, x):
    d = c["gap"]
    empty = {1, 5, 7, 10, 14, 16, 20, 23}
    cells = ""
    for i in range(24):
        if i in empty:
            cells += f'<div style="width:24mm;height:12mm;border:0.7pt dashed {NOD};display:flex;align-items:center;justify-content:center;font-size:7.5pt;color:{MUTE}">{x["grid_empty"]}</div>'
        else:
            cells += f'<div>{barcode(i + 3)}</div>'
    months = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.5mm"><div style="width:11mm;height:{h}mm;background:{G if i>1 else "#b7cbc3"}"></div><div style="font-size:8.5pt;color:#3d4643">{m}</div></div>' for i, ((m, _), h) in enumerate(zip(d["months"], [25, 25, 20, 15])))
    search = ", ".join(d["search"])
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][5]}</div>
<div class="fig" style="font-size:{'84pt' if c['lang']=='ko' else '74pt'};margin-top:12mm">{d["big"]}</div><div class="figcap">{d["cap"]}</div>
<h2 style="margin-top:9mm;max-width:150mm">{d["title"]}</h2>
<p class="p" style="margin-top:4mm;max-width:150mm">{d["body"]}</p>
<div class="t9" style="margin-top:10mm;margin-bottom:4mm">{x["grid_title"]}</div>
<div style="display:grid;grid-template-columns:repeat(6,24mm);column-gap:5.6mm;row-gap:4mm">{cells}</div>
<div style="display:grid;grid-template-columns:62mm 1fr;column-gap:10mm;margin-top:12mm;align-items:end">
 <div><div class="t9" style="margin-bottom:3mm">{x["month_title"]}</div><div style="display:flex;gap:4mm;align-items:flex-end;border-bottom:0.6pt solid {LINE};padding-bottom:0">{months}</div></div>
 <div><div class="t9">{x["search_lead"]}</div><div style="font-size:13pt;font-weight:600;color:{DEEP};margin-top:2mm;line-height:1.4">{search}</div></div>
</div>
<p style="margin-top:10mm;font-size:13.5pt;font-weight:600;line-height:1.5;color:{G};max-width:150mm">{d["callout"]}</p>
</div>{foot(c, 7)}</section>'''

def act(c, x):
    d = c["act"]
    def mark(n, color=G):
        return f'<span style="display:inline-flex;width:5.2mm;height:5.2mm;border-radius:50%;background:{color};color:#fff;font-size:8pt;font-weight:700;align-items:center;justify-content:center">{n}</span>'
    rows = ""
    pins = {1: [4], 2: [1, 2], 4: [3]}
    for i, (k, v) in enumerate(x["label"]):
        pin = "".join(mark(n) + " " for n in pins.get(i, []))
        rows += f'<div style="display:grid;grid-template-columns:22mm 1fr 14mm;border-top:{"0" if i==0 else "0.5pt solid #555"}"><div style="background:#eef1ef;padding:2.2mm 2.5mm;font-size:8.6pt;font-weight:600;border-right:0.5pt solid #555">{k}</div><div style="padding:2.2mm 3mm;font-size:8.6pt;line-height:1.6">{v}</div><div style="padding-top:2mm;text-align:right;padding-right:1mm">{pin}</div></div>'
    label = f'''<div style="position:relative;border:0.9pt solid {INK};width:172mm">{rows}</div>
<div class="fine" style="margin-top:2mm">{x["label_cap"]}</div>'''
    items = "".join(f'<div style="display:grid;grid-template-columns:8mm 1fr"><div>{mark(i+1)}</div><div><div style="font-size:11pt;font-weight:700;color:{DEEP};line-height:1.35">{t}</div><div style="font-size:9.3pt;line-height:1.62;color:#3d4643;margin-top:1.5mm">{dsc}</div></div></div>' for i, (t, dsc) in enumerate(d["items"]))
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][6]}</div>
<h2 style="margin-top:14mm;font-size:24pt;max-width:160mm">{d["title"]}</h2>
<div style="margin-top:12mm">{label}</div>
<div style="margin-top:12mm;display:grid;grid-template-columns:1fr 1fr;column-gap:10mm;row-gap:9mm">{items}</div>
</div>{foot(c, 8)}</section>'''

def custom(c, x):
    d = c["custom"]
    units = "".join(f'<div style="display:grid;grid-template-columns:48mm 1fr;padding:4mm 0;border-top:0.6pt solid {LINE}"><div style="font-size:12pt;font-weight:700;color:{DEEP}">{t}</div><div class="p" style="font-size:10pt">{dsc}</div></div>' for t, dsc in d["units"])
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][7]}</div>
<h2 style="margin-top:22mm;font-size:30pt;line-height:1.22;max-width:160mm">{d["title"]}</h2>
<p class="p" style="margin-top:7mm;max-width:150mm">{d["body"]}</p>
<div style="margin-top:12mm">{units}<div style="border-top:0.6pt solid {LINE}"></div></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:100mm;background:{DEEP};color:#fff;overflow:hidden">
 <div style="position:absolute;width:130mm;height:130mm;border-radius:50%;right:-58mm;bottom:-50mm;background:{G}"></div>
 <div style="position:absolute;width:130mm;height:130mm;border-radius:50%;right:-76mm;bottom:-28mm;border:0.8pt solid {MINT}"></div>
 <div style="position:absolute;left:20mm;top:18mm;width:130mm">
  <div style="font-size:11pt;font-weight:600;color:{MINT}">{d["cta_title"]}</div>
  <div style="font-size:10.5pt;color:#d2e0da;margin-top:3mm;line-height:1.6">{d["cta_body"]}</div>
  <div style="font-size:28pt;font-weight:800;margin-top:10mm;letter-spacing:-0.02em">{d["email"]}</div>
  <div style="font-size:13pt;color:{MINT};margin-top:2.5mm;font-weight:600">{d["site"]}</div>
 </div>
 {foot(c, 9, "#86a89b")}
</div></section>'''

def method(c, x):
    d = c["method"]
    rows = "".join(f'<div style="display:grid;grid-template-columns:28mm 1fr;border-top:{"0" if i==0 else "0.5pt solid #555"}"><div style="background:#eef1ef;padding:2.3mm 3mm;font-size:8.8pt;font-weight:600;border-right:0.5pt solid #555">{k}</div><div style="padding:2.3mm 3.5mm;font-size:8.8pt;line-height:1.55">{v}</div></div>' for i, (k, v) in enumerate(d["rows"]))
    vcols = "".join(f'<div style="border-top:2.4mm solid {V[k]};padding-top:3mm"><div style="font-size:9pt;font-weight:700;color:{V[k]};letter-spacing:0.01em">{n}</div><div style="font-size:8.6pt;line-height:1.5;color:#3d4643;margin-top:1.5mm">{dsc}</div></div>' for k, n, dsc in reversed(d["verdicts"]))
    return f'''<section class="page"><div class="col">
<div class="rh">{x["heads"][8]}</div>
<h2 style="margin-top:14mm">{d["title"]}</h2>
<div style="margin-top:7mm;border:0.9pt solid {INK}">{rows}</div>
<div class="t9" style="margin-top:9mm;margin-bottom:3mm">{d["verdict_title"]}</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);column-gap:5mm">{vcols}</div>
</div>
<div style="position:absolute;left:20mm;right:18mm;bottom:34mm">
 <div style="border-top:0.9pt solid {INK};padding-top:6mm;display:grid;grid-template-columns:1fr auto;column-gap:10mm;align-items:end">
  <div>
   <div class="t9">{d["cite_title"]}</div>
   <div style="font-size:15pt;font-weight:700;color:{DEEP};margin-top:2.5mm;letter-spacing:-0.01em">{d["cite"]}</div>
   <div style="font-size:9.5pt;color:#3d4643;margin-top:6mm">{d["contact"]}</div>
  </div>
  <img src="data:image/png;base64,{LOGO_G}" style="height:15mm">
 </div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:24mm">
 {strip(VERDICT_STRIP, "24mm")}
 <div class="foot" style="color:#fff;bottom:9mm">{c["footer"]} · 10</div>
</div>
</section>'''

def build(c):
    x = EXTRA[c["lang"]]
    pages = [f(c, x) for f in (cover, summary, who, what, verdict, buy, gap, act, custom, method)]
    return f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{c["lang"]}">' + "".join(pages) + "</body></html>"

async def render(html_path, pdf_path):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await pg.goto(html_path.resolve().as_uri())
        await pg.evaluate("document.fonts.ready")
        await pg.pdf(path=str(pdf_path), format="A4", print_background=True, prefer_css_page_size=True)
        await b.close()

if __name__ == "__main__":
    from content import KR, EN
    out = HERE / "out2"; out.mkdir(exist_ok=True)
    for c in (KR, EN):
        h = out / c["file"].replace(".pdf", ".html")
        h.write_text(build(c), encoding="utf-8")
        asyncio.run(render(h, out / c["file"]))
        print("built", c["file"])
