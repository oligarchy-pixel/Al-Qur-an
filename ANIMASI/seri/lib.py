"""Pustaka seri Kisah Para Sahabat (9:16): 25 gaya visual + pustaka adegan yang bisa dipakai ulang.
Karakter tanpa wajah. Nabi, rasul, dan malaikat tidak digambarkan."""
import os, sys, math
os.environ.setdefault("ANIM_W", "1080"); os.environ.setdefault("ANIM_H", "1920")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
from anim2d import *
from PIL import ImageOps, ImageEnhance

HZ, GR = 1120, 1660
PALETTES["night"] = dict(sky=[(0, (6, 8, 20)), (0.45, (18, 24, 52)), (0.62, (44, 50, 86)), (0.68, (70, 70, 100))],
                         haze=(70, 78, 110), far=(30, 34, 56), mid=(40, 42, 62), ground=[(0, (60, 58, 74)), (1, (22, 22, 32))],
                         sun=(236, 236, 250), rim=(170, 190, 240), shadow=(8, 8, 16))
PALETTES["noon"] = dict(sky=[(0, (70, 120, 180)), (0.45, (150, 180, 210)), (0.62, (226, 214, 190)), (0.68, (240, 226, 196))],
                        haze=(230, 214, 186), far=(170, 146, 120), mid=(196, 160, 116), ground=[(0, (222, 186, 130)), (1, (170, 124, 80))],
                        sun=(255, 250, 230), rim=(255, 240, 200), shadow=(110, 80, 54))

# ============================================================ GAYA VISUAL
def _paper(seed=1, tone=(236, 224, 196), amt=18):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (H // 4, W // 4)); n = np.array(Image.fromarray(((n - n.min()) / (np.ptp(n) + 1e-9) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
    fib = rng.normal(0, 1, (H, W)) * 0.25
    base = np.zeros((H, W, 3), np.float32); base[:] = tone
    base += ((n - 0.5) * amt + fib * amt * 0.4)[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))

_CACHE = {}
def cached(key, fn):
    if key not in _CACHE: _CACHE[key] = fn()
    return _CACHE[key]

def lum(fr): return np.asarray(fr.convert("L"), np.float32) / 255.0

def edges(fr, thick=1):
    e = fr.convert("L").filter(ImageFilter.FIND_EDGES)
    if thick > 1: e = e.filter(ImageFilter.MaxFilter(thick if thick % 2 else thick + 1))
    return e

def colorize_map(L, stops):
    """L: array 0..1 -> RGB via stops [(pos, rgb)]"""
    out = np.zeros(L.shape + (3,), np.float32)
    for c in range(3): out[..., c] = np.interp(L, [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def s_flat(fr, fi, t): return fr
def s_wayang(fr, fi, t):
    p = cached("paper_w", lambda: _paper(3, (255, 200, 130), 30).convert("RGBA"))
    fr = Image.blend(fr, p, 0.18)
    return fr
def s_ink(fr, fi, t):
    L = lum(fr); p = cached("paper_i", lambda: np.asarray(_paper(5, (238, 228, 204), 22), np.float32))
    wash = colorize_map(L, [(0, (40, 34, 38)), (0.35, (110, 92, 86)), (0.7, (196, 170, 140)), (1, (246, 236, 214))])
    wash = np.asarray(wash.filter(ImageFilter.GaussianBlur(2)), np.float32)
    e = np.asarray(edges(fr, 3), np.float32)[..., None] / 255
    out = wash * 0.6 + p * 0.4; out = out * (1 - np.clip(e * 2.2, 0, 0.85))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
def s_neon(fr, fi, t):
    e = edges(fr, 3).point(lambda v: 255 if v > 24 else 0)
    c1 = Image.new("RGB", (W, H), (60, 230, 255)); c2 = Image.new("RGB", (W, H), (255, 70, 200))
    L = fr.convert("L").point(lambda v: 255 if v > 128 else 0)
    col = Image.composite(c1, c2, L)
    base = Image.new("RGB", (W, H), (6, 4, 18))
    g = Image.composite(col, base, e.filter(ImageFilter.GaussianBlur(6)).point(lambda v: min(255, v * 3)))
    g = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)), g, e.point(lambda v: v // 2))
    dark = Image.blend(fr.convert("RGB"), base, 0.86)
    return ImageChops.lighter(dark, g).convert("RGBA")
def s_chalk(fr, fi, t):
    bg = cached("slate", lambda: Image.blend(_paper(7, (34, 52, 44), 26), Image.new("RGB", (W, H), (30, 46, 40)), 0.3))
    e = edges(fr, 3).point(lambda v: 230 if v > 20 else 0)
    rng = np.random.default_rng(fi % 7); n = Image.fromarray((rng.random((H // 2, W // 2)) * 255).astype(np.uint8)).resize((W, H))
    e = ImageChops.multiply(e, n.point(lambda v: 120 + v // 2))
    L = lum(fr); fill = Image.fromarray((np.clip(L * 70, 0, 70)).astype(np.uint8))
    out = Image.composite(Image.new("RGB", (W, H), (236, 240, 230)), bg, ImageChops.add(e, fill))
    return out.convert("RGBA")
def s_blueprint(fr, fi, t):
    def mk():
        im = Image.new("RGB", (W, H), (22, 70, 140)); d = ImageDraw.Draw(im)
        for x in range(0, W, 40): d.line((x, 0, x, H), fill=(44, 96, 170) if x % 200 else (70, 120, 190), width=1)
        for y in range(0, H, 40): d.line((0, y, W, y), fill=(44, 96, 170) if y % 200 else (70, 120, 190), width=1)
        return im
    bg = cached("bp", mk)
    e = edges(fr, 3).point(lambda v: 255 if v > 22 else 0)
    return Image.composite(Image.new("RGB", (W, H), (226, 240, 255)), bg, e).convert("RGBA")
def s_pixel(fr, fi, t):
    sm = fr.convert("RGB").resize((W // 9, H // 9), Image.BILINEAR).quantize(24, method=Image.Quantize.MEDIANCUT).convert("RGB")
    return sm.resize((W, H), Image.NEAREST).convert("RGBA")
def s_sepia(fr, fi, t):
    L = lum(fr); flick = 1 + 0.04 * math.sin(t * 31) + 0.03 * math.sin(t * 7)
    out = colorize_map(np.clip(L * flick, 0, 1), [(0, (24, 16, 10)), (0.5, (140, 104, 70)), (1, (246, 226, 190))])
    d = ImageDraw.Draw(out); rng = np.random.default_rng(fi)
    for _ in range(3):
        x = rng.uniform(0, W); d.line((x, 0, x + rng.uniform(-20, 20), H), fill=(230, 214, 180), width=1)
    for _ in range(8):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(1, 4); d.ellipse((x - r, y - r, x + r, y + r), fill=(20, 14, 10))
    return out.convert("RGBA")
def s_glass(fr, fi, t):
    q = fr.convert("RGB").resize((W // 3, H // 3)).filter(ImageFilter.ModeFilter(5)).quantize(14).convert("RGB").resize((W, H), Image.NEAREST)
    e = edges(q, 7).point(lambda v: 255 if v > 10 else 0)
    q = ImageEnhance.Color(q).enhance(1.5)
    glow = Image.new("RGB", (W, H), (255, 240, 200))
    q = Image.blend(q, glow, 0.08)
    return Image.composite(Image.new("RGB", (W, H), (12, 10, 12)), q, e).convert("RGBA")
def s_manuscript(fr, fi, t):
    p = cached("parch", lambda: _paper(9, (232, 210, 166), 26))
    L = lum(fr); col = np.asarray(fr.convert("RGB"), np.float32)
    tint = col * 0.55 + np.asarray(p, np.float32) * 0.45
    out = Image.fromarray(np.clip(tint * (0.75 + 0.25 * L[..., None]), 0, 255).astype(np.uint8))
    def border():
        b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        for k, (w, c) in enumerate([(14, (150, 110, 40)), (4, (210, 170, 80)), (2, (120, 30, 30))]):
            o = 26 + k * 18; d.rectangle((o, o, W - o, H - o), outline=c + (255,), width=w)
        for cx, cy in [(60, 60), (W - 60, 60), (60, H - 60), (W - 60, H - 60)]:
            for r in (30, 20): d.regular_polygon((cx, cy, r), 8, rotation=22.5, outline=(170, 120, 40, 255), width=3)
        return b
    out = out.convert("RGBA"); out.alpha_composite(cached("mborder", border)); return out
def s_moon(fr, fi, t):
    L = lum(fr)
    return colorize_map(L, [(0, (4, 6, 16)), (0.4, (30, 50, 96)), (0.8, (140, 170, 220)), (1, (236, 244, 255))]).convert("RGBA")
def s_duotone(fr, fi, t):
    L = lum(fr)
    im = colorize_map(L, [(0, (110, 16, 30)), (0.55, (200, 60, 50)), (1, (250, 230, 196))])
    def dots():
        a = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W]
        a = (np.sin(xx * math.pi / 7) * np.sin(yy * math.pi / 7) + 1) / 2
        return a
    pat = cached("dots", dots)
    shade = (L < 0.45) & (pat > 0.75)
    arr = np.asarray(im).copy(); arr[shade] = (70, 8, 20)
    return Image.fromarray(arr).convert("RGBA")
def s_sand(fr, fi, t):
    L = lum(fr); L = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    rng = np.random.default_rng(11); grain = cached("sandg", lambda: rng.normal(0, 0.06, (H, W)).astype(np.float32))
    v = np.clip(L + grain, 0, 1)
    return colorize_map(v, [(0, (60, 34, 14)), (0.4, (150, 96, 48)), (0.75, (226, 178, 110)), (1, (255, 236, 196))]).convert("RGBA")
def s_mosaic(fr, fi, t):
    c = 40; sm = fr.convert("RGB").resize((W // c + 1, H // c + 1), Image.BILINEAR)
    sm = ImageEnhance.Color(sm).enhance(1.3)
    big = sm.resize(((W // c + 1) * c, (H // c + 1) * c), Image.NEAREST).crop((0, 0, W, H))
    def grout():
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for x in range(0, W, c): d.line((x, 0, x, H), fill=(240, 232, 214, 130), width=2)
        for y in range(0, H, c): d.line((0, y, W, y), fill=(240, 232, 214, 130), width=2)
        return g
    big = big.convert("RGBA"); big.alpha_composite(cached("grout", grout)); return big
def s_crayon(fr, fi, t):
    q = ImageOps.posterize(fr.convert("RGB"), 3)
    def strokes():
        rng = np.random.default_rng(31)
        n = Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(1))
        k = ImageFilter.Kernel((5, 5), [1 if i == j else 0 for i in range(5) for j in range(5)], 5)
        return n.filter(k).filter(k).point(lambda v: 150 + v * 105 // 255)
    st = cached("strokes", strokes)
    p = cached("paper_c", lambda: _paper(13, (246, 240, 226), 14))
    q = Image.blend(q, p, 0.22)
    q = ImageChops.multiply(q, Image.merge("RGB", [st] * 3))
    return q.convert("RGBA")

def s_comic(fr, fi, t):
    q = ImageOps.posterize(fr.convert("RGB"), 2); q = ImageEnhance.Color(q).enhance(1.4)
    e = edges(fr, 5).point(lambda v: 255 if v > 30 else 0)
    q = Image.composite(Image.new("RGB", (W, H), (10, 10, 10)), q, e)
    d = ImageDraw.Draw(q); d.rectangle((18, 18, W - 18, H - 18), outline=(10, 10, 10), width=14)
    return q.convert("RGBA")
def s_woodcut(fr, fi, t):
    L = lum(fr)
    def hatch():
        yy, xx = np.mgrid[0:H, 0:W]; return ((xx + yy) % 14) / 14.0
    hp = cached("hatch", hatch)
    ink = (L < 0.25) | ((L < 0.55) & (hp < 0.45)) | ((L < 0.75) & (hp < 0.12))
    arr = np.zeros((H, W, 3), np.uint8); arr[:] = (238, 226, 200); arr[ink] = (26, 20, 18)
    return Image.fromarray(arr).convert("RGBA")
def s_origami(fr, fi, t):
    q = fr.convert("RGB").resize((W // 6, H // 6)).filter(ImageFilter.ModeFilter(7)).quantize(10).convert("RGB").resize((W, H), Image.BILINEAR)
    q = ImageEnhance.Color(Image.blend(q, Image.new("RGB", (W, H), (240, 230, 220)), 0.25)).enhance(1.2)
    def folds():
        f = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(f)
        for k in range(-6, 14):
            d.line((k * 160, 0, k * 160 + 900, H), fill=(255, 255, 255, 28), width=2); d.line((k * 160 + 900, 0, k * 160, H), fill=(0, 0, 0, 22), width=2)
        return f
    q = q.convert("RGBA"); q.alpha_composite(cached("folds", folds)); return q
def s_emerald(fr, fi, t):
    L = lum(fr)
    im = colorize_map(L, [(0, (2, 20, 16)), (0.45, (10, 90, 66)), (0.8, (196, 170, 90)), (1, (255, 236, 170))]).convert("RGBA")
    def geo():
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for y in (0, H - 90):
            for x in range(0, W + 90, 90):
                d.regular_polygon((x, y + 45, 40), 8, rotation=22.5, outline=(220, 190, 100, 200), width=3)
                d.regular_polygon((x, y + 45, 40), 4, rotation=45, outline=(220, 190, 100, 160), width=2)
        return g
    im.alpha_composite(cached("geo", geo)); return im
def s_redshadow(fr, fi, t):
    L = lum(fr)
    im = colorize_map(L, [(0, (10, 0, 0)), (0.35, (70, 6, 6)), (0.7, (210, 60, 30)), (1, (255, 210, 140))]).convert("RGBA")
    im.alpha_composite(cached("hot", lambda: radial(W, H, W // 2, int(H * 0.45), 900, 1100, (255, 200, 120), 1.4, 0.35)))
    return im
def s_line(fr, fi, t):
    e = edges(fr, 3).point(lambda v: 255 if v > 22 else 0)
    bg = cached("cream", lambda: _paper(17, (244, 238, 226), 10))
    L = lum(fr); wash = colorize_map(L, [(0, (200, 190, 176)), (1, (248, 244, 234))])
    bg2 = Image.blend(bg, wash, 0.4)
    return Image.composite(Image.new("RGB", (W, H), (40, 36, 40)), bg2, e).convert("RGBA")
def s_dream(fr, fi, t):
    b = fr.filter(ImageFilter.GaussianBlur(10))
    out = ImageChops.screen(fr.convert("RGB"), b.convert("RGB"))
    out = Image.blend(out, Image.new("RGB", (W, H), (255, 226, 236)), 0.12)
    return ImageEnhance.Contrast(out).enhance(0.9).convert("RGBA")
def s_relief(fr, fi, t):
    g = fr.convert("L")
    e = ImageOps.autocontrast(g.filter(ImageFilter.EMBOSS), cutoff=2)
    L = (np.asarray(e, np.float32) / 255 - 0.5) * 1.6
    base = np.asarray(g, np.float32)[..., None] / 255
    stone = cached("stone", lambda: np.asarray(_paper(19, (176, 156, 128), 40), np.float32))
    out = stone * (0.55 + 0.5 * base) * (1 + L[..., None] * 0.9)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")

def s_pencil(fr, fi, t):
    g = fr.convert("L"); inv = ImageOps.invert(g).filter(ImageFilter.GaussianBlur(6))
    a = np.asarray(g, np.float32); b = np.asarray(inv, np.float32)
    dodge = np.clip(a * 255 / (256 - b), 0, 255) / 255
    dodge = dodge ** 3.2
    e = np.asarray(edges(fr, 3), np.float32) / 255
    p = cached("paper_p", lambda: np.asarray(_paper(23, (246, 244, 238), 12).convert("L"), np.float32))
    shade = (a / 255) * 0.35 + 0.65
    out = np.clip(p * dodge * shade * (1 - np.clip(e * 1.5, 0, 0.7)), 0, 255).astype(np.uint8)
    return Image.merge("RGB", [Image.fromarray(out)] * 3).convert("RGBA")

def s_oil(fr, fi, t):
    q = fr.convert("RGB").resize((W // 2, H // 2)).filter(ImageFilter.ModeFilter(9)).filter(ImageFilter.SMOOTH_MORE).resize((W, H), Image.BICUBIC)
    q = ImageEnhance.Color(q).enhance(1.35)
    canvas = cached("canvas", lambda: _paper(29, (128, 128, 128), 40))
    return ImageChops.overlay(q, canvas).convert("RGBA")

# nama: (fungsi, palet, mode karakter, warna teks utama, aksen)
STYLE_DEFS = {
    "wayang":     (s_wayang, "sunset", "sil", (255, 240, 220), (255, 200, 120)),
    "tinta":      (s_ink, "golden", "normal", (40, 30, 28), (140, 40, 30)),
    "neon":       (s_neon, "golden", "normal", (240, 250, 255), (120, 240, 255)),
    "kapur":      (s_chalk, "golden", "normal", (240, 244, 236), (250, 230, 150)),
    "cetakbiru":  (s_blueprint, "golden", "normal", (236, 246, 255), (255, 230, 150)),
    "piksel":     (s_pixel, "golden", "normal", (255, 250, 236), (255, 210, 110)),
    "sepia":      (s_sepia, "golden", "normal", (250, 236, 206), (255, 214, 150)),
    "kacapatri":  (s_glass, "dawn", "normal", (255, 248, 236), (255, 214, 120)),
    "manuskrip":  (s_manuscript, "golden", "normal", (54, 30, 18), (130, 34, 30)),
    "bulan":      (s_moon, "night", "normal", (236, 244, 255), (170, 200, 255)),
    "duotone":    (s_duotone, "golden", "normal", (255, 240, 220), (255, 214, 170)),
    "pasir":      (s_sand, "golden", "normal", (255, 240, 214), (255, 220, 150)),
    "mozaik":     (s_mosaic, "dawn", "normal", (255, 250, 240), (255, 220, 150)),
    "krayon":     (s_crayon, "noon", "normal", (40, 32, 30), (160, 50, 40)),
    "komik":      (s_comic, "noon", "normal", (255, 255, 255), (255, 220, 60)),
    "cukilkayu":  (s_woodcut, "golden", "normal", (26, 20, 18), (150, 30, 24)),
    "origami":    (s_origami, "dawn", "normal", (255, 250, 246), (255, 220, 180)),
    "zamrud":     (s_emerald, "golden", "normal", (255, 244, 210), (240, 206, 120)),
    "bayangmerah": (s_redshadow, "sunset", "sil", (255, 236, 210), (255, 190, 120)),
    "garis":      (s_line, "noon", "normal", (40, 36, 40), (150, 60, 40)),
    "vektor":     (s_flat, "golden", "normal", (250, 244, 232), (236, 206, 140)),
    "mimpi":      (s_dream, "dawn", "normal", (255, 250, 250), (255, 220, 230)),
    "relief":     (s_relief, "golden", "normal", (255, 246, 230), (255, 220, 160)),
    "pensil":     (s_pencil, "noon", "normal", (30, 30, 34), (90, 90, 100)),
    "catminyak":  (s_oil, "sunset", "normal", (255, 244, 226), (255, 206, 140)),
}

SIL = dict(tunic=(8, 6, 8), pants=(8, 6, 8), boots=(6, 5, 6), turban=(8, 6, 8), scarf=(8, 6, 8), skin=(8, 6, 8), cape=(8, 6, 8), quiver=True)
ROLES = {
    "hero":  dict(tunic=(36, 52, 86), pants=(70, 58, 50), boots=(40, 30, 26), turban=(168, 136, 96), scarf=(176, 40, 34), skin=(150, 110, 84), cape=None, quiver=False),
    "hero2": dict(tunic=(40, 80, 60), pants=(80, 66, 52), boots=(40, 30, 26), turban=(220, 210, 190), scarf=(230, 220, 200), skin=(150, 110, 84), cape=(110, 80, 54), quiver=False),
    "ally":  dict(tunic=(176, 160, 132), pants=(120, 104, 86), boots=(70, 56, 44), turban=(196, 184, 160), scarf=(186, 172, 146), skin=(150, 110, 84), cape=(120, 96, 70), quiver=False),
    "enemy": dict(tunic=(50, 30, 28), pants=(36, 30, 28), boots=(24, 20, 18), turban=(34, 26, 26), scarf=(34, 26, 26), skin=(120, 84, 64), cape=(60, 20, 20), quiver=False),
    "woman": dict(tunic=(60, 44, 60), pants=(60, 44, 60), boots=(40, 30, 36), turban=(60, 44, 60), scarf=(60, 44, 60), skin=(150, 110, 84), cape=(50, 36, 50), quiver=False),
    "archer": dict(tunic=(36, 52, 86), pants=(70, 58, 50), boots=(40, 30, 26), turban=(168, 136, 96), scarf=(176, 40, 34), skin=(150, 110, 84), cape=None, quiver=True),
}

class Ctx:
    def __init__(self, style):
        self.name = style; self.post, self.pal, self.mode, self.tcol, self.acc = STYLE_DEFS[style]
        self.D = Desert(self.pal, width=5000, horizon=HZ, sun_x=760, sun_y=1000 if self.pal != "night" else 760, seed=hash(style) % 97, trees=self.pal != "night")
        self.P = self.D.p
    def H(self, role="hero", s=1.0):
        st = dict(SIL) if self.mode == "sil" else dict(ROLES[role])
        if self.mode == "sil" and role == "archer": st["quiver"] = True
        return Human(st, s)
    def horse(self, coat="bay", s=1.0):
        hz = Horse(coat, s)
        if self.mode == "sil": hz.c = (8, 6, 8)
        return hz
    def camel(self, s=1.0):
        c = Camel(s)
        if self.mode == "sil": c.c = (8, 6, 8)
        return c

def fig(fr, ctx, h, P, facing, x, y, t, fast=False, **kw):
    if fast:
        h.draw(Offset(ImageDraw.Draw(fr), x, y), P, facing, t, kw.get("wind", 1.0), kw.get("bow"), kw.get("spear", False), 1.0)
    else:
        draw_human_sprite(fr, h, P, facing, x, y, t, ctx.P, **kw)

def hipy(s, foot=GR): return foot - 144 * s

# ============================================================ POSE TAMBAHAN
def pose_sujud(): return dict(torso=95, head=20, thR=92, kbR=165, thL=88, kbL=160, uaR=150, ebR=-20, uaL=146, ebL=-20, bob=92)
def pose_adzan(): return dict(torso=-4, head=-10, thR=6, kbR=4, thL=-6, kbL=4, uaR=150, ebR=150, uaL=146, ebL=150, bob=0)
def pose_raise(k=1.0): return dict(torso=-3, head=-6, thR=8, kbR=4, thL=-8, kbL=4, uaR=lerp(6, 170, k), ebR=0, uaL=-4, ebL=10, bob=0)
def pose_lie(): return dict(torso=90, head=0, thR=90, kbR=0, thL=92, kbL=0, uaR=60, ebR=0, uaL=80, ebL=0, bob=110)
def pose_sit(): return dict(torso=4, head=6, thR=86, kbR=90, thL=84, kbL=88, uaR=40, ebR=50, uaL=34, ebL=56, bob=60)
def pose_dig(ph): k = (math.sin(ph) + 1) / 2; return dict(torso=lerp(20, 50, k), head=10, thR=20, kbR=20, thL=-10, kbL=30, uaR=lerp(150, 60, k), ebR=10, uaL=lerp(140, 50, k), ebL=10, bob=lerp(0, 20, k))
def pose_give(k=1.0): return dict(torso=6, head=6, thR=8, kbR=6, thL=-8, kbL=6, uaR=lerp(6, 80, k), ebR=10, uaL=lerp(-4, 70, k), ebL=20, bob=0)

# ============================================================ ADEGAN (semua mengembalikan RGBA 1080x1920)
def bg(ctx, cx=900): return ctx.D.render(cx)

def sc_walk(ctx, t, T, p):
    cx = 800 + t * 110; fr = bg(ctx, cx)
    fig(fr, ctx, ctx.H(p.get("role", "hero"), 1.6), pose_walk(t * 4.2), 1, 470, hipy(1.6), t, wind=0.8)
    if p.get("follower"): fig(fr, ctx, ctx.H("ally", 1.3), pose_walk(t * 4.2 + 1), 1, 230, hipy(1.3, GR - 60), t, wind=0.8)
    ctx.D.foreground(fr, cx); return camera(fr, 1.0 + 0.05 * t / T, 540, 1350)

def sc_run(ctx, t, T, p):
    cx = 1200 + t * 480; fr = bg(ctx, cx)
    fig(fr, ctx, ctx.H(p.get("role", "hero"), 1.6), pose_run(t * 10.5), 1, 400, hipy(1.6) - 0, t, wind=1.6)
    ctx.D.foreground(fr, cx); return camera(fr, 1.0, 540, 1350, blur=2)

def sc_ride(ctx, t, T, p):
    n = p.get("n", 3); role = p.get("role", "ally"); d = p.get("dir", 1); cx = 1000 + t * 300 * d; fr = bg(ctx, cx)
    for i in range(n):
        s = 0.95 - 0.12 * (i % 3); x = (-250 + t * 330 - i * 250) if d > 0 else (W + 250 - t * 330 + i * 250); y = GR - 120 + (i % 3) * 50 - 60 * (i // 3)
        hz = ctx.horse(["bay", "grey", "dun", "black"][i % 4], s)
        draw_horse_sprite(fr, hz, hz.gallop(t * 9 + i), d, x, y, t, ctx.P, ctx.H(role, s), pose_ride(t * 9 + i), p.get("spear", True))
    dust_puffs(fr, [lambda ts, i=i: ((-250 + ts * 330 - i * 250 - 120) if d > 0 else (W + 250 - ts * 330 + i * 250 + 120), GR - 120 + (i % 3) * 50 - 60 * (i // 3)) for i in range(min(n, 4))], t, ctx.P, life=1.4, rate=0.08, max_r=80, alpha=0.4)
    return camera(fr, 1.0, 540, 1300)

def _banner(d, x, y, h, col, t, facing=1, w=90):
    d.line((x, y, x, y - h), fill=(60, 44, 30, 255), width=6)
    pts = [(x, y - h + 4 + i * 0) for i in range(1)]
    poly = [(x, y - h)]
    for i in range(1, 7): poly.append((x + facing * w * i / 6, y - h + 6 * math.sin(t * 6 + i)))
    for i in range(6, 0, -1): poly.append((x + facing * w * i / 6, y - h + w * 0.6 + 6 * math.sin(t * 6 + i)))
    poly.append((x, y - h + w * 0.6)); d.polygon(poly, fill=col + (255,))

def sc_armies(ctx, t, T, p):
    fr = bg(ctx, 1500); d = ImageDraw.Draw(fr)
    nL, nR = p.get("left", 3), p.get("right", 8)
    hl, hr = ctx.H("ally", 0.32), ctx.H("enemy", 0.32)
    for row in range(3):
        y = HZ + 120 + row * 60; s = 0.32 + row * 0.08
        hl.s = hr.s = s
        for i in range(nL * 4):
            x = 60 + i * (36 + row * 6)
            if x > 470: break
            fig(fr, ctx, hl, pose_stand(t + i), 1, x, y - 144 * s, t, fast=True, spear=(i % 3 == 0))
        for i in range(nR * 4):
            x = W - 60 - i * (26 + row * 4)
            if x < 600: break
            fig(fr, ctx, hr, pose_stand(t + i), -1, x, y - 144 * s, t, fast=True, spear=(i % 2 == 0))
    d = ImageDraw.Draw(fr)
    _banner(d, 250, HZ + 200, 200, ctx.acc, t, 1); _banner(d, 860, HZ + 200, 200, (60, 20, 20), t, -1)
    if p.get("clash") and t > T * 0.5:
        dust_puffs(fr, [lambda ts: (540, HZ + 260)], t, ctx.P, life=2.0, rate=0.06, max_r=220, alpha=0.5)
    return camera(fr, 1.0 + 0.08 * t / T, 540, HZ + 250)

def _house(d, x, y, w, h, col, door=True):
    d.rectangle((x, y - h, x + w, y), fill=col + (255,)); d.rectangle((x - 4, y - h - 8, x + w + 4, y - h), fill=tuple(int(v * 0.8) for v in col) + (255,))
    if door: d.rectangle((x + w * 0.4, y - h * 0.5, x + w * 0.6, y), fill=(30, 22, 18, 255))

def _palm(d, x, y, s, col):
    d.line((x, y, x + 10 * s, y - 160 * s), fill=col + (255,), width=int(8 * s) + 1)
    for a in range(0, 360, 45):
        r = math.radians(a); d.line((x + 10 * s, y - 160 * s, x + 10 * s + math.cos(r) * 70 * s, y - 160 * s + abs(math.sin(r)) * 30 * s - 10 * s), fill=col + (255,), width=int(6 * s) + 1)

def sc_city(ctx, t, T, p):
    fr = bg(ctx, 700); d = ImageDraw.Draw(fr); rng = np.random.default_rng(p.get("seed", 3))
    wall = lerpc(ctx.P["mid"], ctx.P["shadow"], 0.3)
    for i in range(16):
        x = rng.uniform(-40, W); w_ = rng.uniform(70, 160); h = rng.uniform(70, 150); y = HZ + 70 + rng.uniform(0, 120)
        _house(d, x, y, w_, h, lerpc(wall, ctx.P["rim"], rng.uniform(0, 0.25)))
    for i in range(6): _palm(d, rng.uniform(0, W), HZ + 120 + rng.uniform(0, 160), rng.uniform(0.8, 1.4), ctx.P["shadow"])
    if p.get("walkers", True):
        for i in range(4):
            fig(fr, ctx, ctx.H(["ally", "hero2", "ally", "woman"][i], 0.8), pose_walk(t * 4 + i), 1 if i % 2 else -1, (100 + i * 260 + (t * 40 if i % 2 else -t * 40)) % W, hipy(0.8, GR - 40 - i * 20), t, fast=True)
    return camera(fr, 1.0 + 0.06 * t / T, 540, 1350)

def _kaaba(fr, x, y, s, ctx, glow=0.0):
    d = ImageDraw.Draw(fr)
    if glow > 0: fr.alpha_composite(radial(W, H, x, y - 150 * s, 500 * s, 500 * s, (255, 236, 190), 1.4, glow)); d = ImageDraw.Draw(fr)
    d.polygon([(x - 160 * s, y), (x + 120 * s, y), (x + 120 * s, y - 280 * s), (x - 160 * s, y - 280 * s)], fill=(14, 12, 14, 255))
    d.polygon([(x + 120 * s, y), (x + 200 * s, y - 40 * s), (x + 200 * s, y - 310 * s), (x + 120 * s, y - 280 * s)], fill=(24, 22, 24, 255))
    d.polygon([(x - 160 * s, y - 280 * s), (x + 120 * s, y - 280 * s), (x + 200 * s, y - 310 * s), (x - 80 * s, y - 310 * s)], fill=(34, 30, 34, 255))
    d.rectangle((x - 160 * s, y - 220 * s, x + 120 * s, y - 196 * s), fill=(200, 160, 70, 255))
    d.polygon([(x + 120 * s, y - 220 * s), (x + 200 * s, y - 250 * s), (x + 200 * s, y - 226 * s), (x + 120 * s, y - 196 * s)], fill=(170, 130, 56, 255))

def sc_kaaba(ctx, t, T, p):
    fr = bg(ctx, 600); d = ImageDraw.Draw(fr)
    d.rectangle((0, HZ + 80, W, H), fill=lerpc(ctx.P["ground"][0][1], (230, 220, 200), 0.3) + (255,))
    _kaaba(fr, 540, HZ + 420, 1.3, ctx, glow=p.get("glow", 0.0) * fade(t, 0.5, 2.0))
    if p.get("tawaf", True):
        for i in range(10):
            a = t * 0.5 + i * 0.63; x = 560 + math.cos(a) * 420; y = HZ + 470 + math.sin(a) * 90
            if math.sin(a) > 0 or True:
                fig(fr, ctx, ctx.H("ally", 0.55), pose_walk(t * 4 + i), -1 if math.sin(a) > 0 else 1, x, hipy(0.55, y), t, fast=True)
    return camera(fr, 1.0 + 0.08 * t / T, 540, 1350)

def sc_trench(ctx, t, T, p):
    fr = bg(ctx, 1100); d = ImageDraw.Draw(fr)
    d.polygon([(0, 1380), (W, 1300), (W, 1380), (0, 1470)], fill=(40, 24, 18, 255))
    d.polygon([(0, 1470), (W, 1380), (W, 1410), (0, 1500)], fill=(90, 58, 36, 255))
    for i in range(4):
        x = 140 + i * 240
        fig(fr, ctx, ctx.H("ally", 0.95), pose_dig(t * 4 + i), 1, x, hipy(0.95, 1620 - i * 10), t, fast=i > 1)
        if (t * 4 + i) % 6.28 < 1.2:
            d = ImageDraw.Draw(fr); d.ellipse((x + 60, 1420 - 30, x + 100, 1420), fill=(120, 80, 50, 255))
    if p.get("enemies"):
        for i in range(6):
            fig(fr, ctx, ctx.H("enemy", 0.45), pose_stand(t + i), -1, 640 + i * 70, hipy(0.45, 1290 - i * 4), t, fast=True, spear=True)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1400)

def sc_storm(ctx, t, T, p):
    fr = bg(ctx, 1600); d = ImageDraw.Draw(fr)
    for i in range(5):   # tenda roboh
        x = 120 + i * 200; k = ease((t - 1.0 - i * 0.5) / 1.5)
        top = (x + 80 * k, HZ + 180 + 60 * k)
        d.polygon([(x - 80, HZ + 260), top, (x + 80 + 60 * k, HZ + 260)], fill=(120, 90, 60, 255))
    rng = np.random.default_rng(4)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for i in range(160):
        x = (rng.uniform(0, W * 3) - t * 2400) % (W + 400) - 200; y = rng.uniform(300, 1800)
        ld.line((x, y, x + rng.uniform(100, 380), y - 20), fill=(220, 200, 170, 120), width=3)
    fr.alpha_composite(L)
    mist_col = lerpc(ctx.P["haze"], (200, 170, 130), 0.5)
    fr.alpha_composite(Image.new("RGBA", (W, H), mist_col + (int(90 * fade(t, 0.5, 2)),)))
    return camera(fr, 1.0, 540, 1300, shake=0.6, t=t, blur=2)

def sc_hill(ctx, t, T, p):
    fr = bg(ctx, 1300); d = ImageDraw.Draw(fr)
    hill = [(0, 1500), (120, 1250), (320, 1150), (520, 1240), (680, 1500)]
    d.polygon(hill + [(680, H), (0, H)], fill=lerpc(ctx.P["mid"], ctx.P["shadow"], 0.45) + (255,))
    leave = p.get("leave", False) and t > T * 0.45
    for i in range(6):
        x = 180 + i * 50; y = 1180 + abs(i - 2.5) * 14
        if leave: x += (t - T * 0.45) * (200 + i * 40); y += (t - T * 0.45) * 160
        fig(fr, ctx, ctx.H("archer", 0.5), pose_aim(0.6) if not leave else pose_run(t * 9 + i), 1, x, hipy(0.5, y), t, fast=True, bow=0.6 if not leave else None)
    for i in range(8):
        fig(fr, ctx, ctx.H("ally", 0.55), pose_stand(t + i), 1, 700 + i * 45, hipy(0.55, 1560 + (i % 2) * 20), t, fast=True, spear=True)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1350)

def sc_cave(ctx, t, T, p):
    fr = bg(ctx, 900); d = ImageDraw.Draw(fr)
    d.polygon([(-50, H), (-50, 1000), (300, 860), (620, 900), (900, 1050), (W + 50, 1150), (W + 50, H)], fill=lerpc(ctx.P["mid"], ctx.P["shadow"], 0.5) + (255,))
    d.ellipse((330, 1180, 620, 1400), fill=(4, 4, 6, 255))
    d.chord((330, 1180, 620, 1400), 180, 360, fill=(4, 4, 6, 255))
    if p.get("trackers", True):
        for i in range(3):
            x = 900 - t * 50 - i * 90
            fig(fr, ctx, ctx.H("enemy", 0.6), pose_walk(t * 3 + i) if t < T * 0.6 else pose_stand(t), -1, x, hipy(0.6, 1500 + i * 10), t, fast=True)
    for i in range(6):   # jejak kaki
        x = 700 + i * 60; d.ellipse((x, 1560 + (i % 2) * 14, x + 18, 1568 + (i % 2) * 14), fill=(0, 0, 0, 90))
    return camera(fr, 1.0 + 0.08 * t / T, 480, 1300)

def sc_well(ctx, t, T, p):
    fr = bg(ctx, 700); d = ImageDraw.Draw(fr)
    d.ellipse((330, 1420, 750, 1520), fill=(70, 56, 46, 255)); d.rectangle((330, 1340, 750, 1470), fill=(130, 110, 90, 255)); d.ellipse((330, 1290, 750, 1390), fill=(150, 128, 104, 255)); d.ellipse((370, 1305, 710, 1375), fill=(20, 30, 40, 255))
    d.line((360, 1340, 360, 1080), fill=(70, 50, 34, 255), width=12); d.line((720, 1340, 720, 1080), fill=(70, 50, 34, 255), width=12); d.line((340, 1090, 740, 1090), fill=(70, 50, 34, 255), width=12)
    by = 1120 + 180 * (0.5 + 0.5 * math.sin(t * 1.5)); d.line((540, 1090, 540, by), fill=(200, 180, 140, 255), width=3); d.rectangle((520, by, 560, by + 40), fill=(110, 80, 50, 255))
    for i, x in enumerate((160, 900)):
        fig(fr, ctx, ctx.H("ally" if i else "hero2", 1.1), pose_give(0.5) if i == 0 else pose_stand(t), 1 if i == 0 else -1, x, hipy(1.1, 1640), t)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1350)

def sc_market(ctx, t, T, p):
    fr = bg(ctx, 800); d = ImageDraw.Draw(fr); rng = np.random.default_rng(6)
    for i in range(4):
        x = -20 + i * 290; col = [(170, 60, 40), (60, 100, 140), (200, 160, 60), (90, 130, 80)][i]
        d.rectangle((x + 20, 1300, x + 250, 1480), fill=(90, 66, 46, 255))
        d.polygon([(x, 1300), (x + 270, 1300), (x + 240, 1230), (x + 30, 1230)], fill=col + (255,))
        for j in range(4): d.ellipse((x + 40 + j * 50, 1400, x + 80 + j * 50, 1440), fill=tuple(int(v * 0.8) for v in col) + (255,))
    for i in range(5):
        fig(fr, ctx, ctx.H(["ally", "hero", "woman", "ally", "hero2"][i], 0.95), pose_walk(t * 4 + i), 1 if i % 2 else -1, (i * 240 + (t * 60 if i % 2 else -t * 60)) % (W + 200) - 100, hipy(0.95, 1660 - (i % 2) * 30), t, fast=i > 1)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1400)

def sc_sea(ctx, t, T, p):
    fr = ctx.D.sky.copy(); d = ImageDraw.Draw(fr)
    sea = vgrad(H - HZ, [(0, lerpc(ctx.P["haze"], (40, 80, 120), 0.5)), (1, (14, 30, 50))]); fr.paste(sea, (0, HZ))
    d = ImageDraw.Draw(fr)
    for i in range(30):
        y = HZ + 20 + i ** 1.5 * 6; d.line((0, y + 6 * math.sin(t * 2 + i), W, y + 6 * math.sin(t * 2 + i + 1)), fill=(255, 255, 255, 30), width=2)
    x = 200 + t * 60; y = 1420 + 12 * math.sin(t * 1.6); rock = 3 * math.sin(t * 1.6)
    d.polygon([(x - 220, y - 40), (x + 240, y - 40), (x + 180, y + 40), (x - 170, y + 40)], fill=(70, 46, 30, 255))
    d.line((x, y - 40, x, y - 420), fill=(60, 40, 26, 255), width=10)
    d.polygon([(x + 8, y - 400), (x + 200, y - 160 + rock * 4), (x + 8, y - 120)], fill=(232, 220, 196, 255))
    for i in range(4): fig(fr, ctx, ctx.H(["ally", "woman", "hero2", "ally"][i], 0.45), pose_stand(t + i), 1, x - 150 + i * 60, y - 40 - 144 * 0.45, t, fast=True)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1350)

def sc_tree(ctx, t, T, p):
    fr = bg(ctx, 1000); d = ImageDraw.Draw(fr)
    acacia(d, 540, 1320, 5.5, dict(shadow=ctx.P["shadow"]))
    for row in range(3):
        for i in range(9):
            x = 90 + i * 110 + (row % 2) * 50; y = 1420 + row * 90; s = 0.5 + row * 0.12
            fig(fr, ctx, ctx.H("ally", s), pose_sit() if (i + row) % 3 else pose_raise(0.8 * fade(t, 1.0 + i * 0.1, 0.6)), 1 if x < 540 else -1, x, hipy(s, y), t, fast=True)
    return camera(fr, 1.0 + 0.06 * t / T, 540, 1400)

def sc_banner(ctx, t, T, p):
    fr = bg(ctx, 2200 + t * 40); h = ctx.H(p.get("role", "hero2"), 1.6)
    fig(fr, ctx, h, pose_raise(ease(t / 1.2)), 1, 470, hipy(1.6), t, wind=1.2)
    J = h.joints(pose_raise(ease(t / 1.2)), 1); wx, wy = 470 + J["wrR"][0], hipy(1.6) + J["wrR"][1]
    _banner(ImageDraw.Draw(fr), wx, wy + 260, 520, p.get("col", ctx.acc), t, 1, 240)
    if p.get("fort"):
        d = ImageDraw.Draw(fr)
        for i in range(5): d.rectangle((620 + i * 90, HZ - 60, 690 + i * 90, HZ + 120), fill=(90, 70, 56, 255))
    motes(fr, t, ctx.P, 50, 5, 0.6)
    return camera(fr, 1.05, 560, 1250)

def sc_fortress(ctx, t, T, p):
    fr = bg(ctx, 1400); d = ImageDraw.Draw(fr); wall = lerpc(ctx.P["mid"], (90, 70, 56), 0.5)
    d.rectangle((120, 1000, 960, 1400), fill=wall + (255,))
    for i in range(10): d.rectangle((120 + i * 88, 960, 170 + i * 88, 1000), fill=wall + (255,))
    for x in (120, 880): d.rectangle((x - 30, 900, x + 110, 1400), fill=tuple(int(v * 0.85) for v in wall) + (255,))
    open_ = ease((t - T * 0.5) / 1.5) if p.get("open") else 0
    d.rectangle((460, 1180, 620, 1400), fill=(30, 20, 16, 255)); d.rectangle((460, 1180, 540 - 80 * open_, 1400), fill=(110, 70, 40, 255)); d.rectangle((540 + 80 * open_, 1180, 620, 1400), fill=(110, 70, 40, 255))
    for i in range(6): fig(fr, ctx, ctx.H("ally", 0.6), pose_walk(t * 4 + i) if open_ > 0 else pose_stand(t + i), 1, 100 + i * 80 + open_ * 200, hipy(0.6, 1600 + (i % 2) * 20), t, fast=True, spear=i % 2 == 0)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1300)

def sc_swords(ctx, t, T, p):
    fr = bg(ctx, 3000); d = ImageDraw.Draw(fr)
    fr.alpha_composite(radial(W, H, 540, 1100, 600, 600, ctx.P["sun"], 1.5, 0.35)); d = ImageDraw.Draw(fr)
    n = min(9, int(t / (T / 9.5)) + 1)
    for i in range(n):
        x = 130 + (i % 5) * 200; y = 1500 + (i // 5) * 130; a = -0.5 + (i % 3) * 0.4
        for half, off in ((0, 0), (1, 70)):
            cx_, cy_ = x + off * math.cos(a), y + off * math.sin(a)
            d.line((cx_, cy_, cx_ + 60 * math.cos(a + half * 0.3), cy_ + 60 * math.sin(a + half * 0.3)), fill=(210, 210, 216, 255), width=8)
        d.line((x - 30 * math.cos(a), y - 30 * math.sin(a), x, y), fill=(90, 60, 36, 255), width=12)
    tx = 540; d.text((tx, 1300), f"{n}", font=F(LORA_B, 160), fill=ctx.acc + (255,), anchor="mm")
    return camera(fr, 1.0, 540, 1350)

def sc_sunrock(ctx, t, T, p):
    fr = bg(ctx, 2400); fr.alpha_composite(radial(W, H, 760, 900, 900, 700, (255, 240, 200), 1.2, 0.55 + 0.1 * math.sin(t * 2)))
    h = ctx.H(p.get("role", "hero"), 1.3); fig(fr, ctx, h, pose_lie(), 1, 420, hipy(1.3, 1640) , t, wind=0.2, shadow=False)
    d = ImageDraw.Draw(fr); d.ellipse((430, 1380, 700, 1560), fill=(120, 100, 84, 255)); d.chord((440, 1385, 640, 1500), 190, 300, fill=(170, 150, 120, 255))
    return camera(fr, 1.0 + 0.08 * t / T, 540, 1450)

def sc_adzan(ctx, t, T, p):
    fr = bg(ctx, 700); d = ImageDraw.Draw(fr)
    _house(d, 300, 1500, 480, 300, lerpc(ctx.P["mid"], ctx.P["rim"], 0.2), door=True)
    fig(fr, ctx, ctx.H(p.get("role", "hero"), 1.0), pose_adzan(), 1, 540, hipy(1.0, 1200), t, wind=0.8, shadow=False)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for k in range(4):
        dt = (t * 0.7 + k * 0.25) % 1.0; r = 80 + dt * 600
        ld.arc((560 - r, 1000 - r * 0.7, 560 + r, 1000 + r * 0.7), -60, 60, fill=ctx.acc + (int(200 * (1 - dt)),), width=5)
        ld.arc((520 - r, 1000 - r * 0.7, 520 + r, 1000 + r * 0.7), 120, 240, fill=ctx.acc + (int(200 * (1 - dt)),), width=5)
    fr.alpha_composite(L)
    return camera(fr, 1.0 + 0.06 * t / T, 540, 1250)

def sc_scroll(ctx, t, T, p):
    fr = bg(ctx, 500); fr.alpha_composite(Image.new("RGBA", (W, H), (20, 12, 8, 110)))
    fr.alpha_composite(radial(W, H, 540, 1250, 380, 380, (255, 200, 120), 1.6, 0.7))
    d = ImageDraw.Draw(fr); d.ellipse((510, 1320, 570, 1350), fill=(255, 220, 150, 255))
    fig(fr, ctx, ctx.H(p.get("role", "hero2"), 1.2), pose_sit(), 1, 320, hipy(1.2, 1640), t, wind=0.2)
    if p.get("other", True): fig(fr, ctx, ctx.H("woman", 1.1), pose_sit(), -1, 780, hipy(1.1, 1640), t, wind=0.2)
    d = ImageDraw.Draw(fr); w_ = 160 * ease(t / 1.5)
    d.rectangle((540 - w_, 1380, 540 + w_, 1470), fill=(236, 220, 180, 255))
    for i in range(4): d.line((540 - w_ + 20, 1400 + i * 18, 540 + w_ - 20, 1400 + i * 18), fill=(80, 60, 40, 255), width=2)
    return camera(fr, 1.0 + 0.08 * t / T, 540, 1400)

def sc_give(ctx, t, T, p):
    fr = bg(ctx, 900); d = ImageDraw.Draw(fr)
    n = int(clamp(t / (T * 0.7)) * p.get("piles", 6))
    for i in range(n):
        x = 480 + (i % 3) * 70; y = 1560 - (i // 3) * 40
        d.ellipse((x - 40, y - 24, x + 40, y + 24), fill=(200, 160, 60, 255)); d.ellipse((x - 30, y - 22, x + 30, y + 6), fill=(240, 206, 110, 255))
    fig(fr, ctx, ctx.H(p.get("role", "hero2"), 1.4), pose_give(ease(t / 1.2)), 1, 300, hipy(1.4), t, wind=0.5)
    motes(fr, t, ctx.P, 60, 7, 0.8)
    return camera(fr, 1.0 + 0.06 * t / T, 540, 1400)

def sc_shield(ctx, t, T, p):
    fr = bg(ctx, 2600); h = ctx.H(p.get("role", "hero2"), 1.5)
    fig(fr, ctx, h, pose_raise(1.0), -1, 560, hipy(1.5), t, wind=1.0)
    d = ImageDraw.Draw(fr); rng = np.random.default_rng(2)
    for i in range(10):
        k = ((t * 1.4 + i * 0.37) % 1.0); sx = W + 100 - k * 450; sy = 700 + i * 30 + k * 160
        d.line((sx, sy, sx + 80, sy - 20), fill=(110, 76, 46, 255), width=5)
    return camera(fr, 1.0 + 0.05 * t / T, 560, 1250, shake=0.2, t=t)

def sc_night(ctx, t, T, p):
    fr = bg(ctx, 600)
    fr.alpha_composite(Image.new("RGBA", (W, H), (8, 10, 30, 120 if ctx.pal != "night" else 0)))
    d = ImageDraw.Draw(fr); rng = np.random.default_rng(3)
    for i in range(150):
        x, y = rng.uniform(0, W), rng.uniform(0, HZ - 100); b = int(120 + 120 * math.sin(t * 2 + i)); d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=(b, b, b, 255))
    d.ellipse((760, 420, 860, 520), fill=(240, 240, 230, 255)); d.ellipse((790, 410, 890, 510), fill=ctx.P["sky"][0][1] + (255,))
    fig(fr, ctx, ctx.H(p.get("role", "hero"), 1.3), pose_sit() if p.get("sit", True) else pose_stand(t), 1, 460, hipy(1.3, 1640), t, wind=0.3)
    return camera(fr, 1.0 + 0.06 * t / T, 520, 1350)

def sc_prayer(ctx, t, T, p):
    fr = bg(ctx, 700)
    for row in range(3):
        for i in range(7):
            s = 0.55 + row * 0.15; x = 120 + i * 140 + (row % 2) * 40; y = 1380 + row * 110
            ph = (t * 0.25) % 1.0
            P = pose_stand(t) if ph < 0.4 else (pose_sujud() if ph > 0.7 else pose_kneel(1.0))
            fig(fr, ctx, ctx.H("ally", s), P, 1, x, hipy(s, y), t, fast=True)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1450)

def sc_caravan(ctx, t, T, p):
    cx = 800 + t * 60; fr = bg(ctx, cx)
    for i in range(5):
        c = ctx.camel(0.7 - 0.05 * i); draw_camel_sprite(fr, c, c.walk(t * 2 + i), 1, 100 + i * 200 + t * 40, GR - 60 - i * 40, t, ctx.P)
    fig(fr, ctx, ctx.H(p.get("role", "ally"), 1.0), pose_walk(t * 3.6), 1, 1000 - 0 + t * 40 - 100, hipy(1.0, GR - 10), t, fast=False)
    return camera(fr, 1.0, 540, 1350)

def sc_embrace(ctx, t, T, p):   # dua sahabat bersaudara / berbincang
    fr = bg(ctx, 1000); k = ease(t / 1.5)
    fig(fr, ctx, ctx.H(p.get("a", "hero2"), 1.4), pose_give(0.5 * k), 1, 330, hipy(1.4), t, wind=0.5)
    fig(fr, ctx, ctx.H(p.get("b", "ally"), 1.4), pose_give(0.5 * k), -1, 760, hipy(1.4), t, wind=0.5)
    motes(fr, t, ctx.P, 40, 9, 0.6)
    return camera(fr, 1.0 + 0.06 * t / T, 540, 1400)

def sc_plague(ctx, t, T, p):
    fr = bg(ctx, 1800); fr.alpha_composite(Image.new("RGBA", (W, H), (40, 60, 40, int(90 * fade(t, 0.3, 2)))))
    for i in range(5): fig(fr, ctx, ctx.H("ally", 0.7), pose_stand(t + i), 1 if i < 3 else -1, 160 + i * 190, hipy(0.7, 1560 + (i % 2) * 30), t, fast=True, spear=i % 2 == 0)
    fig(fr, ctx, ctx.H("hero2", 1.3), pose_stand(t), 1, 540, hipy(1.3, 1680), t, wind=0.4)
    mist_ = rb_fog(ctx, t); fr.alpha_composite(mist_)
    return camera(fr, 1.0 + 0.05 * t / T, 540, 1400)

def rb_fog(ctx, t):
    rng = np.random.default_rng(1); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i in range(30):
        x = (rng.uniform(0, W * 2) + t * 40) % (W + 400) - 200; y = rng.uniform(1100, 1700); r = rng.uniform(120, 260)
        d.ellipse((x - r, y - r * 0.3, x + r, y + r * 0.3), fill=(170, 190, 170, 40))
    return L.filter(ImageFilter.GaussianBlur(30))

def sc_quote(ctx, t, T, p):   # latar tenang untuk ayat/hadis penutup
    fr = bg(ctx, 400)
    fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 70)))
    fig(fr, ctx, ctx.H(p.get("role", "hero"), 1.2), pose_stand(t), -1, 540, hipy(1.2, 1700), t, wind=0.5)
    motes(fr, t, ctx.P, 60, 21, 0.6)
    return camera(fr, lerp(1.0, 1.08, t / T), 540, 1350)

SCENES = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}
