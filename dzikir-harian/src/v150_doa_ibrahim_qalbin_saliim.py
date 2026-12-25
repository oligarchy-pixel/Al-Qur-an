"""150 · Doa Nabi Ibrahim "Wa laa tukhzinii yauma yub'atsuun, yauma laa yanfa'u maaluw wa laa banuun, illaa man atallaaha biqalbin saliim" (QS. Asy-Syu'ara: 87–89). Gaya: seni quilling — gulungan pita kertas berwarna disusun satu per satu membentuk hati yang bersih."""
from common import *

NAME = "150_doa_nabi_ibrahim_qalbin_saliim"
INK = (60, 40, 50); ACC = (196, 70, 90); BG = (248, 242, 236)
PH = [("وَلَا تُخْزِنِي يَوْمَ يُبْعَثُونَ", "Wa laa tukhzinii yauma yub‘atsuun", "Dan janganlah Engkau hinakan aku pada hari mereka dibangkitkan", 104),
      ("يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ", "yauma laa yanfa‘u maaluw wa laa banuun", "(yaitu) pada hari harta dan anak-anak tidak berguna", 100),
      ("إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ", "illaa man atallaaha biqalbin saliim", "kecuali orang yang menghadap Allah dengan hati yang bersih", 98)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.3) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HC = (540, 1280); HS = 26
COLS = [(232, 96, 110), (246, 150, 150), (250, 196, 180), (214, 64, 90), (252, 220, 210), (180, 40, 70)]


def heart(u, s=HS):
    x = 16 * math.sin(u) ** 3
    y = 13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)
    return HC[0] + x * s, HC[1] - y * s - 40


def inside(x, y):
    # uji titik di dalam hati via poligon
    return _c["poly"].contains(x, y)


class Poly:
    def __init__(self, pts): self.p = pts
    def contains(self, x, y):
        n = len(self.p); ins = False; j = n - 1
        for i in range(n):
            xi, yi = self.p[i]; xj, yj = self.p[j]
            if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi): ins = not ins
            j = i
        return ins


def coil(r, col, turns=None, tear=0.0):
    turns = turns or max(4, int(r / 7))
    S = int(r * 2 + 24)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2
    pts = []
    for k in range(turns * 60 + 1):
        th = k / 60 * 2 * math.pi
        rr = r * (0.12 + 0.88 * k / (turns * 60))
        sx = 1 + tear * max(0, math.cos(th))
        pts.append((c + rr * math.cos(th) * sx, c + rr * math.sin(th)))
    dk = tuple(int(v * 0.62) for v in col)
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(sh).line([(x + 3, y + 4) for x, y in pts], fill=(80, 50, 40, 90), width=4)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    d.line(pts, fill=dk, width=4)
    d.line([(x - 0.8, y - 0.8) for x, y in pts], fill=col, width=2)
    return im


_c = {}
def assets():
    if _c: return _c
    hp = [heart(u) for u in np.linspace(0, 2 * math.pi, 400)]
    _c["hp"] = hp; _c["poly"] = Poly(hp)
    rng = np.random.default_rng(150)
    items = []
    tries = 0
    while len(items) < 130 and tries < 12000:
        tries += 1
        x = rng.uniform(HC[0] - 16 * HS, HC[0] + 16 * HS); y = rng.uniform(HC[1] - 17 * HS - 40, HC[1] + 17 * HS - 40)
        r = rng.uniform(18, 46)
        if not _c["poly"].contains(x, y): continue
        if any(math.hypot(x - a, y - b) < (r + rr) * 0.92 for a, b, rr, *_ in items): continue
        # jarak ke tepi
        if min(math.hypot(x - px, y - py) for px, py in hp[::4]) < r + 6: continue
        items.append((x, y, r, rng.integers(0, 6), rng.uniform(0, 360), rng.uniform(0, 0.6)))
    items.sort(key=lambda it: it[1] * 0.3 + math.hypot(it[0] - HC[0], it[1] - HC[1]))
    _c["items"] = [(x, y, r, coil(r, COLS[ci], tear=te).rotate(ro, resample=Image.BICUBIC), ) for x, y, r, ci, ro, te in items]
    bg = vgrad(W, H, [(0, (250, 245, 240)), (1, (236, 226, 218))])
    n = value_noise(W // 4, H // 4, 40, 3, 150)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255
    arr = np.asarray(bg.convert("RGB")).astype(np.float32) * (0.97 + 0.05 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0] + 0.2) / (SEQ[-1][1] - SEQ[0][0]))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = progress(t)
    # pita tepi hati tergambar dulu (30% pertama)
    e = clamp(P / 0.3)
    hp = A["hp"]
    if e > 0:
        n = max(2, int(len(hp) * e))
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.line([(x + 4, y + 5) for x, y in hp[:n]], fill=(90, 50, 40, 70), width=9)
        L = L.filter(ImageFilter.GaussianBlur(3))
        d = ImageDraw.Draw(L)
        d.line(hp[:n], fill=(150, 30, 60), width=9); d.line([(x - 1.5, y - 1.5) for x, y in hp[:n]], fill=(220, 70, 100), width=4)
        c.alpha_composite(L)
    items = A["items"]; N = len(items)
    q = clamp((P - 0.12) / 0.88) * (N + 4)
    for i, (x, y, r, im) in enumerate(items):
        k = clamp((q - i) / 3.0)
        if k <= 0: continue
        paste(c, im, x, y - 40 * (1 - ease(k)), ease(k), 0.4 + 0.6 * ease(k))
    if P >= 1 and not cov:
        g = window(t, SEQ[-1][1], T_FAD[0], 0.8, 0.5)
        paste(c, radial_glow(520, (255, 200, 200, int(80 * g)), 2.0), HC[0], HC[1] - 40)
    card_intro(c, t, 150, "Hati yang Bersih", "Doa Nabi Ibrahim · QS. Asy-Syu‘ara: 87–89", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Pada hari itu harta & anak tak berguna,", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("yang dibawa hanyalah hati…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Rawat hati, helai demi helai", "serif", 68, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("qalbun saliim", "hand", 76, ACC), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 242), 250)
    card_text(c, t, *T_FAD, "“Dan janganlah Engkau hinakan aku pada hari mereka dibangkitkan, (yaitu) pada hari (ketika) harta dan anak-anak laki-laki tidak berguna, kecuali orang-orang yang menghadap Allah dengan hati yang bersih.”",
              "QS. ASY-SYU‘ARA: 87–89", INK, ACC, y=920, size=50, label="DALIL", says="Doa Nabi Ibrahim ‘alaihissalam:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1501, lfo=0.05, depth=0.4) * 0.005
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((116.5, 0.4), (146.8, 0.3), (174.6, 0.25), (233.1, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1502)
    span = SEQ[-1][1] - SEQ[0][0]
    for k in range(12): place(s, sfx("paper", 1503 + k), SEQ[0][0] + k * 0.3 * span / 12, 0.08, rng.uniform(-0.4, 0.4))
    for k in range(70):
        tt = SEQ[0][0] - 0.2 + (0.12 + 0.88 * (k + 1.5) / 74) * span
        place(s, sfx("paper", 1520 + k % 10), tt, 0.07, rng.uniform(-0.5, 0.5))
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1600 + i), st + 0.1, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Ibrahim: Menghadap Allah dengan Hati yang Bersih 🤍
Seri Dzikir Harian #150

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Doa Nabi Ibrahim 'alaihissalam yang Allah abadikan dalam QS. Asy-Syu'ara: 87–89.

Qalbun saliim: hati yang selamat dari syirik, dengki, dan penyakit hati lainnya. Itulah bekal yang sesungguhnya 🌸

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#qalbunsaliim #doanabiibrahim #asysyuara #hatibersih #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 150", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Hati yang", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Bersih", "serif", 136, ACC, weight=600), W / 2, 465)
    paste(im, text_img("illaa man atallaaha biqalbin saliim", "hand", 54, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
