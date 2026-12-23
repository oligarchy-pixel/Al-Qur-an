"""51 · Doa pasangan & keturunan penyejuk mata (QS. Al-Furqan 74). Gaya: pohon kehidupan garis emas — akar menyala, cabang tumbuh, bunga & buah."""
from common import *

NAME = "51_doa_keluarga_penyejuk_mata"
LIGHT = (244, 238, 222); GOLD = (222, 184, 104); PALE = (250, 226, 160); BG = (12, 38, 34)
PH = [("رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِنَا قُرَّةَ أَعْيُنٍ", "Rabbanaa hab lanaa min azwaajinaa wa dzurriyyaatinaa qurrata a’yun",
       "Ya Rabb kami, anugerahkanlah kepada kami pasangan dan keturunan sebagai penyejuk mata", 62),
      ("وَاجْعَلْنَا لِلْمُتَّقِينَ إِمَامًا", "waj‘alnaa lil muttaqiina imaamaa", "dan jadikanlah kami pemimpin bagi orang-orang yang bertakwa", 88)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["dzur1", "dzur2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BASE = (540, 1760)
MAXD = 8


def grow(t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[0][0] + 0.2, SEQ[-1][1] + 0.6))


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(51)
    br = []

    def rec(x, y, ang, L, w, dep):
        x1 = x + math.cos(ang) * L; y1 = y + math.sin(ang) * L
        br.append((x, y, x1, y1, w, dep))
        if dep >= MAXD: return
        n = 3 if (dep in (1, 3) and rng.random() < 0.5) else 2
        spread = math.radians(rng.uniform(16, 25))
        for k in range(n):
            a = ang + (k - (n - 1) / 2) * spread * (2 if n == 2 else 1.2) + rng.uniform(-0.08, 0.08)
            # condong sedikit ke atas agar tajuk membulat
            a = a * 0.9 + (-math.pi / 2) * 0.1
            rec(x1, y1, a, L * rng.uniform(0.68, 0.76), w * 0.7, dep + 1)
    rec(BASE[0], BASE[1], -math.pi / 2, 250, 30, 0)
    _c["br"] = br
    tips = [(b[2], b[3]) for b in br if b[5] == MAXD]
    _c["leaves"] = [(x, y, rng.uniform(0, 2 * math.pi), rng.uniform(0.7, 1.2)) for x, y in tips]
    idx = rng.choice(len(tips), 28, replace=False)
    _c["fruits"] = [tips[i] for i in idx]
    roots = []
    for k in range(9):
        a = math.radians(20 + k * 17.5)
        pts = [BASE]
        x, y = BASE; aa = a
        for s in range(6):
            aa += rng.uniform(-0.25, 0.25)
            x += math.cos(aa) * 26 * (1 - s * 0.08) * 1.5; y += math.sin(aa) * 18
            pts.append((x, y))
        roots.append(pts)
    _c["roots"] = roots
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt((xx - W / 2) ** 2 + (yy - 1200) ** 2) / 1100
    r = np.clip(r, 0, 1)
    bg = np.array((22, 62, 54), np.float32) * (1 - r[..., None]) ** 1.2 + np.array((6, 20, 18), np.float32) * np.clip(r[..., None], 0, 1)
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for rr, a in ((560, 70), (530, 40)):
        d.ellipse((W / 2 - rr, 1220 - rr, W / 2 + rr, 1220 + rr), outline=GOLD + (a,), width=2)
    for k in range(96):
        ang = k / 96 * 2 * math.pi
        x, y = W / 2 + math.cos(ang) * 545, 1220 + math.sin(ang) * 545
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GOLD + (90,))
    # pola geometris samar (bintang 8) di sudut
    for cx, cy in ((90, 760), (990, 760), (90, 1780), (990, 1780)):
        for k in range(2):
            pts = [(cx + 60 * math.cos(math.radians(45 * j + k * 22.5)), cy + 60 * math.sin(math.radians(45 * j + k * 22.5))) for j in range(0, 8, 1)]
            sq = [pts[j] for j in (0, 2, 4, 6)]; sq2 = [pts[j] for j in (1, 3, 5, 7)]
            d.polygon(sq, outline=GOLD + (50,)); d.polygon(sq2, outline=GOLD + (50,))
    _c["bg"] = im
    return _c


def leaf(d, x, y, ang, s, a, col):
    L = 18 * s; Wd = 7 * s
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for u in np.linspace(0, 1, 8):
        pts.append((x + ca * L * u - sa * Wd * math.sin(math.pi * u), y + sa * L * u + ca * Wd * math.sin(math.pi * u)))
    for u in np.linspace(1, 0, 8):
        pts.append((x + ca * L * u + sa * Wd * math.sin(math.pi * u), y + sa * L * u - ca * Wd * math.sin(math.pi * u)))
    d.polygon(pts, fill=col + (int(255 * a),))


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    g = grow(t)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay, "RGBA")
    # akar
    rk = 1.0 if cov else ease(lin(t, SEQ[0][0], SEQ[0][1] + 0.5))
    for pts in A["roots"]:
        n = max(2, int(len(pts) * rk))
        if rk > 0: d.line(pts[:n], fill=GOLD + (200,), width=5, joint="curve")
    # cabang tumbuh berdasar kedalaman
    span = 1 / (MAXD + 1.5)
    for x0, y0, x1, y1, w, dep in A["br"]:
        k = clamp((g - dep * span * 0.92) / span)
        if k <= 0: continue
        sw = math.sin(t * 0.8 + dep) * dep * 0.4
        xe = x0 + (x1 - x0) * k + sw; ye = y0 + (y1 - y0) * k
        ww = max(2, int(w))
        d.line([(x0, y0), (xe, ye)], fill=(130, 100, 50, 255), width=ww + 3)
        d.line([(x0, y0), (xe, ye)], fill=GOLD + (255,), width=ww)
        if ww > 6: d.line([(x0 - ww * 0.25, y0), (xe - ww * 0.25, ye)], fill=PALE + (200,), width=max(1, ww // 4))
    c.alpha_composite(lay)
    # daun
    lk = clamp((g - 0.78) / 0.15)
    if lk > 0:
        ll = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(ll, "RGBA")
        for i, (x, y, ang, s) in enumerate(A["leaves"]):
            kk = clamp(lk * 1.5 - (i % 7) / 14)
            if kk <= 0: continue
            sw = math.sin(t * 1.3 + i) * 0.15
            leaf(ld, x, y, ang + sw, s * kk * 1.4, 0.95, mix((110, 170, 120), (170, 200, 130), (i % 5) / 4))
        c.alpha_composite(ll)
    # buah/bunga bercahaya (keturunan)
    fk = clamp((g - 0.92) / 0.08) if not cov else 1.0
    for i, (x, y) in enumerate(A["fruits"]):
        kk = clamp(fk * 1.6 - (i % 6) / 10)
        if kk <= 0: continue
        pul = 0.85 + 0.15 * math.sin(t * 2 + i)
        paste(c, radial_glow(46, (255, 220, 140, int(170 * kk * pul)), 1.2), x, y + 8, 1)
        dd = ImageDraw.Draw(c, "RGBA")
        r = 9 * kk
        dd.ellipse((x - r, y + 8 - r, x + r, y + 8 + r), fill=(255, 214, 120, 255), outline=(170, 110, 50, 255), width=2)
    tdn = np.zeros((700, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(700) / 700, 0, 1) * 120).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 51, "Keluarga Penyejuk Mata", "Doa ‘Ibadurrahman dalam Al-Qur’an", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Keluarga adalah pohon", "serif", 60, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("yang tumbuh dengan doa…", "hand", 66, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 650, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Penyejuk mata di dunia,", "serif", 68, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("berkumpul kembali di surga", "serif", 66, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1720), (8, 26, 24), 244)
    card_text(c, t, *T_FAD, "“Dan orang-orang yang berkata: Ya Rabb kami, anugerahkanlah kepada kami pasangan kami dan keturunan kami sebagai penyejuk mata, dan jadikanlah kami pemimpin bagi orang-orang yang bertakwa.”",
              "QS. AL-FURQAN: 74", LIGHT, GOLD, y=860, size=46, label="DALIL", says="Allah Ta‘ala berfirman tentang sifat ‘Ibadurrahman:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=511, lfo=0.05, depth=0.4) * 0.014     # semilir daun
    g = np.clip((u - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0]), 0, 1)
    chord = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.35), (293.7, 0.25)))
    hi = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((370, 0.2), (440, 0.15), (587.3, 0.1)))
    pad = (chord + hi * g) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 510 + i), st + 0.4, 0.08, pan=(-1) ** i * 0.4)
    place(s, sfx("sparkle", 519), SEQ[-1][1] + 0.3, 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Keluarga Penyejuk Mata 🌳
Seri Dzikir Harian #51

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang sifat 'Ibadurrahman (hamba-hamba Allah Yang Maha Pengasih): "Dan orang-orang yang berkata: Ya Rabb kami, anugerahkanlah kepada kami pasangan kami dan keturunan kami sebagai penyejuk mata, dan jadikanlah kami pemimpin bagi orang-orang yang bertakwa." (QS. Al-Furqan: 74)

Doa untuk yang belum menikah, pengantin baru, maupun orang tua yang mendidik anak-anaknya 🤍

💾 Simpan · 📤 Bagikan (kirim ke pasanganmu)
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaketurunan #doajodoh #keluargasakinah #qurrataayun #dzikir #dzikirharian #amalanharian #alquran #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 51", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Keluarga", "serif", 130, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Penyejuk Mata", "serif", 118, LIGHT, weight=600), W / 2, 478)
    paste(im, text_img("doa pasangan & keturunan", "sans", 44, GOLD, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
