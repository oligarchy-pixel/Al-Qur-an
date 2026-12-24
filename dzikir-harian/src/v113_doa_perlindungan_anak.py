"""113 · Doa perlindungan untuk anak: "U'iidzukumaa bikalimaatillaahit taammah…" (HR. Bukhari 3371). Gaya: selimut perca (patchwork quilt) — potongan kain motif dijahit baris demi baris."""
from common import *

NAME = "113_doa_perlindungan_untuk_anak"
BG = (238, 228, 214); INK = (70, 50, 44); ACC = (196, 96, 80)
PH = [("أُعِيذُكُمَا بِكَلِمَاتِ اللهِ التَّامَّةِ", "U‘iidzukumaa bikalimaatillaahit taammah", "Aku memohonkan perlindungan untuk kalian berdua dengan kalimat-kalimat Allah yang sempurna", 74),
      ("مِنْ كُلِّ شَيْطَانٍ وَهَامَّةٍ", "min kulli syaithaanin wa haammah", "dari setiap setan dan binatang berbisa", 90),
      ("وَمِنْ كُلِّ عَيْنٍ لَامَّةٍ", "wa min kulli ‘ainin laammah", "dan dari setiap mata yang jahat (‘ain)", 92)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NCOL, NROW = 6, 6
PS = 132
QX0, QY0 = (W - NCOL * PS) // 2, 1000
PAL = [(214, 110, 96), (240, 190, 110), (120, 170, 160), (90, 120, 170), (236, 220, 196), (170, 120, 160), (140, 170, 110)]


def patch(kind, col, col2):
    im = Image.new("RGBA", (PS, PS), col + (255,)); d = ImageDraw.Draw(im)
    if kind == 0:
        for x in range(-PS, PS, 22): d.line([(x, PS), (x + PS, 0)], fill=col2, width=8)
    elif kind == 1:
        for y in range(10, PS, 26):
            for x in range(10 + (y // 26 % 2) * 13, PS, 26): d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col2)
    elif kind == 2:
        d.polygon([(0, 0), (PS, 0), (0, PS)], fill=col2)
    elif kind == 3:
        for y in range(0, PS, 33): d.rectangle((0, y, PS, y + 14), fill=col2)
    elif kind == 4:   # bintang delapan
        c = PS / 2
        d.polygon([(c, 14), (c + 18, c - 18), (PS - 14, c), (c + 18, c + 18), (c, PS - 14), (c - 18, c + 18), (14, c), (c - 18, c - 18)], fill=col2)
    elif kind == 5:   # kotak-kotak
        for y in range(0, PS, 33):
            for x in range(0, PS, 33):
                if (x // 33 + y // 33) % 2: d.rectangle((x, y, x + 33, y + 33), fill=col2)
    else:             # bunga sederhana
        c = PS / 2
        for a in range(6):
            g = a * math.pi / 3
            d.ellipse((c + 26 * math.cos(g) - 16, c + 26 * math.sin(g) - 16, c + 26 * math.cos(g) + 16, c + 26 * math.sin(g) + 16), fill=col2)
        d.ellipse((c - 12, c - 12, c + 12, c + 12), fill=(250, 230, 170))
    return im


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1131)
    P = []
    for r in range(NROW):
        for q in range(NCOL):
            col = PAL[rng.integers(len(PAL))]
            col2 = mix(col, (255, 255, 255), 0.45) if rng.random() < 0.5 else mix(col, (60, 40, 40), 0.25)
            P.append(patch(int(rng.integers(7)), col, col2))
    _c["P"] = P
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c, "RGBA")
    # papan lantai kayu
    for y in range(780, H, 70):
        d.rectangle((0, y, W, y + 66), fill=(206, 176, 140)); d.line([(0, y + 68), (W, y + 68)], fill=(180, 150, 116), width=3)
    # ranjang
    d.rounded_rectangle((QX0 - 50, 800, QX0 + NCOL * PS + 50, 1840), 30, fill=(150, 104, 74))
    d.rounded_rectangle((QX0 - 30, 820, QX0 + NCOL * PS + 30, 1820), 24, fill=(250, 246, 238))
    # dua bantal kecil
    for q in range(2):
        bx = QX0 + 90 + q * 400
        d.rounded_rectangle((bx, 850, bx + 300, 970), 50, fill=(255, 252, 246), outline=(226, 216, 200), width=4)
        d.line([(bx + 40, 910), (bx + 260, 910)], fill=(236, 228, 214), width=3)
    # perca dijahit baris demi baris (setiap frasa = 1 baris)
    for i in range(NROW * NCOL):
        r, q = divmod(i, NCOL)
        if cov: p = 1.0
        else:
            s, e, _ = SEQ[r]
            p = ease(lin(t, s + (e - s) * q / NCOL * 0.9, s + (e - s) * (q + 1) / NCOL * 0.9 + 0.3))
        if p <= 0: continue
        x, y = QX0 + q * PS, QY0 + r * PS
        im = A["P"][i]
        if p < 1:
            off = int((1 - p) * 60)
            im = im.copy(); im.putalpha(int(255 * p))
            c.alpha_composite(im, (x, y - off))
        else:
            c.alpha_composite(im, (x, y))
            # jahitan putus-putus
            for k in range(0, PS, 16):
                d.line([(x + k, y + 6), (x + k + 8, y + 6)], fill=(255, 250, 240), width=3)
                d.line([(x + 6, y + k), (x + 6, y + k + 8)], fill=(255, 250, 240), width=3)
    # tepi selimut
    done_rows = NROW if cov else sum(t >= e + 0.3 for s, e, _ in SEQ)
    if done_rows:
        d.rounded_rectangle((QX0 - 10, QY0 - 10, QX0 + NCOL * PS + 10, QY0 + done_rows * PS + 10), 14, outline=(196, 96, 80), width=10)
    # jarum & benang mengikuti perca terakhir
    if not cov and SEQ[0][0] <= t < t1:
        r = min(NROW - 1, sum(t >= s for s, e, _ in SEQ) - 1)
        s, e, _ = SEQ[r]
        q = clamp(lin(t, s, e)) * (NCOL - 0.01)
        nx, ny = QX0 + min(q * PS, NCOL * PS - 90), QY0 + r * PS + 40 + 8 * math.sin(t * 9)
        d.line([(nx, ny), (nx + 40, ny - 60)], fill=(150, 150, 160), width=5)
        d.line([(nx + 40, ny - 60), (nx + 70, ny - 80), (nx + 80, ny - 40)], fill=ACC, width=3)
    card_intro(c, t, 113, "Doa Perlindungan Anak", "Ruqyah Nabi untuk al-Hasan & al-Husain", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sebelum anak-anak tidur,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("selimuti mereka dengan doa…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 700, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Doa yang sama dari", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Nabi Ibrahim untuk anaknya", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 248, 240), 248)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam memohonkan perlindungan untuk al-Hasan dan al-Husain, dan bersabda: “Sesungguhnya bapak kalian (Ibrahim) dulu memohonkan perlindungan dengannya untuk Isma‘il dan Ishaq: U‘iidzukumaa bikalimaatillaahit taammah…”",
              "HR. BUKHARI NO. 3371", INK, ACC, y=900, size=46, label="DALIL", says="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1131, lfo=0.04, depth=0.4) * 0.007
    # kotak musik lembut (lullaby)
    mel = [523.3, 659.3, 784, 659.3, 587.3, 698.5, 880, 698.5, 523.3, 659.3, 784, 1046.5, 987.8, 784, 659.3, 587.3]
    mb = np.zeros(m)
    for k in range(int((DUR - 6) / 0.6)):
        st = 4 + k * 0.6; a = int(st * SR); n = int(1.2 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR
        f = mel[k % len(mel)]
        mb[a:b] += (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 3 * uu)) * np.exp(-uu * 4) * 0.007
    x += np.stack([mb, mb * 0.9], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        for q in range(NCOL):
            place(s, sfx("paper", 1132 + i * 6 + q), st + (e - st) * q / NCOL * 0.9, 0.04, pan=(q - 2.5) * 0.15)
        place(s, sfx("pop", 1170 + i), e + 0.3, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Perlindungan untuk Anak 🧸
Seri Dzikir Harian #113

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari Ibnu 'Abbas radhiyallahu 'anhuma: Nabi shallallahu 'alaihi wa sallam memohonkan perlindungan untuk al-Hasan dan al-Husain, dan bersabda: "Sesungguhnya bapak kalian (Ibrahim) dulu memohonkan perlindungan dengannya untuk Isma'il dan Ishaq." (HR. Bukhari no. 3371)

Catatan: "U'iidzukumaa" untuk dua anak. Untuk satu anak laki-laki: "U'iidzuka", satu anak perempuan: "U'iidzuki", lebih dari dua: "U'iidzukum".

Selimuti buah hati dengan doa sebelum mereka tidur 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaanak #ruqyahanak #perlindungananak #parenting #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 113", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Perlindungan", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("untuk Anak", "serif", 124, ACC, weight=600), W / 2, 460)
    paste(im, text_img("u‘iidzukumaa bikalimaatillaahit taammah", "hand", 50, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
