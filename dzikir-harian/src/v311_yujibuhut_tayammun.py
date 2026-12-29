"""311 · Kebiasaan Nabi: mendahulukan yang kanan — “Kaana yu‘jibuhut tayammunu fii tana‘‘ulihi wa tarajjulihi wa thuhuurihi wa fii sya’nihi kullih” (HR. Bukhari no. 168; Muslim no. 268).
Gaya: infografis flat modern — ikon-ikon sandal, sisir, wudhu, makan, pakaian, masuk masjid; setiap ikon muncul dengan panah ke kanan dan centang, membentuk diagram alur yang rapi."""
from rich3 import *

NAME = "311_yujibuhut_tayammun"
INK = (30, 40, 60); ACC = (40, 150, 130); BG = (240, 244, 246)
PH = [("كَانَ يُعْجِبُهُ التَّيَمُّنُ", "Kaana yu‘jibuhut tayammun", "Beliau menyukai mendahulukan yang kanan", 120),
      ("فِي تَنَعُّلِهِ وَتَرَجُّلِهِ وَطُهُورِهِ", "fii tana‘‘ulihi wa tarajjulihi wa thuhuurih", "saat memakai sandal, menyisir, dan bersuci", 92),
      ("وَفِي شَأْنِهِ كُلِّهِ", "wa fii sya’nihi kullih", "dan dalam seluruh urusannya", 120)]
REPS = 5
E = dict(no=311, title="Mendahulukan yang Kanan", sub="Kebiasaan kecil Rasulullah",
         story=[("Aisyah radhiyallahu ‘anha memperhatikan", "kebiasaan kecil Nabi shallallahu ‘alaihi wa sallam."),
                ("Saat memakai sandal, menyisir rambut, berwudhu,", "beliau selalu memulai dari kanan."),
                ("“Dan dalam seluruh urusannya,”", "kata Aisyah.")],
         words=[("يُعْجِبُهُ", "beliau menyukai"), ("التَّيَمُّنُ", "mendahulukan kanan"), ("تَنَعُّلِهِ", "memakai sandal"),
                ("تَرَجُّلِهِ", "menyisir rambut"), ("طُهُورِهِ", "bersucinya")],
         tips=["Sandal & sepatu: kanan dulu, lepas kiri dulu", "Wudhu: tangan & kaki kanan dulu",
               "Makan dan minum dengan tangan kanan", "Masuk masjid kaki kanan, keluar kaki kiri",
               "Masuk WC kaki kiri, keluar kaki kanan", "Memberi dan menerima dengan tangan kanan"],
         msg=("Kanan lebih dulu, dalam segala hal", "sunnah kecil yang mengisi seluruh hari"),
         dalil="Aisyah radhiyallahu ‘anha berkata: “Nabi shallallahu ‘alaihi wa sallam menyukai mendahulukan yang kanan saat memakai sandal, menyisir rambut, bersuci, dan dalam seluruh urusannya.”",
         src="HR. BUKHARI NO. 168 · MUSLIM NO. 268", says="", dsize=42,
         virt=[("Jika salah seorang dari kalian makan, hendaklah makan dengan tangan kanan, dan minum dengan tangan kanan.", "HR. MUSLIM NO. 2020"),
               ("Jika memakai sandal, mulailah dengan yang kanan; jika melepas, mulailah dengan yang kiri.", "HR. BUKHARI NO. 5856")],
         when=[("HAL-HAL YANG MULIA", "Kanan: wudhu, makan, berpakaian, masuk masjid"),
               ("KEBALIKANNYA", "Kiri: melepas, masuk WC, keluar masjid"),
               ("SEPANJANG HARI", "Puluhan kesempatan meneladani Nabi")],
         points=["Nabi menyukai kanan untuk hal-hal yang baik dan mulia.",
                 "Sunnah kecil ini bisa diamalkan puluhan kali sehari.",
                 "Mengikuti Nabi dalam hal kecil adalah tanda cinta."],
         reflect="Berapa kali hari ini aku sudah memulai dari kanan dengan niat mengikuti Nabi?",
         panel=(246, 248, 250, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
TEAL = (40, 150, 130); CORAL = (240, 110, 90); NAVY = (40, 60, 100); SUN = (250, 190, 70)
_c = {}


def icon(kind, s=120):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    if kind == "sandal":
        d.rounded_rectangle((c + 4, 14, c + 38, s - 14), 16, fill=TEAL); d.rounded_rectangle((c - 38, 14, c - 4, s - 14), 16, fill=(180, 200, 200))
        d.arc((c + 2, 30, c + 40, 64), 180, 360, fill=(255, 255, 255), width=5)
    elif kind == "comb":
        d.rounded_rectangle((16, 40, s - 16, 58), 6, fill=CORAL)
        for x in range(22, s - 18, 9): d.rectangle((x, 58, x + 4, 92), fill=CORAL)
    elif kind == "wudhu":
        d.polygon([(c, 14), (c + 32, 66), (c, s - 14), (c - 32, 66)], fill=(80, 170, 230))
        d.ellipse((c - 32, 48, c + 32, s - 14), fill=(80, 170, 230))
        d.ellipse((c - 16, 62, c - 4, 76), fill=(220, 240, 255))
    elif kind == "eat":
        d.ellipse((14, 30, s - 14, s - 14), fill=(250, 230, 200)); d.ellipse((30, 44, s - 30, s - 30), fill=SUN)
        d.line([(s - 10, 20), (s - 10, s - 10)], fill=NAVY, width=5)
    elif kind == "shirt":
        d.polygon([(30, 24), (c - 12, 18), (c, 30), (c + 12, 18), (s - 30, 24), (s - 10, 50), (s - 28, 58), (s - 28, s - 14), (28, s - 14), (28, 58), (10, 50)], fill=NAVY)
        d.polygon([(c, 30), (c + 12, 18), (s - 30, 24), (s - 10, 50), (s - 28, 58), (s - 28, s - 14), (c, s - 14)], fill=TEAL)
    elif kind == "mosque":
        d.rectangle((24, 60, s - 24, s - 14), fill=NAVY); d.pieslice((32, 26, s - 32, 94), 180, 360, fill=NAVY)
        d.rectangle((s - 22, 30, s - 12, s - 14), fill=NAVY); d.rounded_rectangle((c - 10, 78, c + 10, s - 14), 8, fill=SUN)
    return im


ITEMS = [("sandal", "Memakai sandal"), ("comb", "Menyisir rambut"), ("wudhu", "Berwudhu"),
         ("eat", "Makan & minum"), ("shirt", "Berpakaian"), ("mosque", "Masuk masjid")]


def assets():
    if _c: return _c
    _c["ic"] = [icon(k) for k, _ in ITEMS]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # kisi titik
    for y in range(800, 1740, 40):
        for x in range(40, W, 40): d.point((x, y), fill=(200, 210, 216))
    n = clamp(P / 0.85) * 6
    for k, ((kind, lab), ic) in enumerate(zip(ITEMS, A["ic"])):
        q = clamp(n - k)
        if q <= 0: continue
        y = 870 + k * 140
        x = 90 + 30 * (1 - ease(q))
        a = ease(q)
        d = ImageDraw.Draw(c)
        d.rounded_rectangle((x, y, x + 900, y + 118), 24, fill=(255, 255, 255, int(255 * a)), outline=(220, 228, 232, int(255 * a)), width=2)
        paste(c, ic.resize((92, 92)), x + 70, y + 59, a)
        d = ImageDraw.Draw(c)
        d.text((x + 140, y + 59), lab, font=font("sans", 36, 700), fill=INK + (int(255 * a),), anchor="lm")
        # tombol L / R
        prog_r = clamp((q - 0.3) / 0.4)
        for j, (tx, txt) in enumerate(((x + 640, "KIRI"), (x + 810, "KANAN"))):
            on = j == 1 and prog_r > 0
            col = TEAL if on else (226, 232, 236)
            d.rounded_rectangle((tx - 50, y + 32, tx + 50, y + 86), 27, fill=col + (int(255 * a),))
            d.text((tx, y + 59), txt, font=font("sans", 24, 800), fill=((255, 255, 255) if on else (150, 160, 170)) + (int(255 * a),), anchor="mm")
        if prog_r > 0:
            ax = x + 700 + 40 * ease(prog_r)
            d.line([(x + 696, y + 59), (ax - 4, y + 59)], fill=CORAL + (int(255 * prog_r),), width=6)
            d.polygon([(ax + 10, y + 59), (ax - 8, y + 47), (ax - 8, y + 71)], fill=CORAL + (int(255 * prog_r),))
            # centang
            if q >= 1:
                d.ellipse((x + 865, y - 12, x + 905, y + 28), fill=SUN)
                d.line([(x + 874, y + 8), (x + 883, y + 17), (x + 897, y)], fill=(255, 255, 255), width=5)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3110, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("pop", "tick"))


CAPTION = make_caption2(E, "👉", PH,
    "Beliau menyukai mendahulukan yang kanan saat memakai sandal, menyisir, bersuci, dan dalam seluruh urusannya.",
    "Aisyah radhiyallahu 'anha berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam yu'jibuhut tayammunu fii tana''ulihi wa tarajjulihi wa thuhuurihi wa fii sya'nihi kullih.\" (HR. Bukhari no. 168; Muslim no. 268)",
    "#sunnahkanan #adabislam #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 311, "Mendahulukan", "yang Kanan", "yu‘jibuhut tayammun", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
