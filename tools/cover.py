# Blog cover generator: vertical photo card on the left, title + verdict chips on the right (1547x784).
# Usage (as module): make_cover(photo_path, out_path, kicker, title_lines, dek, chips)
#   chips: list of (count, kind) with kind in h / hi / m / x
import base64, os
from playwright.sync_api import sync_playwright

FONT_DIR = '/tmp/pf/node_modules/pretendard/dist/public/static'
CHIP = {'h': ('HALAL', '#E6F5EC', '#11683A'), 'hi': ('HALAL INGREDIENTS', '#EEF8E4', '#3F6B12'),
        'm': ('MASHBOOH', '#FFF3D6', '#8A5A00'), 'x': ('HARAM', '#FDEAEA', '#B42318')}

def _b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()

def _font(w, name):
    return f"@font-face{{font-family:P;font-weight:{w};src:url(data:font/otf;base64,{_b64(os.path.join(FONT_DIR, name))})}}"

def make_cover(photo, out, kicker, title_lines, dek, chips):
    ext = 'png' if photo.lower().endswith('.png') else 'jpeg'
    chips_html = ''.join(f'<span style="background:{CHIP[k][1]};color:{CHIP[k][2]}">{n} {CHIP[k][0]}</span>' for n, k in chips)
    html = f'''<html><head><style>{_font(400,'Pretendard-Regular.otf')}{_font(800,'Pretendard-ExtraBold.otf')}{_font(700,'Pretendard-Bold.otf')}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1547px;height:784px;background:#1E4C40;font-family:P;color:#fff;display:flex;align-items:center;gap:48px;padding:0 0 0 101px}}
.ph{{width:380px;height:675px;border-radius:22px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.35);flex:none}}
.ph img{{width:100%;height:100%;object-fit:cover}}
.k{{font-size:19px;font-weight:700;letter-spacing:.14em;color:#9fe3c4;text-transform:uppercase}}
h1{{margin-top:22px;font-size:64px;font-weight:800;letter-spacing:-.035em;line-height:1.08}}
p{{margin-top:26px;font-size:24px;color:rgba(255,255,255,.85);max-width:820px;line-height:1.45}}
.c{{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}}.c span{{font-size:20px;font-weight:800;letter-spacing:.04em;padding:9px 18px;border-radius:999px}}
</style></head><body><div class="ph"><img src="data:image/{ext};base64,{_b64(photo)}"></div>
<div><div class="k">{kicker}</div><h1>{'<br>'.join(title_lines)}</h1><p>{dek}</p><div class="c">{chips_html}</div></div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1547, 'height': 784})
        pg.set_content(html); pg.wait_for_timeout(300)
        tmp = out + '.png'; pg.screenshot(path=tmp); b.close()
    from PIL import Image
    Image.open(tmp).convert('RGB').save(out, quality=86); os.remove(tmp)

def crop_card(cover_in, out):
    """Cut the vertical photo card out of an old cover (card sits at x101-481, y55-730)."""
    from PIL import Image
    Image.open(cover_in).crop((101, 55, 481, 730)).save(out, quality=92)

def make_board_cover(out, kicker, title_lines, dek, items):
    """Photo-free cover: a scorecard panel (items with verdict pills) on the left, title on the right.
    items: list of (name, kind) with kind in h / hi / m / x"""
    rows = ''.join(f'<div class="r"><b>{n}</b><span style="background:{CHIP[k][1]};color:{CHIP[k][2]}">{CHIP[k][0]}</span></div>' for n, k in items[:6])
    html = f'''<html><head><style>{_font(400,'Pretendard-Regular.otf')}{_font(800,'Pretendard-ExtraBold.otf')}{_font(700,'Pretendard-Bold.otf')}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1547px;height:784px;background:#1E4C40;font-family:P;color:#fff;display:flex;align-items:center;gap:56px;padding:0 0 0 101px}}
.bd{{width:520px;height:640px;border-radius:24px;background:#fff;color:#0d0d0d;padding:40px 34px 26px;box-shadow:0 30px 60px rgba(0,0,0,.35);flex:none;display:flex;flex-direction:column;justify-content:center}}
.bd .t{{font-size:17px;font-weight:800;letter-spacing:.16em;color:#1E4C40}}.bd .s{{font-size:30px;font-weight:800;letter-spacing:-.02em;margin:10px 0 18px;line-height:1.2}}
.r{{display:flex;flex-direction:column;gap:10px;padding:22px 0;border-top:1px solid #e3e8e6}}.r b{{font-size:24px;font-weight:700;line-height:1.3}}
.r span{{align-self:flex-start;font-size:14px;font-weight:800;letter-spacing:.05em;padding:6px 12px;border-radius:999px}}
.k{{font-size:19px;font-weight:700;letter-spacing:.14em;color:#9fe3c4;text-transform:uppercase}}
h1{{margin-top:22px;font-size:60px;font-weight:800;letter-spacing:-.035em;line-height:1.1}}
p{{margin-top:26px;font-size:24px;color:rgba(255,255,255,.85);max-width:760px;line-height:1.45}}
</style></head><body><div class="bd"><div class="t">HALAL SEOUL · SCORECARD</div><div class="s">What we found</div>{rows}</div>
<div><div class="k">{kicker}</div><h1>{'<br>'.join(title_lines)}</h1><p>{dek}</p></div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1547, 'height': 784})
        pg.set_content(html); pg.wait_for_timeout(300)
        tmp = out + '.png'; pg.screenshot(path=tmp); b.close()
    from PIL import Image
    Image.open(tmp).convert('RGB').save(out, quality=86); os.remove(tmp)
