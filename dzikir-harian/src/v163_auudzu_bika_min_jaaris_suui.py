"""163 · Doa berlindung dari tetangga yang buruk "Allaahumma innii a'uudzu bika min jaaris suu-i fii daaril muqaamah, fa inna jaaral baadiyati yatahawwal" (HR. An-Nasa'i no. 5502). Gaya: gambar tapak arsitektur — denah lingkungan digambar garis demi garis dengan pena teknik: kavling, rumah, pohon, jalan, dan masjid; tetangga ditandai hati."""
from common import *

NAME = "163_doa_berlindung_dari_tetangga_buruk"
INK = (30, 40, 60); ACC = (200, 80, 50); BG = (246, 244, 236)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ جَارِ السُّوءِ فِي دَارِ الْمُقَامَةِ", "Allaahumma innii a‘uudzu bika min jaaris suu-i fii daaril muqaamah", "Ya Allah, aku berlindung kepada-Mu dari tetangga yang buruk di tempat tinggal yang menetap", 58),
      ("فَإِنَّ جَارَ الْبَادِيَةِ يَتَحَوَّلُ", "fa inna jaaral baadiyati yatahawwal", "karena tetangga di perjalanan (pedalaman) akan berpindah", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PX0, PY0, PX1, PY1 = 70, 790, W - 70, 1780


def rect_lines(x0, y0, x1, y1):
    return [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(163)
    groups = []  # (orde, daftar garis, lebar, warna)
    # jalan
    groups.append([((PX0, 1280), (PX1, 1280)), ((PX0, 1350), (PX1, 1350)), ((520, PY0), (520, 1280)), ((580, PY0), (580, 1280)), ((520, 1350), (520, PY1)), ((580, 1350), (580, PY1))])
    lots = [(110, 840, 480, 1050), (110, 1070, 480, 1250), (620, 840, 990, 1050), (620, 1070, 990, 1250),
            (110, 1380, 480, 1560), (110, 1580, 480, 1740), (620, 1380, 990, 1560), (620, 1580, 990, 1740)]
    houses = []
    for k, (x0, y0, x1, y1) in enumerate(lots):
        groups.append(rect_lines(x0, y0, x1, y1))
        hx0 = x0 + 40 + rng.uniform(0, 30); hy0 = y0 + 30 + rng.uniform(0, 20)
        hx1 = hx0 + rng.uniform(170, 230); hy1 = hy0 + rng.uniform(100, 130)
        hl = rect_lines(hx0, hy0, hx1, hy1)
        # sekat ruang
        mx = (hx0 + hx1) / 2; hl.append(((mx, hy0), (mx, hy1)))
        hl.append(((hx0, (hy0 + hy1) / 2), (mx, (hy0 + hy1) / 2)))
        # pintu (garis)
        hl.append((((hx0 + hx1) / 2 - 16, hy1), ((hx0 + hx1) / 2 + 16, hy1 + 28)))
        if k != 6: groups.append(hl)
        houses.append(((hx0 + hx1) / 2, (hy0 + hy1) / 2, k))
    # pohon: lingkaran
    trees = []
    for k in range(200):
        if len(trees) >= 16: break
        j = k % 8
        if j == 6: continue
        x0, y0, x1, y1 = lots[j]
        cx, cy = rng.uniform(x1 - 70, x1 - 34), rng.uniform(y0 + 36, y1 - 36)
        r = rng.uniform(16, 24)
        if all(math.hypot(cx - a, cy - b) > r + rr + 6 for a, b, rr in trees): trees.append((cx, cy, r))
    _c["groups"], _c["houses"], _c["trees"], _c["lots"] = groups, houses, trees, lots
    bg = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(bg)
    for x in range(PX0, PX1, 30): d.line([(x, PY0), (x, PY1)], fill=(230, 232, 226), width=1)
    for y in range(PY0, PY1, 30): d.line([(PX0, y), (PX1, y)], fill=(230, 232, 226), width=1)
    d.rectangle((PX0, PY0, PX1, PY1), outline=INK, width=3)
    d.rectangle((PX0 + 8, PY0 + 8, PX1 - 8, PY1 - 8), outline=INK, width=1)
    _c["bg"] = bg
    return _c


def prog(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0] - 0.5))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    P = prog(t)
    G = A["groups"]; n = len(G)
    for k, lines in enumerate(G):
        g0 = k / n * 0.8; g = clamp((P - g0) / (0.8 / n * 1.6))
        if g <= 0: continue
        tot = len(lines); upto = g * tot
        for j, (a, b) in enumerate(lines):
            f = clamp(upto - j)
            if f <= 0: break
            e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            d.line([a, e], fill=INK, width=3 if k == 0 else 2)
        if k == 0 and g >= 1:
            for x in range(PX0 + 20, PX1 - 40, 70): d.line([(x, 1315), (x + 36, 1315)], fill=(150, 150, 150), width=2)
            for y in range(PY0 + 20, PY1, 70):
                if 1260 < y < 1370: continue
                d.line([(550, y), (550, y + 36)], fill=(150, 150, 150), width=2)
    # arsir rumah & pohon
    for k, (x, y, r) in enumerate(A["trees"]):
        g = clamp((P - 0.55 - k * 0.01) / 0.08)
        if g <= 0: continue
        rr = r * ease(g)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(60, 120, 80), width=2)
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(60, 120, 80))
    for (x, y, k) in A["houses"]:
        g = clamp((P - 0.8 - k * 0.02) / 0.06)
        if g <= 0: continue
        if k == 6: continue
        if k == 3:
            d.rounded_rectangle((x - 78, y - 16, x + 78, y + 16), 6, fill=ACC)
            d.text((x, y), "RUMAH KITA", font=font("sans", 22, 800), fill=(255, 250, 240), anchor="mm")
        else:
            sz = 14 * ease(g)
            d.polygon([(x, y + sz), (x - sz, y - sz * 0.2), (x - sz * 0.5, y - sz * 0.8), (x, y - sz * 0.35), (x + sz * 0.5, y - sz * 0.8), (x + sz, y - sz * 0.2)], fill=(200, 80, 60))
    # masjid di kavling 6
    gm = clamp((P - 0.9) / 0.08)
    if gm > 0:
        x0, y0, x1, y1 = A["lots"][6]
        cx, cy = (x0 + x1) / 2 - 40, (y0 + y1) / 2 - 10
        mc = (40, 110, 140)
        d.rectangle((cx - 110, cy - 60, cx + 110, cy + 60), outline=mc, width=3)
        d.ellipse((cx - 50 * gm, cy - 50 * gm, cx + 50 * gm, cy + 50 * gm), outline=mc, width=3)
        d.ellipse((cx - 30 * gm, cy - 30 * gm, cx + 30 * gm, cy + 30 * gm), outline=mc, width=2)
        d.ellipse((cx + 140 - 16, cy - 50 - 16, cx + 140 + 16, cy - 50 + 16), outline=mc, width=3)
        d.text((cx, cy + 82), "MASJID", font=font("sans", 20, 700), fill=mc, anchor="mm")
    # utara & skala
    d.polygon([(PX1 - 40, PY1 - 90), (PX1 - 54, PY1 - 50), (PX1 - 40, PY1 - 58), (PX1 - 26, PY1 - 50)], fill=INK)
    d.text((PX1 - 40, PY1 - 32), "U", font=font("sans", 22, 700), fill=INK, anchor="mm")
    d.text((PX0 + 20, PY1 - 36), "DENAH LINGKUNGAN · SKALA 1:500", font=font("mono", 22), fill=INK)
    card_intro(c, t, 163, "Tetangga yang Baik", "Dari tetangga buruk · HR. An-Nasa’i 5502", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Rumah bisa dirancang dengan teliti,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi tetangga hanya bisa didoakan…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mohon tetangga yang baik,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan jadilah tetangga yang baik", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 246, 240), 250)
    card_text(c, t, *T_FAD, "Dari Abu Hurairah radhiyallahu ‘anhu, Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Berlindunglah kalian kepada Allah dari tetangga yang buruk di tempat tinggal yang menetap, karena tetangga di pedalaman (dalam perjalanan) akan berpindah darimu.”",
              "HR. AN-NASA’I NO. 5502 (HASAN)", INK, ACC, y=920, size=46, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1200, seed=1631, lfo=0.06, depth=0.3) * 0.004
    act = np.array([1.0 if 0 < prog(tt) < 1 else 0.0 for tt in np.arange(0, DUR, 0.05)]); act = np.interp(u, np.arange(len(act)) * 0.05, act)
    pen = noise_bed(DUR, 2500, 8000, seed=1632, lfo=2.0, depth=0.9)[:, 0] * 0.0035 * act
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pen + pad, pen * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pen", 1633 + i), st, 0.1)
    place(s, sfx("sparkle", 1650), SEQ[-1][1], 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Tetangga yang Buruk 🏘️
Seri Dzikir Harian #163

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Abu Hurairah radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam memerintahkan untuk berlindung kepada Allah dari tetangga yang buruk di tempat tinggal yang menetap, karena tetangga dalam perjalanan akan berpindah. (HR. An-Nasa'i no. 5502)

Saat membangun atau mencari rumah, jangan lupa doakan lingkungannya. Dan mulai dari diri sendiri: jadilah tetangga yang baik 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tetangga #doarumah #adabbertetangga #doaperlindungan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 163", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 118, INK, weight=600), W / 2, 340)
    paste(im, text_img("Tetangga yang Baik", "serif", 100, ACC, weight=600), W / 2, 460)
    paste(im, text_img("a‘uudzu bika min jaaris suu-i", "hand", 58, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
