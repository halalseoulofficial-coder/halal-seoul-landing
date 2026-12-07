"""Cut a product pack out of a card-news image that has a plain dark background.
cutout(src, box, out): crops `box` (x0, y0, x1, y1) from `src`, makes the dark background around the pack
transparent (flood fill from the crop edges, so dark parts inside the pack stay), trims and saves a PNG.
Returns False when the background is not plain dark (then don't use a photo for that product)."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage


def cutout(src, box, out, tol=34, pad=12):
    im = Image.open(src).convert('RGB').crop(box)
    a = np.asarray(im).astype(int)
    edge = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg = np.median(edge, axis=0)
    if bg.max() > 60 or (np.abs(edge - bg).max(axis=1) > tol).mean() > 0.2:
        return False  # not a plain dark background
    near = np.abs(a - bg).max(axis=2) <= tol
    lab, _ = ndimage.label(near)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bgmask = np.isin(lab, list(border))
    fg = ndimage.binary_fill_holes(~bgmask)
    fg = ndimage.binary_opening(fg, iterations=1)
    keep, n = ndimage.label(fg)
    if n == 0:
        return False
    sizes = ndimage.sum(fg, keep, range(1, n + 1))
    fg = np.isin(keep, [i + 1 for i, s in enumerate(sizes) if s >= sizes.max() * 0.02])
    fg = ndimage.binary_erosion(fg, iterations=1)
    alpha = Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.convert('RGBA'); rgba.putalpha(alpha)
    ys, xs = np.nonzero(fg)
    rgba = rgba.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad + 1, im.width), min(ys.max() + pad + 1, im.height)))
    if max(rgba.size) < 400:  # small source: upscale so it stays sharp enough on the cover
        rgba = rgba.resize((rgba.width * 2, rgba.height * 2), Image.LANCZOS)
    rgba.save(out, optimize=True)
    return True
