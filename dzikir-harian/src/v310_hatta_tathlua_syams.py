"""310 · Kebiasaan Nabi: duduk di tempat shalat setelah Subuh hingga matahari terbit — “Kaana idzaa shallal fajra jalasa fii mushallaahu hattaa tathlu‘asy syamsu hasanaa” (HR. Muslim no. 670); keutamaan seperti pahala haji dan umrah (HR. Tirmidzi no. 586).
Gaya: tampak atas (top-down) lantai ubin geometris masjid — sajadah di tengah; berkas cahaya matahari dari jendela bergeser perlahan di atas ubin, sementara biji tasbih bergulir satu per satu."""
from rich3 import *

NAME = "310_hatta_tathlua_syams"
INK = (250, 244, 230); ACC = (232, 180, 90); BG = (40, 50, 62)
PH = [("جَلَسَ فِي مُصَلَّاهُ", "Jalasa fii mushallaahu", "Beliau duduk di tempat shalatnya", 130),
      ("حَتَّىٰ تَطْلُعَ الشَّمْسُ حَسَنًا", "hattaa tathlu‘asy syamsu hasanaa", "hingga matahari benar-benar terbit", 110)]
REPS = 7
E = dict(no=310, title="Duduk Hingga Mentari Terbit", sub="Pagi Rasulullah setelah Subuh",
         story=[("Setelah shalat Subuh, Nabi shallallahu ‘alaihi wa sallam", "tidak langsung beranjak."),
                ("Beliau duduk di tempat shalatnya, berdzikir,", "hingga matahari benar-benar terbit."),
                ("Para sahabat duduk di sekitarnya, berbincang tentang", "masa jahiliyah, lalu tertawa, dan beliau tersenyum.")],
         words=[("جَلَسَ", "beliau duduk"), ("مُصَلَّاهُ", "tempat shalatnya"), ("حَتَّىٰ", "hingga"),
                ("تَطْلُعَ", "terbit"), ("حَسَنًا", "dengan sempurna")],
         tips=["Tetap duduk setelah salam Subuh", "Isi dengan dzikir pagi dan tilawah",
               "Hindari obrolan yang melalaikan", "Tunggu sekitar 15 menit setelah terbit",
               "Tutup dengan dua rakaat (syuruq/isyraq)", "Mulai hari dengan Allah, sebelum dunia"],
         msg=("Cahaya bergeser di atas ubin", "pagi yang dimulai dengan dzikir"),
         dalil="Dari Jabir bin Samurah radhiyallahu ‘anhu: “Nabi shallallahu ‘alaihi wa sallam apabila selesai shalat Subuh, beliau duduk di tempat shalatnya hingga matahari terbit dengan sempurna.”",
         src="HR. MUSLIM NO. 670", says="", dsize=44,
         virt=[("Siapa shalat Subuh berjamaah, lalu duduk berdzikir hingga matahari terbit, kemudian shalat dua rakaat, ia mendapat pahala seperti haji dan umrah, sempurna, sempurna, sempurna.", "HR. TIRMIDZI NO. 586"),
               ("Ya Allah, berkahilah umatku pada waktu paginya.", "HR. ABU DAWUD NO. 2606")],
         when=[("SETELAH SUBUH", "Tetap di tempat shalat"),
               ("SAMPAI TERBIT", "Sekitar 15–20 menit setelah syuruq"),
               ("DUA RAKAAT", "Shalat isyraq sebagai penutup")],
         points=["Pagi Nabi dimulai dengan dzikir, bukan kesibukan.",
                 "Duduk hingga terbit lalu dua rakaat berpahala haji dan umrah.",
                 "Waktu pagi adalah waktu yang diberkahi."],
         reflect="Bisakah aku memberi pagi esok lima belas menit lebih lama untuk Allah?",
         panel=(46, 56, 70, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def tile(s):
    im = Image.new("RGBA", (s, s), (226, 220, 204, 255)); d = ImageDraw.Draw(im)
    c = s / 2
    # bintang delapan
    pts = []
    for k in range(16):
        a = k * math.pi / 8; r = s * 0.42 if k % 2 == 0 else s * 0.24
        pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=(40, 90, 120, 255))
    pts2 = [(c + s * 0.16 * math.cos(k * math.pi / 4), c + s * 0.16 * math.sin(k * math.pi / 4)) for k in range(8)]
    d.polygon(pts2, fill=(226, 220, 204, 255))
    for (x, y) in ((0, 0), (s, 0), (0, s), (s, s)):
        d.polygon([(x, y - s * 0.18), (x + s * 0.18, y), (x, y + s * 0.18), (x - s * 0.18, y)], fill=(180, 120, 60, 255))
    d.rectangle((0, 0, s - 1, s - 1), outline=(170, 160, 140, 255), width=2)
    return im


def assets():
    if _c: return _c
    s = 120
    tl = tile(s)
    floor = Image.new("RGBA", (W, H), BG + (255,))
    for y in range(760, H, s):
        for x in range(-20, W, s):
            floor.alpha_composite(tl, (x, y))
    d = ImageDraw.Draw(floor)
    # sajadah tampak atas
    x0, y0, x1, y1 = 330, 1020, 750, 1660
    d.rectangle((x0, y0, x1, y1), fill=(130, 30, 40))
    d.rectangle((x0 + 20, y0 + 20, x1 - 20, y1 - 20), outline=(220, 180, 100), width=6)
    d.rectangle((x0 + 40, y0 + 40, x1 - 40, y1 - 40), outline=(220, 180, 100), width=2)
    cx = (x0 + x1) / 2
    d.polygon([(x0 + 70, y0 + 260), (x0 + 70, y0 + 160), (cx, y0 + 70), (x1 - 70, y0 + 160), (x1 - 70, y0 + 260)], outline=(220, 180, 100), width=5)
    for k in range(12):
        d.line([(x0 + 8 + k * 35, y1), (x0 + 8 + k * 35, y1 + 22)], fill=(230, 210, 170), width=4)
    _c["floor"] = floor
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.6 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["floor"].copy()
    u = clamp(P)
    # bayangan gelap (sebelum terbit) memudar, berkas cahaya bergeser
    dark = Image.new("RGBA", (W, H), (10, 14, 30, int(150 * (1 - u))))
    c.alpha_composite(dark)
    l = layer(); d = ImageDraw.Draw(l)
    shift = -300 + 700 * u
    for k in range(3):
        bx = 120 + k * 300 + shift
        poly = [(bx, 780), (bx + 140, 780), (bx + 140 + 420, 1740), (bx + 420, 1740)]
        d.polygon(poly, fill=(255, 220, 150, int(110 * clamp(u * 1.6))))
    l = l.filter(ImageFilter.GaussianBlur(14))
    c.alpha_composite(l)
    # partikel debu dalam berkas cahaya
    rng = np.random.default_rng(3101)
    d = ImageDraw.Draw(c)
    for k in range(40):
        x = (rng.uniform(0, W) + tt * 6 * rng.uniform(0.3, 1)) % W; y = rng.uniform(820, 1700) + 10 * math.sin(tt * 0.6 + k)
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 240, 200, int(120 * u)))
    # untaian tasbih di atas sajadah (lingkaran 33)
    tx, ty, R = 540, 1360, 120
    cnt = int(tt * 0.9) % 33 if not cov else 20
    for k in range(33):
        a = -math.pi / 2 + k * 2 * math.pi / 33
        x, y = tx + R * math.cos(a), ty + R * 0.9 * math.sin(a)
        col = (240, 200, 120) if k <= cnt else (110, 70, 40)
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=col, outline=(60, 30, 20), width=2)
    d.polygon([(tx - 10, ty - R * 0.9 - 8), (tx + 10, ty - R * 0.9 - 8), (tx, ty - R * 0.9 - 50)], fill=(200, 150, 60))
    # jam terbit
    d.rounded_rectangle((W / 2 - 190, 935, W / 2 + 190, 995), 30, fill=(30, 36, 50, 220))
    d.text((W / 2, 965), ["Selepas Subuh", "Langit memerah", "Matahari terbit", "Waktu isyraq"][min(3, int(u * 4))], font=font("serif", 34, 700), fill=(255, 240, 210), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3100, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "🌅", PH,
    "Beliau duduk di tempat shalatnya hingga matahari benar-benar terbit.",
    "Jabir bin Samurah berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam idzaa shallal fajra jalasa fii mushallaahu hattaa tathlu'asy syamsu hasanaa.\" (HR. Muslim no. 670)",
    "#dzikirpagi #isyraq #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 310, "Duduk Hingga", "Mentari Terbit", "hattaa tathlu‘asy syamsu hasanaa", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
