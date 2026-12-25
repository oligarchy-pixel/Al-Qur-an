"""149 · "Rabbanaa aamannaa faghfir lanaa warhamnaa wa anta khairur raahimiin" (QS. Al-Mu'minun: 109). Gaya: kunang-kunang di hutan malam — siluet pepohonan berlapis, tiap bacaan menambah kawanan cahaya kecil yang melayang hingga hutan terang lembut."""
from common import *

NAME = "149_doa_rabbana_aamannaa_faghfir_lanaa_warhamnaa"
INK = (236, 244, 226); ACC = (214, 240, 120); BG = (8, 18, 20)
PH = [("رَبَّنَا آمَنَّا", "Rabbanaa aamannaa", "Ya Rabb kami, kami telah beriman", 120),
      ("فَاغْفِرْ لَنَا وَارْحَمْنَا", "faghfir lanaa warhamnaa", "maka ampunilah kami dan rahmatilah kami", 114),
      ("وَأَنْتَ خَيْرُ الرَّاحِمِينَ", "wa anta khairur raahimiin", "Engkaulah pemberi rahmat yang terbaik", 114)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NF = 180


def tree_layer(seed, base, hmin, hmax, col, n, edge=False):
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, base, W, H), fill=col)
    for k in range(n):
        x = rng.uniform(-40, W + 40)
        if edge: x = rng.choice([rng.uniform(-80, 220), rng.uniform(860, W + 80)])
        h = rng.uniform(hmin, hmax); w = h * rng.uniform(0.18, 0.28)
        d.rectangle((x - 8, base - h * 0.25, x + 8, base + 10), fill=col)
        for j in range(4):
            yy = base - h * 0.2 - j * h * 0.22; ww = w * (1 - j * 0.2)
            d.polygon([(x - ww, yy), (x, yy - h * 0.36), (x + ww, yy)], fill=col)
    return im


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 22, 34)), (0.5, (14, 34, 40)), (1, (6, 14, 14))])
    d = ImageDraw.Draw(bg)
    rng = np.random.default_rng(149)
    for k in range(120):
        x, y = rng.uniform(0, W), rng.uniform(0, 900); r = rng.uniform(0.8, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 220, 230))
    d.ellipse((760, 600, 850, 690), fill=(230, 236, 210))
    _c["bg"] = bg
    _c["far"] = tree_layer(1491, 1260, 260, 420, (18, 40, 44), 22)
    _c["mid"] = tree_layer(1492, 1450, 380, 620, (12, 28, 30), 14)
    _c["near"] = tree_layer(1493, 1720, 600, 900, (4, 10, 10), 5, True)
    _c["f"] = rng.random((NF, 6))
    _c["glow"] = radial_glow(40, (220, 255, 120, 200), 2.2)
    _c["glow2"] = radial_glow(16, (250, 255, 200, 255), 2.0)
    return _c


def count(t):
    if FLAGS["cover"]: return NF
    n = 6
    for s, e, _ in SEQ:
        n += (NF - 6) / len(SEQ) * clamp((t - s) / 1.6)
    return n


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    n = count(t)
    lit = n / NF
    c.alpha_composite(A["far"])
    tint = Image.new("RGBA", (W, H), (120, 160, 60, int(40 * lit)))
    flies = []
    for i, (a, b, cc, dd, e, f) in enumerate(A["f"]):
        if i >= n: break
        k = clamp(n - i)
        x = a * W + 70 * math.sin(t * (0.3 + cc * 0.5) + dd * 9)
        y = 760 + b * 1050 + 50 * math.sin(t * (0.4 + e * 0.5) + f * 9)
        blink = 0.5 + 0.5 * math.sin(t * (1.5 + cc * 2.5) + dd * 20)
        flies.append((x, y, blink * k, b))
    for (x, y, bl, depth) in flies:
        if depth < 0.4: paste(c, A["glow"], x, y, bl * 0.8, 0.7); paste(c, A["glow2"], x, y, bl, 0.5)
    c.alpha_composite(A["mid"])
    for (x, y, bl, depth) in flies:
        if 0.4 <= depth < 0.8: paste(c, A["glow"], x, y, bl, 1.0); paste(c, A["glow2"], x, y, bl, 0.7)
    c.alpha_composite(A["near"])
    for (x, y, bl, depth) in flies:
        if depth >= 0.8: paste(c, A["glow"], x, y, bl, 1.4); paste(c, A["glow2"], x, y, bl, 1.0)
    c.alpha_composite(tint)
    card_intro(c, t, 149, "Ampuni & Rahmati Kami", "QS. Al-Mu’minun: 109", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Mereka dahulu diolok-olok,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi cahaya doa mereka tak padam…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sekecil apa pun cahaya iman,", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Allah Maha Penyayang", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 20, 20), 246)
    card_text(c, t, *T_FAD, "“Sungguh, ada segolongan dari hamba-hamba-Ku berdoa: ‘Ya Rabb kami, kami telah beriman, maka ampunilah kami dan berilah kami rahmat, Engkau adalah pemberi rahmat yang terbaik.’ Lalu kamu jadikan mereka bahan ejekan… Sungguh, pada hari ini Aku memberi balasan kepada mereka karena kesabaran mereka; sungguh mereka itulah orang yang memperoleh kemenangan.”",
              "QS. AL-MU’MINUN: 109–111", INK, ACC, y=920, size=42, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 700, seed=1494, lfo=0.05, depth=0.4) * 0.006
    rng = np.random.default_rng(1495)
    crick = np.zeros(m)
    for k in range(int(DUR * 1.5)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); nn = int(0.25 * SR); uu = np.arange(nn) / SR
        crick[a:a + nn] += np.sin(2 * np.pi * rng.uniform(3800, 5200) * uu) * (np.sin(2 * np.pi * 30 * uu) > 0.3) * np.sin(np.pi * uu / uu[-1]) * 0.0022
    frog = np.zeros(m)
    for k in range(int(DUR / 4)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); nn = int(0.18 * SR); uu = np.arange(nn) / SR
        frog[a:a + nn] += np.sin(2 * np.pi * (300 - 80 * uu / uu[-1]) * uu) * np.sin(np.pi * uu / uu[-1]) * 0.003
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (130.8, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([crick + frog + pad, crick * 0.6 + frog + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for k in range(4): place(s, sfx("sparkle", 1500 + i * 4 + k), st + 0.2 + k * 0.35, 0.05, rng.uniform(-0.6, 0.6))
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaa Aamannaa Faghfir Lanaa Warhamnaa ✨
Seri Dzikir Harian #149

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Sungguh, ada segolongan dari hamba-hamba-Ku berdoa: 'Ya Rabb kami, kami telah beriman, maka ampunilah kami dan berilah kami rahmat, Engkau adalah pemberi rahmat yang terbaik.'" Lalu mereka diejek, dan Allah membalas kesabaran mereka dengan kemenangan. (QS. Al-Mu'minun: 109–111)

Sekecil apa pun cahaya iman, jangan biarkan padam karena ejekan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #almuminun #istighfar #rahmat #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 149", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Ampuni &", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Rahmati Kami", "serif", 116, ACC, weight=600), W / 2, 460)
    paste(im, text_img("wa anta khairur raahimiin", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
