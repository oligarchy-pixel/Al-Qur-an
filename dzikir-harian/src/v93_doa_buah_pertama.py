"""93 · Doa keberkahan saat melihat buah pertama (HR. Muslim no. 1373). Gaya: retro geometris 70-an — kebun kurma & buah dengan garis pelangi, warna oranye-mustard-cokelat."""
from common import *

NAME = "93_doa_keberkahan_buah_pertama"
BG = (248, 232, 200); INK = (80, 40, 24); ACC = (210, 90, 40)
RET = [(220, 90, 40), (236, 150, 50), (240, 196, 80), (120, 150, 80), (90, 60, 40)]
PH = [("اللَّهُمَّ بَارِكْ لَنَا فِي ثَمَرِنَا", "Allaahumma baarik lanaa fii tsamarinaa", "Ya Allah, berkahilah buah-buahan kami", 104),
      ("وَبَارِكْ لَنَا فِي مَدِينَتِنَا", "wa baarik lanaa fii madiinatinaa", "berkahilah kota kami", 108),
      ("وَبَارِكْ لَنَا فِي صَاعِنَا وَمُدِّنَا", "wa baarik lanaa fii shaa‘inaa wa muddinaa", "berkahilah takaran sha’ dan mud kami", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GROUND = 1500
TREES = [(200, 0.9, "palm"), (420, 1.05, "round"), (660, 0.95, "palm"), (880, 1.0, "round")]


_c = {}
def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    # matahari pelangi bergaris (retro)
    cx, cy = 540, GROUND
    for i, col in enumerate(RET[:3] + [(200, 120, 70)]):
        r = 760 - i * 80
        d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=col)
    d.pieslice((cx - 440, cy - 440, cx + 440, cy + 440), 180, 360, fill=BG)
    d.pieslice((cx - 300, cy - 300, cx + 300, cy + 300), 180, 360, fill=(250, 210, 110))
    # garis horizon putus (efek "sunset stripes")
    for k in range(6):
        y = cy - 40 - k * 46; hgt = 6 + k * 3
        d.rectangle((cx - 300, y, cx + 300, y + hgt), fill=BG)
    # tanah bergaris
    d.rectangle((0, GROUND, W, H), fill=RET[4])
    for k, col in enumerate((RET[3], (100, 130, 70), RET[3])):
        d.rectangle((0, GROUND + 20 + k * 70, W, GROUND + 50 + k * 70), fill=col)
    _c["bg"] = im
    return _c


def draw_tree(d, x, s, kind, grow):
    base = GROUND + 4
    if kind == "palm":
        h = 380 * s
        d.rounded_rectangle((x - 16 * s, base - h, x + 16 * s, base), 14, fill=RET[4])
        for k in range(8):
            y = base - h + 30 + k * h / 9
            d.line([(x - 16 * s, y), (x + 16 * s, y + 10)], fill=(120, 80, 50), width=4)
        top = (x, base - h)
        for a in (-2.8, -2.2, -1.57, -0.9, -0.35):
            L = 150 * s
            ex, ey = top[0] + L * math.cos(a), top[1] + L * math.sin(a) * 0.7 + 30
            mx, my = (top[0] + ex) / 2, (top[1] + ey) / 2 - 30 * s
            nx, ny = -(ey - top[1]), ex - top[0]; nl = math.hypot(nx, ny) or 1
            w = 22 * s
            d.polygon([top, (mx + nx / nl * w, my + ny / nl * w), (ex, ey), (mx - nx / nl * w, my - ny / nl * w)], fill=(70, 110, 60))
        fruits = [(top[0] + dx * s, top[1] + 40 * s + dy * s) for dx, dy in ((-30, 0), (-12, 16), (10, 6), (28, 18), (-20, 34), (6, 34), (24, 40))]
        return fruits, (150, 70, 40), 12 * s
    else:
        h = 300 * s
        d.rectangle((x - 18 * s, base - h, x + 18 * s, base), fill=RET[4])
        r = 150 * s
        cy = base - h - r * 0.4
        d.ellipse((x - r, cy - r, x + r, cy + r), fill=RET[3])
        d.ellipse((x - r * 0.7, cy - r * 0.7, x + r * 0.7, cy + r * 0.7), fill=(140, 170, 90))
        d.ellipse((x - r * 0.4, cy - r * 0.4, x + r * 0.4, cy + r * 0.4), fill=(160, 190, 100))
        rng = np.random.default_rng(int(x))
        fruits = [(x + rng.uniform(-0.75, 0.75) * r, cy + rng.uniform(-0.75, 0.6) * r) for _ in range(9)]
        return fruits, RET[0], 18 * s


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for s, e, _ in SEQ) / len(SEQ)
    allf = []
    for x, s, kind in TREES:
        fr, col, r = draw_tree(d, x, s, kind, 1)
        allf += [(fx, fy, col, r) for fx, fy in fr]
    # buah matang satu per satu
    n = k * len(allf)
    for i, (fx, fy, col, r) in enumerate(allf):
        f = clamp(n - i)
        if f <= 0:
            d.ellipse((fx - r * 0.35, fy - r * 0.35, fx + r * 0.35, fy + r * 0.35), fill=(150, 170, 90))
            continue
        rr = r * (0.35 + 0.65 * back_out(min(1, f)))
        sw = 2 * math.sin(t * 2 + i)
        d.ellipse((fx - rr + sw, fy - rr, fx + rr + sw, fy + rr), fill=col)
        d.ellipse((fx - rr * 0.5 + sw, fy - rr * 0.6, fx - rr * 0.05 + sw, fy - rr * 0.15), fill=(255, 220, 170))
    # keranjang panen bertambah isi
    bx, by = 540, GROUND + 160
    d.polygon([(bx - 150, by - 40), (bx + 150, by - 40), (bx + 120, by + 70), (bx - 120, by + 70)], fill=(190, 130, 60))
    for j in range(5):
        d.line([(bx - 150 + j * 6, by - 40 + j * 22), (bx + 150 - j * 6, by - 40 + j * 22)], fill=(150, 96, 40), width=5)
    nb = int(k * 12)
    for j in range(nb):
        px = bx - 110 + (j % 6) * 44; py = by - 52 - (j // 6) * 30
        d.ellipse((px - 22, py - 22, px + 22, py + 22), fill=RET[j % 3])
    card_intro(c, t, 93, "Doa Keberkahan", "Saat melihat buah pertama", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Buah pertama musim ini dibawa", "serif", 58, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kepada Rasulullah, lalu beliau berdoa…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 3 + 1, 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sedikit yang diberkahi", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("lebih baik dari banyak yang tidak", "serif", 58, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 238, 214), 250)
    card_text(c, t, *T_FAD, "Para sahabat, apabila melihat buah pertama, membawanya kepada Rasulullah shallallahu ‘alaihi wa sallam. Beliau mengambilnya lalu berdoa: “Allaahumma baarik lanaa fii tsamarinaa, wa baarik lanaa fii madiinatinaa, wa baarik lanaa fii shaa‘inaa, wa baarik lanaa fii muddinaa...”",
              "HR. MUSLIM NO. 1373", INK, ACC, y=880, size=42, label="DALIL", says="Dari Abu Hurairah radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=BG)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 400, 4000, seed=931, lfo=0.1, depth=0.4) * 0.006
    # pad hangat + bass berjalan lembut ala retro
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.35), (261.6, 0.3), (349.2, 0.1))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    N = 4 * 0 + sum(7 if kd == "palm" else 9 for _, _, kd in TREES)
    for i in range(N):
        tt = SEQ[0][0] + (i + 0.6) / N * (SEQ[-1][1] + 0.4 - SEQ[0][0])
        place(s, sfx("pop", 9300 + i), tt, 0.07, pan=-0.6 + 1.2 * (i / N))
    place(s, sfx("sparkle", 939), SEQ[-1][1] + 0.5, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Keberkahan Saat Melihat Buah Pertama 🍊
Seri Dzikir Harian #93

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari Abu Hurairah radhiyallahu 'anhu, para sahabat apabila melihat buah pertama membawanya kepada Rasulullah shallallahu 'alaihi wa sallam. Beliau mengambilnya lalu membaca doa ini, kemudian memberikannya kepada anak kecil yang paling muda yang hadir. (HR. Muslim no. 1373)

Sha' dan mud adalah takaran makanan, maksudnya: berkahilah rezeki dan makanan kami 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doakeberkahan #allahummabariklana #doapanen #berkah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 93", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Keberkahan", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("allaahumma baarik lanaa fii tsamarinaa", "hand", 48, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
