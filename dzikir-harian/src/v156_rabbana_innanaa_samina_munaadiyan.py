"""156 · "Rabbanaa innanaa sami'naa munaadiyay yunaadii lil iimaan…" (QS. Ali 'Imran: 193). Gaya: osiloskop analog — layar fosfor kuning di panel logam; derau acak berubah menjadi gelombang jernih dan figur Lissajous yang harmonis saat seruan iman didengar."""
from common import *

NAME = "156_doa_rabbana_innanaa_samina_munaadiyan"
INK = (255, 236, 200); ACC = (255, 180, 60); BG = (22, 22, 24)
PH = [("رَبَّنَا إِنَّنَا سَمِعْنَا مُنَادِيًا يُنَادِي لِلْإِيمَانِ", "Rabbanaa innanaa sami‘naa munaadiyay yunaadii lil iimaan", "Ya Rabb kami, sungguh kami mendengar seruan yang menyeru kepada iman", 80),
      ("أَنْ آمِنُوا بِرَبِّكُمْ فَآمَنَّا", "an aaminuu birabbikum fa aamannaa", "“Berimanlah kalian kepada Rabb kalian”, maka kami pun beriman", 104),
      ("رَبَّنَا فَاغْفِرْ لَنَا ذُنُوبَنَا وَكَفِّرْ عَنَّا سَيِّئَاتِنَا", "Rabbanaa faghfir lanaa dzunuubanaa wa kaffir ‘annaa sayyi-aatinaa", "Ya Rabb kami, ampunilah dosa-dosa kami dan hapuskanlah kesalahan-kesalahan kami", 78),
      ("وَتَوَفَّنَا مَعَ الْأَبْرَارِ", "wa tawaffanaa ma‘al abraar", "dan wafatkanlah kami bersama orang-orang yang berbakti", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SX0, SY0, SX1, SY1 = 110, 840, 970, 1540


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (34, 34, 36)), (1, (16, 16, 18))])
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((60, 790, W - 60, 1790), 30, fill=(70, 72, 76), outline=(110, 112, 118), width=4)
    rng = np.random.default_rng(156)
    for k in range(800):
        x, y = rng.uniform(70, W - 70), rng.uniform(800, 1780)
        d.point((x, y), fill=(84, 86, 90))
    d.rounded_rectangle((SX0 - 14, SY0 - 14, SX1 + 14, SY1 + 14), 30, fill=(12, 12, 12))
    d.rounded_rectangle((SX0, SY0, SX1, SY1), 24, fill=(20, 16, 8))
    # kenop
    for i, x in enumerate((220, 420, 620, 820)):
        y = 1660
        d.ellipse((x - 46, y - 46, x + 46, y + 46), fill=(30, 30, 32), outline=(150, 150, 156), width=4)
        d.line([(x, y), (x + 30 * math.cos(1 + i), y - 30 * math.sin(1 + i))], fill=(220, 220, 224), width=5)
    for i, lab in enumerate(("TIME", "VOLT", "TRIG", "FOCUS")):
        d.text((220 + i * 200, 1730), lab, font=font("sans", 22, 700), fill=(190, 190, 196), anchor="mm")
    _c["bg"] = bg
    g = Image.new("RGBA", (SX1 - SX0, SY1 - SY0), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    w, h = g.size
    for k in range(1, 10): gd.line([(k * w / 10, 0), (k * w / 10, h)], fill=(120, 90, 40, 70), width=2)
    for k in range(1, 8): gd.line([(0, k * h / 8), (w, k * h / 8)], fill=(120, 90, 40, 70), width=2)
    gd.line([(w / 2, 0), (w / 2, h)], fill=(140, 100, 50, 100), width=2); gd.line([(0, h / 2), (w, h / 2)], fill=(140, 100, 50, 100), width=2)
    _c["grid"] = g
    return _c


def clarity(t):
    if FLAGS["cover"]: return 1.0
    c = 0.0
    for s, e, _ in SEQ: c += clamp((t - s) / (e - s)) / len(SEQ)
    return c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    C = clarity(t)
    w, h = SX1 - SX0, SY1 - SY0
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    rng = np.random.default_rng(int(t * 30))
    noise = (1 - C) ** 1.5
    # mode: gelombang (setengah pertama) -> Lissajous (setelahnya)
    lis = clamp((C - 0.55) / 0.3)
    pts = []
    N = 700
    for k in range(N):
        u = k / (N - 1)
        # gelombang
        wx = u * w
        wy = h / 2 + h * 0.28 * math.sin(2 * math.pi * 3 * u + t * 2) * (0.3 + 0.7 * C) + rng.normal(0, h * 0.12 * noise)
        # Lissajous 3:2
        th = u * 2 * math.pi
        lx = w / 2 + w * 0.36 * math.sin(3 * th + t * 0.6)
        ly = h / 2 + h * 0.36 * math.sin(2 * th)
        pts.append((wx * (1 - lis) + lx * lis, wy * (1 - lis) + ly * lis))
    d.line(pts, fill=(255, 200, 80, 255), width=4)
    glow = L.filter(ImageFilter.GaussianBlur(10))
    S = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    S.alpha_composite(A["grid"]); S.alpha_composite(glow); S.alpha_composite(glow); S.alpha_composite(L)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=255)
    S.putalpha(ImageChops_mul(S.split()[3], m))
    c.alpha_composite(S, (SX0, SY0))
    dd = ImageDraw.Draw(c)
    dd.text((SX0 + 20, SY0 + 16), f"SINYAL {int(C * 100):3d}% JERNIH", font=font("mono", 26), fill=(255, 190, 90))
    lamp = (90, 230, 120) if C > 0.95 else (230, 80, 60)
    dd.ellipse((SX1 - 40, SY0 + 18, SX1 - 18, SY0 + 40), fill=lamp)
    card_intro(c, t, 156, "Kami Mendengar\nSeruan Iman", "QS. Ali ‘Imran: 193", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di tengah bisingnya dunia,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("ada seruan yang menembus hati…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1, ar_size=None or 70)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 2, 710, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dengar, imani,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("lalu mohon ampun", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (18, 18, 20), 246)
    card_text(c, t, *T_FAD, "“Ya Rabb kami, sungguh kami mendengar orang yang menyeru kepada iman: ‘Berimanlah kalian kepada Rabb kalian,’ maka kami pun beriman. Ya Rabb kami, ampunilah dosa-dosa kami, hapuskanlah kesalahan-kesalahan kami, dan wafatkanlah kami bersama orang-orang yang berbakti.”",
              "QS. ALI ‘IMRAN: 193", INK, ACC, y=920, size=46, label="DALIL", says="Doa Ulul Albab dalam firman Allah:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-420)
    watermark(c, col=INK)
    return c


def ImageChops_mul(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    cv = np.array([clarity(tt) for tt in np.arange(0, DUR, 0.1)]); cv = np.interp(u, np.arange(len(cv)) * 0.1, cv)
    static = noise_bed(DUR, 500, 6000, seed=1561, lfo=0.6, depth=0.6) * (0.02 * (1 - cv) ** 1.5)[:, None]
    tone = np.sin(2 * np.pi * 220 * u) * 0.004 * cv + np.sin(2 * np.pi * 330 * u) * 0.003 * np.clip((cv - 0.55) / 0.3, 0, 1)
    tone *= np.clip((T_FAD[0] - u) / 2, 0, 1) * np.clip((u - 9) / 2, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x = static + np.stack([tone + pad, tone + pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1562 + i), st, 0.12)
    place(s, sfx("sparkle", 1575), SEQ[-1][1], 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ulul Albab: Kami Mendengar Seruan Iman 📡
Seri Dzikir Harian #156

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}

{PH[0][1]}, {PH[1][1]}. {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}: {PH[1][2]}. {PH[2][2]}, {PH[3][2]}."

📖 Dalil
QS. Ali 'Imran: 193, bagian dari rangkaian doa Ulul Albab: orang-orang yang mengingat Allah sambil berdiri, duduk, dan berbaring, serta memikirkan penciptaan langit dan bumi.

Di tengah bisingnya dunia, semoga hati kita tetap jernih menangkap seruan iman 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ululalbab #aliimran #doaquran #husnulkhatimah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 156", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Kami Mendengar", "serif", 116, INK, weight=600), W / 2, 340)
    paste(im, text_img("Seruan Iman", "serif", 120, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbanaa innanaa sami‘naa munaadiyan", "hand", 52, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
