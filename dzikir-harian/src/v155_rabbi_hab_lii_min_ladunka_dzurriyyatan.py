"""155 · Doa Nabi Zakariya "Rabbi hab lii mil ladunka dzurriyyatan thayyibah, innaka samii'ud du'aa'" (QS. Ali 'Imran: 38). Gaya: cetak cyanotype — kertas biru Prusia, siluet tanaman putih (pakis, rumput, dandelion, kuncup) muncul seperti foto matahari yang perlahan berkembang."""
from common import *

NAME = "155_doa_rabbi_hab_lii_min_ladunka_dzurriyyatan_thayyibah"
INK = (240, 246, 255); ACC = (200, 226, 255); BG = (16, 44, 96)
PH = [("رَبِّ هَبْ لِي مِنْ لَدُنْكَ ذُرِّيَّةً طَيِّبَةً", "Rabbi hab lii mil ladunka dzurriyyatan thayyibah", "Ya Rabbku, anugerahkanlah kepadaku dari sisi-Mu keturunan yang baik", 88),
      ("إِنَّكَ سَمِيعُ الدُّعَاءِ", "innaka samii‘ud du‘aa’", "sungguh, Engkau Maha Mendengar doa", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def fern(d, x, y, ang, L, rng, w=5):
    pts = []
    for k in range(40):
        u = k / 39
        a = ang + 0.5 * u * math.sin(ang * 3)
        pts.append((x + math.cos(ang) * L * u + 30 * math.sin(u * 3) * u, y - math.sin(ang) * L * u))
    d.line(pts, fill=255, width=w)
    for k in range(2, 39):
        px, py = pts[k]; u = k / 39
        ll = L * 0.2 * math.sin(math.pi * (0.15 + 0.85 * u)) * (1.1 - u * 0.5) + 8
        for s in (-1, 1):
            a = ang + s * 0.95
            # anak daun berbentuk elips meruncing
            prev = None
            for v in np.linspace(0.0, 1, 9):
                cx_, cy_ = px + math.cos(a) * ll * v + math.cos(ang) * 10 * v * v, py - math.sin(a) * ll * v - math.sin(ang) * 10 * v * v
                r = max(1.5, 6 * (1 - v * 0.8) * (1.1 - u * 0.6))
                if prev: d.line([prev, (cx_, cy_)], fill=255, width=int(2 * r))
                prev = (cx_, cy_)


def dandelion(d, x, y, h, rng):
    d.line([(x, y), (x + 10, y - h * 0.5), (x, y - h)], fill=255, width=4)
    cx, cy = x, y - h
    for k in range(48):
        a = k / 48 * 2 * math.pi
        r = rng.uniform(40, 60)
        ex, ey = cx + math.cos(a) * r, cy + math.sin(a) * r
        d.line([(cx, cy), (ex, ey)], fill=200, width=2)
        d.ellipse((ex - 4, ey - 4, ex + 4, ey + 4), fill=230)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=255)


def grass(d, x, y, h, rng):
    for k in range(16):
        bend = rng.uniform(-110, 110)
        pts = [(x + rng.uniform(-14, 14), y)]
        for v in np.linspace(0.1, 1, 10):
            pts.append((pts[0][0] + bend * v * v, y - h * v * rng.uniform(0.7, 1.0)))
        for j in range(len(pts) - 1):
            d.line([pts[j], pts[j + 1]], fill=255, width=max(2, int(7 - j * 0.6)))


def bud(d, x, y, h, rng):
    d.line([(x, y), (x - 10, y - h)], fill=255, width=5)
    for s in (-1, 1):
        d.ellipse((x + s * 30 - 22, y - h * 0.45 - 10, x + s * 30 + 22, y - h * 0.45 + 10), fill=255)
    cx, cy = x - 10, y - h
    for k in range(6):
        a = k / 6 * 2 * math.pi + 0.3
        d.ellipse((cx + math.cos(a) * 24 - 18, cy + math.sin(a) * 24 - 18, cx + math.cos(a) * 24 + 18, cy + math.sin(a) * 24 + 18), fill=255)
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=160)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(155)
    shapes = []
    specs = [("fern", 220, 1760), ("bud", 540, 1760), ("dand", 840, 1760), ("grass", 380, 1760), ("fern", 760, 1760), ("dand", 140, 1760),
             ("bud", 940, 1760), ("grass", 640, 1760), ("fern", 470, 1760)]
    for k, (kind, x, y) in enumerate(specs):
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        if kind == "fern": fern(d, x, y, math.pi / 2 + rng.uniform(-0.35, 0.35), rng.uniform(560, 820), rng)
        if kind == "bud": bud(d, x, y, rng.uniform(560, 760), rng)
        if kind == "dand": dandelion(d, x, y, rng.uniform(520, 720), rng)
        if kind == "grass": grass(d, x, y, rng.uniform(320, 460), rng)
        shapes.append(np.asarray(m.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32) / 255)
    _c["shapes"] = shapes
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32) / H
    n = value_noise(W // 3, H // 3, 30, 4, 1551)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    paper = np.stack([18 + 20 * yy, 50 + 26 * yy, 110 + 20 * yy], -1) * (0.86 + 0.28 * n[..., None])
    _c["paper"] = paper
    # tepi kuas sapuan emulsi
    edge = np.ones((H, W), np.float32)
    rng2 = np.random.default_rng(1552)
    for side in range(2):
        xs = np.arange(H)
        prof = 34 + 16 * np.sin(xs / 140 + side) + 9 * np.sin(xs / 47 + 2 * side) + 4 * np.sin(xs / 17 + side)
        for y in range(H):
            p = int(prof[y])
            if side == 0: edge[y, :p] = np.linspace(0.15, 1, p) if p > 0 else 1
            else: edge[y, W - p:] = np.linspace(1, 0.15, p) if p > 0 else 1
    _c["edge"] = edge
    return _c


def dev(i, t):
    if FLAGS["cover"]: return 1.0
    k = i * len(SEQ) / 9
    j = min(int(k), len(SEQ) - 1)
    s, e, _ = SEQ[j]
    return clamp((t - s - (k - j) * (e - s)) / 3.0)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    img = A["paper"].copy()
    white = np.array((236, 244, 250), np.float32)
    tot = np.zeros((H, W), np.float32)
    for i, sh in enumerate(A["shapes"]):
        dv = dev(i, t)
        if dv <= 0: continue
        tot = np.maximum(tot, sh * ease(dv))
    img = img * (1 - tot[..., None] * 0.88) + white * tot[..., None] * 0.88
    edge = A["edge"][..., None]
    img = img * edge + np.array((240, 236, 222), np.float32) * (1 - edge)
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(top)
    for yy in range(0, 760, 8): td.rectangle((0, yy, W, yy + 8), fill=(14, 36, 80, int(170 * (1 - yy / 760))))
    c.alpha_composite(top)
    card_intro(c, t, 155, "Keturunan yang Baik", "Doa Nabi Zakariya · QS. Ali ‘Imran: 38", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Melihat rezeki Maryam di mihrab,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("Zakariya pun berdoa di tempat itu…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Seperti cahaya yang mencetak", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("jejak kebaikan lintas generasi", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (14, 34, 76), 244)
    card_text(c, t, *T_FAD, "“Di sanalah Zakariya berdoa kepada Rabbnya. Dia berkata: ‘Ya Rabbku, berilah aku keturunan yang baik dari sisi-Mu, sungguh Engkau Maha Mendengar doa.’ Kemudian para malaikat memanggilnya, ketika dia berdiri melaksanakan shalat di mihrab: ‘Allah memberi kabar gembira kepadamu dengan (kelahiran) Yahya…’”",
              "QS. ALI ‘IMRAN: 38–39", INK, ACC, y=920, size=44, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 2500, seed=1553, lfo=0.1, depth=0.5) * 0.004
    birds = np.zeros(m); rng = np.random.default_rng(1554)
    for k in range(int(DUR / 3)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); n = int(0.12 * SR); uu = np.arange(n) / SR
        f0 = rng.uniform(2500, 4200)
        birds[a:a + n] += np.sin(2 * np.pi * (f0 + 1500 * np.sin(2 * np.pi * 12 * uu)) * uu) * np.sin(np.pi * uu / uu[-1]) * 0.003
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([birds + pad, birds * 0.5 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(9):
        k = i * len(SEQ) / 9; j = min(int(k), len(SEQ) - 1); st, en, _ = SEQ[j]
        place(s, sfx("sparkle", 1560 + i), st + (k - j) * (en - st) + 0.3, 0.08, rng.uniform(-0.5, 0.5))
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 1580 + i), st, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Keturunan yang Baik 🌿
Seri Dzikir Harian #155

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Ketika Nabi Zakariya 'alaihissalam melihat rezeki yang Allah berikan kepada Maryam di mihrab, beliau berdoa di tempat itu juga, lalu Allah memberi kabar gembira tentang kelahiran Yahya. (QS. Ali 'Imran: 38–39)

Doa untuk calon orang tua, juga untuk orang tua yang ingin anak-anaknya tumbuh menjadi keturunan yang baik 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaketurunan #doanabizakariya #aliimran #doaanak #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 155", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Keturunan", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("yang Baik", "serif", 120, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbi hab lii mil ladunka dzurriyyatan thayyibah", "hand", 44, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
