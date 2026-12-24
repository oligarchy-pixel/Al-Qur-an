"""109 · "Allaahumma laa sahla illaa maa ja'altahu sahlaa…" (HR. Ibnu Hibban 974). Gaya: voxel isometrik — bukit balok terjal yang perlahan menjadi tangga landai."""
from common import *

NAME = "109_doa_dimudahkan_urusan_laa_sahla"
BG0 = (196, 228, 240); BG1 = (250, 240, 220); INK = (40, 52, 70); ACC = (230, 110, 60)
PH = [("اللَّهُمَّ لَا سَهْلَ إِلَّا مَا جَعَلْتَهُ سَهْلًا", "Allaahumma laa sahla illaa maa ja‘altahu sahlaa", "Ya Allah, tidak ada yang mudah kecuali yang Engkau jadikan mudah", 70),
      ("وَأَنْتَ تَجْعَلُ الْحَزْنَ إِذَا شِئْتَ سَهْلًا", "wa anta taj‘alul hazna idzaa syi’ta sahlaa", "dan Engkau menjadikan yang sulit, jika Engkau kehendaki, menjadi mudah", 70)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
N = 9          # grid N x N
S = 46         # setengah lebar kubus isometrik
OX, OY = 540, 1000


def heights(k):
    """Tinggi kolom (i,j): dari tebing acak (sulit) -> tangga landai (mudah)."""
    rng = np.random.default_rng(1091)
    hard = rng.integers(0, 9, (N, N)).astype(float)
    hard[N - 1, :] = 0
    easy = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            easy[i, j] = max(0, (N - 1 - i) * 0.9 + (N - 1 - j) * 0.0) * 0.8
    return hard * (1 - k) + easy * k


def cube(d, x, y, h, top, left, right):
    """Kolom isometrik dengan dasar di (x, y) dan tinggi h piksel."""
    tp = [(x, y - h - S / 2), (x + S, y - h), (x, y - h + S / 2), (x - S, y - h)]
    d.polygon([(x - S, y - h), (x, y - h + S / 2), (x, y + S / 2), (x - S, y)], fill=left)
    d.polygon([(x + S, y - h), (x, y - h + S / 2), (x, y + S / 2), (x + S, y)], fill=right)
    d.polygon(tp, fill=top)
    d.line(tp + [tp[0]], fill=mix(top, (255, 255, 255), 0.3), width=2)


def prog(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    cov = FLAGS["cover"]
    c = vgrad(W, H, [(0, BG0), (0.6, BG1), (1, (236, 220, 196))]); d = ImageDraw.Draw(c, "RGBA")
    # awan piksel
    for q, (cx, cy) in enumerate(((180, 820), (860, 900), (560, 760))):
        x = (cx + t * 12 * (1 + q * 0.3)) % (W + 300) - 150
        for k in range(4):
            d.rectangle((x + k * 36 - 60, cy - (k % 2) * 24, x + k * 36 - 20, cy + 30), fill=(255, 255, 255, 220))
    k = prog(t)
    Hm = heights(k)
    for s_ in range(2 * N - 1):   # urut dari belakang ke depan
        for i in range(N):
            j = s_ - i
            if not (0 <= j < N): continue
            x = OX + (i - j) * S
            y = OY + (i + j) * S / 2 + 260
            h = Hm[i, j] * 34 + 18
            g = clamp(Hm[i, j] / 8)
            top = mix((120, 200, 110), (150, 140, 130), (1 - k) * g)
            cube(d, x, y, h, top, mix(top, (60, 50, 40), 0.35), mix(top, (60, 50, 40), 0.18))
    # pejalan kecil (voxel) menaiki jalur tengah
    pi_ = min(N - 1, int((1 - (lin(t, SEQ[0][0], t1) if not cov else 0.6)) * (N - 1) + 0.5))
    pj = N // 2
    px = OX + (pi_ - pj) * S
    py = OY + (pi_ + pj) * S / 2 + 260 - (Hm[pi_, pj] * 34 + 18)
    bob = 4 * abs(math.sin(t * 6))
    d.rectangle((px - 12, py - 64 - bob, px + 12, py - 30 - bob), fill=(240, 120, 70))
    d.rectangle((px - 10, py - 86 - bob, px + 10, py - 66 - bob), fill=(250, 210, 170))
    d.rectangle((px - 10, py - 30, px - 2, py - 6), fill=(60, 70, 90)); d.rectangle((px + 2, py - 30, px + 10, py - 6), fill=(60, 70, 90))
    # bendera di puncak
    fi, fj = 0, N // 2
    fx = OX + (fi - fj) * S; fy = OY + (fi + fj) * S / 2 + 260 - (Hm[fi, fj] * 34 + 18)
    d.rectangle((fx - 3, fy - 130, fx + 3, fy - 10), fill=(80, 70, 60))
    wv = 6 * math.sin(t * 4)
    d.polygon([(fx + 3, fy - 130), (fx + 70, fy - 112 + wv), (fx + 3, fy - 92)], fill=ACC)
    card_intro(c, t, 109, "Mudahkanlah, ya Allah", "Doa saat urusan terasa sulit", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Urusan terasa terjal?", "serif", 70, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("hanya Allah yang bisa melandaikannya", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Yang sulit menjadi mudah", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("jika Allah menghendaki", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 248, 240), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam berdoa: “Allaahumma laa sahla illaa maa ja‘altahu sahlaa, wa anta taj‘alul hazna idzaa syi’ta sahlaa.”",
              "HR. IBNU HIBBAN NO. 974 (SHAHIH)", INK, ACC, y=900, size=50, label="DALIL", says="Dari Anas bin Malik radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=1091, lfo=0.1, depth=0.4) * 0.006   # angin bukit
    # chiptune lembut: arpeggio segitiga
    arp = np.zeros(m)
    notes = [261.6, 329.6, 392, 523.3, 392, 329.6]
    step = 0.3
    for k in range(int(DUR / step)):
        a = int(k * step * SR); b = min(m, a + int(step * SR))
        uu = np.arange(b - a) / SR
        f = notes[k % 6] * (1 if (k // 24) % 2 == 0 else 0.8909)
        tri = 2 * np.abs(2 * ((f * uu) % 1) - 1) - 1
        arp[a:b] += tri * np.exp(-uu * 9) * 0.006
    arp *= np.clip((u - 9) / 3, 0, 1) * np.clip((T_FAD[1] - u) / 3, 0, 1)
    x += np.stack([arp, arp], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3))) * 0.014 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        for q in range(6):   # balok-balok turun/bergeser
            place(s, sfx("pop", 1092 + i * 6 + q), st + (e - st) * q / 6, 0.03, pan=(q - 2.5) * 0.15)
        n = int(0.5 * SR); uu = np.arange(n) / SR
        up = np.sign(np.sin(2 * np.pi * np.cumsum(440 + 440 * uu / uu[-1]) / SR)) * np.exp(-uu * 6) * 0.006
        place(s, np.stack([up, up], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("sparkle", 1099), t1 - 0.3, 0.16)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Agar Urusan Dimudahkan 🧱
Seri Dzikir Harian #109

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Anas bin Malik radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam berdoa dengan doa ini. (HR. Ibnu Hibban no. 974, dinilai shahih oleh al-Albani)

Ujian, pekerjaan, atau masalah yang terasa terjal — Allah mampu melandaikannya. Bacalah doa ini lalu melangkahlah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doadimudahkan #laasahla #doaujian #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 109", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Agar Urusan", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Dimudahkan", "serif", 124, ACC, weight=600), W / 2, 460)
    paste(im, text_img("laa sahla illaa maa ja‘altahu sahlaa", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
