"""145 · "Bismillaahi majreehaa wa mursaahaa, inna rabbii laghafuurur rahiim" (QS. Hud: 41). Gaya: kapal dalam botol kaca — botol di meja kayu, layar terangkat satu per satu, ombak kecil di dalam botol, kilau kaca."""
from common import *
from PIL import ImageChops

NAME = "145_bismillaahi_majreehaa_wa_mursaahaa"
INK = (250, 244, 230); ACC = (240, 190, 110)
PH = [("بِسْمِ اللَّهِ مَجْرٖىهَا وَمُرْسَاهَا", "Bismillaahi majreehaa wa mursaahaa", "Dengan nama Allah di waktu berlayar dan berlabuhnya", 100),
      ("إِنَّ رَبِّي لَغَفُورٌ رَحِيمٌ", "inna rabbii laghafuurur rahiim", "sungguh, Rabbku Maha Pengampun, Maha Penyayang", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BX0, BX1, BY0, BY1 = 150, 900, 1040, 1500   # badan botol (horizontal)
NECK = (900, 1180, 1030, 1360)
CXB, CYB = (BX0 + BX1) / 2, (BY0 + BY1) / 2


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (38, 30, 28)), (0.6, (60, 44, 36)), (1, (30, 22, 18))])
    d = ImageDraw.Draw(bg)
    # meja kayu
    rng = np.random.default_rng(145)
    d.rectangle((0, 1560, W, H), fill=(92, 58, 34))
    for k in range(40):
        y = rng.uniform(1570, H); d.line([(0, y), (W, y + rng.uniform(-8, 8))], fill=(78, 48, 28), width=int(rng.uniform(1, 4)))
    _c["bg"] = bg
    paste(bg, radial_glow(600, (255, 190, 120, 70), 1.8), 300, 700)
    # bayangan botol
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((BX0 - 20, 1520, NECK[2] + 80, 1600), fill=(0, 0, 0, 120))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.rounded_rectangle((BX0, BY0, BX1, BY1), 200, fill=255)
    dm.rounded_rectangle((BX1 - 60, NECK[1], NECK[2], NECK[3]), 40, fill=255)
    _c["mask"] = m
    return _c


def sails(t):
    if FLAGS["cover"]: return [1, 1, 1]
    return [ease(clamp((t - SEQ[i][0] - 0.3) / 2.0)) for i in (0, 2, 4)]


def ship(d, t, rk):
    sx, sy = CXB - 10, 1330 + 6 * math.sin(t * 1.4)
    ang = math.radians(4 * math.sin(t * 1.1))
    def R(px, py):
        dx, dy = px - sx, py - sy
        return (sx + dx * math.cos(ang) - dy * math.sin(ang), sy + dx * math.sin(ang) + dy * math.cos(ang))
    hull = [R(sx - 200, sy - 30), R(sx + 220, sy - 30), R(sx + 160, sy + 50), R(sx - 160, sy + 50)]
    d.polygon(hull, fill=(110, 60, 36)); d.line(hull + [hull[0]], fill=(60, 30, 18), width=4)
    for k in range(5): d.ellipse([*R(sx - 120 + k * 60 - 7, sy - 8), *R(sx - 120 + k * 60 + 7, sy + 6)], fill=(60, 30, 18))
    masts = [(-110, 190), (20, 240), (140, 170)]
    for i, (mx, mh) in enumerate(masts):
        d.line([R(sx + mx, sy - 30), R(sx + mx, sy - 30 - mh)], fill=(70, 40, 24), width=7)
        p = rk[i]
        if p > 0:
            top = sy - 30 - mh + 14
            h = (mh - 40) * p
            w = 62 + 10 * (i == 1)
            billow = 16 * p * (1 + 0.15 * math.sin(t * 2 + i))
            pts = [R(sx + mx - w, top), R(sx + mx + w, top), R(sx + mx + w + billow, top + h * 0.5), R(sx + mx + w, top + h), R(sx + mx - w, top + h), R(sx + mx - w + billow, top + h * 0.5)]
            d.polygon(pts, fill=(246, 236, 214)); d.line(pts + [pts[0]], fill=(180, 160, 130), width=3)
    d.line([R(sx + 20, sy - 270), R(sx + 20, sy - 300)], fill=(70, 40, 24), width=5)
    d.polygon([R(sx + 22, sy - 300), R(sx + 70, sy - 290), R(sx + 22, sy - 280)], fill=ACC)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    inner = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(inner)
    # langit dalam botol
    d.rectangle((BX0, BY0, BX1, BY1), fill=(120, 150, 170, 255))
    for k in range(10):
        d.rectangle((BX0, BY0 + k * 30, BX1, BY0 + k * 30 + 30), fill=mix((90, 120, 150), (230, 190, 150), k / 10) + (255,))
    rk = sails(t)
    ship(d, t, rk)
    # laut
    for layer in range(3):
        pts = [(BX0, BY1)]
        for x in np.linspace(BX0, BX1, 80):
            pts.append((x, 1350 + layer * 28 + 10 * math.sin(x / (40 + layer * 10) + t * (1.6 + layer * 0.4) + layer)))
        pts.append((BX1, BY1))
        d.polygon(pts, fill=mix((40, 90, 120), (20, 50, 80), layer / 2) + (255,))
    inner.putalpha(ImageChops.multiply(inner.split()[3], A["mask"]))
    c.alpha_composite(inner)
    S = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(S)
    ds.rounded_rectangle((BX1 - 60, NECK[1], NECK[2], NECK[3]), 40, fill=(200, 230, 235, 40))
    sx = BX0 + ((t * 120) % 1400) - 300
    ds.polygon([(sx, BY0 + 10), (sx + 60, BY0 + 10), (sx + 10, BY1 - 10), (sx - 50, BY1 - 10)], fill=(255, 255, 255, 36))
    S.putalpha(ImageChops.multiply(S.split()[3], A["mask"]))
    c.alpha_composite(S)
    # kaca: tepi, sumbat, kilau
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(G)
    g.rounded_rectangle((BX0, BY0, BX1, BY1), 200, outline=(220, 240, 240, 150), width=8)
    g.rounded_rectangle((BX1 - 60, NECK[1], NECK[2], NECK[3]), 40, outline=(220, 240, 240, 150), width=8)
    g.rounded_rectangle((NECK[2] - 10, NECK[1] + 14, NECK[2] + 70, NECK[3] - 14), 18, fill=(150, 108, 66, 255))
    g.rounded_rectangle((BX0 + 70, BY0 + 30, BX1 - 120, BY0 + 56), 13, fill=(255, 255, 255, 80))
    c.alpha_composite(G)
    card_intro(c, t, 145, "Bismillaahi\nMajreehaa wa Mursaahaa", "QS. Hud: 41 · doa naik kendaraan air", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap perjalanan, berlayar atau berlabuh,", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dimulai dengan nama Allah…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Seruan Nabi Nuh", "serif", 78, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("saat menaiki bahtera", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (30, 24, 22), 246)
    card_text(c, t, *T_FAD, "Dan dia (Nuh) berkata: “Naiklah kalian ke dalamnya (bahtera) dengan (menyebut) nama Allah pada waktu berlayar dan berlabuhnya. Sungguh, Rabbku Maha Pengampun, Maha Penyayang.”",
              "QS. HUD: 41", INK, ACC, y=900, size=52, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = ocean(DUR, seed=1451) * 0.35
    x += noise_bed(DUR, 60, 300, seed=1452, lfo=0.04, depth=0.3) * 0.006
    creak = np.zeros(m)
    rng = np.random.default_rng(1453)
    for k in range(int(DUR / 5)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); n = int(0.5 * SR); uu = np.arange(n) / SR
        creak[a:a + n] += np.sin(2 * np.pi * (180 + 40 * uu) * uu) * (np.sin(2 * np.pi * 22 * uu) > 0) * np.sin(np.pi * uu / uu[-1]) * 0.004
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([creak + pad, creak * 0.7 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in (0, 2, 4):
        place(s, sfx("paper", 1454 + i), SEQ[i][0] + 0.4, 0.2)
        place(s, sfx("whoosh", 1460 + i), SEQ[i][0] + 0.6, 0.06)
    for i in (1, 3, 5):
        place(s, sfx("bead", 1470 + i), SEQ[i][0] + 0.1, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Bismillaahi Majreehaa wa Mursaahaa ⛵
Seri Dzikir Harian #145

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan dia (Nuh) berkata: 'Naiklah kalian ke dalamnya dengan (menyebut) nama Allah pada waktu berlayar dan berlabuhnya. Sungguh, Rabbku Maha Pengampun, Maha Penyayang.'" (QS. Hud: 41)

Kalimat yang diucapkan Nabi Nuh 'alaihissalam saat menaiki bahtera; baik dibaca ketika memulai perjalanan dengan kapal atau perahu. Mulai dan akhiri setiap perjalanan dengan nama Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanaikkapal #doaperjalanan #nabinuh #doaquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (38, 30, 28), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 145", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Bismillaahi", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Majreehaa wa Mursaahaa", "serif", 86, ACC, weight=600), W / 2, 460)
    paste(im, text_img("بِسْمِ اللَّهِ مَجْرٖىهَا وَمُرْسَاهَا", "amiri", 80, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
