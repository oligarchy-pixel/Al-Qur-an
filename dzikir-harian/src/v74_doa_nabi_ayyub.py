"""74 · Doa Nabi Ayyub (QS. Al-Anbiya: 83–84). Gaya: lukisan cat minyak impasto — tanah kering menghijau dari mata air."""
from common import *
from PIL import ImageChops

NAME = "74_doa_nabi_ayyub"
INK = (252, 244, 228); ACC = (250, 210, 120)
PH = [("أَنِّي مَسَّنِيَ الضُّرُّ", "Annii massaniyadh dhurru", "(Ya Rabbku), sungguh aku telah ditimpa kesusahan", 110),
      ("وَأَنْتَ أَرْحَمُ الرَّاحِمِينَ", "wa anta arhamur raahimiin", "dan Engkau Yang Maha Penyayang di antara semua penyayang", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.8) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SPX, SPY = 560, 1500  # mata air


def scene(lush):
    w, h = W // 2, H // 2
    g = np.linspace(0, 1, h)[:, None, None]
    if lush:
        top, hor = np.array((120, 170, 230)), np.array((250, 226, 180))
    else:
        top, hor = np.array((200, 150, 110)), np.array((240, 200, 140))
    sky = top * (1 - g) + hor * g
    im = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    sun = (255, 240, 190) if lush else (255, 210, 140)
    d.ellipse((330, 330, 430, 430), fill=sun)
    hills = [(0.52, (150, 190, 120) if lush else (190, 150, 100)), (0.6, (110, 160, 90) if lush else (170, 128, 84)), (0.7, (80, 140, 70) if lush else (150, 110, 70))]
    for k, (yb, col) in enumerate(hills):
        pts = [(x, h * yb + 24 * math.sin(x * 0.012 + k * 1.9)) for x in range(0, w + 6, 6)]
        d.polygon(pts + [(w, h), (0, h)], fill=col)
    # tanah depan
    d.rectangle((0, h * 0.74, w, h), fill=(96, 150, 72) if lush else (176, 132, 86))
    if not lush:
        rng = np.random.default_rng(741)
        for _ in range(40):  # retakan
            x, y = rng.uniform(0, w), rng.uniform(h * 0.76, h)
            pts = [(x, y)]
            for _ in range(4): x += rng.uniform(-18, 18); y += rng.uniform(-6, 10); pts.append((x, y))
            d.line(pts, fill=(120, 84, 54), width=2)
    # pohon
    tx, ty = 140, h * 0.74
    d.line([(tx, ty), (tx - 4, ty - 170)], fill=(90, 60, 40), width=14)
    for a, L in ((-0.9, 80), (-0.4, 100), (0.5, 90), (0.95, 70)):
        d.line([(tx - 4, ty - 120 - L * 0.3), (tx - 4 + math.sin(a) * L, ty - 160 - math.cos(a) * L * 0.8)], fill=(90, 60, 40), width=7)
    if lush:
        for (dx, dy, r) in ((-60, -230, 60), (40, -240, 66), (-10, -280, 64), (-90, -180, 44), (80, -190, 46)):
            d.ellipse((tx + dx - r, ty + dy - r, tx + dx + r, ty + dy + r), fill=(70, 140, 70))
        rng = np.random.default_rng(742)
        for _ in range(26):
            x, y = tx + rng.uniform(-120, 120), ty + rng.uniform(-320, -160)
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(250, 190, 200))
        for _ in range(90):  # bunga di rumput
            x, y = rng.uniform(0, w), rng.uniform(h * 0.75, h)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=[(250, 240, 120), (255, 255, 255), (240, 130, 140)][int(rng.integers(3))])
        # aliran air
        sx, sy = SPX // 2, SPY // 2
        d.polygon([(sx - 20, sy), (sx + 20, sy), (sx + 140, h), (sx - 110, h)], fill=(120, 190, 220))
        d.ellipse((sx - 60, sy - 20, sx + 60, sy + 20), fill=(140, 205, 230))
    else:
        d.ellipse((SPX // 2 - 50, SPY // 2 - 14, SPX // 2 + 50, SPY // 2 + 14), fill=(150, 108, 70))
    # efek cat minyak: mode filter + guratan
    im = im.filter(ImageFilter.ModeFilter(7)).filter(ImageFilter.SMOOTH_MORE)
    im = im.resize((W, H), Image.BICUBIC)
    return im


_c = {}
def assets():
    if _c: return _c
    dry, lush = scene(False), scene(True)
    # tekstur kanvas & sapuan kuas (emboss dari noise berarah)
    n = value_noise(W // 3, H // 3, 6, 3, 743)
    n = Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1))
    strokes = n.filter(ImageFilter.EMBOSS)
    tex = np.asarray(strokes).astype(np.float32) / 255.0 - 0.5
    def apply(im):
        a = np.asarray(im).astype(np.float32) * (1 + tex[..., None] * 0.35)
        return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    _c["dry"], _c["lush"] = apply(dry), apply(lush)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt((xx - SPX) ** 2 + ((yy - SPY) * 1.2) ** 2)
    nn = value_noise(W // 20, H // 20, 4, 2, 744)
    nn = np.asarray(Image.fromarray((nn * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    _c["dist"] = (dist + (nn - 0.5) * 300).astype(np.float32)
    gr = np.zeros((H, W, 4), np.uint8); gr[..., 3] = (np.clip(1 - np.arange(H) / 760, 0, 1) ** 1.3 * 150).astype(np.uint8)[:, None]
    gr[..., :3] = (40, 24, 16)
    _c["top"] = Image.fromarray(gr)
    return _c


def bloom(t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[0][0], SEQ[-1][1] + 1.0))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    k = bloom(t)
    R = k * 2300
    m = np.clip((R - A["dist"]) / 120, 0, 1)
    mask = Image.fromarray((m * 255).astype(np.uint8))
    c = A["dry"].copy()
    c.paste(A["lush"], (0, 0), mask)
    # kilau air
    if k > 0.05:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        rng = np.random.default_rng(int(t * 6))
        for _ in range(int(14 * k)):
            yy = rng.uniform(SPY, H); x = SPX + (yy - SPY) * rng.uniform(-0.4, 0.5)
            d.line([(x - 12, yy), (x + 12, yy)], fill=(255, 255, 255, 170), width=3)
        c.alpha_composite(ov)
        paste(c, radial_glow(160, (200, 240, 255, int(110 * k)), 1.4), SPX, SPY, 1)
    # kelopak berterbangan saat subur
    if k > 0.6:
        for j in range(12):
            ph = (t * 0.12 + j / 12) % 1
            x = (j * 97 + ph * 600) % W; y = 700 + ph * 1100 + 40 * math.sin(t + j)
            paste(c, radial_glow(10, (250, 200, 210, int(220 * (k - 0.6) / 0.4)), 1.0), x, y, 1)
    c.alpha_composite(A["top"])
    card_intro(c, t, 74, "Doa Nabi Ayyub", "Saat ditimpa sakit & kesusahan", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sakit bertahun-tahun, tetap sabar…", "serif", 58, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("lalu beliau mengadu kepada Rabbnya", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Maka Kami kabulkan doanya", "serif", 66, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("dan Kami lenyapkan penyakitnya", "serif", 62, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (44, 34, 28), 238)
    card_text(c, t, *T_FAD, "“Dan (ingatlah) Ayyub, ketika ia menyeru Rabbnya: Sungguh aku telah ditimpa kesusahan, dan Engkau Yang Maha Penyayang di antara semua penyayang. Maka Kami kabulkan (doa)nya, lalu Kami lenyapkan penyakit yang ada padanya.”",
              "QS. AL-ANBIYA: 83–84", INK, ACC, y=880, size=46, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.clip((u - SEQ[0][0]) / (SEQ[-1][1] + 1.0 - SEQ[0][0]), 0, 1)
    x = noise_bed(DUR, 100, 900, seed=741, lfo=0.1, depth=0.5) * 0.016 * (1 - 0.7 * k)[:, None]  # angin kering
    x += noise_bed(DUR, 1200, 5000, seed=742, lfo=0.6, depth=0.5) * 0.01 * k[:, None]  # gemericik air
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (174.6, 0.3 * (1 - k)), (185, 0.3 * k), (220, 0.3))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("drop", 741), SEQ[0][0], 0.2)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("drop", 742 + i), e + 0.3, 0.1, pan=0.3 * math.sin(i))
    place(s, sfx("sparkle", 749), SEQ[-1][1] + 1.0, 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Ayyub saat Ditimpa Kesusahan 🌱
Seri Dzikir Harian #74

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dan (ingatlah) Ayyub, ketika ia menyeru Rabbnya: Sungguh aku telah ditimpa kesusahan, dan Engkau Yang Maha Penyayang di antara semua penyayang. Maka Kami kabulkan (doa)nya, lalu Kami lenyapkan penyakit yang ada padanya..." (QS. Al-Anbiya: 83–84)

Doa ini mengajarkan adab berdoa: mengadukan keadaan dan memuji sifat rahmat Allah, tanpa berkeluh kesah kepada makhluk 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiayyub #doasakit #sabar #kesembuhan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 74", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi", "serif", 124, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Ayyub", "serif", 124, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("wa anta arhamur raahimiin", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
