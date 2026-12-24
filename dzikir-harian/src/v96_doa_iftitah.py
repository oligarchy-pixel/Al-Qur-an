"""96 · Doa iftitah "Allahumma baa'id" (HR. Bukhari 744, Muslim 598). Gaya: malam bersalju — kain putih di jemuran makin bersih, timur & barat menjauh."""
from common import *

NAME = "96_doa_iftitah_allahumma_baaid"
BG0 = (14, 26, 52); BG1 = (40, 62, 104); INK = (238, 244, 252); ACC = (150, 205, 255)
PH = [("اللَّهُمَّ بَاعِدْ بَيْنِي وَبَيْنَ خَطَايَايَ", "Allaahumma baa‘id bainii wa baina khathaayaaya", "Ya Allah, jauhkanlah antara aku dan kesalahan-kesalahanku", 72),
      ("كَمَا بَاعَدْتَ بَيْنَ الْمَشْرِقِ وَالْمَغْرِبِ", "kamaa baa‘adta bainal masyriqi wal maghrib", "sebagaimana Engkau menjauhkan antara timur dan barat", 72),
      ("اللَّهُمَّ نَقِّنِي مِنَ الْخَطَايَا", "Allaahumma naqqinii minal khathaayaa", "Ya Allah, bersihkanlah aku dari kesalahan-kesalahan", 80),
      ("كَمَا يُنَقَّى الثَّوْبُ الْأَبْيَضُ مِنَ الدَّنَسِ", "kamaa yunaqqats tsaubul abyadhu minad danas", "sebagaimana kain putih dibersihkan dari kotoran", 70),
      ("اللَّهُمَّ اغْسِلْ خَطَايَايَ", "Allaahummaghsil khathaayaaya", "Ya Allah, cucilah kesalahan-kesalahanku", 84),
      ("بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ", "bil maa-i wats tsalji wal barad", "dengan air, salju, dan embun (es)", 90)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.2) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HOR = 1560

_c = {}
def assets():
    if _c: return _c
    im = vgrad(W, H, [(0, BG0), (0.6, BG1), (0.82, (70, 92, 130)), (1, (30, 40, 64))])
    d = ImageDraw.Draw(im)
    # bukit salju
    pts = [(x, HOR + 40 * math.sin(x / 170) + 30 * math.sin(x / 61)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=(214, 226, 242))
    pts2 = [(x, HOR + 120 + 30 * math.sin(x / 130 + 1)) for x in range(0, W + 20, 20)]
    d.polygon(pts2 + [(W, H), (0, H)], fill=(236, 242, 250))
    # tiang jemuran
    for x in (150, 930):
        d.rectangle((x - 9, 1020, x + 9, HOR + 20), fill=(60, 44, 36))
    _c["bg"] = im
    # noda: bercak abu-abu acak
    rng = np.random.default_rng(961)
    _c["stains"] = [(rng.uniform(250, 830), rng.uniform(1110, 1420), rng.uniform(18, 46)) for _ in range(36)]
    _c["flakes"] = rng.uniform(0, 1, (160, 4))
    return _c


def clean_k(t):
    """0 = kain kotor, 1 = bersih penuh (bertambah tiap bacaan)."""
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c, "RGBA")
    # timur (fajar) & barat (senja) yang menjauh di cakrawala
    sep = 1.0 if cov else ease(lin(t, SEQ[0][0], SEQ[1][1] + 1))
    ex = 540 - 120 - 300 * sep; wx = 540 + 120 + 300 * sep
    paste(c, radial_glow(220, (255, 190, 120, 150), 1.6), ex, HOR - 10, 1)
    paste(c, radial_glow(220, (200, 120, 200, 130), 1.6), wx, HOR - 10, 1)
    paste(c, text_img("TIMUR", "sans", 24, (255, 220, 180), weight=700, track=6), ex, HOR - 70, 0.6 * sep)
    paste(c, text_img("BARAT", "sans", 24, (230, 190, 240), weight=700, track=6), wx, HOR - 70, 0.6 * sep)
    # tali & kain putih
    sw = 10 * math.sin(t * 1.1)
    d.line([(150, 1040), (540, 1075), (930, 1040)], fill=(200, 200, 210), width=4)
    cl = [(260, 1060 + 4), (820, 1060 + 4), (820 + sw, 1450), (260 + sw * 0.6, 1450)]
    k = clean_k(t)
    cloth = mix((176, 168, 150), (250, 252, 255), k)
    d.polygon(cl, fill=cloth + (255,))
    for j, (x, y, r) in enumerate(A["stains"]):
        vis = clamp(((j + 1) / (len(A["stains"]) + 1) - k) / 0.08)
        if vis > 0.02:
            xx = x + sw * (y - 1060) / 390
            d.ellipse((xx - r, y - r * 0.7, xx + r, y + r * 0.7), fill=(120, 108, 92, int(150 * vis)))
    for x in (300, 540, 780):  # jepitan
        d.rounded_rectangle((x - 10, 1048, x + 10, 1090), 4, fill=(190, 150, 110))
    # kilau bersih
    if k > 0.4:
        paste(c, radial_glow(260, (255, 255, 255, int(110 * (k - 0.4) / 0.6)), 2.2), 540 + sw / 2, 1250, 1)
    # salju turun (deras saat frasa terakhir: air, salju, embun)
    heavy = 1.0 if cov else max((window(t, s - 0.2, e + 1.4, 0.5, 0.8) for i, (s, e, _) in enumerate(SEQ) if i % 6 == 5), default=0)
    n = 70 + int(90 * heavy)
    for j in range(n):
        fx, fy, fs, fp = A["flakes"][j]
        y = (fy * H + t * (60 + 80 * fs)) % (H + 40) - 20
        x = fx * W + 30 * math.sin(t * 0.7 + fp * 6)
        r = 2 + 4 * fs
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(120 + 120 * fs)))
    card_intro(c, t, 96, "Doa Iftitah", "“Allaahumma baa‘id…” pembuka shalat", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sebelum membaca Al-Fatihah…", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("Rasulullah diam sejenak & membaca ini", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 400, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 6, 6, 770, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bersih seperti kain putih", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dicuci air, salju, dan embun", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (10, 20, 42), 238)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam diam sejenak antara takbir dan bacaan (Al-Fatihah). Aku bertanya: “Apa yang engkau baca?” Beliau menjawab: “Aku membaca: Allaahumma baa‘id bainii wa baina khathaayaaya…”",
              "HR. BUKHARI NO. 744 · MUSLIM NO. 598", INK, ACC, y=900, size=46, label="DALIL", says="Dari Abu Hurairah radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2500, seed=961, lfo=0.06, depth=0.5) * 0.010   # angin musim dingin
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220.0, 0.35), (293.7, 0.25), (370.0, 0.12))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (880, 987.8, 1108.7, 1318.5, 1480, 1760)[i % 6]
        bell = (np.sin(2 * np.pi * f * uu) + 0.25 * np.sin(2 * np.pi * f * 3.01 * uu)) * np.exp(-uu * 2.6) * 0.02
        place(s, np.stack([bell, bell], 1).astype(np.float32), e + 0.1, 1.0, pan=(-0.4, 0.4)[i % 2])
        if i % 6 == 5:
            place(s, sfx("sparkle", 962 + i), st + 0.3, 0.12)
            place(s, sfx("drop", 970 + i), st + 0.8, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Iftitah "Allaahumma Baa‘id" ❄️
Seri Dzikir Harian #96

{PH[0][0]} {PH[1][0]}، {PH[2][0]} {PH[3][0]}، {PH[4][0]} {PH[5][0]}

{PH[0][1]}, {PH[1][1]}. {PH[2][1]}, {PH[3][1]}. {PH[4][1]} {PH[5][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}, {PH[3][2]}. {PH[4][2]}, {PH[5][2]}."

📖 Dalil
Dari Abu Hurairah radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam biasa diam sejenak antara takbiratul ihram dan bacaan Al-Fatihah. Ketika ditanya, beliau menjawab bahwa beliau membaca doa ini. (HR. Bukhari no. 744, Muslim no. 598)

Dibaca setelah takbiratul ihram, sebelum Al-Fatihah. Satu doa, tiga permohonan: dijauhkan, dibersihkan, dan dicuci dari dosa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaiftitah #allahummabaaid #bacaanshalat #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 96", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Iftitah", "serif", 130, INK, weight=600), W / 2, 350)
    paste(im, text_img("Allaahumma baa‘id…", "hand", 70, ACC), W / 2, 490)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
