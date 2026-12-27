"""223 · Doa dengan nama Allah yang paling agung: “Allaahumma innii as-aluka bi anna lakal hamd, laa ilaaha illaa antal mannaan, badii‘us samaawaati wal ardh, yaa dzal jalaali wal ikraam, yaa hayyu yaa qayyuum” (HR. Abu Dawud no. 1495, An-Nasa’i no. 1300; shahih).
Gaya: kisi geometris emas di atas merah marun — bintang delapan sudut menyala dari pusat ke luar, gelombang demi gelombang."""
from common import *
from rich2 import *

NAME = "223_lakal_hamdu_al_mannaan"
INK = (246, 232, 214); ACC = (232, 184, 100); BG = (70, 20, 30)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ بِأَنَّ لَكَ الْحَمْدَ", "Allaahumma innii as-aluka bi anna lakal hamd", "Ya Allah, aku memohon kepada-Mu, karena sungguh segala puji hanya milik-Mu", 84),
      ("لَا إِلَٰهَ إِلَّا أَنْتَ الْمَنَّانُ، بَدِيعُ السَّمَاوَاتِ وَالْأَرْضِ", "laa ilaaha illaa antal mannaan, badii‘us samaawaati wal ardh", "tiada tuhan selain Engkau, Yang Maha Pemberi karunia, Pencipta langit dan bumi", 64),
      ("يَا ذَا الْجَلَالِ وَالْإِكْرَامِ، يَا حَيُّ يَا قَيُّومُ", "yaa dzal jalaali wal ikraam, yaa hayyu yaa qayyuum", "wahai Pemilik keagungan dan kemuliaan, wahai Yang Mahahidup, wahai Yang Maha Berdiri sendiri", 72)]
REPS = 3
E = dict(no=223, title="Doa dengan Nama yang Paling Agung", sub="Rasulullah memuji doa seorang sahabat",
         story=[("Rasulullah duduk bersama Anas di masjid.", "Seorang laki-laki shalat, lalu berdoa…"),
                ("Ia memuji Allah dengan nama-nama-Nya yang mulia:", "Al-Mannaan, Badii‘, Dzal Jalaali wal Ikraam, Al-Hayy, Al-Qayyuum"),
                ("Rasulullah bersabda: “Ia telah berdoa dengan nama-Nya yang agung,", "yang jika diminta dengannya Dia memberi”")],
         words=[("الْحَمْدَ", "segala puji"), ("الْمَنَّانُ", "Maha Pemberi karunia"), ("بَدِيعُ", "Pencipta tanpa contoh"),
                ("الْجَلَالِ", "keagungan"), ("الْإِكْرَامِ", "kemuliaan"), ("الْقَيُّومُ", "Maha Berdiri sendiri")],
         tips=["Awali permintaan dengan pujian", "Semua karunia datang dari Al-Mannaan",
               "Dialah yang menciptakan tanpa contoh", "Agung sekaligus Maha Memuliakan",
               "Hidup-Nya sempurna, semua makhluk bergantung kepada-Nya", "Setelah memuji, sampaikan hajatmu"],
         msg=("Doa terbaik dibuka", "dengan mengenal siapa yang kau minta"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu: Ia sedang duduk bersama Rasulullah shallallahu ‘alaihi wa sallam, lalu seorang laki-laki shalat kemudian berdoa: “Allaahumma innii as-aluka bi anna lakal hamd, laa ilaaha illaa antal mannaan, badii‘us samaawaati wal ardh, yaa dzal jalaali wal ikraam, yaa hayyu yaa qayyuum.” Maka Nabi bersabda: “Sungguh ia telah berdoa kepada Allah dengan nama-Nya yang agung, yang jika diseru dengannya Dia mengabulkan, dan jika diminta dengannya Dia memberi.”",
         src="HR. ABU DAWUD NO. 1495 · AN-NASA’I NO. 1300", says="", dsize=34,
         virt=[("Disebut Rasulullah sebagai doa dengan nama Allah yang paling agung.", "HR. ABU DAWUD NO. 1495"),
               ("Allah memiliki nama-nama yang terbaik, maka berdoalah dengannya.", "QS. AL-A‘RAF: 180")],
         when=[("SETELAH SHALAT", "Sebelum menyampaikan hajat"),
               ("SAAT HAJAT BESAR", "Pembuka doa untuk urusan penting"),
               ("DALAM SUJUD & MALAM", "Waktu-waktu yang mustajab")],
         points=["Adab berdoa: puji Allah sebelum meminta.",
                 "Mengenal nama-nama Allah menambah keyakinan saat berdoa.",
                 "Hidup kita sepenuhnya bergantung kepada Al-Qayyuum."],
         reflect="Seberapa sering aku memuji Allah sebelum menyampaikan permintaanku?",
         panel=(60, 16, 26, 244), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY, S = 540, 1300, 120

_c = {}
def star8(cx, cy, r):
    pts = []
    for i in range(16):
        rr = r if i % 2 == 0 else r * 0.62
        a = math.pi * i / 8 + math.pi / 8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (64, 18, 28)), (1, (84, 24, 36))])
    tiles = []
    for gy in range(-5, 6):
        for gx in range(-5, 6):
            x, y = CX + gx * S, CY + gy * S
            if y < 780 or y > H + 60: continue
            tiles.append((math.hypot(gx, gy), x, y))
    tiles.sort()
    _c["tiles"] = tiles
    d = ImageDraw.Draw(bg)
    for _, x, y in tiles:
        d.polygon(star8(x, y, S * 0.52), outline=(130, 80, 60), width=2)
        d.rectangle((x + S / 2 - 8, y + S / 2 - 8, x + S / 2 + 8, y + S / 2 + 8), outline=(110, 60, 50), width=2)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tiles = A["tiles"]; maxd = tiles[-1][0]
    reach = (maxd + 1) * P
    d = ImageDraw.Draw(c)
    for dist, x, y in tiles:
        q = clamp(reach - dist)
        if q <= 0: break
        pul = 0.85 + 0.15 * math.sin(t * 1.5 - dist)
        col = mix((110, 50, 46), (236, 186, 100), q * pul)
        d.polygon(star8(x, y, S * 0.52), fill=col, outline=(250, 220, 150))
        d.polygon(star8(x, y, S * 0.26), fill=mix(col, (255, 240, 200), 0.5))
    paste(c, radial_glow(320, (255, 220, 150, 120), 2), CX, CY, 0.3 + 0.6 * P)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (400, 2000, 0.003), 2231)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 2232 + i), st + 0.2, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2260)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "✨", PH,
    "Ya Allah, aku memohon kepada-Mu, karena sungguh segala puji hanya milik-Mu, tiada tuhan selain Engkau, Yang Maha Pemberi karunia, Pencipta langit dan bumi. Wahai Pemilik keagungan dan kemuliaan, wahai Yang Mahahidup, wahai Yang Maha Berdiri sendiri.",
    "Dari Anas bin Malik radhiyallahu 'anhu: seorang laki-laki shalat lalu berdoa dengan doa ini. Maka Nabi shallallahu 'alaihi wa sallam bersabda: \"Sungguh ia telah berdoa kepada Allah dengan nama-Nya yang agung, yang jika diseru dengannya Dia mengabulkan, dan jika diminta dengannya Dia memberi.\" (HR. Abu Dawud no. 1495, An-Nasa'i no. 1300)",
    "#asmaulhusna #ismullahalazham #adabberdoa #doamustajab #dzikirharian")


def cover(im):
    std_cover(im, BG, 223, "Doa dengan Nama", "yang Paling Agung", "yaa dzal jalaali wal ikraam, yaa hayyu yaa qayyuum", INK, ACC, 116, 108)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
