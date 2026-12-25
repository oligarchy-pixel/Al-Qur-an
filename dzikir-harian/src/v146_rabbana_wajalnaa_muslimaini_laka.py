"""146 · Doa Nabi Ibrahim & Ismail "Rabbanaa waj'alnaa muslimaini laka…" (QS. Al-Baqarah: 128). Gaya: ubin zellige Maroko — kepingan bintang segi delapan berglasir dipasang satu per satu dari tengah, membentuk pola geometris yang utuh."""
from common import *

NAME = "146_doa_rabbana_wajalnaa_muslimaini_laka"
INK = (250, 246, 236); ACC = (236, 196, 110); BG = (16, 34, 38)
PH = [("رَبَّنَا وَاجْعَلْنَا مُسْلِمَيْنِ لَكَ", "Rabbanaa waj‘alnaa muslimaini laka", "Ya Rabb kami, jadikanlah kami berdua orang yang berserah diri kepada-Mu", 98),
      ("وَمِنْ ذُرِّيَّتِنَا أُمَّةً مُسْلِمَةً لَكَ", "wa min dzurriyyatinaa ummatam muslimatal laka", "dan (jadikanlah) di antara keturunan kami umat yang berserah diri kepada-Mu", 92),
      ("وَأَرِنَا مَنَاسِكَنَا وَتُبْ عَلَيْنَا", "wa arinaa manaasikanaa wa tub ‘alainaa", "tunjukkanlah kepada kami cara ibadah kami, dan terimalah taubat kami", 96),
      ("إِنَّكَ أَنْتَ التَّوَّابُ الرَّحِيمُ", "innaka antat tawwaabur rahiim", "sungguh, Engkaulah Yang Maha Penerima taubat, Maha Penyayang", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
S = 112; COLS = 9; ROWS = 8; GX = (W - COLS * S) / 2; GY = 830
PAL = [(236, 196, 110), (24, 120, 104), (34, 78, 150), (246, 240, 226), (180, 70, 50), (20, 24, 28)]


def glaze(size, col, shape):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    m = Image.new("L", (size, size), 0); d = ImageDraw.Draw(m)
    c = size / 2
    if shape == "star":
        r = size * 0.47; q = r * 0.72
        d.polygon([(c - q, c - q), (c + q, c - q), (c + q, c + q), (c - q, c + q)], fill=255)
        d.polygon([(c, c - r), (c + r, c), (c, c + r), (c - r, c)], fill=255)
    else:
        w = size * 0.2
        d.rectangle((c - w, 0, c + w, size), fill=255); d.rectangle((0, c - w, size, c + w), fill=255)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32) / size
    g = 0.82 + 0.3 * (1 - (xx * 0.6 + yy * 0.8))
    rgb = np.clip(np.array(col, np.float32)[None, None] * g[..., None], 0, 255)
    hl = np.exp(-(((xx - 0.32) ** 2 + (yy - 0.3) ** 2) / 0.012)) * 120
    rgb = np.clip(rgb + hl[..., None], 0, 255)
    im = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA"); im.putalpha(m)
    return im


_c = {}
def assets():
    if _c: return _c
    cells = []
    cx, cy = (COLS - 1) / 2, (ROWS - 1) / 2
    for r in range(ROWS):
        for c in range(COLS):
            ring = int(max(abs(c - cx), abs(r - cy)) + 0.5)
            cells.append((math.hypot(c - cx, (r - cy) * 1.05), c, r, ring))
    cells.sort()
    _c["cells"] = cells
    _c["star"] = [glaze(S, PAL[k % 5], "star") for k in range(6)]
    _c["cross"] = [glaze(S, PAL[k], "cross") for k in range(6)]
    bg = vgrad(W, H, [(0, (20, 40, 44)), (1, (10, 22, 26))])
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((GX - 26, GY - 26, GX + COLS * S + 26, GY + ROWS * S + 26), 18, fill=(214, 204, 186))
    _c["bg"] = bg
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0] + 0.3) / (SEQ[-1][1] - SEQ[0][0]))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    cells = A["cells"]; N = len(cells)
    p = progress(t) * (N + 5)
    for i, (dist, cc, rr, ring) in enumerate(cells):
        k = clamp((p - i) / 3.0)
        if k <= 0: continue
        x = GX + cc * S + S / 2; y = GY + rr * S + S / 2
        sc = back_out(k) if k < 1 else 1.0
        paste(c, A["star"][ring], x, y - 30 * (1 - k), k, 0.6 + 0.4 * sc)
    # salib di sudut sel (muncul bila keempat tetangga sudah terpasang)
    order = {(cc, rr): i for i, (_, cc, rr, _) in enumerate(cells)}
    for r in range(1, ROWS):
        for cc in range(1, COLS):
            need = max(order[(cc - 1, r - 1)], order[(cc, r - 1)], order[(cc - 1, r)], order[(cc, r)])
            k = clamp((p - need - 2) / 2.0)
            if k <= 0: continue
            ring = cells[need][3]
            paste(c, A["cross"][(ring + 2) % 6], GX + cc * S, GY + r * S, k, 0.55)
    if not cov:
        hi = max([window(t, s - 0.1, s + 1.0, 0.1, 0.9) for s, e, _ in SEQ] + [0])
        if hi > 0: paste(c, radial_glow(420, (255, 220, 140, int(60 * hi)), 2.0), W / 2, GY + ROWS * S / 2)
    card_intro(c, t, 146, "Jadikan Kami\nBerserah Diri", "Doa Nabi Ibrahim & Ismail · QS. Al-Baqarah: 128", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sambil meninggikan Ka‘bah,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mereka memikirkan anak cucu…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 2, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Keping demi keping,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("generasi yang berserah diri", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (14, 30, 34), 246)
    card_text(c, t, *T_FAD, "“Ya Rabb kami, jadikanlah kami berdua orang yang berserah diri kepada-Mu, dan (jadikanlah) di antara anak cucu kami umat yang berserah diri kepada-Mu, tunjukkanlah kepada kami cara-cara ibadah kami, dan terimalah taubat kami. Sungguh, Engkaulah Yang Maha Penerima taubat, Maha Penyayang.”",
              "QS. AL-BAQARAH: 128", INK, ACC, y=920, size=44, label="DALIL", says="Doa Nabi Ibrahim dan Nabi Isma‘il ‘alaihimassalam:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 500, seed=1461, lfo=0.05, depth=0.4) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (138.6, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    N = COLS * ROWS; span = SEQ[-1][1] - SEQ[0][0]
    rng = np.random.default_rng(1462)
    for i in range(N):
        tt = SEQ[0][0] - 0.3 + (i + 1.5) / N * span
        place(s, sfx("tick", 1463 + i % 9), tt, 0.10 + 0.04 * rng.random(), rng.uniform(-0.6, 0.6))
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 1480 + i), st + 0.1, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Ibrahim & Ismail untuk Anak Cucu 🕋
Seri Dzikir Harian #146

{PH[0][0]} {PH[1][0]}
{PH[2][0]} {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}; {PH[2][2]}. {PH[3][2]}."

📖 Dalil
Doa ini dipanjatkan Nabi Ibrahim dan Nabi Isma'il 'alaihimassalam ketika meninggikan fondasi Ka'bah. (QS. Al-Baqarah: 128)

Seperti ubin yang dipasang keping demi keping, doa orang tua menyusun generasi yang berserah diri kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #albaqarah #doanabiibrahim #doauntukanak #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 146", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Jadikan Kami", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Berserah Diri", "serif", 112, ACC, weight=600), W / 2, 460)
    paste(im, text_img("doa Nabi Ibrahim & Isma‘il", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
