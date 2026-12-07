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


# ---------------------------------------------------------------- 2026-12 covers (no text title; the card title sits under the thumbnail)
PALETTES = [  # (background, accent dots)
    ('#FFE8D6', '#FFCFA8'), ('#E8E4FF', '#D2CBFF'), ('#DFF3E4', '#BFE6CA'),
    ('#FFF1BF', '#FFE27A'), ('#DCEEFF', '#B9DCFF'), ('#FBE1EC', '#F5C2D7')]

def make_collage_cover(photos, out, gap=10):
    """Full-bleed collage of 2-3 portrait photos (paths) side by side, 1547x784."""
    from PIL import Image
    W, H = 1547, 784
    n = len(photos)
    cw = (W - gap * (n - 1)) // n
    canvas = Image.new('RGB', (W, H), '#ffffff')
    for i, p in enumerate(photos):
        im = Image.open(p).convert('RGB')
        r = max(cw / im.width, H / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        l = (im.width - cw) // 2; t = int((im.height - H) * 0.35)
        canvas.paste(im.crop((l, t, l + cw, t + H)), (i * (cw + gap), 0))
    canvas.save(out, quality=86)

def make_sticker_cover(out, items, tag, seed=0):
    """Pastel background filled with tilted product 'label stickers' (name, Korean name, verdict).
    items: list of (name, korean_name, verdict h/hi/m/x), 1-6. tag: small corner label. seed picks the palette."""
    bg, dot = PALETTES[seed % len(PALETTES)]
    rots = [-4, 3, -2.5, 4, -3, 2]
    offs = [0, 46, -20, 30, -10, 40]
    n = min(len(items), 6)
    cols = n if n <= 3 else 3
    rows = 1 if n <= 3 else 2
    size = {1: 96, 2: 72, 3: 62, 4: 46, 5: 46, 6: 46}[n]
    st = ''.join(
        f'''<div class="s" style="transform:translateY({offs[i] if rows == 1 else 0}px) rotate({rots[i]}deg)"><div class="n"><b style="font-size:{size}px">{name}</b><i>{ko}</i></div>
<span style="background:{CHIP[v][2]}">{CHIP[v][0]}</span></div>''' for i, (name, ko, v) in enumerate(items[:6]))
    html = f'''<html><head><style>{_font(400,'Pretendard-Regular.otf')}{_font(700,'Pretendard-Bold.otf')}{_font(800,'Pretendard-ExtraBold.otf')}
*{{margin:0;box-sizing:border-box}}body{{width:1547px;height:784px;font-family:P;background:{bg};overflow:hidden;position:relative;
background-image:radial-gradient({dot} 3px,transparent 3.5px);background-size:34px 34px}}
.g{{position:absolute;inset:{'90px 56px 70px' if rows == 1 else '70px 56px 40px'};display:grid;grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr);gap:30px 34px}}
.s{{display:flex;flex-direction:column;justify-content:space-between;background:#fff;border-radius:26px;padding:{'40px 38px' if rows == 1 else '24px 26px'};box-shadow:0 4px 0 #191f28,0 26px 44px rgba(40,30,20,.16);border:3px solid #191f28}}
.s b{{display:block;font-weight:800;letter-spacing:-.035em;line-height:1.06;color:#191f28}}
.s i{{display:block;font-style:normal;margin-top:14px;font-size:{26 if rows == 1 else 20}px;color:#5c6773}}
.s span{{align-self:flex-start;color:#fff;font-weight:800;font-size:{26 if rows == 1 else 19}px;letter-spacing:.06em;padding:{'12px 22px' if rows == 1 else '8px 14px'};border-radius:999px}}
.t{{position:absolute;left:58px;top:30px;font-size:20px;font-weight:800;letter-spacing:.14em;color:#191f28}}
</style></head><body><div class="t">{tag}</div><div class="g">{st}</div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1547, 'height': 784})
        pg.set_content(html); pg.wait_for_timeout(300)
        tmp = out + '.png'; pg.screenshot(path=tmp); b.close()
    from PIL import Image
    Image.open(tmp).convert('RGB').save(out, quality=86); os.remove(tmp)


def make_photo_cover(out, items, tag, seed=0):
    """Pastel background with product-photo stickers. items: list of (name, korean_name, verdict, photo_path[, 'cover']), 1-6. Add 'cover' when the photo is a scene crop that should fill the tile.
    photo_path: a transparent product cut-out (img/p-<product>.png, made with tools/cutout.py from the card-news image)."""
    bg, dot = PALETTES[seed % len(PALETTES)]
    rots = [-3, 2.5, -2, 3, -2.5, 2]
    n = min(len(items), 6)
    cols = n if n <= 3 else 3
    rows = 1 if n <= 3 else 2
    def uri(p):
        mime = 'image/png' if p.endswith('.png') else 'image/jpeg'
        return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    st = ''.join(
        f'''<div class="s" style="transform:rotate({rots[i]}deg)"><div class="ph{' f' if it[4:] == ('cover',) else ''}"><img src="{uri(it[3])}"></div>
<div class="n"><div><b>{it[0]}</b><i>{it[1]}</i></div><span style="background:{CHIP[it[2]][2]}">{CHIP[it[2]][0]}</span></div></div>'''
        for i, it in enumerate(items[:6]))
    nm = 30 if rows == 2 else 40
    html = f'''<html><head><style>{_font(400,'Pretendard-Regular.otf')}{_font(700,'Pretendard-Bold.otf')}{_font(800,'Pretendard-ExtraBold.otf')}
*{{margin:0;box-sizing:border-box}}body{{width:1547px;height:784px;font-family:P;background:{bg};overflow:hidden;position:relative;
background-image:radial-gradient({dot} 3px,transparent 3.5px);background-size:34px 34px}}
.g{{position:absolute;inset:{'96px 56px 60px' if rows == 1 else '74px 56px 36px'};display:grid;grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr);gap:28px 34px}}
.s{{display:flex;flex-direction:column;background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 4px 0 #191f28,0 24px 40px rgba(40,30,20,.16);border:3px solid #191f28}}
.ph{{flex:1;min-height:0;background:#f3f4f6;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:14px}}
.ph img{{width:100%;height:100%;object-fit:contain}}.ph.f{{padding:0}}.ph.f img{{object-fit:cover}}
.n{{display:flex;align-items:{'center' if rows == 2 else 'flex-start'};flex-direction:{'row' if rows == 2 else 'column'};justify-content:space-between;gap:{'12px' if rows == 2 else '10px'};padding:{'12px 18px' if rows == 2 else '16px 24px 20px'};border-top:3px solid #191f28}}
.n b{{display:block;font-weight:800;font-size:{nm}px;letter-spacing:-.03em;line-height:1.05;color:#191f28;white-space:nowrap}}
.n i{{display:block;font-style:normal;margin-top:4px;font-size:{17 if rows == 2 else 22}px;color:#5c6773;white-space:nowrap}}
.n span{{flex:none;color:#fff;font-weight:800;font-size:{15 if rows == 2 else 20}px;letter-spacing:.05em;padding:7px 12px;border-radius:999px}}
.t{{position:absolute;left:58px;top:28px;font-size:20px;font-weight:800;letter-spacing:.14em;color:#191f28}}
</style></head><body><div class="t">{tag}</div><div class="g">{st}</div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1547, 'height': 784})
        pg.set_content(html); pg.wait_for_timeout(300)
        over = pg.evaluate("[...document.querySelectorAll('.n')].some(e => e.scrollWidth > e.clientWidth + 1)")
        tmp = out + '.png'; pg.screenshot(path=tmp); b.close()
    from PIL import Image
    Image.open(tmp).convert('RGB').save(out, quality=86); os.remove(tmp)
    return not over  # False = a name/chip row overflows: shorten the names
