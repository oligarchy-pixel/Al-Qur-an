"""157 · "Qulillaahumma maalikal mulki, tu'til mulka man tasyaa'…" (QS. Ali 'Imran: 26). Gaya: spirograf — roda gigi plastik berputar di dalam cincin, pena menggambar kurva berlapis warna permata hingga terbentuk roset yang megah."""
from common import *

NAME = "157_qulillaahumma_maalikal_mulk"
INK = (40, 30, 50); ACC = (150, 60, 120); BG = (248, 244, 234)
PH = [("قُلِ اللَّهُمَّ مَالِكَ الْمُلْكِ", "Qulillaahumma maalikal mulki", "Katakanlah: “Wahai Allah, Pemilik kerajaan,", 110),
      ("تُؤْتِي الْمُلْكَ مَنْ تَشَاءُ وَتَنْزِعُ الْمُلْكَ مِمَّنْ تَشَاءُ", "tu’til mulka man tasyaa-u wa tanzi‘ul mulka mimman tasyaa’", "Engkau berikan kerajaan kepada siapa yang Engkau kehendaki dan Engkau cabut kerajaan dari siapa yang Engkau kehendaki,", 60),
      ("وَتُعِزُّ مَنْ تَشَاءُ وَتُذِلُّ مَنْ تَشَاءُ", "wa tu‘izzu man tasyaa-u wa tudzillu man tasyaa’", "Engkau muliakan siapa yang Engkau kehendaki dan Engkau hinakan siapa yang Engkau kehendaki.", 88),
      ("بِيَدِكَ الْخَيْرُ إِنَّكَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "biyadikal khair, innaka ‘alaa kulli syai-in qadiir", "Di tangan-Mu segala kebaikan. Sungguh, Engkau Mahakuasa atas segala sesuatu.”", 84)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1290; RR = 420
CURVES = [(96, 52, 30, (200, 60, 90)), (96, 36, 26, (40, 90, 170)), (96, 60, 44, (30, 140, 110)), (96, 28, 22, (220, 140, 40)),
          (96, 45, 38, (120, 60, 160)), (96, 66, 20, (210, 80, 50)), (96, 40, 34, (30, 120, 170)), (96, 56, 50, (180, 40, 110))]


def curve(R, r, dd, n=2400):
    g = math.gcd(R, r); turns = r // g
    th = np.linspace(0, 2 * math.pi * turns, n)
    k = RR / R
    x = ((R - r) * np.cos(th) + dd * np.cos((R - r) / r * th)) * k
    y = ((R - r) * np.sin(th) - dd * np.sin((R - r) / r * th)) * k
    return CX + x, CY + y, th


_c = {}
def assets():
    if _c: return _c
    _c["cur"] = [curve(R, r, dd) for R, r, dd, col in CURVES]
    bg = vgrad(W, H, [(0, (250, 246, 238)), (1, (236, 228, 214))])
    d = ImageDraw.Draw(bg)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((CX - RR - 60, CY - RR - 50, CX + RR + 60, CY + RR + 70), fill=(80, 60, 40, 60))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    d = ImageDraw.Draw(bg)
    d.ellipse((CX - RR - 50, CY - RR - 50, CX + RR + 50, CY + RR + 50), fill=(255, 253, 248), outline=(220, 210, 196), width=3)
    _c["bg"] = bg
    return _c


def prog(i, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[i]
    return clamp((t - s - 0.2) / (e - s + 0.6))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    active = None
    for i, ((x, y, th), (R, r, dd, col)) in enumerate(zip(A["cur"], CURVES)):
        p = prog(i, t)
        if p <= 0: continue
        n = max(2, int(len(x) * p))
        d.line(list(zip(x[:n], y[:n])), fill=col + (230,), width=3)
        if 0 < p < 1: active = (i, n, th[n - 1], R, r, dd, col)
    c.alpha_composite(L)
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(G)
    k = RR / 96
    g.ellipse((CX - RR - 18, CY - RR - 18, CX + RR + 18, CY + RR + 18), outline=(150, 190, 220, 120), width=30)
    for j in range(120):
        a = j / 120 * 2 * math.pi
        g.line([(CX + math.cos(a) * (RR - 2), CY + math.sin(a) * (RR - 2)), (CX + math.cos(a) * (RR + 8), CY + math.sin(a) * (RR + 8))], fill=(120, 160, 200, 140), width=3)
    if active:
        i, n, th0, R, r, dd, col = active
        gx = CX + (R - r) * math.cos(th0) * k; gy = CY + (R - r) * math.sin(th0) * k
        rr = r * k
        g.ellipse((gx - rr, gy - rr, gx + rr, gy + rr), fill=col + (60,), outline=col + (160,), width=4)
        spin = -(R - r) / r * th0
        for j in range(24):
            a = spin + j / 24 * 2 * math.pi
            g.line([(gx + math.cos(a) * (rr - 8), gy + math.sin(a) * (rr - 8)), (gx + math.cos(a) * rr, gy + math.sin(a) * rr)], fill=col + (180,), width=3)
        px, py = A["cur"][i][0][n - 1], A["cur"][i][1][n - 1]
        g.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(30, 30, 30, 230))
        g.ellipse((gx - 6, gy - 6, gx + 6, gy + 6), fill=(255, 255, 255, 200))
    c.alpha_composite(G)
    card_intro(c, t, 157, "Wahai Allah,\nPemilik Kerajaan", "QS. Ali ‘Imran: 26", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap putaran kehidupan,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("naik-turunnya ada dalam kuasa-Nya…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 2, 720, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Biyadikal khair:", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("di tangan-Nya segala kebaikan", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 248, 242), 250)
    card_text(c, t, *T_FAD, "“Katakanlah: ‘Wahai Allah, Pemilik kerajaan, Engkau berikan kerajaan kepada siapa pun yang Engkau kehendaki, dan Engkau cabut kerajaan dari siapa pun yang Engkau kehendaki. Engkau muliakan siapa pun yang Engkau kehendaki dan Engkau hinakan siapa pun yang Engkau kehendaki. Di tangan-Mu segala kebajikan. Sungguh, Engkau Mahakuasa atas segala sesuatu.’”",
              "QS. ALI ‘IMRAN: 26", INK, ACC, y=920, size=42, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1571, lfo=0.05, depth=0.4) * 0.005
    act = np.zeros(m)
    for i in range(len(SEQ)):
        s, e, _ = SEQ[i]; a0, a1 = int((s + 0.2) * SR), int(min(DUR, e + 0.8) * SR)
        act[a0:a1] = 1
    tick = (np.sin(2 * np.pi * 24 * u) > 0.96).astype(float)
    pen = noise_bed(DUR, 2000, 7000, seed=1572, lfo=0.3, depth=0.4)[:, 0] * 0.003 * act + tick * 0.004 * act * np.sin(2 * np.pi * 3000 * u)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pen + pad, pen * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pop", 1573 + i), st + 0.15, 0.12)
    place(s, sfx("sparkle", 1590), SEQ[-1][1] + 0.6, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Qulillaahumma Maalikal Mulk 👑
Seri Dzikir Harian #157

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: {PH[0][2]} {PH[1][2]} {PH[2][2]} {PH[3][2]}

📖 Dalil
QS. Ali 'Imran: 26. Ayat yang mengajarkan bahwa kekuasaan, kemuliaan, dan kehinaan sepenuhnya dalam genggaman Allah.

Hidup berputar seperti roda: di atas atau di bawah, semuanya atas kehendak-Nya. Bergantunglah hanya kepada Pemilik kerajaan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#maalikalmulk #aliimran #doaquran #tawakal #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 157", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Wahai Allah,", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Pemilik Kerajaan", "serif", 104, ACC, weight=600), W / 2, 460)
    paste(im, text_img("qulillaahumma maalikal mulk", "hand", 58, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
