"""61 · Doa setelah adzan (HR. Bukhari 614). Gaya: poster geometris Bauhaus — menara dari bentuk dasar, gelombang suara busur."""
from common import *

NAME = "61_doa_setelah_adzan"
CREAM = (240, 232, 214); RED = (214, 64, 46); BLUE = (34, 72, 140); YEL = (240, 184, 40); INK = (26, 26, 30)
PH = [("اللَّهُمَّ رَبَّ هَٰذِهِ الدَّعْوَةِ التَّامَّةِ، وَالصَّلَاةِ الْقَائِمَةِ", "Allaahumma rabba haadzihid da‘watit taammah, wash shalaatil qaa-imah",
       "Ya Allah, Rabb pemilik seruan yang sempurna ini dan shalat yang akan didirikan", 62),
      ("آتِ مُحَمَّدًا الْوَسِيلَةَ وَالْفَضِيلَةَ", "aati Muhammadanil wasiilata wal fadhiilah",
       "berikanlah kepada Nabi Muhammad al-wasilah dan keutamaan", 76),
      ("وَابْعَثْهُ مَقَامًا مَحْمُودًا الَّذِي وَعَدْتَهُ", "wab‘atshu maqaamam mahmuudanil ladzii wa‘adtah",
       "dan bangkitkanlah beliau di tempat terpuji yang telah Engkau janjikan", 72)]
T_CUE = (4.6, 9.2)
SEQ, t1 = seq(["adzan1", "adzan2", "adzan3"] * 2, 9.8, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MX = 540; BASE = 1700


def prog(t):
    """0..6 — berapa kalimat yang sudah mulai dibaca (pecahan halus)."""
    if FLAGS["cover"]: return 6.0
    return sum(ease(lin(t, s, s + 1.0)) for s, e, n in SEQ)


TILES = []
_r = np.random.default_rng(611)
for gy in range(8):
    for gx in range(6):
        TILES.append((gx, gy, int(_r.integers(0, 4)), [RED, BLUE, YEL, INK][int(_r.integers(0, 4))], float(_r.random())))


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), CREAM + (255,))
    tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tl)
    p = prog(t)
    # kisi ubin di latar: menyala bertahap
    S = 180; x0 = 0; y0 = 760
    for gx, gy, kind, col, rnd in TILES:
        on = clamp((p / 6) * 1.4 - rnd * 0.4 - (abs(gx - 2.5) / 6) * 0.3)
        if on <= 0: continue
        x, y = x0 + gx * S, y0 + gy * S
        a = int(255 * on)
        if kind == 0: d.pieslice((x - S, y, x + S, y + 2 * S), 270, 360, fill=col + (a,))
        elif kind == 1: d.ellipse((x + 30, y + 30, x + S - 30, y + S - 30), fill=col + (a,))
        elif kind == 2: d.polygon([(x, y + S), (x + S, y + S), (x, y)], fill=col + (a,))
        else: d.rectangle((x + 60, y, x + S - 60, y + S), fill=col + (a,))
    tl.putalpha(tl.getchannel("A").point(lambda v: int(v * 0.2)))
    c.alpha_composite(tl)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # garis horizon tebal
    d.rectangle((0, BASE, W, BASE + 18), fill=INK + (255,))
    d.rectangle((0, BASE + 18, W, H), fill=(226, 214, 190, 255))
    # gelombang suara: busur dari puncak menara
    top = (MX, 930)
    for i, (s, e, n) in enumerate(SEQ):
        if cov: break
        for k in range(3):
            age = t - s - k * 0.45
            if 0 < age < 3.2:
                r = 60 + age * 230; a = int(220 * (1 - age / 3.2))
                col = [RED, BLUE, YEL][i % 3]
                for sgn in (-1, 1):
                    st, en = (200, 250) if sgn < 0 else (290, 340)
                    d.arc((top[0] - r, top[1] - r, top[0] + r, top[1] + r), st, en, fill=col + (a,), width=16)
    if cov:
        for k, r in enumerate((160, 260, 360)):
            col = [RED, BLUE, YEL][k]
            d.arc((top[0] - r, top[1] - r, top[0] + r, top[1] + r), 200, 250, fill=col + (230,), width=16)
            d.arc((top[0] - r, top[1] - r, top[0] + r, top[1] + r), 290, 340, fill=col + (230,), width=16)
    # menara tersusun dari bentuk dasar (naik bertahap di awal)
    build = 1.0 if cov else ease(lin(t, 0.6, 3.6))
    parts = [  # (bentuk, kotak, warna, urutan)
        ("rect", (MX - 80, 1240, MX + 80, BASE), BLUE, 0),
        ("rect", (MX - 110, 1200, MX + 110, 1240), INK, 1),
        ("rect", (MX - 60, 1040, MX + 60, 1200), RED, 2),
        ("rect", (MX - 90, 1010, MX + 90, 1040), INK, 3),
        ("half", (MX - 60, 950, MX + 60, 1070), YEL, 4),
        ("rect", (MX - 6, 900, MX + 6, 960), INK, 5),
    ]
    for kind, (ax, ay, bx, by), col, k in parts:
        a = clamp(build * 6 - k)
        if a <= 0: continue
        dy = (1 - ease_out(a)) * 120
        if kind == "rect": d.rectangle((ax, ay - dy, bx, by - dy), fill=col + (int(255 * a),))
        else: d.pieslice((ax, ay - dy, bx, by - dy), 180, 360, fill=col + (int(255 * a),))
    # jendela menara
    if build > 0.5:
        for y in (1300, 1420, 1540):
            d.pieslice((MX - 22, y - 22, MX + 22, y + 22), 180, 360, fill=CREAM + (255,)); d.rectangle((MX - 22, y, MX + 22, y + 40), fill=CREAM + (255,))
    # bulatan matahari/bulan geometris
    sunk = (p / 6) if not cov else 1
    d.ellipse((800, 1180 - 140 * sunk, 960, 1340 - 140 * sunk), fill=RED + (255,))
    d.rectangle((120, 1520, 330, BASE), fill=INK + (255,)); d.pieslice((120, 1410, 330, 1630), 180, 360, fill=INK + (255,))
    d.rectangle((700, 1580, 1000, BASE), fill=BLUE + (255,)); d.polygon([(700, 1580), (850, 1500), (1000, 1580)], fill=YEL + (255,))
    c.alpha_composite(ov)
    # label sudut gaya poster
    paste(c, text_img("SETELAH ADZAN", "sans", 30, INK, weight=800, track=12), W / 2, 1790, 1)
    card_intro(c, t, 61, "Doa Setelah Adzan", "Doa yang menghadirkan syafaat Nabi", INK, RED, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat adzan selesai berkumandang,", "serif", 58, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("jangan lewatkan doa ini…", "hand", 58, RED), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, RED, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= SEQ[i][0] for i in range(6))
            counter_dots(c, (n - 1) % 3 + 1, 3, 680, RED)
            paste(c, text_img(f"BACAAN {1 if n <= 3 else 2} DARI 2", "sans", 24, INK, weight=700, track=6), W / 2, 725, 0.7)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Syafaat Rasulullah", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("menanti pembaca doa ini", "serif", 66, RED, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 244, 230), 248)
    card_text(c, t, *T_FAD, "“Barang siapa ketika mendengar adzan mengucapkan: Allaahumma rabba haadzihid da‘watit taammah… niscaya ia berhak mendapatkan syafaatku pada hari kiamat.”",
              "HR. BUKHARI NO. 614", INK, RED, y=880, size=48)
    card_outro(c, t, *T_OUT, INK, RED, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 120, 1600, seed=611, lfo=0.05, depth=0.25) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.35), (220, 0.25), (277.2, 0.1))) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for k in range(6): place(s, sfx("pop", 610 + k), 0.6 + k * 0.5, 0.12)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("drop", 615 + i), st, 0.12)
    place(s, sfx("sparkle", 619), T_MSG[0], 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Setelah Adzan 🕌
Seri Dzikir Harian #61

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa ketika mendengar adzan mengucapkan: Allaahumma rabba haadzihid da'watit taammah, wash shalaatil qaa-imah, aati Muhammadanil wasiilata wal fadhiilah, wab'atshu maqaamam mahmuudanil ladzii wa'adtah, niscaya ia berhak mendapatkan syafaatku pada hari kiamat." (HR. Bukhari no. 614)

Dibaca setelah menjawab adzan dan bershalawat kepada Nabi shallallahu 'alaihi wa sallam 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasetelahadzan #adzan #syafaat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 61", "sans", 32, RED, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Setelah", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Adzan", "serif", 124, INK, weight=600), W / 2, 468)
    paste(im, text_img("raih syafaat Rasulullah", "hand", 60, RED), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
