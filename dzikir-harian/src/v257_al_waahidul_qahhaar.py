"""257 · Dzikir ketika berbalik dari tidur di malam hari: “Laa ilaaha illallaahul waahidul qahhaar, rabbus samaawaati wal ardhi wa maa bainahumal ‘aziizul ghaffaar” (HR. An-Nasa-i dalam ‘Amalul Yaum wal Lailah, Ibnu Hibban no. 5530, Al-Hakim; dishahihkan Al-Albani).
Gaya: aurora di atas tundra bersalju — tirai cahaya hijau-ungu bergelombang perlahan di langit kutub, salju putih kebiruan, satu pondok kecil menyala hangat; keheningan malam yang mengagungkan Yang Maha Esa."""
from rich3 import *

NAME = "257_al_waahidul_qahhaar"
INK = (236, 244, 248); ACC = (140, 236, 190); BG = (8, 16, 34)
PH = [("لَا إِلَٰهَ إِلَّا اللَّهُ الْوَاحِدُ الْقَهَّارُ", "Laa ilaaha illallaahul waahidul qahhaar", "Tiada ilah selain Allah, Yang Maha Esa, Yang Maha Perkasa", 92),
      ("رَبُّ السَّمَاوَاتِ وَالْأَرْضِ وَمَا بَيْنَهُمَا", "rabbus samaawaati wal ardhi wa maa bainahumaa", "Rabb langit dan bumi serta apa yang ada di antara keduanya", 86),
      ("الْعَزِيزُ الْغَفَّارُ", "al-‘aziizul ghaffaar", "Yang Mahamulia lagi Maha Pengampun", 116)]
REPS = 4
E = dict(no=257, title="Yang Esa, Yang Maha Perkasa", sub="Dzikir saat berbalik dari tidur di malam hari",
         story=[("Di tengah malam, saat tubuh berbalik dalam tidur,", "Rasulullah shallallahu ‘alaihi wa sallam berdzikir…"),
                ("Bukan keluhan, bukan gelisah —", "melainkan pengagungan kepada Rabb langit dan bumi."),
                ("Sejenak terjaga pun menjadi ibadah,", "lalu kembali tidur dalam ketenangan tauhid.")],
         words=[("الْوَاحِدُ", "Yang Maha Esa"), ("الْقَهَّارُ", "Yang Maha Menundukkan"), ("مَا بَيْنَهُمَا", "apa yang di antara keduanya"),
                ("الْعَزِيزُ", "Yang Mahamulia, Perkasa"), ("الْغَفَّارُ", "Yang Maha Pengampun")],
         tips=["Biasakan lisan berdzikir saat terjaga", "Jadikan detik terbangun sebagai ibadah",
               "Tauhid adalah teman terbaik di malam sunyi", "Langit dan bumi tunduk kepada-Nya",
               "Kemuliaan-Nya disertai ampunan", "Kembali tidur dengan hati tenang"],
         msg=("Langit kutub menari dalam diam;", "semuanya bersaksi: Dialah Yang Maha Esa"),
         dalil="Dari ‘Aisyah radhiyallahu ‘anha: Rasulullah shallallahu ‘alaihi wa sallam apabila berbalik (dari tidurnya) di malam hari, beliau mengucapkan: “Laa ilaaha illallaahul waahidul qahhaar, rabbus samaawaati wal ardhi wa maa bainahumal ‘aziizul ghaffaar.”",
         src="HR. IBNU HIBBAN NO. 5530 · AL-HAKIM · DISHAHIHKAN AL-ALBANI", says="", dsize=42,
         virt=[("Katakanlah: Hanya saja aku seorang pemberi peringatan, dan tidak ada ilah selain Allah Yang Maha Esa lagi Maha Mengalahkan, Rabb langit dan bumi dan apa yang ada di antara keduanya, Yang Mahaperkasa lagi Maha Pengampun.", "QS. SHAD: 65–66"),
               ("Milik siapakah kerajaan pada hari ini? Milik Allah Yang Maha Esa lagi Maha Mengalahkan.", "QS. GHAFIR: 16")],
         when=[("SAAT BERBALIK DALAM TIDUR", "Sesuai sunnah Rasulullah"),
               ("SAAT TERJAGA DI MALAM HARI", "Mengisi kesadaran dengan tauhid"),
               ("SAAT MERASA LEMAH", "Mengingat keperkasaan Allah")],
         points=["Lafaz dzikir ini selaras dengan QS. Shad ayat 65–66.",
                 "Al-Qahhar: tak ada yang mampu menolak kehendak-Nya.",
                 "Al-‘Aziz disandingkan Al-Ghaffar: perkasa namun mengampuni."],
         reflect="Saat terbangun di malam hari, apa yang pertama kali kuingat — gawai, atau Allah?",
         panel=(10, 18, 36, 240), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
AW, AH = 270, 300  # resolusi rendah aurora lalu di-upscale (halus, tanpa flicker)
_c = {}


def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, BG + (255,)), (0.55, (14, 30, 60, 255)), (0.72, (30, 56, 90, 255)), (1, (30, 56, 90, 255))])
    d = ImageDraw.Draw(sky)
    rng = np.random.default_rng(2571)
    for _ in range(160):
        x, y, r = rng.uniform(0, W), rng.uniform(720, 1400), rng.uniform(0.8, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 246, 255, int(rng.uniform(120, 255))))
    _c["sky"] = sky
    snow = layer(); ds = ImageDraw.Draw(snow)
    ds.polygon([(0, 1460), (200, 1400), (420, 1440), (640, 1380), (860, 1430), (W, 1400), (W, H), (0, H)], fill=(214, 228, 244))
    ds.polygon([(0, 1560), (300, 1520), (560, 1570), (W, 1510), (W, H), (0, H)], fill=(232, 240, 250))
    for _ in range(26):
        x = rng.uniform(0, W); y = rng.uniform(1420, 1520); h = rng.uniform(40, 90)
        ds.polygon([(x, y - h), (x - h * 0.3, y), (x + h * 0.3, y)], fill=(24, 44, 56))
    _c["snow"] = snow
    yy, xx = np.mgrid[0:AH, 0:AW].astype(np.float32)
    _c["grid"] = (xx / AW, yy / AH)
    return _c


def aurora(t, P):
    X, Y = _c["grid"]
    out = np.zeros((AH, AW, 4), np.float32)
    for k, (col, ph, amp, base) in enumerate((((80, 240, 170), 0.0, 0.10, 0.40), ((150, 110, 230), 1.7, 0.08, 0.28), ((90, 220, 210), 3.1, 0.12, 0.52))):
        cy = base + amp * np.sin(X * 6.0 + t * 0.25 + ph) + 0.04 * np.sin(X * 15 + t * 0.4 + ph * 2)
        dy = Y - cy
        band = np.exp(-np.clip(dy, 0, None) * 9) * (dy > -0.01) * np.exp(-np.clip(-dy, 0, None) * 60)
        curtain = np.exp(-np.clip(-dy, 0, None) * 3.0) * (dy < 0) * 0.7
        strength = (band + curtain) * (0.55 + 0.45 * np.sin(X * 9 + t * 0.3 + ph) ** 2)
        a = strength * (0.35 + 0.65 * P)
        for ch in range(3): out[..., ch] += col[ch] * a
        out[..., 3] += a
    out[..., :3] /= np.maximum(out[..., 3:4], 1e-3)
    out[..., 3] = np.clip(out[..., 3], 0, 1) * 200
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").resize((W, int(W * AH / AW)), Image.BICUBIC)
    return im.filter(ImageFilter.GaussianBlur(6))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tt = 40 if cov else t
    au = aurora(tt, P)
    c.alpha_composite(au, (0, 640))
    c.alpha_composite(A["snow"])
    d = ImageDraw.Draw(c)
    # pondok kecil
    hx, hy = 740, 1500
    d.polygon([(hx - 60, hy), (hx + 60, hy), (hx + 60, hy - 60), (hx, hy - 110), (hx - 60, hy - 60)], fill=(70, 46, 36))
    d.polygon([(hx - 76, hy - 56), (hx, hy - 124), (hx + 76, hy - 56), (hx + 76, hy - 46), (hx, hy - 110), (hx - 76, hy - 46)], fill=(240, 246, 252))
    paste(c, radial_glow(70, (255, 190, 100, 160), 1.6), hx, hy - 34, 0.9); d = ImageDraw.Draw(c)
    d.rectangle((hx - 18, hy - 50, hx + 18, hy - 18), fill=(255, 210, 120))
    top = vgrad(W, 720, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2570, ((46.2, 0.4), (69.3, 0.3), (92.5, 0.2), (138.6, 0.06)), ("sparkle", "bead"), noise=(300, 1400, 0.004), rv=(2.6, 0.32))


CAPTION = make_caption2(E, "🌌", PH,
    "Tiada ilah selain Allah, Yang Maha Esa lagi Maha Perkasa, Rabb langit dan bumi serta apa yang ada di antara keduanya, Yang Mahamulia lagi Maha Pengampun.",
    "Dari 'Aisyah radhiyallahu 'anha: Rasulullah shallallahu 'alaihi wa sallam apabila berbalik (dari tidurnya) di malam hari, beliau mengucapkan: \"Laa ilaaha illallaahul waahidul qahhaar, rabbus samaawaati wal ardhi wa maa bainahumal 'aziizul ghaffaar.\" (HR. Ibnu Hibban no. 5530, Al-Hakim; dishahihkan Al-Albani)",
    "#dzikirmalam #tauhid #asmaulhusna #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 257, "Yang Esa, Yang", "Maha Perkasa", "laa ilaaha illallaahul waahidul qahhaar", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
