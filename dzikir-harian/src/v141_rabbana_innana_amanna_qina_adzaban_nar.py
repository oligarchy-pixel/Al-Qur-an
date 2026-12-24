"""141 · "Rabbanaa innanaa aamannaa faghfir lanaa dzunuubanaa wa qinaa 'adzaaban naar" (QS. Ali 'Imran: 16). Gaya: kristal es yang tumbuh — kepingan salju heksagonal merambat menutupi bara merah hingga sejuk dan tenang."""
from common import *
from common import _fft_filter

NAME = "141_doa_rabbana_innana_amanna_qinaa_adzaaban_naar"
INK = (240, 246, 252); ACC = (150, 220, 255)
PH = [("رَبَّنَا إِنَّنَا آمَنَّا فَاغْفِرْ لَنَا ذُنُوبَنَا", "Rabbanaa innanaa aamannaa faghfir lanaa dzunuubanaa", "Ya Rabb kami, sungguh kami telah beriman, maka ampunilah dosa-dosa kami", 84),
      ("وَقِنَا عَذَابَ النَّارِ", "wa qinaa ‘adzaaban naar", "dan peliharalah kami dari azab neraka", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(141)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W // 4, H // 4, 10, 4, 141)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    heat = np.clip((yy - 700) / 1100, 0, 1) * (0.6 + 0.6 * n)
    _c["fire"] = np.clip(np.stack([60 + 200 * heat, 14 + 90 * heat ** 1.6, 10 + 30 * heat ** 3], -1), 0, 255)
    _c["ice"] = np.stack([16 + 30 * (1 - yy / H), 30 + 50 * (1 - yy / H), 60 + 70 * (1 - yy / H)], -1) * (0.9 + 0.2 * n[..., None])
    flakes = []
    for k in range(46):
        x, y = rng.uniform(0, W), rng.uniform(780, H)
        edge = min(x, W - x, H - y, (y - 780) * 1.5)
        flakes.append((x, y, rng.uniform(50, 120), rng.uniform(0, math.pi / 3), clamp(edge / 420) * 0.85 + rng.uniform(0, 0.15)))
    _c["flakes"] = sorted(flakes, key=lambda f: f[4])
    _c["sparks"] = rng.random((90, 3))
    _c["dist"] = None
    return _c


def flake(d, x, y, R, rot, g, col, w):
    for a in range(6):
        ang = rot + a * math.pi / 3
        L = R * g
        ex, ey = x + math.cos(ang) * L, y + math.sin(ang) * L
        d.line([(x, y), (ex, ey)], fill=col, width=w)
        for b in (0.35, 0.6, 0.82):
            if g < b: continue
            bx, by = x + math.cos(ang) * R * b, y + math.sin(ang) * R * b
            bl = R * 0.28 * (1 - b * 0.6) * clamp((g - b) / 0.2)
            for s in (-1, 1):
                aa = ang + s * math.pi / 3
                d.line([(bx, by), (bx + math.cos(aa) * bl, by + math.sin(aa) * bl)], fill=col, width=max(1, w - 1))


def frost(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0] + 0.5) / (SEQ[-1][1] - SEQ[0][0] + 2.0))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    F = frost(t)
    img = A["fire"] * (1 - F * 0.92) + A["ice"] * F * 0.92
    if F < 0.9:   # kedip bara
        img = img * (1 + 0.05 * (1 - F) * math.sin(t * 9))
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # percikan api naik (berkurang)
    for (x0, y0, sp) in A["sparks"][: int(90 * (1 - F))]:
        y = H - ((y0 * 1100 + t * 140 * (0.5 + sp)) % 1100)
        x = x0 * W + 20 * math.sin(t * 2 + x0 * 30)
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 190, 90, 200))
    for (x, y, R, rot, st) in A["flakes"]:
        g = clamp((F * 1.15 - st) / 0.2)
        if g <= 0: continue
        flake(d, x, y, R, rot, ease(g), (220, 240, 255, 230), 4)
    c.alpha_composite(L)
    glow = L.filter(ImageFilter.GaussianBlur(8))
    c.alpha_composite(glow)
    card_intro(c, t, 141, "Peliharalah Kami\ndari Azab Neraka", "QS. Ali ‘Imran: 16", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Iman, istighfar, lalu memohon", "serif", 62, INK, weight=600, shadow=3), W / 2, 280, a)
        paste(c, text_img("agar dijauhkan dari panasnya api…", "hand", 58, ACC, shadow=3), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1, shadow=3)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Doa orang-orang bertakwa", "serif", 70, INK, weight=600, shadow=3), W / 2, 300, a)
            paste(c, text_img("di waktu sahur", "serif", 68, ACC, weight=700, shadow=3), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (14, 24, 40), 244)
    card_text(c, t, *T_FAD, "“(Yaitu) orang-orang yang berdoa: ‘Ya Rabb kami, sungguh kami telah beriman, maka ampunilah dosa-dosa kami dan peliharalah kami dari azab neraka.’ (Juga) orang yang sabar, yang benar, yang taat, yang berinfak, dan yang memohon ampunan di waktu sahur.”",
              "QS. ALI ‘IMRAN: 16–17", INK, ACC, y=920, size=44, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    Fv = np.array([frost(tt) for tt in np.arange(0, DUR, 0.1)]); Fv = np.interp(u, np.arange(len(Fv)) * 0.1, Fv)
    rng = np.random.default_rng(1411)
    fire = noise_bed(DUR, 100, 2500, seed=1412, lfo=0.2, depth=0.5) * (0.03 * (1 - Fv))[:, None]
    crack = np.zeros(m)
    for k in range(int(DUR * 6)):
        st = rng.uniform(0, DUR); a = int(st * SR); n = int(0.01 * SR)
        if a + n < m: crack[a:a + n] += rng.standard_normal(n) * 0.06 * (1 - Fv[a])
    wind = noise_bed(DUR, 300, 3000, seed=1413, lfo=0.06, depth=0.5) * (0.01 * Fv)[:, None]
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (196, 0.3), (246.9, 0.2), (392, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x = fire + wind + np.stack([crack + pad, crack * 0.8 + pad], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 1414 + i), st + 0.2, 0.12)
        place(s, sfx("sparkle", 1420 + i), st + 1.4, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Ampunan & Perlindungan dari Neraka ❄️🔥
Seri Dzikir Harian #141

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "(Yaitu) orang-orang yang berdoa: 'Ya Rabb kami, sungguh kami telah beriman, maka ampunilah dosa-dosa kami dan peliharalah kami dari azab neraka.' (Juga) orang yang sabar, orang yang benar, orang yang taat, orang yang menginfakkan hartanya, dan orang yang memohon ampunan pada waktu sebelum fajar." (QS. Ali 'Imran: 16–17)

Doa yang indah dibaca di waktu sahur, sebelum fajar menyingsing 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #aliimran #doasahur #istighfar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (14, 24, 40), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 141", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Peliharalah Kami", "serif", 116, INK, weight=600), W / 2, 340)
    paste(im, text_img("dari Azab Neraka", "serif", 100, ACC, weight=600), W / 2, 460)
    paste(im, text_img("وَقِنَا عَذَابَ النَّارِ", "amiri", 90, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
