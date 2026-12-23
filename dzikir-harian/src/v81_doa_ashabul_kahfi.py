"""81 · Doa Ashabul Kahfi (QS. Al-Kahfi: 10). Gaya: siluet berlapis (shadow box) dari dalam gua — sinar matahari bergeser."""
from common import *

NAME = "81_doa_ashabul_kahfi"
INK = (250, 240, 220); ACC = (250, 200, 120)
PH = [("رَبَّنَا آتِنَا مِنْ لَدُنْكَ رَحْمَةً", "Rabbanaa aatinaa min ladunka rahmah", "Ya Rabb kami, berikanlah rahmat kepada kami dari sisi-Mu", 98),
      ("وَهَيِّئْ لَنَا مِنْ أَمْرِنَا رَشَدًا", "wa hayyi’ lanaa min amrinaa rasyadaa", "dan sempurnakanlah petunjuk yang lurus bagi kami dalam urusan kami", 98)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.7) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MX, MY = 540, 1120  # pusat mulut gua


def cave_layer(seed, inset, col):
    """lapisan dinding gua dengan lubang mulut gua yang makin besar ke dalam."""
    im = Image.new("RGBA", (W, H), col + (255,)); m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    rng = np.random.default_rng(seed)
    pts = []
    for a in np.linspace(0, 2 * math.pi, 48, endpoint=False):
        rx, ry = 330 - inset, 470 - inset
        r = 1 + 0.08 * rng.standard_normal()
        y = MY + ry * math.sin(a) * r
        pts.append((MX + rx * math.cos(a) * r, min(y, 1720)))
    d.polygon(pts, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    im.putalpha(Image.eval(m, lambda v: 255 - v))
    # stalaktit
    dd = ImageDraw.Draw(im)
    for _ in range(14):
        x = rng.uniform(MX - 320 + inset, MX + 320 - inset); top = MY - 460 + inset + rng.uniform(-30, 60)
        dd.polygon([(x - 20, top - 40), (x + 20, top - 40), (x, top + rng.uniform(40, 140))], fill=col + (255,))
    return im


_c = {}
def assets():
    if _c: return _c
    # luar gua: langit fajar & bukit
    g = np.linspace(0, 1, H)[:, None, None]
    sky = np.array((250, 200, 140)) * (1 - g) + np.array((120, 150, 200)) * g
    sky = np.where(g < 0.55, np.array((110, 140, 210)) * (1 - g / 0.55) + np.array((255, 196, 140)) * (g / 0.55), np.array((255, 196, 140)))
    im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for k, (yb, col) in enumerate(((1240, (130, 110, 140)), (1340, (100, 84, 120)), (1460, (70, 60, 96)))):
        pts = [(x, yb - 60 * abs(math.sin(x * 0.006 + k))) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W, H), (0, H)], fill=col)
    _c["sky"] = im
    cols = [(56, 40, 70), (40, 28, 54), (28, 20, 40), (16, 12, 26)]
    _c["layers"] = [cave_layer(811 + i, 110 - i * 50, cols[i]) for i in range(4)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    # matahari bergerak melengkung (terbit → condong), tak pernah menyinari langsung
    u = 0.6 if cov else clamp(t / DUR)
    sx = 140 + u * 800; sy = 900 - 260 * math.sin(u * math.pi)
    paste(c, radial_glow(260, (255, 220, 150, 160), 1.4), sx, sy, 1)
    ImageDraw.Draw(c).ellipse((sx - 60, sy - 60, sx + 60, sy + 60), fill=(255, 236, 190))
    # lapisan gua dengan sedikit paralaks
    for i, L in enumerate(A["layers"]):
        dx = int((i + 1) * 6 * math.sin(t * 0.25)); dy = int((i + 1) * 3 * math.cos(t * 0.2))
        c.alpha_composite(L, (dx, dy))
    de = ImageDraw.Draw(c)
    for box in ((0, 0, 40, H), (W - 40, 0, W, H), (0, 0, W, 40)):
        de.rectangle(box, fill=(16, 12, 26))
    # berkas sinar menyamping masuk gua — bergeser (QS. Al-Kahfi: 17)
    rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rays)
    k = 1.0 if cov else ease(lin(t, SEQ[0][0], SEQ[-1][1] + 1))
    ang = -0.5 + u * 1.0
    for j in range(5):
        a = ang + (j - 2) * 0.06
        x0, y0 = MX + 200 * math.sin(a), MY - 300
        x1, y1 = x0 - math.sin(a) * 1400, y0 + 1400
        d.polygon([(x0 - 14, y0), (x0 + 14, y0), (x1 + 90, y1), (x1 - 90, y1)], fill=(255, 220, 160, int(26 * (0.4 + 0.6 * k))))
    c.alpha_composite(rays.filter(ImageFilter.GaussianBlur(8)))
    # debu melayang dalam sinar
    for j in range(30):
        ph = (t * 0.05 + j / 30) % 1
        x = 300 + (j * 67) % 520 + 30 * math.sin(t + j); y = 600 + ph * 1100
        paste(c, radial_glow(6, (255, 230, 180, int(150 * math.sin(ph * math.pi) * (0.3 + 0.7 * k))), 1.0), x, y, 1)
    # lantai gua & lentera kecil yang makin terang tiap bacaan
    d = ImageDraw.Draw(c)
    d.rectangle((0, 1720, W, H), fill=(12, 10, 20))
    lk = 1.0 if cov else sum(ease(lin(t, s, e + 0.5)) for s, e, n in SEQ) / 6
    paste(c, radial_glow(220, (255, 190, 100, int(40 + 140 * lk)), 1.4), 540, 1690, 1)
    d.polygon([(510, 1700), (570, 1700), (560, 1640), (520, 1640)], fill=(80, 60, 40)); d.ellipse((525, 1650, 555, 1690), fill=mix((120, 90, 50), (255, 220, 130), lk))
    card_intro(c, t, 81, "Doa Ashabul Kahfi", "Memohon rahmat & petunjuk", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Para pemuda berlindung ke gua,", "serif", 60, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("lalu mereka berdoa…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Saat jalan terasa buntu,", "serif", 70, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("mintalah rahmat & petunjuk-Nya", "serif", 62, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (20, 16, 32), 244)
    card_text(c, t, *T_FAD, "“(Ingatlah) ketika para pemuda itu berlindung ke dalam gua lalu mereka berdoa: Ya Rabb kami, berikanlah rahmat kepada kami dari sisi-Mu dan sempurnakanlah petunjuk yang lurus bagi kami dalam urusan kami.”",
              "QS. AL-KAHFI: 10", INK, ACC, y=880, size=48, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 500, seed=811, lfo=0.06, depth=0.4) * 0.02
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (130.8, 0.3), (164.8, 0.3), (220, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    # tetesan air di gua
    rng = np.random.default_rng(812)
    for k in range(int(DUR / 3.2)):
        place(s, sfx("drop", 8100 + k), 2 + k * 3.2 + rng.uniform(-0.6, 0.6), 0.07, pan=rng.uniform(-0.6, 0.6))
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("sparkle", 813 + i), e + 0.3, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.6, 0.32), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ashabul Kahfi — Memohon Rahmat & Petunjuk 🌄
Seri Dzikir Harian #81

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"(Ingatlah) ketika para pemuda itu berlindung ke dalam gua lalu mereka berdoa: Ya Rabb kami, berikanlah rahmat kepada kami dari sisi-Mu dan sempurnakanlah petunjuk yang lurus bagi kami dalam urusan kami." (QS. Al-Kahfi: 10)

Doa saat menghadapi pilihan sulit dan jalan yang terasa buntu 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ashabulkahfi #alkahfi #doapetunjuk #rabbanaatinaminladunka #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 81", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Ashabul", "serif", 124, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Kahfi", "serif", 124, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("rahmat & petunjuk yang lurus", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
