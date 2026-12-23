"""54 · Doa agar hati tidak condong setelah petunjuk (QS. Ali 'Imran 8). Gaya: mercusuar di tengah badai — badai mereda, perahu dipandu."""
from common import *

NAME = "54_doa_agar_hati_tetap_teguh"
LIGHT = (236, 242, 250); BEAM = (255, 222, 146)
PH = [("رَبَّنَا لَا تُزِغْ قُلُوبَنَا بَعْدَ إِذْ هَدَيْتَنَا", "Rabbanaa laa tuzigh quluubanaa ba‘da idz hadaitanaa",
       "Ya Rabb kami, janganlah Engkau condongkan hati kami setelah Engkau beri kami petunjuk", 66),
      ("وَهَبْ لَنَا مِنْ لَدُنْكَ رَحْمَةً، إِنَّكَ أَنْتَ الْوَهَّابُ", "wa hab lanaa min ladunka rahmah, innakaa antal wahhaab",
       "dan karuniakanlah kami rahmat dari sisi-Mu; sesungguhnya Engkau Maha Pemberi", 60)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["zigh1", "zigh2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LH = (800, 1000)          # puncak lentera
SEA = [1400, 1490, 1600, 1740]
FLASH = [3.2, 10.6, 15.8]


def storm(t):
    if FLAGS["cover"]: return 0.35
    return 1 - ease(lin(t, SEQ[0][0], SEQ[-1][1] + 1.0))


def wave_y(x, L, t, A):
    return SEA[L] + A * (30 * np.sin(x * 0.011 + t * 1.4 + L * 1.7) + 14 * np.sin(x * 0.029 - t * 1.1 + L)) + 4 * np.sin(x * 0.05 + t * 0.8 + L)


_c = {}
def assets():
    if _c: return _c
    cn = value_noise(W // 4, 1100 // 4, 60, 4, 541); _c["cloud"] = np.concatenate([cn, cn[:, ::-1]], axis=1)
    rng = np.random.default_rng(54)
    _c["stars"] = [(rng.uniform(0, W), rng.uniform(0, 900), rng.uniform(0.6, 2.2)) for _ in range(160)]
    _c["rain"] = [(rng.uniform(-200, W + 200), rng.uniform(0, H), rng.uniform(0.6, 1.0)) for _ in range(260)]
    # mercusuar
    S = 2; w, h = 200, 520
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top, bot = 120, 500
    for k in range(6):
        y0 = top + (bot - top) * k / 6; y1 = top + (bot - top) * (k + 1) / 6
        hw0 = 34 + 26 * k / 6; hw1 = 34 + 26 * (k + 1) / 6
        col = (200, 60, 56) if k % 2 == 0 else (236, 232, 222)
        d.polygon([((w / 2 - hw0) * S, y0 * S), ((w / 2 + hw0) * S, y0 * S), ((w / 2 + hw1) * S, y1 * S), ((w / 2 - hw1) * S, y1 * S)], fill=col)
    d.polygon([((w / 2 + 10) * S, top * S), ((w / 2 + 34) * S, top * S), ((w / 2 + 60) * S, bot * S), ((w / 2 + 20) * S, bot * S)], fill=(0, 0, 0, 50))
    d.rectangle(((w / 2 - 48) * S, (top - 10) * S, (w / 2 + 48) * S, top * S), fill=(40, 40, 46))
    d.rectangle(((w / 2 - 30) * S, (top - 70) * S, (w / 2 + 30) * S, (top - 10) * S), outline=(40, 40, 46), width=6 * S, fill=(255, 236, 170))
    d.polygon([((w / 2 - 40) * S, (top - 70) * S), ((w / 2 + 40) * S, (top - 70) * S), (w / 2 * S, (top - 110) * S)], fill=(40, 40, 46))
    d.rectangle(((w / 2 - 10) * S, 380 * S, (w / 2 + 10) * S, 410 * S), fill=(60, 50, 40))
    _c["lh"] = im.resize((w, h), Image.LANCZOS)
    return _c


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    s = storm(t)
    # langit
    v = np.linspace(0, 1, H)[:, None, None]
    top = np.array(mix((22, 36, 70), (8, 12, 22), s), np.float32); bot = np.array(mix((60, 84, 120), (28, 36, 50), s), np.float32)
    sky = Image.fromarray(np.repeat(top * (1 - v) + bot * v, W, axis=1).clip(0, 255).astype(np.uint8))
    c = Image.new("RGBA", (W, H), (6, 10, 18, 255)); c.paste(sky, (0, 0))
    d = ImageDraw.Draw(c, "RGBA")
    for x, y, r in A["stars"]:
        a = (1 - s) * (0.6 + 0.4 * math.sin(t * 2 + x))
        if a > 0.05: d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(220 * a)))
    if s < 0.6:
        paste(c, radial_glow(140, (240, 240, 255, int(200 * (0.6 - s) / 0.6)), 1.2), 200, 820, 1)
        d.ellipse((170, 790, 230, 850), fill=(250, 248, 236, int(255 * (0.6 - s) / 0.6)))
    # awan bergerak
    cl = A["cloud"]; shift = int(t * 20) % cl.shape[1]
    cl2 = np.roll(cl, -shift, axis=1)[:, :W // 4]
    al = np.clip((cl2 - 0.45 + 0.3 * s) * 2.2, 0, 1) * (0.25 + 0.7 * s) * np.clip(1.6 - np.linspace(0, 1.6, cl2.shape[0]), 0, 1)[:, None]
    cimg = np.zeros(cl2.shape + (4,), np.uint8); cimg[..., :3] = np.array(mix((60, 70, 90), (26, 30, 40), s), np.uint8); cimg[..., 3] = (al * 255).astype(np.uint8)
    c.alpha_composite(Image.fromarray(cimg).resize((W, 1100), Image.BICUBIC), (0, 0))
    # kilat
    fl = 0.0
    if not cov:
        for ft in FLASH:
            if 0 <= t - ft < 0.35: fl = max(fl, (1 - (t - ft) / 0.35) * s)
    if fl > 0:
        c.alpha_composite(Image.new("RGBA", (W, H), (200, 210, 255, int(90 * fl))))
        rng = np.random.default_rng(int(t * 3)); x = rng.uniform(100, 500); y = 0; pts = [(x, y)]
        while y < 900: x += rng.uniform(-50, 50); y += rng.uniform(40, 90); pts.append((x, y))
        d.line(pts, fill=(240, 240, 255, int(255 * fl)), width=5)
    # sorot mercusuar
    ang = math.radians(185 + 55 * (0.5 + 0.5 * math.sin(t * 0.9))) if s > 0.15 else math.radians(200 + 30 * math.sin(t * 0.5))
    if cov: ang = math.radians(205)
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beam)
    for spread, al in ((0.10, 50), (0.05, 80)):
        p1 = (LH[0] + math.cos(ang - spread) * 1400, LH[1] + math.sin(ang - spread) * 1400)
        p2 = (LH[0] + math.cos(ang + spread) * 1400, LH[1] + math.sin(ang + spread) * 1400)
        bd.polygon([LH, p1, p2], fill=BEAM + (int(al * (0.6 + 0.4 * (1 - s))),))
    c.alpha_composite(beam.filter(ImageFilter.GaussianBlur(14)))
    # tebing & mercusuar
    d.polygon([(600, 1440), (650, 1360), (720, 1330), (900, 1320), (980, 1350), (1100, 1330), (1100, 1500), (600, 1500)], fill=(20, 22, 28, 255))
    paste(c, A["lh"], LH[0], LH[1] + 230, 1)
    paste(c, radial_glow(150, BEAM + (230,), 1.2), LH[0], LH[1], 1)
    # laut
    xs = np.linspace(-20, W + 20, 90)
    Aw = 0.25 + 1.25 * s
    boat_x = 140 + 380 * (1 - s) if not cov else 400
    for L in range(4):
        ys = wave_y(xs, L, t, Aw * (1 + 0.15 * L))
        col = mix((24, 50, 80), (12, 22, 36), s); col = tuple(int(v * (0.9 + 0.12 * L)) for v in col)
        d.polygon(list(zip(xs, ys)) + [(W + 20, H), (-20, H)], fill=col + (255,))
        d.line(list(zip(xs, ys)), fill=(170, 200, 220, int(80 + 100 * s)), width=3)
        if L == 1:
            # perahu di lapisan kedua
            by = float(wave_y(np.array([boat_x]), 1, t, Aw * 1.15)[0])
            sl = float(wave_y(np.array([boat_x + 20]), 1, t, Aw * 1.15)[0]) - by
            bt = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); bdd = ImageDraw.Draw(bt)
            bdd.polygon([(30, 150), (190, 150), (165, 185), (55, 185)], fill=(110, 70, 40, 255))
            bdd.line([(110, 150), (110, 40)], fill=(70, 50, 30, 255), width=5)
            bdd.polygon([(114, 45), (114, 140), (180, 140)], fill=(240, 236, 220, 255))
            bdd.polygon([(106, 60), (106, 140), (55, 140)], fill=(220, 216, 200, 255))
            bt = bt.rotate(-math.degrees(math.atan2(sl, 20)), Image.BICUBIC)
            paste(c, bt, boat_x, by - 50, 1, 0.8)
            if s < 0.5:
                paste(c, radial_glow(60, (255, 220, 150, int(160 * (0.5 - s) * 2)), 1.2), boat_x + 2, by - 60, 1)
    # hujan
    if s > 0.05:
        rl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rl)
        nrain = int(len(A["rain"]) * s)
        for x, y, sp in A["rain"][:nrain]:
            yy = (y + t * 1400 * sp) % H; xx = x - (yy / H) * 200
            rd.line([(xx, yy), (xx - 10, yy + 34)], fill=(190, 210, 230, int(120 * sp)), width=2)
        c.alpha_composite(rl)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 120).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 54, "Doa Agar Hati Teguh", "Di tengah badai fitnah", LIGHT, BEAM, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di tengah badai kehidupan,", "serif", 60, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("mohonlah hati yang tetap terarah…", "hand", 60, BEAM), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, BEAM, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 660, BEAM)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Petunjuk adalah cahaya,", "serif", 68, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("mohon agar tak pernah padam", "serif", 64, BEAM, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1740), (10, 16, 28), 244)
    card_text(c, t, *T_FAD, "“(Mereka berdoa): Ya Rabb kami, janganlah Engkau condongkan hati kami kepada kesesatan setelah Engkau berikan petunjuk kepada kami, dan karuniakanlah kepada kami rahmat dari sisi-Mu; sesungguhnya Engkau Maha Pemberi.”",
              "QS. ALI ‘IMRAN: 8", LIGHT, BEAM, y=880, size=46, label="DALIL", says="Allah Ta‘ala berfirman tentang doa orang-orang yang mendalam ilmunya:")
    card_outro(c, t, *T_OUT, LIGHT, BEAM, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    sv = np.array([storm(tt) for tt in np.linspace(0, DUR, 400)])
    sk = np.interp(u, np.linspace(0, DUR, 400), sv).astype(np.float32)
    rain = noise_bed(DUR, 2000, 9000, seed=541, lfo=0.3, depth=0.3) * 0.06
    surf = noise_bed(DUR, 60, 700, seed=542, lfo=0.12, depth=0.8) * 0.09
    calm = noise_bed(DUR, 200, 1500, seed=543, lfo=0.1, depth=0.7) * 0.03
    x = rain * sk[:, None] + surf * (0.3 + 0.7 * sk[:, None]) + calm * (1 - sk[:, None])
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3), (261.6, 0.25), (329.6, 0.1))) * 0.024 * (1 - sk)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for ft in FLASH:
        place(s, sfx("thump", int(ft * 10)), ft + 0.4, 0.3)
        place(s, sfx("whoosh", int(ft * 10)), ft + 0.3, 0.15)
    place(s, sfx("sparkle", 549), SEQ[-1][1] + 0.8, 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Agar Hati Tetap Teguh di Atas Petunjuk 🌊🗼
Seri Dzikir Harian #54

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang doa orang-orang yang mendalam ilmunya: "(Mereka berdoa): Ya Rabb kami, janganlah Engkau condongkan hati kami kepada kesesatan setelah Engkau berikan petunjuk kepada kami, dan karuniakanlah kepada kami rahmat dari sisi-Mu; sesungguhnya Engkau Maha Pemberi." (QS. Ali 'Imran: 8)

Hidayah adalah nikmat terbesar — mohonlah agar Allah menjaganya hingga akhir hayat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaistiqamah #hatiteguh #laatuzighqulubana #hidayah #dzikir #dzikirharian #amalanharian #alquran #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 54", "sans", 32, BEAM, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Agar Hati", "serif", 124, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Tetap Teguh", "serif", 124, LIGHT, weight=600), W / 2, 478)
    paste(im, text_img("rabbanaa laa tuzigh quluubanaa", "sans", 40, BEAM, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
