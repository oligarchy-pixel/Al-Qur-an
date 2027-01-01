"""anim2d - mesin animasi 2D sinematik untuk kisah para sahabat (@alurziyadahku).

Karakter tanpa wajah (sorban + litsam), kuda, unta, busur & panah, latar gurun paralaks,
kamera virtual, debu, bloom, grading warna, grain. Dipakai ulang oleh setiap skrip cerita.
"""
import math, os, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H, FPS = int(os.environ.get("ANIM_W", 1920)), int(os.environ.get("ANIM_H", 1080)), 24   # ANIM_W=1080 ANIM_H=1920 untuk vertikal
FONT_DIR = os.environ.get("ANIM_FONTS", "/tmp/claude-0/s/168649344305/scratchpad/fonts")
SUN = (-0.8, -0.35)          # arah datang cahaya matahari (dari kiri atas) untuk cahaya tepi

def F(path, size): return ImageFont.truetype(os.path.join(FONT_DIR, path), size)
AR = "fontsource-amiri-5.3.0/package/files/amiri-arabic-700-normal.woff"
LORA_R = "fontsource-lora-5.3.0/package/files/lora-latin-400-normal.woff"
LORA_I = "fontsource-lora-5.3.0/package/files/lora-latin-400-italic.woff"
LORA_B = "fontsource-lora-5.3.0/package/files/lora-latin-600-normal.woff"
MONO = "fontsource-space-mono-5.3.0/package/files/space-mono-latin-400-normal.woff"
MONT = "mont/package/files/montserrat-latin-500-normal.woff"

# ------------------------------------------------------------------ util
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def fade(t, t0, d=0.5): return ease((t - t0) / d)
def lerp(a, b, x): return a + (b - a) * x
def lerpc(a, b, x): return tuple(int(lerp(a[i], b[i], x)) for i in range(len(a)))

def vgrad(h, stops, w=W):
    ys = np.linspace(0, 1, h); out = np.zeros((h, 3), np.float32)
    for c in range(3): out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.repeat(out[:, None, :], w, axis=1).clip(0, 255).astype(np.uint8)).convert("RGBA")

def radial(w, h, cx, cy, rx, ry, color, power=2.0, strength=1.0):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    a = np.clip(1 - d, 0, 1) ** power * strength
    L = np.zeros((h, w, 4), np.float32); L[..., :3] = color; L[..., 3] = np.clip(a, 0, 1) * 255
    return Image.fromarray(L.astype(np.uint8), "RGBA")

def ridge(n, rough, seed):
    r = np.random.default_rng(seed); size = 1
    while size < n: size *= 2
    y = np.zeros(size + 1); y[0], y[-1] = r.uniform(0.3, 0.7), r.uniform(0.3, 0.7)
    step, amp = size, 1.0
    while step > 1:
        half = step // 2
        for i in range(half, size, step): y[i] = (y[i - half] + y[i + half]) / 2 + r.uniform(-amp, amp)
        amp *= rough; step = half
    y = y[:n]; y -= y.min(); return y / (y.max() + 1e-9)

def alpha_mul(im, a):
    if a >= 0.999: return im
    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im

# ------------------------------------------------------------------ palet waktu
PALETTES = {
    "dawn":   dict(sky=[(0, (40, 46, 72)), (0.45, (150, 120, 120)), (0.62, (236, 170, 110)), (0.68, (250, 205, 150))],
                   haze=(232, 180, 140), far=(120, 96, 100), mid=(150, 108, 82), ground=[(0, (196, 146, 100)), (1, (120, 82, 56))],
                   sun=(255, 232, 190), rim=(255, 214, 160), shadow=(60, 36, 30)),
    "golden": dict(sky=[(0, (70, 74, 96)), (0.4, (196, 140, 96)), (0.6, (244, 176, 102)), (0.68, (255, 214, 150))],
                   haze=(240, 176, 116), far=(150, 104, 84), mid=(176, 116, 72), ground=[(0, (210, 150, 92)), (1, (128, 80, 46))],
                   sun=(255, 236, 190), rim=(255, 210, 140), shadow=(70, 40, 24)),
    "sunset": dict(sky=[(0, (36, 30, 58)), (0.35, (150, 70, 80)), (0.58, (236, 110, 70)), (0.68, (255, 170, 100))],
                   haze=(230, 120, 90), far=(90, 50, 60), mid=(110, 62, 52), ground=[(0, (150, 84, 56)), (1, (60, 34, 30))],
                   sun=(255, 200, 140), rim=(255, 170, 110), shadow=(30, 16, 18)),
}

# ------------------------------------------------------------------ latar gurun
class Desert:
    """Latar berlapis paralaks. Setiap lapisan punya faktor paralaks f (0=diam, 1=tanah)."""
    def __init__(self, palette="golden", width=6000, horizon=600, sun_x=1300, sun_y=520, seed=1, trees=True, rocks=True):
        self.p = PALETTES[palette]; self.hz = horizon; self.width = width; self.sun = (sun_x, sun_y)
        rng = np.random.default_rng(seed); P = self.p
        self.sky = vgrad(H, P["sky"] + [(1, P["sky"][-1][1])])
        self.sky.alpha_composite(radial(W, H, sun_x, sun_y, 900, 520, P["sun"], 1.6, 0.55))
        sd = ImageDraw.Draw(self.sky)
        sd.ellipse((sun_x - 46, sun_y - 46, sun_x + 46, sun_y + 46), fill=P["sun"] + (255,))
        self.layers = []
        def band(f, base, amp, col, rough, sd_):
            w = int(W + width * f + 400)
            L = Image.new("RGBA", (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            yv = ridge(max(64, w // 6), rough, sd_); xs = np.linspace(0, w, len(yv))
            d.polygon([(0, H)] + [(x, base - amp * y) for x, y in zip(xs, yv)] + [(w, H)], fill=col + (255,))
            return L
        # gunung jauh -> bukit
        self.layers.append((0.06, band(0.06, horizon - 10, 170, lerpc(P["far"], P["haze"], 0.55), 0.55, seed + 1)))
        self.layers.append((0.15, band(0.15, horizon + 5, 120, lerpc(P["far"], P["haze"], 0.25), 0.5, seed + 2)))
        self.layers.append((0.32, band(0.32, horizon + 25, 60, lerpc(P["mid"], P["haze"], 0.2), 0.45, seed + 3)))
        # tanah utama (f=1) dengan batu, rumput kering, akasia
        gw = int(W + width + 400)
        g = vgrad(H - horizon, P["ground"], gw)
        G = Image.new("RGBA", (gw, H), (0, 0, 0, 0)); G.paste(g, (0, horizon))
        d = ImageDraw.Draw(G)
        for _ in range(int(gw / 3)):        # tekstur kerikil
            x, y = rng.uniform(0, gw), rng.uniform(horizon + 4, H)
            k = (y - horizon) / (H - horizon); r = 1 + 4 * k
            c = lerpc(P["ground"][0][1], P["shadow"], rng.uniform(0.15, 0.5))
            d.ellipse((x - r * 1.6, y - r * 0.6, x + r * 1.6, y + r * 0.6), fill=c + (int(rng.uniform(60, 180)),))
        if rocks:
            for _ in range(int(gw / 160)):
                x, y = rng.uniform(0, gw), rng.uniform(horizon + 30, H - 20)
                k = (y - horizon) / (H - horizon); r = (8 + 40 * k) * rng.uniform(0.5, 1.4)
                d.ellipse((x - r * 1.4 + r * 0.6, y - r * 0.15, x + r * 1.4 + r * 1.6, y + r * 0.25), fill=P["shadow"] + (110,))
                d.chord((x - r * 1.4, y - r, x + r * 1.4, y + r * 0.5), 180, 360, fill=lerpc(P["mid"], P["shadow"], 0.35) + (255,))
                d.chord((x - r * 1.1, y - r * 0.95, x + r * 0.5, y + r * 0.2), 190, 300, fill=lerpc(P["mid"], P["rim"], 0.35) + (255,))
        for _ in range(int(gw / 60)):        # rumput kering
            x, y = rng.uniform(0, gw), rng.uniform(horizon + 10, H)
            k = (y - horizon) / (H - horizon); hgt = 4 + 26 * k
            for j in range(5):
                d.line((x, y, x + rng.uniform(-1, 1) * hgt * 0.6, y - hgt * rng.uniform(0.5, 1)), fill=lerpc(P["mid"], P["shadow"], 0.4) + (200,), width=max(1, int(k * 3)))
        if trees:
            for _ in range(int(gw / 900)):
                x = rng.uniform(0, gw); y = rng.uniform(horizon + 15, horizon + 160); k = (y - horizon) / (H - horizon)
                acacia(d, x, y, 0.4 + 2.2 * k, P)
        self.layers.append((1.0, G))
        # latar depan (semak buram, f>1)
        fw = int(W + width * 1.5 + 400)
        FG = Image.new("RGBA", (fw, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(FG)
        for _ in range(int(fw / 700)):
            x = rng.uniform(0, fw); y = H + rng.uniform(-40, 60); r = rng.uniform(70, 160)
            for j in range(9):
                cx_, cy_ = x + rng.uniform(-r, r), y - rng.uniform(0, r)
                fd.ellipse((cx_ - r * 0.5, cy_ - r * 0.4, cx_ + r * 0.5, cy_ + r * 0.4), fill=P["shadow"] + (255,))
        self.fg = FG.filter(ImageFilter.GaussianBlur(10))

    def render(self, cam_x, fg=True):
        fr = self.sky.copy()
        for f, L in self.layers:
            x0 = int(200 + cam_x * f)
            fr.alpha_composite(L.crop((x0, 0, x0 + W, H)))
        return fr

    def foreground(self, fr, cam_x):
        x0 = int(200 + cam_x * 1.5)
        fr.alpha_composite(self.fg.crop((x0, 0, x0 + W, H)))

def acacia(d, x, y, s, P):
    col = P["shadow"] + (255,)
    d.line((x, y, x - 6 * s, y - 60 * s), fill=col, width=max(2, int(7 * s)))
    d.line((x - 6 * s, y - 60 * s, x - 40 * s, y - 95 * s), fill=col, width=max(2, int(5 * s)))
    d.line((x - 6 * s, y - 60 * s, x + 35 * s, y - 100 * s), fill=col, width=max(2, int(5 * s)))
    for (cx, cy, rx, ry) in [(-40, -102, 60, 14), (30, -108, 70, 15), (-5, -118, 80, 16)]:
        d.ellipse((x + (cx - rx) * s, y + (cy - ry) * s, x + (cx + rx) * s, y + (cy + ry) * s), fill=col)

# ------------------------------------------------------------------ karakter manusia (tanpa wajah)
STYLES = {
    "salamah": dict(tunic=(36, 52, 86), pants=(70, 58, 50), boots=(40, 30, 26), turban=(168, 136, 96), scarf=(176, 40, 34), skin=(150, 110, 84), cape=None, quiver=True),
    "raider":  dict(tunic=(46, 34, 30), pants=(36, 30, 28), boots=(24, 20, 18), turban=(30, 26, 26), scarf=(30, 26, 26), skin=(120, 84, 64), cape=(26, 22, 22), quiver=False),
    "muslim":  dict(tunic=(176, 160, 132), pants=(120, 104, 86), boots=(70, 56, 44), turban=(196, 184, 160), scarf=(186, 172, 146), skin=(150, 110, 84), cape=(120, 96, 70), quiver=False),
}

def _pt(o, ang, L, facing):
    a = math.radians(ang); return (o[0] + math.sin(a) * L * facing, o[1] + math.cos(a) * L)

def pose_run(ph, lean=14):
    s1 = math.sin(ph); s2 = math.sin(ph + math.pi)
    kb = lambda p: 18 + 80 * ((1 - math.sin(p + 0.7)) / 2) ** 1.4
    return dict(torso=lean, head=-lean * 0.6, thR=48 * s1, kbR=kb(ph), thL=48 * s2, kbL=kb(ph + math.pi),
                uaR=-55 * s1, ebR=85, uaL=-55 * s2, ebL=85, bob=-abs(math.cos(ph)) * 12)

def pose_walk(ph):
    s1 = math.sin(ph)
    return dict(torso=3, head=0, thR=24 * s1, kbR=6 + 26 * max(0, -math.sin(ph + 0.5)), thL=-24 * s1, kbL=6 + 26 * max(0, math.sin(ph + 0.5)),
                uaR=-20 * s1, ebR=15, uaL=20 * s1, ebL=15, bob=-abs(math.cos(ph)) * 4)

def pose_stand(breath=0.0):
    return dict(torso=1 + 1.5 * math.sin(breath), head=0, thR=4, kbR=4, thL=-4, kbL=4, uaR=6, ebR=12, uaL=-4, ebL=10, bob=0)

def pose_shout(k=1.0):
    return dict(torso=-8 * k, head=-18 * k, thR=10, kbR=6, thL=-12, kbL=6, uaR=lerp(6, 128, k), ebR=lerp(12, 112, k), uaL=lerp(-4, 118, k), ebL=lerp(10, 120, k), bob=0)

def pose_aim(draw=1.0):
    """busur di tangan belakang (L) terulur ke depan; tangan depan (R) menarik tali ke pipi."""
    return dict(torso=-2, head=4, thR=22, kbR=8, thL=-18, kbL=6, uaL=88, ebL=2, uaR=lerp(88, 84, draw), ebR=lerp(10, 158, draw), bob=0)

def pose_ride(ph=0.0):
    return dict(torso=8 + 4 * math.sin(ph), head=-4, thR=72, kbR=108, thL=66, kbL=104, uaR=40, ebR=46, uaL=34, ebL=50, bob=0)

def pose_kneel(k=1.0, reach=0.0):
    return dict(torso=lerp(4, 38, k), head=10, thR=lerp(4, 88, k), kbR=lerp(4, 150, k), thL=lerp(-4, 20, k), kbL=lerp(4, 110, k),
                uaR=lerp(6, 50 + 30 * reach, k), ebR=10, uaL=lerp(-4, 40 + 20 * reach, k), ebL=8, bob=lerp(0, 48, k))

def pose_throw(k):
    return dict(torso=lerp(-10, 18, k), head=0, thR=20, kbR=10, thL=-20, kbL=10, uaR=lerp(170, 60, k), ebR=lerp(40, 0, k), uaL=40, ebL=20, bob=0)

def _limb(d, a, b, wa, wb, col):
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
    d.polygon([(a[0] + nx * wa / 2, a[1] + ny * wa / 2), (b[0] + nx * wb / 2, b[1] + ny * wb / 2),
               (b[0] - nx * wb / 2, b[1] - ny * wb / 2), (a[0] - nx * wa / 2, a[1] - ny * wa / 2)], fill=col)
    d.ellipse((a[0] - wa / 2, a[1] - wa / 2, a[0] + wa / 2, a[1] + wa / 2), fill=col)
    d.ellipse((b[0] - wb / 2, b[1] - wb / 2, b[0] + wb / 2, b[1] + wb / 2), fill=col)

def _ribbon(d, pts, w0, w1, col):
    n = len(pts)
    left, right = [], []
    for i, p in enumerate(pts):
        q = pts[min(n - 1, i + 1)] if i < n - 1 else pts[i - 1]
        ang = math.atan2(q[1] - p[1], q[0] - p[0]); w = lerp(w0, w1, i / (n - 1))
        nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
        left.append((p[0] + nx, p[1] + ny)); right.append((p[0] - nx, p[1] - ny))
    d.polygon(left + right[::-1], fill=col)

class Human:
    def __init__(self, style="salamah", s=1.0):
        self.st = STYLES[style] if isinstance(style, str) else style; self.s = s

    def joints(self, P, facing):
        s = self.s; hip = (0.0, P.get("bob", 0) * s)
        neck = _pt(hip, 180 - P["torso"], 98 * s, facing)
        sh = (neck[0], neck[1] + 10 * s)
        head = _pt(neck, 180 - P["torso"] - P["head"], 28 * s, facing)
        J = dict(hip=hip, neck=neck, sh=sh, head=head)
        for side in "LR":
            kn = _pt(hip, P["th" + side], 72 * s, facing); an = _pt(kn, P["th" + side] - P["kb" + side], 72 * s, facing)
            el = _pt(sh, P["ua" + side], 52 * s, facing); wr = _pt(el, P["ua" + side] + P["eb" + side], 50 * s, facing)
            J.update({"kn" + side: kn, "an" + side: an, "el" + side: el, "wr" + side: wr})
        return J

    def draw(self, d, P, facing, t=0.0, wind=1.0, bow=None, spear=False, sprite_scale=1.0):
        """gambar di koordinat lokal (hip = 0,0) yang sudah diskalakan sprite_scale"""
        st, s = self.st, self.s
        J = self.joints(P, facing); k = sprite_scale
        T = lambda p: (p[0] * k, p[1] * k)
        dark = lambda c, f=0.72: tuple(int(v * f) for v in c)
        # syal berkibar (di belakang badan)
        base = T(J["neck"]); pts = [base]
        for i in range(1, 10):
            px = base[0] - facing * (16 * s * k) * i * (0.6 + 0.4 * wind)
            py = base[1] + (4 * i * s * k) * (1.2 - wind) + math.sin(t * 9 + i * 0.75) * (3 + i * 1.6) * s * k * wind
            pts.append((px, py))
        _ribbon(d, pts, 16 * s * k, 4 * s * k, st["scarf"] + (255,))
        if st.get("cape"):
            sh = T(J["sh"]); cp = [sh]
            for i in range(1, 7):
                cp.append((sh[0] - facing * (10 + 9 * i * wind) * s * k, sh[1] + 22 * i * s * k + math.sin(t * 7 + i) * 4 * s * k * wind))
            _ribbon(d, cp, 30 * s * k, 44 * s * k, st["cape"] + (255,))
        if st.get("quiver"):
            q0 = T(_pt(J["sh"], 200, 8 * s, facing)); q1 = T(_pt(J["sh"], 165, -70 * s, facing))
            _limb(d, (q0[0] - facing * 14 * s * k, q0[1] + 6 * s * k), (q0[0] - facing * 30 * s * k, q0[1] + 70 * s * k), 14 * s * k, 12 * s * k, (90, 62, 40, 255))
            for j in range(3):
                d.line((q0[0] - facing * (16 + j * 5) * s * k, q0[1], q0[0] - facing * (8 + j * 5) * s * k, q0[1] - 18 * s * k), fill=(220, 210, 190, 255), width=max(1, int(2 * s * k)))
        # lengan & kaki belakang (lebih gelap)
        _limb(d, T(J["hip"]), T(J["knL"]), 22 * s * k, 17 * s * k, dark(st["pants"]) + (255,))
        _limb(d, T(J["knL"]), T(J["anL"]), 17 * s * k, 13 * s * k, dark(st["boots"]) + (255,))
        d.ellipse((T(J["anL"])[0] - 8 * s * k + facing * 6 * s * k, T(J["anL"])[1] - 4 * s * k, T(J["anL"])[0] + 12 * s * k + facing * 6 * s * k, T(J["anL"])[1] + 6 * s * k), fill=dark(st["boots"]) + (255,))
        _limb(d, T(J["sh"]), T(J["elL"]), 15 * s * k, 13 * s * k, dark(st["tunic"]) + (255,))
        _limb(d, T(J["elL"]), T(J["wrL"]), 13 * s * k, 10 * s * k, dark(st["tunic"]) + (255,))
        d.ellipse((T(J["wrL"])[0] - 6 * s * k, T(J["wrL"])[1] - 6 * s * k, T(J["wrL"])[0] + 6 * s * k, T(J["wrL"])[1] + 6 * s * k), fill=dark(st["skin"]) + (255,))
        # badan + jubah pendek
        hip, neck = T(J["hip"]), T(J["neck"])
        ang = math.atan2(hip[1] - neck[1], hip[0] - neck[0]); nx, ny = -math.sin(ang), math.cos(ang)
        sk = 30 * s * k + 10 * s * k * abs(math.sin(math.radians(P["thR"] - P["thL"])))
        skirt_end = (hip[0] + (hip[0] - neck[0]) * 0.42, hip[1] + (hip[1] - neck[1]) * 0.42)
        d.polygon([(neck[0] + nx * 17 * s * k, neck[1] + ny * 17 * s * k), (neck[0] - nx * 17 * s * k, neck[1] - ny * 17 * s * k),
                   (skirt_end[0] - nx * sk, skirt_end[1] - ny * sk), (skirt_end[0] + nx * sk, skirt_end[1] + ny * sk)], fill=st["tunic"] + (255,))
        d.line((neck[0] + (hip[0] - neck[0]) * 0.62 + nx * 19 * s * k, neck[1] + (hip[1] - neck[1]) * 0.62 + ny * 19 * s * k,
                neck[0] + (hip[0] - neck[0]) * 0.62 - nx * 19 * s * k, neck[1] + (hip[1] - neck[1]) * 0.62 - ny * 19 * s * k), fill=(120, 90, 50, 255), width=max(2, int(6 * s * k)))
        # kaki depan
        _limb(d, T(J["hip"]), T(J["knR"]), 23 * s * k, 18 * s * k, st["pants"] + (255,))
        _limb(d, T(J["knR"]), T(J["anR"]), 18 * s * k, 14 * s * k, st["boots"] + (255,))
        a = T(J["anR"]); d.ellipse((a[0] - 8 * s * k + facing * 6 * s * k, a[1] - 4 * s * k, a[0] + 12 * s * k + facing * 6 * s * k, a[1] + 6 * s * k), fill=st["boots"] + (255,))
        # kepala: sorban + litsam, tanpa wajah
        hd = T(J["head"]); r = 21 * s * k
        d.ellipse((hd[0] - r, hd[1] - r, hd[0] + r, hd[1] + r), fill=st["turban"] + (255,))
        d.ellipse((hd[0] - r * 1.05 - facing * r * 0.25, hd[1] - r * 1.15, hd[0] + r * 1.05 - facing * r * 0.25, hd[1] + r * 0.1), fill=st["turban"] + (255,))
        d.ellipse((hd[0] - facing * r * 1.1 - r * 0.35, hd[1] - r * 0.6, hd[0] - facing * r * 1.1 + r * 0.35, hd[1] + r * 0.1), fill=dark(st["turban"], 0.85) + (255,))
        d.chord((hd[0] - r, hd[1] - r * 0.2, hd[0] + r, hd[1] + r * 1.15), 0, 180, fill=st["scarf"] + (255,))
        d.ellipse((hd[0] + facing * r * 0.15, hd[1] - r * 0.28, hd[0] + facing * r * 0.95, hd[1] - r * 0.08), fill=(30, 24, 22, 255))
        # lengan depan
        _limb(d, T(J["sh"]), T(J["elR"]), 16 * s * k, 14 * s * k, st["tunic"] + (255,))
        _limb(d, T(J["elR"]), T(J["wrR"]), 14 * s * k, 11 * s * k, st["tunic"] + (255,))
        w = T(J["wrR"]); d.ellipse((w[0] - 7 * s * k, w[1] - 7 * s * k, w[0] + 7 * s * k, w[1] + 7 * s * k), fill=st["skin"] + (255,))
        if bow is not None:   # busur di tangan belakang (wrL), tali ke tangan depan (wrR)
            bh = T(J["wrL"]); L = 70 * s * k
            pts = [(bh[0] + facing * (math.cos(a_) * 18 * s * k), bh[1] + math.sin(a_) * L) for a_ in np.linspace(-1.35, 1.35, 12)]
            d.line(pts, fill=(92, 60, 36, 255), width=max(2, int(6 * s * k)), joint="curve")
            nock = w if bow > 0.05 else (pts[0][0] - facing * 2, bh[1])
            d.line((pts[0], nock, pts[-1]), fill=(230, 220, 200, 255), width=max(1, int(2 * s * k)))
            if bow > 0.05:
                d.line((nock[0], nock[1], bh[0] + facing * 30 * s * k, bh[1]), fill=(210, 190, 150, 255), width=max(1, int(3 * s * k)))
        if spear:
            sh_ = T(J["wrR"])
            d.line((sh_[0] - facing * 60 * s * k, sh_[1] + 80 * s * k, sh_[0] + facing * 40 * s * k, sh_[1] - 160 * s * k), fill=(70, 50, 34, 255), width=max(2, int(5 * s * k)))
            tip = (sh_[0] + facing * 40 * s * k, sh_[1] - 160 * s * k)
            d.polygon([(tip[0] - 5 * s * k, tip[1]), (tip[0] + 5 * s * k, tip[1]), (tip[0] + facing * 8 * s * k, tip[1] - 26 * s * k)], fill=(200, 196, 186, 255))
        return J

# ------------------------------------------------------------------ kuda & unta
HORSES = {"bay": (92, 52, 30), "black": (30, 24, 22), "grey": (170, 160, 150), "dun": (150, 112, 70)}

class Horse:
    def __init__(self, coat="bay", s=1.0): self.c = HORSES[coat]; self.s = s * 1.4

    def gallop(self, ph):
        f = lambda o: (40 * math.sin(ph + o), 15 + 60 * max(0, math.sin(ph + o + 1.2)))
        return dict(FL=f(0.0), FR=f(0.35), HL=f(math.pi * 0.95), HR=f(math.pi * 0.95 + 0.35), pitch=4 * math.sin(ph * 2 + 0.5), bob=-8 * abs(math.sin(ph)))

    def stand(self, t=0.0):
        return dict(FL=(4, 4), FR=(-3, 4), HL=(-6, 6), HR=(5, 6), pitch=0, bob=0, graze=0.0)

    def draw(self, d, G, facing, t=0.0, k=1.0, rider=None, rider_pose=None, rider_kw=None):
        s = self.s * k; c = self.c; dk = tuple(int(v * 0.7) for v in c)
        by = -150 * self.s * k + G.get("bob", 0) * s
        pitch = math.radians(G.get("pitch", 0))
        def R(x, y):  # rotasi badan
            return (facing * (x * math.cos(pitch) - y * math.sin(pitch)) * s, by + (x * math.sin(pitch) + y * math.cos(pitch)) * s)
        def leg(base, ang, bend, col, w=13):
            b = R(*base); a1 = math.radians(ang)
            kn = (b[0] + facing * math.sin(a1) * 60 * s, b[1] + math.cos(a1) * 60 * s)
            a2 = a1 - math.radians(bend) * (1 if base[0] > 0 else -1)
            ho = (kn[0] + facing * math.sin(a2) * 66 * s, kn[1] + math.cos(a2) * 66 * s)
            _limb(d, b, kn, w * 1.6 * s, w * s, col + (255,)); _limb(d, kn, ho, w * s, w * 0.8 * s, col + (255,))
            d.ellipse((ho[0] - 7 * s, ho[1] - 4 * s, ho[0] + 9 * s, ho[1] + 6 * s), fill=(20, 16, 14, 255))
        # kaki jauh
        leg((78, 18), *G["FL"], col=dk); leg((-78, 14), *G["HL"], col=dk)
        # ekor
        rump = R(-108, -18); pts = [rump]
        for i in range(1, 8):
            pts.append((rump[0] - facing * (12 * i) * s, rump[1] + (10 + 8 * i) * s * 0.6 + math.sin(t * 8 + i) * 4 * i * s * 0.4))
        _ribbon(d, pts, 18 * s, 6 * s, dk + (255,))
        # badan
        body = [R(x, y) for x, y in [(-112, -20), (-90, -46), (40, -48), (95, -36), (112, -6), (98, 30), (40, 40), (-70, 40), (-112, 18)]]
        d.polygon(body, fill=c + (255,))
        d.ellipse((R(-120, -40)[0] - 0, R(-120, -40)[1], R(-120, -40)[0], R(-120, -40)[1]), fill=c + (255,))
        # leher + kepala
        graze = G.get("graze", 0.0)
        hx, hy = lerp(150, 160, graze), lerp(-100, 40, graze)
        neck = [R(56, -46), R(hx - 16, hy - 10), R(hx + 10, hy + 8), R(112, 8)]
        d.polygon(neck, fill=c + (255,))
        d.ellipse((R(60, -30)[0] - 46 * s, R(60, -30)[1] - 40 * s, R(60, -30)[0] + 46 * s, R(60, -30)[1] + 44 * s), fill=c + (255,))
        d.ellipse((R(-84, -10)[0] - 44 * s, R(-84, -10)[1] - 40 * s, R(-84, -10)[0] + 44 * s, R(-84, -10)[1] + 44 * s), fill=c + (255,))
        head = [R(hx - 16, hy - 16), R(hx + 8, hy - 20), R(hx + 58, hy + 16), R(hx + 54, hy + 34), R(hx + 4, hy + 22)]
        d.polygon(head, fill=c + (255,))
        e = R(hx + 2, hy - 22); d.polygon([e, R(hx + 10, hy - 34), R(hx + 12, hy - 16)], fill=c + (255,))
        for i in range(6):   # surai
            p = R(lerp(70, hx - 8, i / 5), lerp(-44, hy - 10, i / 5))
            d.line((p[0], p[1], p[0] - facing * (14 + 4 * math.sin(t * 9 + i)) * s, p[1] + 6 * s), fill=dk + (255,), width=max(2, int(5 * s)))
        # pelana
        sd = [R(-30, -50), R(30, -52), R(26, -30), R(-26, -30)]
        d.polygon(sd, fill=(110, 40, 30, 255))
        # kaki dekat
        leg((78, 18), *G["FR"], col=c); leg((-78, 14), *G["HR"], col=c)
        if rider is not None:
            seat = R(0, -60)
            rider_kw = rider_kw or {}
            sub = Image.new("RGBA", (1, 1))
            # penunggang digambar di koordinat sprite yang sama
            Pd = dict(rider_pose); Pd["bob"] = 0
            J = rider.joints(Pd, facing)
            ox, oy = seat[0] - J["hip"][0] * k, seat[1] - J["hip"][1] * k
            return ox, oy
        return None

class Camel:
    def __init__(self, s=1.0, coat=(118, 82, 52)): self.s = s; self.c = coat
    def walk(self, ph):
        f = lambda o: (26 * math.sin(ph + o), 10 + 30 * max(0, math.sin(ph + o + 1.2)))
        return dict(FL=f(0), FR=f(math.pi), HL=f(math.pi + 0.4), HR=f(0.4), bob=-4 * abs(math.sin(ph)))
    def draw(self, d, G, facing, t=0.0, k=1.0):
        s = self.s * k; c = self.c; dk = tuple(int(v * 0.72) for v in c)
        by = -190 * self.s * k + G.get("bob", 0) * s
        P = lambda x, y: (facing * x * s, by + y * s)
        def leg(bx, ang, bend, col):
            b = P(bx, 22); a1 = math.radians(ang)
            kn = (b[0] + facing * math.sin(a1) * 80 * s, b[1] + math.cos(a1) * 80 * s)
            a2 = a1 - math.radians(bend)
            ho = (kn[0] + facing * math.sin(a2) * 90 * s, kn[1] + math.cos(a2) * 90 * s)
            _limb(d, b, kn, 18 * s, 11 * s, col + (255,)); _limb(d, kn, ho, 11 * s, 10 * s, col + (255,))
        leg(70, *G["FL"], col=dk); leg(-70, *G["HL"], col=dk)
        d.polygon([P(-100, 0), P(-80, -30), P(-30, -40), P(0, -96), P(40, -50), P(90, -30), P(105, 10), P(70, 34), P(-80, 34)], fill=c + (255,))
        d.polygon([P(85, -20), P(130, -70), P(150, -130), P(172, -136), P(196, -120), P(196, -108), P(166, -106), P(150, -60), P(110, 10)], fill=c + (255,))
        leg(70, *G["FR"], col=c); leg(-70, *G["HR"], col=c)

# ------------------------------------------------------------------ sprite: gambar 2x lalu turunkan (anti-alias) + cahaya tepi
def sprite(draw_fn, box, palette, rim=True, scale=2):
    """box = (left, top, right, bottom) relatif terhadap titik jangkar (0,0). draw_fn(d, ox, oy, k)"""
    l, t, r, b = box; w, h = int((r - l) * scale), int((b - t) * scale)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    draw_fn(d, -l * scale, -t * scale, scale)
    if rim:
        a = im.getchannel("A")
        sh = ImageChops.offset(a, int(-SUN[0] * 5 * scale), int(-SUN[1] * 5 * scale))
        edge = ImageChops.subtract(a, sh).filter(ImageFilter.GaussianBlur(1.2 * scale))
        edge = ImageChops.multiply(edge, a)
        lay = Image.new("RGBA", (w, h), palette["rim"] + (0,)); lay.putalpha(edge.point(lambda v: int(v * 0.6)))
        im.alpha_composite(lay)
    return im.resize((max(1, w // scale), max(1, h // scale)), Image.LANCZOS)

class Offset:
    """pembungkus ImageDraw yang menggeser semua koordinat (supaya rig digambar di lokasi sprite)."""
    def __init__(self, d, ox, oy): self.d, self.ox, self.oy = d, ox, oy
    def _p(self, xy):
        if isinstance(xy[0], (tuple, list)): return [(x + self.ox, y + self.oy) for x, y in xy]
        return [v + (self.ox if i % 2 == 0 else self.oy) for i, v in enumerate(xy)]
    def polygon(self, xy, **kw): self.d.polygon(self._p(xy), **kw)
    @staticmethod
    def _box(b): return [min(b[0], b[2]), min(b[1], b[3]), max(b[0], b[2]), max(b[1], b[3])]
    def ellipse(self, xy, **kw): self.d.ellipse(self._box(self._p(list(xy))), **kw)
    def chord(self, xy, a, b, **kw):
        bx = self._p(list(xy))
        if bx[2] < bx[0]:  # dicerminkan: balik sudut busur
            a, b = 180 - b, 180 - a
        self.d.chord(self._box(bx), a, b, **kw)
    def line(self, xy, **kw):
        xy = list(xy)
        self.d.line(self._p(xy) if isinstance(xy[0], (tuple, list)) else self._p(xy), **kw)

def draw_human_sprite(fr, human, P, facing, x, y, t, palette, wind=1.0, bow=None, spear=False, shadow=True, alpha=1.0):
    s = human.s
    box = (-220 * s, -300 * s, 220 * s, 170 * s)
    feet_y = y + (max(human.joints(P, facing)["anL"][1], human.joints(P, facing)["anR"][1]))
    if shadow:
        sd = ImageDraw.Draw(fr)
        sh = Image.new("RGBA", (int(240 * s), int(40 * s)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, int(240 * s) - 1, int(40 * s) - 1), fill=palette["shadow"] + (80,))
        sh = sh.filter(ImageFilter.GaussianBlur(6 * s))
        fr.alpha_composite(alpha_mul(sh, alpha), (int(x - 120 * s + 60 * s), int(feet_y - 14 * s)))
    im = sprite(lambda d, ox, oy, k: human.draw(Offset(d, ox, oy), P, facing, t, wind, bow, spear, k), box, palette)
    fr.alpha_composite(alpha_mul(im, alpha), (int(x + box[0]), int(y + box[1])))

def draw_horse_sprite(fr, horse, G, facing, x, y, t, palette, rider=None, rider_pose=None, rider_spear=False, shadow=True, alpha=1.0):
    s = horse.s
    box = (-260 * s, -420 * s, 260 * s, 20 * s)
    if shadow:
        sh = Image.new("RGBA", (int(320 * s), int(44 * s)), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, int(320 * s) - 1, int(44 * s) - 1), fill=palette["shadow"] + (120,))
        fr.alpha_composite(alpha_mul(sh.filter(ImageFilter.GaussianBlur(8 * s)), alpha), (int(x - 160 * s + 70 * s), int(y - 18 * s)))
    def fn(d, ox, oy, k):
        D = Offset(d, ox, oy)
        res = horse.draw(D, G, facing, t, k, rider, rider_pose)
        if rider is not None:
            seat_x, seat_y = res
            rider.draw(Offset(d, ox + seat_x, oy + seat_y), rider_pose, facing, t, 1.0, None, rider_spear, k)
    im = sprite(fn, box, palette)
    fr.alpha_composite(alpha_mul(im, alpha), (int(x + box[0]), int(y + box[1])))

def draw_camel_sprite(fr, camel, G, facing, x, y, t, palette, alpha=1.0):
    s = camel.s; box = (-240 * s, -400 * s, 260 * s, 20 * s)
    sh = Image.new("RGBA", (int(300 * s), int(40 * s)), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((0, 0, int(300 * s) - 1, int(40 * s) - 1), fill=palette["shadow"] + (110,))
    fr.alpha_composite(alpha_mul(sh.filter(ImageFilter.GaussianBlur(8 * s)), alpha), (int(x - 150 * s + 60 * s), int(y - 16 * s)))
    im = sprite(lambda d, ox, oy, k: camel.draw(Offset(d, ox, oy), G, facing, t, k), box, palette)
    fr.alpha_composite(alpha_mul(im, alpha), (int(x + box[0]), int(y + box[1])))

# ------------------------------------------------------------------ partikel & efek
def dust_puffs(fr, emitters, t, palette, life=1.6, rate=0.07, max_r=70, col=None, alpha=0.5):
    """emitters: list fungsi pos(t)->(x,y) di koordinat layar pada waktu t (untuk masa lalu juga)."""
    col = col or lerpc(palette["haze"], palette["ground"][0][1], 0.5)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for ei, pos in enumerate(emitters):
        n = int(life / rate)
        t0 = math.floor(t / rate) * rate
        for i in range(n):
            ts = t0 - i * rate; age = t - ts
            if age < 0 or age > life: continue
            p = pos(ts)
            if p is None: continue
            k = age / life; r = 10 + max_r * ease_out(k)
            x = p[0] + math.sin(ts * 13 + ei) * 20 * k; y = p[1] - 30 * k
            a = int(255 * alpha * (1 - k) ** 1.5)
            d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.5), fill=col + (a,))
    fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(10)))

def motes(fr, t, palette, n=80, seed=3, strength=0.6):
    rng = np.random.default_rng(seed); d = ImageDraw.Draw(fr)
    for i in range(n):
        x0, y0, sp, ph = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 50), rng.uniform(0, 6.28)
        x = (x0 + t * sp) % W; y = (y0 + math.sin(t * 0.7 + ph) * 30) % H
        a = int(strength * (120 + 100 * math.sin(t * 2 + ph)))
        if a > 8: d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=palette["sun"] + (a,))

def camera(fr, zoom=1.0, cx=W / 2, cy=H / 2, shake=0.0, t=0.0, blur=0):
    if shake > 0:
        cx += shake * math.sin(t * 57) * 10; cy += shake * math.cos(t * 43) * 10
    if zoom > 1.001:
        cw, ch = W / zoom, H / zoom
        x0 = clamp(cx - cw / 2, 0, W - cw); y0 = clamp(cy - ch / 2, 0, H - ch)
        fr = fr.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
    if blur >= 2:
        fr = fr.resize((max(1, W // blur), H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    return fr

class Post:
    def __init__(self, seed=5):
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dv = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
        self.vig = Image.fromarray((np.clip((dv - 0.45) / 0.7, 0, 1) ** 1.7 * 255).astype(np.uint8), "L")
        self.grain = []
        for k in range(6):
            n = rng.normal(0, 1, (H // 2, W // 2)); L = np.zeros((H // 2, W // 2, 4), np.uint8)
            L[..., :3] = np.where(n[..., None] > 0, 255, 0); L[..., 3] = np.clip(np.abs(n) * 8, 0, 18).astype(np.uint8)
            self.grain.append(Image.fromarray(L, "RGBA").resize((W, H), Image.NEAREST))
        # grading hangat ala film (kontras halus, bayangan teal, sorotan jingga)
        x = np.arange(256) / 255.0
        s = x + 0.08 * np.sin((x - 0.5) * math.pi * 2) * 0.5
        self.lut_r = list((np.clip(s * 1.03 + 0.01, 0, 1) * 255).astype(int))
        self.lut_g = list((np.clip(s * 0.99, 0, 1) * 255).astype(int))
        self.lut_b = list((np.clip(s * 0.92 + 0.03 * (1 - x), 0, 1) * 255).astype(int))

    def apply(self, fr, fi, vig=0.75, grade=True):
        if grade:
            r, g, b, a = fr.split()
            fr = Image.merge("RGBA", (r.point(self.lut_r), g.point(self.lut_g), b.point(self.lut_b), a))
        vl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vl.putalpha(self.vig.point(lambda v: int(v * vig)))
        fr.alpha_composite(vl); fr.alpha_composite(self.grain[fi % 6])
        return fr

# ------------------------------------------------------------------ teks gaya film
def arabic(text, size, col=(240, 214, 150), max_w=None):
    max_w = max_w or min(1500, W - 120)
    s = size
    while s > 24:
        f = F(AR, s)
        if f.getlength(text) <= max_w: break
        s -= 2
    asc, desc = f.getmetrics(); h = asc + desc + 40
    m = Image.new("L", (W, h), 0); ImageDraw.Draw(m).text((W / 2, 20 + asc), text, font=f, fill=255, anchor="ms")
    c = Image.new("RGBA", (W, h), col + (0,)); c.putalpha(m)
    g = Image.new("RGBA", (W, h), (0, 0, 0, 0)); g.putalpha(m.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.8)))
    out = Image.alpha_composite(g, c); bb = m.getbbox()
    return out.crop((0, max(0, bb[1] - 10), W, min(h, bb[3] + 10)))

def subtitle(text, size=46, col=(244, 240, 230), italic=False, max_w=None):
    max_w = max_w or min(1500, W - 140)
    f = F(LORA_I if italic else LORA_R, size)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    words = text.split(); lines = []; cur = ""
    for w_ in words:
        tt = (cur + " " + w_).strip()
        if tmp.textlength(tt, font=f) <= max_w: cur = tt
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    lh = int(size * 1.35); h = lh * len(lines) + 30
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        sd.text((W / 2, 15 + lh * i + lh / 2), l, font=f, fill=(0, 0, 0, 230), anchor="mm")
        d.text((W / 2, 15 + lh * i + lh / 2), l, font=f, fill=col + (255,), anchor="mm")
    out = sh.filter(ImageFilter.GaussianBlur(5)); out.alpha_composite(im)
    return out

def spaced_text(text, size, col, tracking=8, font=MONO):
    f = F(font, size); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = sum(tmp.textlength(c, font=f) for c in text) + tracking * (len(text) - 1)
    im = Image.new("RGBA", (W, size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (W - tw) / 2
    for c in text: d.text((x, size), c, font=f, fill=col + (255,), anchor="lm"); x += tmp.textlength(c, font=f) + tracking
    return im

def place(fr, im, y, a=1.0, dy=0.0):
    if a <= 0.01: return
    fr.alpha_composite(alpha_mul(im, a), (int((W - im.width) / 2), int(y + dy)))

# ------------------------------------------------------------------ audio
class Audio:
    def __init__(self, total, sr=44100, seed=1):
        self.sr = sr; self.n = int(total * sr); self.t = np.arange(self.n) / sr
        self.buf = np.zeros(self.n); self.rng = np.random.default_rng(seed)
    def env(self, pts): return np.interp(self.t, [p[0] for p in pts], [p[1] for p in pts])
    def filt(self, x, lo=None, hi=None):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / self.sr); g = np.ones_like(f)
        if hi: g *= 1 / np.sqrt(1 + (f / hi) ** 4)
        if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 4)
        return np.fft.irfft(X * g, len(x))
    def seg(self, d): return np.arange(int(d * self.sr)) / self.sr
    def norm(self, x): return x / (np.abs(x).max() + 1e-9)
    def add(self, sig, t0, g=1.0):
        i0 = int(t0 * self.sr)
        if i0 >= self.n or i0 < 0: return
        e = min(self.n, i0 + len(sig)); self.buf[i0:e] += g * sig[:e - i0]
    def noise(self, d, lo=None, hi=None): return self.norm(self.filt(self.rng.standard_normal(int(d * self.sr) + 64), lo, hi)[:int(d * self.sr)])
    # bunyi siap pakai
    def wind(self, level_pts, g=0.15):
        w = self.norm(self.filt(self.rng.standard_normal(self.n), 120, 1600))
        gust = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * self.t) * np.sin(2 * np.pi * 0.023 * self.t + 1)
        self.buf += g * w * gust * self.env(level_pts)
    def hoof(self, t0, g=0.3):
        lt = self.seg(0.12); s = np.sin(2 * np.pi * 85 * lt) * np.exp(-lt / 0.025) + 0.4 * self.noise(0.12, 200, 2000) * np.exp(-lt / 0.01)
        self.add(s, t0, g)
    def gallop(self, t0, t1, rate=2.4, g=0.25, fade_pts=None):
        k = 0; t = t0
        while t < t1:
            for o in (0, 0.07, 0.15, 0.21): self.hoof(t + o, g * (0.7 if o else 1.0))
            t += 1 / rate
    def step(self, t0, g=0.15):
        lt = self.seg(0.14); self.add(self.noise(0.14, 80, 1200) * np.exp(-lt / 0.03), t0, g)
    def whoosh(self, t0, d=0.5, g=0.2, lo=400, hi=7000):
        lt = self.seg(d); self.add(self.noise(d, lo, hi) * np.sin(np.pi * lt / d) ** 2, t0, g)
    def arrow(self, t0, g=0.3):
        lt = self.seg(0.12); self.add(np.sin(2 * np.pi * 220 * lt) * np.exp(-lt / 0.02) + 0.6 * self.noise(0.12, 1500, 6000) * np.exp(-lt / 0.01), t0, g)  # lepas tali
        self.whoosh(t0 + 0.02, 0.45, g * 0.6, 1500, 9000)
    def thunk(self, t0, g=0.3):
        lt = self.seg(0.3); self.add(np.sin(2 * np.pi * 140 * lt) * np.exp(-lt / 0.05) + 0.5 * self.noise(0.3, 300, 3000) * np.exp(-lt / 0.02), t0, g)
    def boom(self, t0, g=0.4, f0=48):
        lt = self.seg(2.5); s = np.sin(2 * np.pi * (f0 * lt - 4 * lt ** 2)) * np.exp(-lt * 1.6) + 0.3 * self.noise(2.5, 20, 140) * np.exp(-lt * 2.5)
        self.add(self.norm(s) * np.clip(lt / 0.004, 0, 1), t0, g)
    def drum(self, t0, g=0.3, f0=70):
        lt = self.seg(0.6); s = np.sin(2 * np.pi * (f0 + 60 * np.exp(-lt / 0.02)) * lt) * np.exp(-lt / 0.14) + 0.25 * self.noise(0.6, 100, 1200) * np.exp(-lt / 0.03)
        self.add(s, t0, g)
    def pad(self, freqs, level_pts, g=0.03, hi=1200):
        p = self.filt(sum(np.sin(2 * np.pi * f * self.t * (1 + 0.002 * np.sin(2 * np.pi * 0.2 * self.t + i)) + i) for i, f in enumerate(freqs)), None, hi)
        self.buf += g * self.norm(p) * self.env(level_pts)
    def stones(self, t0, g=0.2):
        for i in range(3):
            lt = self.seg(0.08); self.add(np.sin(2 * np.pi * (900 + 200 * i) * lt) * np.exp(-lt / 0.012) + 0.5 * self.noise(0.08, 1000, 6000) * np.exp(-lt / 0.006), t0 + i * 0.09, g)
    def save(self, path, fade_out=1.5, peak=0.92):
        out = np.tanh(self.buf * 1.3); out *= np.clip((self.n - np.arange(self.n)) / (fade_out * self.sr), 0, 1)
        out = out / (np.abs(out).max() + 1e-9) * peak
        st = np.stack([out, np.roll(out, 200)], 1)
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(self.sr); w.writeframes((st * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ render paralel
def render_video(render_fn, build_fn, total, out_path, audio_path, workers=4, crf=21, maxrate="9000k"):
    from multiprocessing import Pool
    nf = int(total * FPS); ch = math.ceil(nf / workers)
    outdir = os.path.dirname(out_path)
    jobs = [(k * ch, min(nf, (k + 1) * ch), os.path.join(outdir, f"_part{k}.mp4"), render_fn, build_fn, crf, maxrate) for k in range(workers)]
    with Pool(workers) as pool: parts = pool.map(_worker, jobs)
    lst = os.path.join(outdir, "_list.txt")
    with open(lst, "w") as f:
        for p in parts: f.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio_path, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out_path], check=True)

def _worker(args):
    a, b, out, render_fn, build_fn, crf, maxrate = args
    build_fn()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-maxrate", maxrate, "-bufsize", "18000k", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for fi in range(a, b): p.stdin.write(render_fn(fi).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); return out
