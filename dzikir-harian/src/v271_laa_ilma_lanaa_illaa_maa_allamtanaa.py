"""271 · Ucapan para malaikat: “Subhaanaka laa ‘ilma lanaa illaa maa ‘allamtanaa, innaka antal ‘aliimul hakiim” (QS. Al-Baqarah: 32).
Gaya: laci katalog kartu perpustakaan dari kayu jati — laci-laci terbuka satu per satu, kartu indeks berisi nama-nama benda muncul, mengingatkan bahwa semua ilmu berasal dari Allah."""
from rich3 import *

NAME = "271_laa_ilma_lanaa_illaa_maa_allamtanaa"
INK = (246, 236, 216); ACC = (226, 178, 96); BG = (44, 30, 22)
PH = [("سُبْحَانَكَ لَا عِلْمَ لَنَا إِلَّا مَا عَلَّمْتَنَا", "Subhaanaka laa ‘ilma lanaa illaa maa ‘allamtanaa", "Mahasuci Engkau, tidak ada yang kami ketahui selain apa yang telah Engkau ajarkan kepada kami", 78),
      ("إِنَّكَ أَنْتَ الْعَلِيمُ الْحَكِيمُ", "innaka antal ‘aliimul hakiim", "Sesungguhnya Engkaulah Yang Maha Mengetahui, Maha Bijaksana", 96)]
REPS = 6
E = dict(no=271, title="Ilmu Hanya dari-Mu", sub="Jawaban para malaikat saat diuji nama-nama",
         story=[("Allah mengajarkan kepada Adam nama-nama benda seluruhnya,", "lalu memperlihatkannya kepada para malaikat."),
                ("“Sebutkan kepada-Ku nama-nama benda ini,", "jika kalian memang benar.”"),
                ("Para malaikat tidak mengaku tahu.", "Mereka menjawab dengan tasbih dan pengakuan yang jujur…")],
         words=[("سُبْحَانَكَ", "Mahasuci Engkau"), ("عِلْمَ", "pengetahuan"), ("عَلَّمْتَنَا", "Engkau ajarkan kami"),
                ("الْعَلِيمُ", "Yang Maha Mengetahui"), ("الْحَكِيمُ", "Yang Maha Bijaksana")],
         tips=["Katakan “aku tidak tahu” saat memang tidak tahu", "Setiap ilmu adalah titipan dari Allah",
               "Awali belajar dengan menyucikan Allah", "Ilmu yang benar melahirkan rendah hati",
               "Jangan malu mengakui keterbatasan", "Mintalah tambahan ilmu kepada Allah"],
         msg=("Laci demi laci terbuka", "tetapi setiap kartu ditulis oleh-Nya"),
         dalil="Allah Ta’ala berfirman: “Mereka menjawab: Mahasuci Engkau, tidak ada yang kami ketahui selain apa yang telah Engkau ajarkan kepada kami. Sesungguhnya Engkaulah Yang Maha Mengetahui, Maha Bijaksana.”",
         src="QS. AL-BAQARAH: 32", says="", dsize=46,
         virt=[("Barangsiapa menempuh suatu jalan untuk mencari ilmu, Allah akan mudahkan baginya jalan menuju surga.", "HR. MUSLIM NO. 2699"),
               ("Dan tidaklah kalian diberi pengetahuan melainkan sedikit.", "QS. AL-ISRA: 85")],
         when=[("SAAT DITANYA HAL YANG TAK DIKETAHUI", "Mengakui dengan jujur dan rendah hati"),
               ("SEBELUM BELAJAR", "Menyadari bahwa ilmu datang dari Allah"),
               ("SAAT MERASA PANDAI", "Mengembalikan pujian kepada Allah")],
         points=["Malaikat makhluk mulia, namun tidak malu berkata “kami tidak tahu”.",
                 "Jawaban mereka dimulai dengan tasbih: menyucikan Allah dari segala kekurangan.",
                 "Al-‘Aliim mengetahui segalanya, Al-Hakiim menempatkan ilmu pada tempatnya."],
         reflect="Kapan terakhir kali aku berani berkata “aku tidak tahu” dengan tenang?",
         panel=(38, 26, 18, 242), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
COLS, ROWS = 4, 5
CX0, CY0, DW, DH = 130, 850, 205, 150
LABELS = ["LANGIT", "BUMI", "AIR", "BINTANG", "GUNUNG", "BIJI", "ANGIN", "CAHAYA", "LAUT", "AWAN",
          "BURUNG", "POHON", "API", "BULAN", "SUNGAI", "BATU", "HUJAN", "BUAH", "MATAHARI", "TANAH"]
WOOD = (122, 74, 40); WOOD2 = (150, 96, 54); WOOD3 = (92, 54, 28)
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 30, 3, 2711)
    arr = np.array(BG)[None, None] * (0.85 + 0.3 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    g = value_noise(DW, DH, 6, 2, 2712)
    stripes = 0.9 + 0.1 * np.sin(np.arange(DW)[None, :] * 0.25 + g * 6)
    da = np.array(WOOD2)[None, None] * stripes[..., None]
    _c["front"] = Image.fromarray(np.clip(da, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def drawer(c, i, q, tt):
    col, row = i % COLS, i // COLS
    x0 = CX0 + col * (DW + 0); y0 = CY0 + row * (DH + 0)
    d = ImageDraw.Draw(c)
    d.rectangle((x0 + 8, y0 + 8, x0 + DW - 8, y0 + DH - 8), fill=(30, 18, 10))
    slide = int(46 * ease(q))
    if q > 0.05:
        # kartu indeks yang menyembul
        cy = y0 + 20 - int(70 * ease(clamp(q * 1.4 - 0.2)))
        d.rectangle((x0 + 30, cy, x0 + DW - 30, cy + 90), fill=(250, 244, 228), outline=(200, 186, 160))
        d.line([(x0 + 30, cy + 26), (x0 + DW - 30, cy + 26)], fill=(214, 120, 110), width=2)
        f = font("mono", 22)
        d.text((x0 + DW / 2, cy + 13), LABELS[i], font=f, fill=(70, 50, 36), anchor="mm")
        for k in range(2):
            d.line([(x0 + 44, cy + 46 + k * 18), (x0 + DW - 44 - k * 30, cy + 46 + k * 18)], fill=(170, 160, 150), width=2)
    c.alpha_composite(_c["front"], (x0, y0 + slide // 3))
    d = ImageDraw.Draw(c)
    yy = y0 + slide // 3
    d.rectangle((x0, yy, x0 + DW - 1, yy + DH - 1), outline=WOOD3, width=4)
    # tempat label & pegangan kuningan
    d.rectangle((x0 + 60, yy + 30, x0 + DW - 60, yy + 64), fill=(236, 226, 200), outline=(180, 140, 70), width=3)
    d.text((x0 + DW / 2, yy + 47), f"{i + 1:02d}", font=font("mono", 20), fill=(90, 60, 40), anchor="mm")
    d.rounded_rectangle((x0 + 70, yy + 92, x0 + DW - 70, yy + 112), 8, fill=(200, 156, 80), outline=(140, 100, 40), width=2)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    # badan lemari
    d.rectangle((CX0 - 34, CY0 - 40, CX0 + COLS * DW + 34, CY0 + ROWS * DH + 60), fill=WOOD3)
    d.rectangle((CX0 - 20, CY0 - 26, CX0 + COLS * DW + 20, CY0 + ROWS * DH + 20), fill=WOOD)
    d.rectangle((CX0 - 50, CY0 - 66, CX0 + COLS * DW + 50, CY0 - 40), fill=WOOD2)
    order = [7, 2, 13, 0, 18, 5, 10, 15, 3, 8, 16, 1, 12, 19, 6, 11, 4, 17, 9, 14]
    opened = P * len(order) * 1.05
    qs = [0.0] * 20
    for k, i in enumerate(order): qs[i] = clamp(opened - k)
    for i in range(20): drawer(c, i, qs[i], tt)
    # lampu baca di atas lemari
    paste(c, radial_glow(320, (255, 214, 140, 90), 1.8), W / 2, CY0 - 120, 0.6 + 0.3 * math.sin(tt * 0.7) ** 2)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2710, ((73.4, 0.4), (110, 0.3), (146.8, 0.15), (220, 0.05)), ("paper", "tick"))


CAPTION = make_caption2(E, "🗂️", PH,
    "Mahasuci Engkau, tidak ada yang kami ketahui selain apa yang telah Engkau ajarkan kepada kami. Sesungguhnya Engkaulah Yang Maha Mengetahui, Maha Bijaksana.",
    "Allah Ta'ala berfirman: \"Mereka menjawab: Mahasuci Engkau, tidak ada yang kami ketahui selain apa yang telah Engkau ajarkan kepada kami. Sesungguhnya Engkaulah Yang Maha Mengetahui, Maha Bijaksana.\" (QS. Al-Baqarah: 32)",
    "#ilmu #rendahhati #ayatquran #malaikat #dzikirharian")


def cover(im):
    std_cover(im, BG, 271, "Ilmu Hanya", "dari-Mu", "subhaanaka laa ‘ilma lanaa", INK, ACC, 130, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
