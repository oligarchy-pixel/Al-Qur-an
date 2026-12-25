"""147 · "Rabbanaa afrigh 'alainaa shabraw wa tawaffanaa muslimiin" (QS. Al-A'raf: 126). Gaya: gelas kaca laboratorium — air jernih dituang dari labu ke gelas ukur besar hingga penuh, gelembung naik, garis skala "SABAR"."""
from common import *

NAME = "147_doa_rabbana_afrigh_alainaa_shabran"
INK = (24, 40, 56); ACC = (30, 130, 170); BG = (236, 242, 246)
PH = [("رَبَّنَا أَفْرِغْ عَلَيْنَا صَبْرًا", "Rabbanaa afrigh ‘alainaa shabraa", "Ya Rabb kami, limpahkanlah kesabaran kepada kami", 110),
      ("وَتَوَفَّنَا مُسْلِمِينَ", "wa tawaffanaa muslimiin", "dan wafatkanlah kami dalam keadaan berserah diri (muslim)", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BX0, BX1, BY0, BY1 = 300, 780, 1010, 1690   # gelas ukur
FX, FY = 690, 900   # mulut labu


def level(t):
    if FLAGS["cover"]: return 0.86
    lv = 0.04
    for i in (0, 2, 4):
        s, e, _ = SEQ[i]
        lv += 0.27 * clamp((t - s - 0.4) / (e - s))
    return lv


def pouring(t):
    if FLAGS["cover"]: return 0.0
    return max([window(t, SEQ[i][0] + 0.2, SEQ[i][1] + 0.4, 0.4, 0.4) for i in (0, 2, 4)] + [0])


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (240, 246, 250)), (1, (214, 226, 234))])
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 1720, W, H), fill=(196, 208, 216)); d.line([(0, 1720), (W, 1720)], fill=(170, 184, 194), width=4)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((BX0 - 30, 1690, BX1 + 30, 1750), fill=(60, 80, 100, 70))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    lv = level(t); po = pouring(t)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # cairan di gelas
    top = BY1 - (BY1 - BY0 - 40) * lv
    pts = [(BX0 + 10, BY1 - 10)]
    for x in np.linspace(BX0 + 10, BX1 - 10, 60):
        pts.append((x, top + (6 + 10 * po) * math.sin(x / 38 + t * 4) * (0.4 + po)))
    pts.append((BX1 - 10, BY1 - 10))
    d.polygon(pts, fill=(80, 170, 210, 150))
    # gelembung
    rng = np.random.default_rng(147)
    for k in range(40):
        bx = rng.uniform(BX0 + 30, BX1 - 30); sp = rng.uniform(60, 160)
        by = BY1 - 20 - ((t * sp + rng.uniform(0, 600)) % 600)
        if by < top + 10: continue
        r = rng.uniform(3, 9)
        d.ellipse((bx - r, by - r, bx + r, by + r), outline=(255, 255, 255, 170), width=2)
    # aliran tuang
    if po > 0.05:
        w = 14 * po
        sx = FX
        for k in range(30):
            y = FY + 10 + k * (top - FY - 10) / 30
            xx = sx - 0.0 + 6 * math.sin(y / 30 + t * 9)
            d.ellipse((xx - w, y - 8, xx + w, y + 8), fill=(120, 196, 230, int(200 * po)))
        for k in range(10):
            a = rng.uniform(0, math.pi); rr = rng.uniform(10, 50) * po
            d.ellipse((sx + math.cos(a) * rr - 4, top - math.sin(a) * rr * 0.6 - 4, sx + math.cos(a) * rr + 4, top - math.sin(a) * rr * 0.6 + 4), fill=(200, 236, 250, 200))
    c.alpha_composite(L)
    # kaca gelas ukur
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(G)
    g.rounded_rectangle((BX0, BY0, BX1, BY1), 26, outline=(150, 180, 200, 230), width=7)
    g.rectangle((BX0 - 2, BY0 - 4, BX1 + 2, BY0 + 30), fill=(0, 0, 0, 0))
    g.line([(BX0, BY0), (BX0 - 26, BY0 - 20)], fill=(150, 180, 200, 230), width=7)
    g.line([(BX1, BY0 + 30), (BX1, BY0)], fill=(150, 180, 200, 230), width=7)
    g.line([(BX0, BY0 + 30), (BX0, BY0)], fill=(150, 180, 200, 230), width=7)
    g.rounded_rectangle((BX1 - 46, BY0 + 40, BX1 - 26, BY1 - 40), 10, fill=(255, 255, 255, 120))
    fs = font("sans", 26, 700)
    for k in range(1, 10):
        y = BY1 - (BY1 - BY0 - 40) * k / 10
        g.line([(BX0 + 14, y), (BX0 + 90 if k % 2 == 0 else BX0 + 60, y)], fill=(40, 70, 90, 200), width=4)
        if k % 2 == 0: g.text((BX0 + 100, y), f"{k * 10}", font=fs, fill=(40, 70, 90, 220), anchor="lm")
    g.text(((BX0 + BX1) / 2 - 20, BY1 - 60), "SABAR", font=font("sans", 40, 800), fill=(40, 70, 90, 200), anchor="mm")
    c.alpha_composite(G)
    # labu penuang (miring saat menuang)
    F = Image.new("RGBA", (360, 360), (0, 0, 0, 0)); f = ImageDraw.Draw(F)
    f.ellipse((60, 140, 300, 340), fill=(180, 226, 244, 120), outline=(150, 180, 200, 255), width=6)
    f.rectangle((150, 30, 210, 150), fill=(180, 226, 244, 120)); f.line([(150, 30), (150, 150)], fill=(150, 180, 200, 255), width=6); f.line([(210, 30), (210, 150)], fill=(150, 180, 200, 255), width=6)
    f.ellipse((80, 230, 280, 335), fill=(90, 180, 220, 170))
    ang = 30 + 70 * ease(po)
    Fr = F.rotate(ang, expand=True, resample=Image.BICUBIC)
    paste(c, Fr, FX + 148, FY - 26 - 50 * (1 - po), 1.0)
    card_intro(c, t, 147, "Limpahkanlah\nKesabaran", "QS. Al-A‘raf: 126", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Diancam Fir‘aun, mereka tidak goyah,", "serif", 56, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("justru memohon kesabaran yang melimpah…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sabar yang dituangkan", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("hingga akhir hayat", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 250, 252), 250)
    card_text(c, t, *T_FAD, "Para penyihir Fir‘aun yang beriman berkata: “Engkau tidak menghukum kami melainkan karena kami beriman kepada ayat-ayat Rabb kami ketika ayat-ayat itu datang kepada kami. Ya Rabb kami, limpahkanlah kesabaran kepada kami dan wafatkanlah kami dalam keadaan berserah diri (kepada-Mu).”",
              "QS. AL-A‘RAF: 126", INK, ACC, y=920, size=44, label="DALIL", says="Allah Ta‘ala mengisahkan:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1471, lfo=0.05, depth=0.4) * 0.005
    pv = np.array([pouring(tt) for tt in np.arange(0, DUR, 0.05)]); pv = np.interp(u, np.arange(len(pv)) * 0.05, pv)
    water = noise_bed(DUR, 400, 4000, seed=1472, lfo=0.8, depth=0.6) * (0.03 * pv)[:, None]
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x = x + water + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1473)
    for i, (st, en, nm) in enumerate(SEQ):
        if i % 2 == 0:
            place(s, sfx("tick", 1474 + i), st + 0.1, 0.12)
            for k in range(6): place(s, sfx("drop", 1480 + i * 6 + k), st + 0.6 + rng.uniform(0, en - st), 0.08, rng.uniform(-0.3, 0.3))
        else:
            place(s, sfx("sparkle", 1500 + i), st + 0.2, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Kesabaran yang Melimpah 💧
Seri Dzikir Harian #147

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Doa para penyihir Fir'aun yang beriman setelah melihat mukjizat Nabi Musa 'alaihissalam, ketika mereka diancam hukuman berat oleh Fir'aun. (QS. Al-A'raf: 126)

"Afrigh" berarti tuangkan hingga penuh: memohon kesabaran yang melimpah dan husnul khatimah dalam Islam 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasabar #doaquran #alaraf #husnulkhatimah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 147", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Limpahkanlah", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Kesabaran", "serif", 124, ACC, weight=600), W / 2, 465)
    paste(im, text_img("rabbanaa afrigh ‘alainaa shabraa", "hand", 58, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
