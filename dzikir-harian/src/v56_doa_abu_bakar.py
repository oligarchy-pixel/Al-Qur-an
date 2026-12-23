"""56 · Doa yang diajarkan kepada Abu Bakar (HR. Bukhari 834, Muslim 2705). Gaya: halaman manuskrip iluminasi — medali & roset emas terlukis."""
from common import *

NAME = "56_doa_abu_bakar_dalam_shalat"
LIGHT = (246, 234, 208); GOLD = (214, 172, 84); LAPIS = (36, 64, 140); RED = (160, 52, 42); PARCH = (236, 222, 190); BROWN = (90, 60, 36)
PH = [("اللَّهُمَّ إِنِّي ظَلَمْتُ نَفْسِي ظُلْمًا كَثِيرًا", "Allaahumma innii zhalamtu nafsii zhulman katsiiraa", "Ya Allah, sungguh aku telah banyak menzalimi diriku", 78),
      ("وَلَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ", "wa laa yaghfirudz dzunuuba illaa anta", "dan tidak ada yang mengampuni dosa-dosa selain Engkau", 84),
      ("فَاغْفِرْ لِي مَغْفِرَةً مِنْ عِنْدِكَ، وَارْحَمْنِي", "faghfir lii maghfiratan min ‘indika warhamnii", "maka ampunilah aku dengan ampunan dari sisi-Mu, dan rahmatilah aku", 78),
      ("إِنَّكَ أَنْتَ الْغَفُورُ الرَّحِيمُ", "innaka antal ghafuurur rahiim", "sesungguhnya Engkaulah Yang Maha Pengampun lagi Maha Penyayang", 88)]
LABS = ["Mengakui dosa", "Hanya Engkau\nyang mengampuni", "Memohon ampunan\n& rahmat", "Al-Ghafur\nAr-Rahim"]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["abk1", "abk2", "abk3", "abk4"] * 3, 9.4, 1.2)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PG = (100, 730, 980, 1770)
RC = (540, 1235)
MED = [(300, 900), (780, 900), (300, 1600), (780, 1600)]


def prog(t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[0][0], SEQ[-1][1] + 0.5))


def med_on(i, t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[i][0] + 0.1, SEQ[i][0] + 1.4))


def star_poly(cx, cy, r, n=8, inner=0.55, rot=0.0):
    pts = []
    for k in range(2 * n):
        rr = r if k % 2 == 0 else r * inner
        a = rot + math.pi * k / n
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 4, H // 4, 30, 3, 561)
    bg = np.array((34, 24, 20), np.float32)[None, None] * (0.85 + 0.3 * n[..., None])
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    # halaman perkamen
    x0, y0, x1, y1 = PG
    pw, ph = x1 - x0, y1 - y0
    pn = value_noise(pw // 2, ph // 2, 20, 4, 562)
    yy, xx = np.mgrid[0:ph // 2, 0:pw // 2].astype(np.float32)
    edge = np.minimum.reduce([xx, yy, pw // 2 - xx, ph // 2 - yy]) / 30
    burn = np.clip(edge + 0.3 * pn, 0, 1)
    pa = np.array(PARCH, np.float32)[None, None] * (0.9 + 0.12 * pn[..., None])
    b3 = (0.35 + 0.65 * burn)[..., None]
    pa = pa * b3 + np.array((150, 108, 66), np.float32) * (1 - b3)
    page = Image.fromarray(pa.clip(0, 255).astype(np.uint8)).resize((pw, ph), Image.BICUBIC).convert("RGBA")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x0 + 14, y0 + 20, x1 + 14, y1 + 20), fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    im.alpha_composite(page, (x0, y0))
    d = ImageDraw.Draw(im, "RGBA")
    # garis tinta tipis (pola dasar sebelum dilukis)
    m = 40
    d.rectangle((x0 + m, y0 + m, x1 - m, y1 - m), outline=BROWN + (90,), width=2)
    d.rectangle((x0 + m + 26, y0 + m + 26, x1 - m - 26, y1 - m - 26), outline=BROWN + (90,), width=2)
    d.polygon(star_poly(*RC, 230, 8, 0.62, math.pi / 8), outline=BROWN + (80,))
    for (mx, my) in MED: d.ellipse((mx - 70, my - 70, mx + 70, my + 70), outline=BROWN + (80,), width=2)
    _c["bg"] = im
    # jalur bingkai untuk animasi (titik-titik keliling)
    per = []
    a0, b0, a1, b1 = x0 + m + 13, y0 + m + 13, x1 - m - 13, y1 - m - 13
    for seg in [((a0, b0), (a1, b0)), ((a1, b0), (a1, b1)), ((a1, b1), (a0, b1)), ((a0, b1), (a0, b0))]:
        (p, q) = seg; L = math.hypot(q[0] - p[0], q[1] - p[1]); N = int(L / 26)
        for k in range(N): per.append((p[0] + (q[0] - p[0]) * k / N, p[1] + (q[1] - p[1]) * k / N))
    _c["per"] = per
    return _c


def rosette(c, k, t):
    if k <= 0: return
    S = 2; R = 240; sz = R * 2 + 20
    im = Image.new("RGBA", (sz * S, sz * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    o = sz * S / 2
    d.polygon(star_poly(o, o, 230 * S, 8, 0.62, math.pi / 8), fill=LAPIS + (255,), outline=GOLD + (255,))
    d.polygon(star_poly(o, o, 230 * S, 8, 0.62, math.pi / 8), outline=GOLD + (255,), width=6 * S)
    d.polygon(star_poly(o, o, 168 * S, 8, 0.7, 0), fill=(28, 50, 112, 255), outline=GOLD + (255,), width=4 * S)
    d.ellipse((o - 110 * S, o - 110 * S, o + 110 * S, o + 110 * S), fill=PARCH + (255,), outline=GOLD + (255,), width=6 * S)
    for j in range(16):
        a = j * math.pi / 8
        px, py = o + math.cos(a) * 140 * S, o + math.sin(a) * 140 * S
        d.ellipse((px - 9 * S, py - 9 * S, px + 9 * S, py + 9 * S), fill=GOLD + (255,))
    for j in range(8):
        a = j * math.pi / 4
        px, py = o + math.cos(a) * 66 * S, o + math.sin(a) * 66 * S
        d.ellipse((px - 30 * S, py - 30 * S, px + 30 * S, py + 30 * S), outline=RED + (255,), width=4 * S)
    d.ellipse((o - 26 * S, o - 26 * S, o + 26 * S, o + 26 * S), fill=GOLD + (255,))
    im = im.resize((sz, sz), Image.LANCZOS)
    # terungkap melingkar dari pusat
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    r = np.sqrt((xx - sz / 2) ** 2 + (yy - sz / 2) ** 2) / (R + 10)
    ang = (np.arctan2(yy - sz / 2, xx - sz / 2) + math.pi) / (2 * math.pi)
    msk = np.clip((k * 1.3 - (r * 0.7 + ang * 0.3)) / 0.15, 0, 1)
    al = np.asarray(im)[..., 3].astype(np.float32) * msk
    arr = np.asarray(im).copy(); arr[..., 3] = al.astype(np.uint8)
    paste(c, Image.fromarray(arr), RC[0], RC[1], 1)


def medal(c, x, y, k, hot):
    if k <= 0: return
    S = 2; sz = 170
    im = Image.new("RGBA", (sz * S, sz * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = sz * S / 2
    d.ellipse((o - 70 * S, o - 70 * S, o + 70 * S, o + 70 * S), fill=GOLD + (255,), outline=BROWN + (255,), width=3 * S)
    d.ellipse((o - 58 * S, o - 58 * S, o + 58 * S, o + 58 * S), fill=LAPIS + (255,))
    for j in range(8):
        a = j * math.pi / 4
        px, py = o + math.cos(a) * 32 * S, o + math.sin(a) * 32 * S
        d.ellipse((px - 18 * S, py - 18 * S, px + 18 * S, py + 18 * S), fill=(250, 230, 170, 255))
    d.ellipse((o - 14 * S, o - 14 * S, o + 14 * S, o + 14 * S), fill=RED + (255,))
    im = im.resize((sz, sz), Image.LANCZOS)
    if hot > 0: paste(c, radial_glow(150, (255, 214, 130, int(170 * hot)), 1.2), x, y, 1)
    paste(c, im, x, y, clamp(k * 1.4), 0.7 + 0.3 * back_out(k))


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = prog(t)
    d = ImageDraw.Draw(c, "RGBA")
    # bingkai emas berpola, tergambar mengelilingi halaman
    per = A["per"]; n = int(len(per) * k)
    for j in range(n):
        x, y = per[j]
        d.polygon([(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], fill=GOLD + (255,) if j % 2 == 0 else LAPIS + (255,))
        d.ellipse((x + 10, y - 3, x + 16, y + 3), fill=RED + (230,))
    if k > 0:
        x0, y0, x1, y1 = PG; m = 40
        a = clamp(k * 3)
        d.rectangle((x0 + m, y0 + m, x1 - m, y1 - m), outline=GOLD + (int(255 * a),), width=4)
        d.rectangle((x0 + m + 26, y0 + m + 26, x1 - m - 26, y1 - m - 26), outline=GOLD + (int(255 * a),), width=3)
    rosette(c, k, t)
    cur = -1
    for i, (s, e, nm) in enumerate(SEQ):
        if s - 0.2 <= t <= e + 1.0: cur = i % 4
    for i, (mx, my) in enumerate(MED):
        on = med_on(i, t)
        medal(c, mx, my, on, 0 if cov else (1.0 if i == cur else 0.0))
        if on > 0:
            ly = my + (100 if i < 2 else -100)
            paste(c, text_img(LABS[i], "serif", 27, BROWN, weight=700, gap=1.05), mx, ly, clamp(on * 1.4))
    if k > 0.98 or cov:
        paste(c, radial_glow(420, (255, 220, 140, int(70 * (1 if cov else ease(lin(t, SEQ[-1][1], SEQ[-1][1] + 1.5))))), 1.2), RC[0], RC[1], 1)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 90).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 56, "Doa Abu Bakar", "Diajarkan Rasulullah untuk dibaca dalam shalat", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Abu Bakar meminta diajari doa…", "serif", 58, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("inilah doa yang beliau terima", "hand", 62, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 320, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 4, 8))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 650, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sebaik-baik sahabat pun", "serif", 66, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("merasa banyak berdosa", "serif", 66, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (28, 20, 16), 246)
    card_text(c, t, *T_FAD, "Abu Bakar ash-Shiddiq radhiyallahu ‘anhu berkata kepada Rasulullah shallallahu ‘alaihi wa sallam: “Ajarkan aku doa yang aku baca dalam shalatku.” Beliau bersabda: “Ucapkanlah: Allaahumma innii zhalamtu nafsii zhulman katsiiraa, wa laa yaghfirudz dzunuuba illaa anta, faghfir lii maghfiratan min ‘indika warhamnii, innaka antal ghafuurur rahiim.”",
              "HR. BUKHARI NO. 834 · MUSLIM NO. 2705", LIGHT, GOLD, y=900, size=40, label="DALIL", says="")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 120, 1400, seed=561, lfo=0.04, depth=0.3) * 0.016
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (138.6, 0.3), (164.8, 0.3), (220, 0.15))) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(4):
        place(s, sfx("sparkle", 560 + i), SEQ[i][0] + 0.3, 0.13, pan=-0.4 if MED[i][0] < 540 else 0.4)
    for i in range(4, 12):
        place(s, sfx("pen", 560 + i), SEQ[i][0] + 0.2, 0.05)
    place(s, sfx("sparkle", 579), SEQ[-1][1] + 0.6, 0.24)
    place(s, sfx("paper", 578), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Abu Bakar ash-Shiddiq — Dibaca dalam Shalat 📜
Seri Dzikir Harian #56

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Abu Bakar ash-Shiddiq radhiyallahu 'anhu berkata kepada Rasulullah shallallahu 'alaihi wa sallam: "Ajarkan aku doa yang aku baca dalam shalatku." Beliau bersabda: "Ucapkanlah: Allaahumma innii zhalamtu nafsii zhulman katsiiraa, wa laa yaghfirudz dzunuuba illaa anta, faghfir lii maghfiratan min 'indika warhamnii, innaka antal ghafuurur rahiim." (HR. Bukhari no. 834, Muslim no. 2705)

Biasa dibaca setelah tasyahud akhir sebelum salam. Jika sahabat terbaik umat ini diajari doa ini, bagaimana dengan kita? 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaabubakar #doadalamshalat #doasebelumsalam #istighfar #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 56", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Abu Bakar", "serif", 124, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("dalam Shalat", "serif", 110, LIGHT, weight=600), W / 2, 470)
    paste(im, text_img("dibaca sebelum salam", "sans", 42, GOLD, weight=600), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
