"""82 · Doa Nabi Musa di Madyan (QS. Al-Qashash: 24). Gaya: lukisan miniatur Persia — bingkai berhias, sumur, pohon rindang, domba. Tanpa sosok manusia."""
from common import *

NAME = "82_doa_nabi_musa_di_madyan"
INK = (60, 30, 30); ACC = (176, 50, 50); GOLD = (206, 160, 60); LAPIS = (34, 60, 130)
PH = [("رَبِّ إِنِّي لِمَا أَنْزَلْتَ إِلَيَّ", "Rabbi innii limaa anzalta ilayya", "Ya Rabb-ku, sesungguhnya aku terhadap apa pun yang Engkau turunkan kepadaku", 104),
      ("مِنْ خَيْرٍ فَقِيرٌ", "min khairin faqiir", "dari kebaikan, sangat membutuhkan", 124)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.9) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FX0, FY0, FX1, FY1 = 90, 720, W - 90, 1760  # bingkai lukisan
SHEEP = [(260, 1560), (390, 1610), (760, 1590), (880, 1520), (320, 1450), (650, 1660), (830, 1660), (200, 1660)]


def border(d, box, w):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=GOLD)
    d.rectangle((x0 + 10, y0 + 10, x1 - 10, y1 - 10), fill=LAPIS)
    d.rectangle((x0 + w - 12, y0 + w - 12, x1 - w + 12, y1 - w + 12), fill=GOLD)
    for k in range(int((x1 - x0) / 46)):
        x = x0 + 30 + k * 46
        for y in (y0 + w / 2, y1 - w / 2):
            d.regular_polygon((x, y, 11), 4, rotation=45, fill=(240, 220, 160))
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=ACC)
    for k in range(int((y1 - y0) / 46)):
        y = y0 + 30 + k * 46
        for x in (x0 + w / 2, x1 - w / 2):
            d.regular_polygon((x, y, 11), 4, rotation=45, fill=(240, 220, 160))
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=ACC)


_c = {}
def assets():
    if _c: return _c
    paper = value_noise(W, H, 40, 3, 821)
    base = np.array((244, 230, 200), np.float32)[None, None] * (0.94 + 0.08 * paper[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    border(d, (FX0 - 40, FY0 - 40, FX1 + 40, FY1 + 40), 40)
    # isi lukisan: langit emas, bukit bertingkat bergaya
    d.rectangle((FX0, FY0, FX1, FY1), fill=(232, 196, 120))
    for k, (yb, col) in enumerate(((1000, (210, 140, 120)), (1120, (150, 160, 110)), (1260, (120, 150, 100)))):
        pts = [(FX0, yb)]
        for j in range(9):
            x = FX0 + (j + 0.5) * (FX1 - FX0) / 9; pts.append((x, yb - 70 - 40 * ((j + k) % 2)))
        pts += [(FX1, yb), (FX1, FY1), (FX0, FY1)]
        d.polygon(pts, fill=col)
        # garis kontur khas miniatur
        d.line(pts[:-3], fill=tuple(int(v * 0.75) for v in col), width=3)
    d.rectangle((FX0, 1340, FX1, FY1), fill=(140, 170, 100))
    rng = np.random.default_rng(822)
    for _ in range(140):  # bunga-bunga kecil di tanah
        x, y = rng.uniform(FX0 + 10, FX1 - 10), rng.uniform(1360, FY1 - 10)
        col = [(240, 240, 230), (230, 90, 90), (250, 200, 80)][rng.integers(3)]
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=col)
    # pohon rindang (kanan) — tempat berteduh
    d.rectangle((760, 1100, 800, 1400), fill=(110, 70, 50))
    for j in range(26):
        a = j / 26 * 2 * math.pi; r = 130 + 30 * math.sin(j * 1.7)
        x, y = 760 + r * math.cos(a) * 0.95, 1000 + r * math.sin(a) * 0.8
        d.ellipse((x - 70, y - 60, x + 70, y + 60), fill=(60, 110, 70), outline=(40, 80, 50), width=3)
    d.ellipse((630, 880, 890, 1120), fill=(70, 125, 80))
    for _ in range(60):
        x, y = rng.uniform(640, 880), rng.uniform(880, 1130)
        d.ellipse((x - 8, y - 5, x + 8, y + 5), fill=(100, 160, 100))
    # sumur (tengah-kiri)
    d.rectangle((300, 1300, 520, 1420), fill=(200, 180, 160), outline=(120, 90, 70), width=4)
    for k in range(5):
        d.line([(300, 1300 + k * 24), (520, 1300 + k * 24)], fill=(160, 130, 110), width=2)
    d.ellipse((290, 1270, 530, 1330), fill=(110, 90, 80), outline=(120, 90, 70), width=4)
    d.ellipse((320, 1282, 500, 1318), fill=(40, 70, 120))
    d.line([(320, 1300), (320, 1160)], fill=(110, 70, 50), width=10); d.line([(500, 1300), (500, 1160)], fill=(110, 70, 50), width=10)
    d.line([(306, 1160), (514, 1160)], fill=(110, 70, 50), width=12)
    _c["bg"] = im
    sh = Image.new("RGBA", (120, 90), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for k in range(7):
        ds.ellipse((14 + k * 11, 14 + 6 * (k % 2), 54 + k * 11, 54 + 6 * (k % 2)), fill=(250, 246, 236), outline=(120, 100, 80), width=2)
    ds.ellipse((86, 22, 116, 50), fill=(60, 50, 50)); ds.line([(36, 60), (36, 86)], fill=(60, 50, 50), width=5); ds.line([(80, 60), (80, 86)], fill=(60, 50, 50), width=5)
    _c["sheep"] = sh
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c, "RGBA")
    # timba naik turun di sumur
    yb = 1170 + 90 * (0.5 + 0.5 * math.sin(t * 1.2))
    d.line([(410, 1160), (410, yb)], fill=(90, 60, 40), width=3)
    d.polygon([(392, yb), (428, yb), (424, yb + 34), (396, yb + 34)], fill=(140, 90, 50))
    # domba datang minum satu per satu tiap bacaan
    sl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    n = len(SHEEP) if cov else sum(ease(lin(t, s, e)) for s, e, _ in SEQ) / 6 * len(SHEEP)
    for i, (x, y) in enumerate(SHEEP):
        k = clamp(n - i)
        if k <= 0: continue
        xx = x + (1 - k) * (500 if x > 540 else -500)
        bob = 3 * math.sin(t * 4 + i) if k < 1 else 2 * math.sin(t * 1.5 + i)
        paste(sl, A["sheep"] if x > 540 else A["sheep"].transpose(Image.FLIP_LEFT_RIGHT), xx, y + bob, min(1, k * 2))
    sl = sl.crop((FX0, FY0, FX1, FY1)); c.alpha_composite(sl, (FX0, FY0))
    # burung-burung terbang (motif miniatur)
    for j in range(4):
        bx = FX0 + ((t * 30 + j * 220) % (FX1 - FX0)); by = 820 + 30 * j + 10 * math.sin(t * 2 + j)
        w = 16 * (1 + 0.4 * math.sin(t * 8 + j))
        d.line([(bx - 18, by - w / 2), (bx, by), (bx + 18, by - w / 2)], fill=(80, 50, 40), width=3)
    # rahmat: kilau emas jatuh dari langit setelah doa
    rk = 1.0 if cov else ease(lin(t, SEQ[0][0], SEQ[-1][1] + 1))
    for j in range(int(30 * rk)):
        ph = (t * 0.08 + j * 0.137) % 1
        x = FX0 + 40 + (j * 73) % (FX1 - FX0 - 80); y = FY0 + 20 + ph * (FY1 - FY0 - 40)
        paste(c, radial_glow(10, (255, 220, 120, int(200 * math.sin(ph * math.pi))), 1.0), x, y, 1)
    card_intro(c, t, 82, "Doa Nabi Musa di Madyan", "Saat sendiri & membutuhkan", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Usai menolong di sumur, beliau berteduh…", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lalu mengadu kepada Rabb-nya", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 660, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Akui kebutuhanmu kepada-Nya,", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Dia Maha Pemberi", "serif", 74, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 238, 214), 250)
    card_text(c, t, *T_FAD, "“Maka dia (Musa) memberi minum (ternak) kedua perempuan itu, kemudian dia kembali ke tempat yang teduh lalu berdoa: Ya Rabb-ku, sesungguhnya aku sangat membutuhkan kebaikan yang Engkau turunkan kepadaku.”",
              "QS. AL-QASHASH: 24", INK, ACC, y=880, size=48, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=821, lfo=0.1, depth=0.4) * 0.008
    # dengung drone + santur lembut
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.35), (293.7, 0.15))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    scale = [293.7, 311.1, 370, 392, 440, 466.2, 554.4, 587.3]  # nuansa hijaz
    rng = np.random.default_rng(823)
    for k in range(int(DUR / 1.6)):
        f = scale[rng.integers(len(scale))]; st = 1.5 + k * 1.6
        n = int(1.4 * SR); uu = np.arange(n) / SR
        note = (np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(4 * np.pi * f * uu)) * np.exp(-uu * 3.5) * 0.03
        place(s, np.stack([note, note], 1).astype(np.float32), st, 1.0, pan=rng.uniform(-0.5, 0.5))
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("drop", 824 + i), st + 0.4, 0.08)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Musa di Madyan — Saat Sangat Membutuhkan 🐑
Seri Dzikir Harian #82

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}."

📖 Dalil
"Maka dia (Musa) memberi minum (ternak) kedua perempuan itu, kemudian dia kembali ke tempat yang teduh lalu berdoa: Ya Rabb-ku, sesungguhnya aku sangat membutuhkan kebaikan yang Engkau turunkan kepadaku." (QS. Al-Qashash: 24)

Seorang diri, lapar, jauh dari kampung halaman, namun beliau mengadu kepada Allah. Tak lama, Allah bukakan jalan keluar 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabimusa #rabbiinnilimaanzalta #doarezeki #alqashash24 #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 82", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Musa", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("di Madyan", "serif", 120, INK, weight=600), W / 2, 460)
    paste(im, text_img("saat sangat membutuhkan", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
