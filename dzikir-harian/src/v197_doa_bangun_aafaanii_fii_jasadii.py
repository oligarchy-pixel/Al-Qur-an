"""197 · Doa bangun tidur “Alhamdulillaahil ladzii ‘aafaanii fii jasadii” (HR. Tirmidzi no. 3401, hasan).
Gaya: jendela bundar pastel — langit fajar berangsur pagi, matahari terbit, burung beterbangan, tanaman di ambang jendela; tiga lambang (tubuh, ruh, dzikir) menyala satu per satu."""
from common import *
from rich2 import *

NAME = "197_doa_bangun_aafaanii_fii_jasadii"
INK = (54, 46, 60); ACC = (214, 98, 70); BG = (250, 236, 222)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي", "Alhamdulillaahil ladzii ‘aafaanii fii jasadii", "Segala puji bagi Allah yang telah menyehatkan tubuhku", 84),
      ("وَرَدَّ عَلَيَّ رُوحِي", "wa radda ‘alayya ruuhii", "dan mengembalikan ruhku kepadaku", 96),
      ("وَأَذِنَ لِي بِذِكْرِهِ", "wa adzina lii bidzikrih", "dan mengizinkanku untuk berdzikir kepada-Nya", 96)]
REPS = 3
E = dict(no=197, title="Bangun Tidur, Tiga Nikmat Sekaligus", sub="Tubuh yang sehat, ruh yang kembali, lisan yang berdzikir",
         story=[("Setiap malam, Allah menggenggam jiwa kita saat tidur,", "lalu mengembalikannya kepada siapa yang Dia kehendaki…"),
                ("Tidak semua orang yang tidur semalam", "diberi kesempatan untuk bangun pagi ini"),
                ("Maka Nabi mengajarkan kalimat pertama saat terjaga:", "tiga syukur dalam satu tarikan napas")],
         words=[("عَافَانِي", "menyehatkanku"), ("جَسَدِي", "tubuhku"), ("رَدَّ", "mengembalikan"),
                ("رُوحِي", "ruhku"), ("أَذِنَ", "mengizinkan"), ("بِذِكْرِهِ", "untuk mengingat-Nya")],
         tips=["Rasakan napasmu; ia nikmat yang dikembalikan pagi ini", "Gerakkan jemarimu; tubuh ini titipan yang dijaga Allah",
               "Banyak yang ingin bangun, tetapi tak lagi diberi izin", "Niatkan hari ini untuk lebih banyak mengingat-Nya"],
         msg=("Bangun pagi bukan hal biasa,", "ia izin dari Allah untuk beramal lagi"),
         dalil="“Apabila salah seorang di antara kalian bangun (dari tidurnya), hendaklah ia mengucapkan: ‘Alhamdulillaahil ladzii ‘aafaanii fii jasadii, wa radda ‘alayya ruuhii, wa adzina lii bidzikrih.’”",
         src="HR. TIRMIDZI NO. 3401 · HASAN", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", dsize=44,
         virt=[("Perintah langsung Rasulullah untuk diucapkan setiap kali bangun tidur.", "HR. TIRMIDZI NO. 3401"),
               ("Allah menggenggam jiwa saat tidur dan melepaskannya kembali — tanda bagi yang berpikir.", "QS. AZ-ZUMAR: 42")],
         when=[("SAAT TERJAGA", "Kalimat pertama sebelum beranjak dari kasur"),
               ("SETIAP TIDUR", "Baik tidur malam maupun tidur siang"),
               ("SESUDAHNYA", "Bersiwak, berwudhu, lalu sambut hari dengan ibadah")],
         points=["Kesehatan bukan milik kita, ia anugerah yang perlu disyukuri.",
                 "Setiap pagi adalah kesempatan baru untuk bertaubat.",
                 "Nikmat terbesar: diberi izin untuk mengingat Allah."],
         reflect="Untuk apa Allah memberiku satu hari lagi pagi ini?",
         panel=(252, 244, 236, 248), dot_y=700, tip_y=1738, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
WX, WY, WR = 540, 1190, 390

_c = {}
def assets():
    if _c: return _c
    _c["bg"] = vgrad(W, H, [(0, (250, 238, 226)), (1, (240, 222, 210))])
    a = np.asarray(vgrad(2 * WR, 2 * WR, [(0, (60, 70, 120)), (0.55, (200, 130, 150)), (0.8, (250, 190, 150)), (1, (250, 210, 170))]), np.float32)
    b = np.asarray(vgrad(2 * WR, 2 * WR, [(0, (120, 180, 230)), (0.6, (190, 225, 245)), (1, (250, 236, 200))]), np.float32)
    _c["sa"], _c["sb"] = a, b
    m = Image.new("L", (2 * WR, 2 * WR), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * WR - 1, 2 * WR - 1), fill=255)
    _c["mask"] = m
    hills = Image.new("RGBA", (2 * WR, 2 * WR), (0, 0, 0, 0)); hd = ImageDraw.Draw(hills)
    hd.polygon([(0, 560)] + [(x, 560 - 60 * math.sin(x / 130)) for x in range(0, 2 * WR + 1, 20)] + [(2 * WR, 2 * WR), (0, 2 * WR)], fill=(150, 170, 140))
    hd.polygon([(0, 640)] + [(x, 640 - 40 * math.sin(x / 90 + 2)) for x in range(0, 2 * WR + 1, 20)] + [(2 * WR, 2 * WR), (0, 2 * WR)], fill=(110, 140, 110))
    _c["hills"] = hills
    fr = Image.new("RGBA", (2 * WR + 80, 2 * WR + 80), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    fd.ellipse((0, 0, 2 * WR + 79, 2 * WR + 79), outline=(236, 214, 196), width=44)
    fd.ellipse((20, 20, 2 * WR + 59, 2 * WR + 59), outline=(200, 170, 150), width=6)
    fd.line([(WR + 40, 40), (WR + 40, 2 * WR + 40)], fill=(236, 214, 196), width=14)
    fd.line([(40, WR + 40), (2 * WR + 40, WR + 40)], fill=(236, 214, 196), width=14)
    _c["frame"] = fr
    sill = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); sd = ImageDraw.Draw(sill)
    B = 230
    for px, col, h, leaf in ((200, (196, 110, 90), 110, (90, 150, 100)), (880, (110, 130, 170), 90, (120, 170, 110))):
        sd.polygon([(px - 50, B - h * 0.55), (px + 50, B - h * 0.55), (px + 38, B), (px - 38, B)], fill=col)
        for k in range(7):
            an = -math.pi / 2 + (k - 3) * 0.38
            cx, cy = px + 75 * math.cos(an), B - h * 0.55 - 20 + 75 * math.sin(an)
            sd.ellipse((cx - 24, cy - 36, cx + 24, cy + 16), fill=leaf)
    sd.rounded_rectangle((60, B, 1020, B + 46), 16, fill=(224, 196, 176))
    _c["sill"] = sill
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    k = ease(clamp(P * 1.1)) if not cov else 0.75
    sky = Image.fromarray((A["sa"] * (1 - k) + A["sb"] * k).astype(np.uint8))
    sd = ImageDraw.Draw(sky)
    sy = 600 - 380 * k
    sun = radial_glow(200, (255, 240, 200, 180), 2)
    sky.alpha_composite(sun, (WR + 120 - 200, int(sy) - 200))
    sd.ellipse((WR + 120 - 60, sy - 60, WR + 120 + 60, sy + 60), fill=(255, 230, 170))
    sky.alpha_composite(A["hills"])
    # burung
    for i in range(5):
        bx = ((t * 40 + i * 170) % (2 * WR + 200)) - 100; by = 260 + 40 * math.sin(i * 1.7) + 10 * math.sin(t * 2 + i)
        fl = 14 * math.sin(t * 7 + i)
        sd.line([(bx - 18, by - fl), (bx, by), (bx + 18, by - fl)], fill=(70, 60, 80), width=4)
    win = Image.new("RGBA", (2 * WR, 2 * WR), (0, 0, 0, 0)); win.paste(sky, (0, 0), A["mask"])
    c.alpha_composite(win, (WX - WR, WY - WR))
    c.alpha_composite(A["frame"], (WX - WR - 40, WY - WR - 40))
    # cahaya pagi masuk
    paste(c, radial_glow(560, (255, 220, 170, 70), 2), WX + 100, WY - 100, k)
    c.alpha_composite(A["sill"], (0, WY + WR - 175))
    # tiga lambang menyala: tubuh, ruh, dzikir
    if not cov and SEQ[0][0] - 0.3 < t < T["T1"] + 0.1:
        nq = sum(t >= s for s, e, _ in SEQ)
        cur = (nq - 1) % 3
        labels = ["TUBUH", "RUH", "DZIKIR"]
        for i, lb in enumerate(labels):
            x = 300 + i * 240; y = 1792
            on = i == cur
            paste(c, text_img(lb, "sans", 24, ACC if on else INK, weight=700, track=4), x, y, 1.0 if on else 0.35)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((130.8, 0.4), (196, 0.3), (261.6, 0.2), (329.6, 0.08)), 0.010, (2000, 7000, 0.003), 1971)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 3 == 0 else "bead", 1972 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 1990)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌅", PH,
    "Segala puji bagi Allah yang telah menyehatkan tubuhku, mengembalikan ruhku kepadaku, dan mengizinkanku untuk berdzikir kepada-Nya.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Apabila salah seorang di antara kalian bangun (dari tidurnya), hendaklah ia mengucapkan: Alhamdulillaahil ladzii 'aafaanii fii jasadii, wa radda 'alayya ruuhii, wa adzina lii bidzikrih.\" (HR. Tirmidzi no. 3401, hasan)",
    "#doabanguntidur #dzikirpagi #syukur #sunnahpagi #alhamdulillah")


def cover(im):
    std_cover(im, BG, 197, "Bangun Tidur,", "Tiga Nikmat Sekaligus", "alhamdulillaahil ladzii ‘aafaanii fii jasadii", INK, ACC, 112, 96)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
