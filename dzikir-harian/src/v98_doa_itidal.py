"""98 · Bacaan i'tidal "Rabbanaa wa lakal hamd, hamdan katsiiran…" (HR. Bukhari 799). Gaya: infografis data — batang & grafik pujian yang terus naik."""
from common import *

NAME = "98_bacaan_itidal_hamdan_katsiiran"
BG = (16, 22, 38); PNL = (26, 34, 56); INK = (236, 240, 248); ACC = (110, 220, 190); C2 = (255, 196, 90); C3 = (150, 160, 255)
PH = [("سَمِعَ اللهُ لِمَنْ حَمِدَهُ", "Sami‘allaahu liman hamidah", "Allah mendengar orang yang memuji-Nya (saat bangkit dari rukuk)", 96),
      ("رَبَّنَا وَلَكَ الْحَمْدُ", "Rabbanaa wa lakal hamd", "Wahai Rabb kami, bagi-Mu segala puji", 100),
      ("حَمْدًا كَثِيرًا طَيِّبًا مُبَارَكًا فِيهِ", "hamdan katsiiran thayyiban mubaarakan fiih", "pujian yang banyak, yang baik, dan penuh berkah", 76)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.4) for p in PH] * 3, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BARS = [("KATSIIR", "banyak", ACC), ("THAYYIB", "baik", C2), ("MUBAARAK", "berkah", C3)]


def prog(t):
    """Kemajuan 0..1 tiap putaran (3 putaran)."""
    if FLAGS["cover"]: return 3.0
    return sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / 3


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c, "RGBA")
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=(30, 40, 64, 255))
    p = prog(t)
    # kartu KPI
    d.rounded_rectangle((70, 820, 520, 1010), 26, fill=PNL)
    d.rounded_rectangle((560, 820, 1010, 1010), 26, fill=PNL)
    nn = len(SEQ) if cov else sum(t >= e for s, e, _ in SEQ)
    paste(c, text_img("PUJIAN DIBACA", "sans", 22, (150, 160, 190), weight=600, track=4), 295, 860)
    paste(c, text_img(f"{nn}", "sans", 86, ACC, weight=700), 295, 945)
    paste(c, text_img("MALAIKAT BEREBUT MENULIS", "sans", 22, (150, 160, 190), weight=600, track=4), 785, 860)
    paste(c, text_img("30+", "sans", 86, C2, weight=700), 785, 945)
    # grafik batang
    d.rounded_rectangle((70, 1050, 1010, 1500), 26, fill=PNL)
    paste(c, text_img("Sifat pujian", "sans", 26, INK, weight=600), 200, 1095)
    base = 1440
    for i, (lab, sub, col) in enumerate(BARS):
        x = 200 + i * 290
        # batang ini tumbuh saat frasa ke-3 (hamdan katsiiran...) dibaca
        g = 1.0 if cov else sum(ease(lin(t, s + (e - s) * i / 3, s + (e - s) * (i + 1) / 3)) for j, (s, e, _) in enumerate(SEQ) if j % 3 == 2) / 3
        h = 260 * g + 6
        d.rounded_rectangle((x - 60, base - h, x + 60, base), 14, fill=col)
        paste(c, text_img(lab, "sans", 22, col, weight=700, track=3), x, base + 26)
        paste(c, text_img(f"{int(round(g * 100))}%", "sans", 28, INK, weight=700), x, base - h - 26)
    # grafik garis naik
    d.rounded_rectangle((70, 1540, 1010, 1790), 26, fill=PNL)
    paste(c, text_img("Pujian terus naik", "sans", 26, INK, weight=600), 220, 1580)
    pts = []
    M = 60
    for j in range(M + 1):
        u = j / M
        if u > min(1, p / 3) + 1e-6: break
        pts.append((110 + u * 860, 1760 - 140 * (u ** 1.3) - 12 * math.sin(u * 14)))
    if len(pts) > 1:
        d.line(pts, fill=ACC, width=6, joint="curve")
        x, y = pts[-1]
        paste(c, radial_glow(30, ACC + (200,), 1.5), x, y, 1)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=ACC)
    card_intro(c, t, 98, "Bacaan I‘tidal", "Saat bangkit dari rukuk", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Satu kalimat pujian…", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("diperebutkan para malaikat untuk ditulis", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 660, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Pujian yang banyak,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("baik, dan penuh berkah", "serif", 66, C2, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (12, 16, 30), 245)
    card_text(c, t, *T_FAD, "Seorang lelaki membaca “Rabbanaa wa lakal hamdu, hamdan katsiiran thayyiban mubaarakan fiih” setelah bangkit dari rukuk. Nabi bersabda: “Aku melihat tiga puluh lebih malaikat berebut, siapa yang pertama menuliskannya.”",
              "HR. BUKHARI NO. 799", INK, ACC, y=900, size=46, label="KEUTAMAAN", says="Dari Rifa‘ah bin Rafi‘ radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 400, 4000, seed=981, lfo=0.1, depth=0.3) * 0.005
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (293.7, 0.35), (392, 0.2), (493.9, 0.12))) * 0.017 * np.clip(u / 5, 0, 1)
    x += np.stack([pad * 0.97, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        if i % 3 == 2:   # tiga batang naik: nada naik
            for k in range(3):
                n = int(0.9 * SR); uu = np.arange(n) / SR
                f = (523.3, 659.3, 784)[k] * (1 + 0.5 * (i // 3) / 2)
                tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 4) * 0.025
                place(s, np.stack([tone, tone], 1).astype(np.float32), st + (e - st) * (k + 1) / 3, 1.0, pan=(k - 1) * 0.4)
        else:
            place(s, sfx("pop", 982 + i), e + 0.1, 0.12)
    place(s, sfx("sparkle", 989), SEQ[-1][1] + 0.6, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Bacaan I'tidal: Hamdan Katsiiran Thayyiban 📈
Seri Dzikir Harian #98

{PH[0][0]}
{PH[1][0]}، {PH[2][0]}

{PH[0][1]}. {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2].split(' (')[0]}. {PH[1][2]}, {PH[2][2]}."

📖 Keutamaan
Dari Rifa'ah bin Rafi' radhiyallahu 'anhu: Seorang lelaki membaca "Rabbanaa wa lakal hamdu, hamdan katsiiran thayyiban mubaarakan fiih" ketika shalat di belakang Nabi. Seusai shalat beliau bersabda: "Aku melihat tiga puluh lebih malaikat berebut siapa di antara mereka yang pertama menuliskannya." (HR. Bukhari no. 799)

Dibaca saat bangkit dari rukuk (i'tidal) 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#itidal #rabbanawalakalhamd #bacaanshalat #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 98", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Bacaan I‘tidal", "serif", 124, INK, weight=600), W / 2, 345)
    paste(im, text_img("hamdan katsiiran thayyiban", "hand", 64, ACC), W / 2, 480)
    paste(im, text_img("mubaarakan fiih", "hand", 64, C2), W / 2, 560)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
