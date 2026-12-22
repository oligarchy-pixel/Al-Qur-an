"""21 · Doa sebelum tidur & bangun tidur (HR. Bukhari 6312, 6324). Gaya: jendela kamar, langit malam berganti fajar."""
from common import *

NAME = "21_doa_tidur_dan_bangun"
CREAM = (246, 238, 220); GOLD = (236, 196, 120); NAVY = (14, 16, 34)
PH_T = ("بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا", "Bismikallaahumma amuutu wa ahyaa", "Dengan nama-Mu ya Allah, aku mati dan aku hidup", 80)
PH_B = ("الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا وَإِلَيْهِ النُّشُورُ", "Alhamdulillaahil ladzii ahyaanaa ba‘da maa amaatanaa wa ilaihin nusyuur",
        "Segala puji bagi Allah yang telah menghidupkan kami setelah mematikan kami, dan kepada-Nya kami kembali", 60)
SEQ_T, t1 = seq(["tidur", "tidur"], 5.2, 2.6)
T_DAWN = (t1 + 0.2, t1 + 5.2)
SEQ_B, t2 = seq(["bangun", "bangun"], T_DAWN[1] + 0.6, 2.6)
T_FAD = (t2 + 0.2, t2 + 11.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
AX0, AX1, ATOP, ABOT = 170, 910, 300, 1300   # bukaan jendela
ACY = ATOP + (AX1 - AX0) / 2


def dawn_k(t):
    if FLAGS["cover"]: return 0.0
    return ease(lin(t, *T_DAWN))


_c = {}
def assets():
    if _c: return _c
    _c["night"] = vgrad(W, H, [(0, (6, 8, 26)), (0.45, (16, 22, 58)), (0.7, (34, 36, 82)), (1, (52, 44, 92))])
    _c["dawn"] = vgrad(W, H, [(0, (58, 92, 158)), (0.42, (150, 150, 190)), (0.62, (246, 172, 128)), (0.75, (255, 212, 150)), (1, (255, 226, 170))])
    rng = np.random.default_rng(21)
    _c["stars"] = [(rng.uniform(AX0, AX1), rng.uniform(ATOP, 1080), rng.uniform(0.8, 2.6), rng.uniform(0, 6.28), rng.uniform(0.6, 1.6)) for _ in range(90)]
    # bulan sabit
    S = 4; R = 70
    m = Image.new("L", (R * 2 * S, R * 2 * S), 0); d = ImageDraw.Draw(m)
    d.ellipse((0, 0, R * 2 * S - 1, R * 2 * S - 1), fill=255)
    d.ellipse((int(R * 0.55 * S), -int(R * 0.15 * S), int(R * 2.45 * S), int(R * 1.75 * S)), fill=0)
    m = m.resize((R * 2, R * 2), Image.LANCZOS)
    moon = Image.new("RGBA", m.size, (250, 238, 200, 0)); moon.putalpha(m)
    _c["moon"] = moon
    # siluet kota + kubah + menara
    sk = Image.new("L", (W * 2, H * 2), 0); d = ImageDraw.Draw(sk)
    base = 1180
    for x0, w_, h_ in [(140, 120, 70), (250, 90, 110), (330, 150, 60), (600, 120, 90), (700, 160, 50), (840, 110, 120)]:
        d.rectangle((x0 * 2, (base - h_) * 2, (x0 + w_) * 2, H * 2), fill=255)
    d.ellipse((430 * 2, (base - 170) * 2, 630 * 2, (base - 30) * 2), fill=255)
    d.rectangle((430 * 2, (base - 100) * 2, 630 * 2, H * 2), fill=255)
    d.polygon([(530 * 2, (base - 215) * 2), (520 * 2, (base - 168) * 2), (540 * 2, (base - 168) * 2)], fill=255)
    for mx in (380, 680):
        d.rectangle(((mx - 12) * 2, (base - 290) * 2, (mx + 12) * 2, H * 2), fill=255)
        d.rectangle(((mx - 20) * 2, (base - 230) * 2, (mx + 20) * 2, (base - 220) * 2), fill=255)
        d.polygon([((mx - 12) * 2, (base - 290) * 2), ((mx + 12) * 2, (base - 290) * 2), (mx * 2, (base - 340) * 2)], fill=255)
    _c["sky_mask"] = sk.resize((W, H), Image.LANCZOS)
    # jendela-jendela kota yang menyala
    _c["lights"] = [(rng.uniform(150, 940), rng.uniform(base - 60, 1290)) for _ in range(26)]
    # dinding kamar dengan bukaan lengkung
    hole = Image.new("L", (W * 2, H * 2), 0); d = ImageDraw.Draw(hole)
    r = (AX1 - AX0)
    d.ellipse((AX0 * 2, ATOP * 2, AX1 * 2, ATOP * 2 + r * 2), fill=255)
    d.rectangle((AX0 * 2, int(ACY * 2), AX1 * 2, ABOT * 2), fill=255)
    hole = hole.resize((W, H), Image.LANCZOS)
    n = value_noise(W, H, 180, 4, seed=5)
    wall = np.zeros((H, W, 4), np.float32)
    yy = np.linspace(0, 1, H)[:, None]
    for ch, v in enumerate((30, 26, 40)):
        wall[..., ch] = v * (0.85 + 0.3 * n) * (1.05 - 0.25 * yy)
    wall[..., 3] = 255 - np.asarray(hole, np.float32)
    _c["wall"] = Image.fromarray(wall.clip(0, 255).astype(np.uint8))
    # kusen + kisi kaca
    fr = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    FC = (70, 56, 46, 255)
    d.arc((AX0 * 2, ATOP * 2, AX1 * 2, ATOP * 2 + r * 2), 180, 360, fill=FC, width=28)
    d.line((AX0 * 2 + 14, int(ACY * 2), AX0 * 2 + 14, ABOT * 2), fill=FC, width=28)
    d.line((AX1 * 2 - 14, int(ACY * 2), AX1 * 2 - 14, ABOT * 2), fill=FC, width=28)
    d.line((W, ATOP * 2, W, ABOT * 2), fill=FC, width=14)
    for yv in (int(ACY * 2), 1640, 2200):
        d.line((AX0 * 2, yv, AX1 * 2, yv), fill=FC, width=10)
    d.rounded_rectangle(((AX0 - 40) * 2, (ABOT - 4) * 2, (AX1 + 40) * 2, (ABOT + 34) * 2), 10, fill=(92, 74, 60, 255))
    d.rectangle(((AX0 - 40) * 2, (ABOT + 30) * 2, (AX1 + 40) * 2, (ABOT + 40) * 2), fill=(40, 32, 30, 255))
    _c["frame"] = fr.resize((W, H), Image.LANCZOS)
    return _c


def frame(t):
    A = assets()
    k = dawn_k(t)
    sky = Image.blend(A["night"], A["dawn"], k) if 0 < k < 1 else (A["dawn"] if k >= 1 else A["night"]).copy()
    sky = sky.copy()
    d = ImageDraw.Draw(sky, "RGBA")
    # bintang
    sa = 1 - k
    if sa > 0:
        for x, y, r, ph, sp in A["stars"]:
            v = 0.55 + 0.45 * math.sin(t * sp + ph)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, int(220 * v * sa)))
    # matahari terbit
    if k > 0:
        sy = 1250 - 330 * k
        paste(sky, radial_glow(420, (255, 214, 150, 170), 1.5), W / 2 + 120, sy, k)
        paste(sky, radial_glow(90, (255, 246, 214, 255), 0.6), W / 2 + 120, sy, k)
    # bulan
    if k < 1:
        my = 560 + 260 * k + 6 * math.sin(t * 0.3)
        paste(sky, radial_glow(220, (200, 210, 255, 60), 1.8), 330 + 30 * k, my, 1 - k)
        paste(sky, A["moon"], 330 + 30 * k, my, 1 - k)
    # awan tipis bergerak
    for i in range(3):
        cx = (t * (10 + 4 * i) + i * 380) % 1300 - 110
        cy = 520 + i * 170
        col = mix((90, 96, 150), (255, 220, 200), k)
        paste(sky, radial_glow(150, col + (60,), 1.2), cx, cy, 1, 1.0)
        paste(sky, radial_glow(110, col + (50,), 1.2), cx + 120, cy + 16, 1)
    # siluet kota
    scol = mix((10, 10, 24), (70, 50, 80), k)
    city = Image.new("RGBA", (W, H), scol + (0,)); city.putalpha(A["sky_mask"])
    sky.alpha_composite(city)
    d = ImageDraw.Draw(sky, "RGBA")
    la = 1 - 0.7 * k
    for j, (x, y) in enumerate(A["lights"]):
        on = 0.6 + 0.4 * math.sin(t * 0.7 + j)
        d.rectangle((x - 4, y - 5, x + 4, y + 5), fill=(255, 210, 130, int(170 * on * la)))
    c = sky
    c.alpha_composite(A["wall"])
    # cahaya jendela jatuh ke dinding saat fajar
    if k > 0:
        paste(c, radial_glow(560, (255, 200, 140, 60), 1.6), W / 2, 1300, k)
    c.alpha_composite(A["frame"])

    card_intro(c, t, 21, "Doa Tidur & Bangun Tidur", "Menutup dan membuka hari dengan nama Allah", CREAM, GOLD, y=1560)
    if not FLAGS["cover"]:
        a = window(t, SEQ_T[0][0] - 0.6, t1 + 0.1, 0.5, 0.5)
        paste(c, text_img("SEBELUM TIDUR", "sans", 34, GOLD, weight=700, track=8), W / 2, 190, a)
        paste(c, text_img("berbaring miring ke kanan, tangan di bawah pipi", "sans", 28, CREAM, weight=400), W / 2, 240, a * 0.8)
        a = window(t, SEQ_B[0][0] - 0.6, t2 + 0.1, 0.5, 0.5)
        paste(c, text_img("SAAT BANGUN TIDUR", "sans", 34, GOLD, weight=700, track=8), W / 2, 190, a)
        paste(c, text_img("ucapan syukur pertama di pagi hari", "sans", 28, CREAM, weight=400), W / 2, 240, a * 0.8)
        show_seq(c, t, SEQ_T, [PH_T, PH_T], 1470, CREAM, GOLD, t1 + 0.1, shadow=3)
        show_seq(c, t, SEQ_B, [PH_B, PH_B], 1450, CREAM, GOLD, t2 + 0.1, shadow=3)
        for SQ in (SEQ_T, SEQ_B):
            for i, (s, e, _) in enumerate(SQ):
                if i == 1:
                    paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1365, window(t, s - 0.3, e + 1.2, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 300, W - 60, 1300), (10, 12, 30), 215)
    card_text(c, t, *T_FAD, "Apabila Nabi shallallahu ‘alaihi wa sallam hendak tidur, beliau membaca: “Bismikallaahumma amuutu wa ahyaa.” Dan apabila bangun, beliau membaca: “Alhamdulillaahil ladzii ahyaanaa ba‘da maa amaatanaa wa ilaihin nusyuur.”",
              "HR. BUKHARI NO. 6312, 6324", CREAM, GOLD, y=820, size=42, label="DALIL", says="Hudzaifah radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=600)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 2500, 7000, seed=211, lfo=0.3, depth=0.6) * 0.012 + noise_bed(DUR, 80, 400, seed=212, lfo=0.05) * 0.03
    # jangkrik malam (memudar saat fajar)
    n = len(x); tt = np.arange(n) / SR
    cr = np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 28 * tt) > 0.6) * (np.sin(2 * np.pi * 0.7 * tt) > 0.2)
    kk = np.clip(1 - (tt - T_DAWN[0]) / (T_DAWN[1] - T_DAWN[0]), 0, 1)
    x += np.stack([cr, np.roll(cr, 900)], 1).astype(np.float32) * (kk * 0.006)[:, None]
    # burung pagi
    s = np.zeros_like(x)
    rng = np.random.default_rng(3)
    for j in range(14):
        t0 = T_DAWN[0] + 1.5 + j * rng.uniform(1.6, 3.2)
        if t0 > DUR - 2: break
        m = int(0.18 * SR); u = np.arange(m) / SR
        f = 2600 + 1400 * np.sin(np.pi * u / u[-1]) + rng.uniform(-300, 300)
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / u[-1]) ** 2
        place(s, np.stack([ch, ch], 1).astype(np.float32), t0, 0.08, pan=rng.uniform(-0.6, 0.6))
    place(s, sfx("whoosh", 2), T_DAWN[0], 0.12)
    place(s, sfx("sparkle", 4), T_DAWN[1] - 0.6, 0.2)
    ev = [(st, nm) for st, e, nm in SEQ_T + SEQ_B]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Sebelum Tidur & Bangun Tidur 🌙☀️
Seri Dzikir Harian #21

Sebelum tidur:
{PH_T[0]}
{PH_T[1]}
Artinya: "{PH_T[2]}."

Saat bangun tidur:
{PH_B[0]}
{PH_B[1]}
Artinya: "{PH_B[2]}."

📖 Dalil
Hudzaifah radhiyallahu 'anhu berkata: Apabila Nabi shallallahu 'alaihi wa sallam hendak tidur, beliau membaca: "Bismikallaahumma amuutu wa ahyaa." Dan apabila bangun, beliau membaca: "Alhamdulillaahil ladzii ahyaanaa ba'da maa amaatanaa wa ilaihin nusyuur." (HR. Bukhari no. 6312, 6324)

Tidur adalah "kematian kecil". Tutup hari dengan nama Allah, buka pagi dengan memuji-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doatidur #doabangtidur #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((300, W, 4), np.uint8); a[..., :3] = (6, 8, 26)
    a[..., 3] = np.linspace(230, 0, 300)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 21", "sans", 32, GOLD, weight=700, track=7), W / 2, 120)
    paste(im, text_img("بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا", "amiri_b", 78, CREAM, shadow=6), W / 2, 1440)
    paste(im, text_img("Doa Tidur & Bangun Tidur", "serif", 86, CREAM, weight=600, shadow=6), W / 2, 1600)
    paste(im, text_img("sunnah yang sering terlupa", "sans", 38, GOLD, weight=500), W / 2, 1700)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 6.0, cover, DUR)
