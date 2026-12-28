"""276 · Syukur Nabi Ibrahim ‘alaihissalam: “Al-hamdu lillaahil ladzii wahaba lii ‘alal kibari Ismaa‘iila wa Ishaaq, inna rabbii lasamii‘ud du‘aa’” (QS. Ibrahim: 39).
Gaya: anyaman makramé — tali katun krem tergantung dari sebatang kayu, simpul demi simpul terikat membentuk pola belah ketupat, berakhir pada dua rumbai panjang di atas dinding terakota."""
from rich3 import *

NAME = "276_wahaba_lii_alal_kibar"
INK = (252, 240, 224); ACC = (250, 206, 150); BG = (168, 92, 64)
PH = [("الْحَمْدُ لِلّٰهِ الَّذِي وَهَبَ لِي عَلَى الْكِبَرِ", "Al-hamdu lillaahil ladzii wahaba lii ‘alal kibari", "Segala puji bagi Allah yang telah menganugerahkan kepadaku di hari tua", 76),
      ("إِسْمَاعِيلَ وَإِسْحَاقَ", "Ismaa‘iila wa Ishaaq", "Isma‘il dan Ishaq", 104),
      ("إِنَّ رَبِّي لَسَمِيعُ الدُّعَاءِ", "inna rabbii lasamii‘ud du‘aa’", "Sesungguhnya Rabbku benar-benar Maha Mendengar doa", 96)]
REPS = 4
E = dict(no=276, title="Doa yang Didengar di Usia Senja", sub="Syukur Nabi Ibrahim atas karunia anak",
         story=[("Bertahun-tahun Ibrahim berdoa:", "“Ya Rabbku, anugerahkan kepadaku anak yang shalih.”"),
                ("Usia telah lanjut, rambut telah memutih,", "namun ia tidak pernah berhenti berharap."),
                ("Allah mengaruniakan Isma‘il, lalu Ishaq.", "Ibrahim pun memuji Rabb yang mendengar doa…")],
         words=[("الْحَمْدُ", "segala puji"), ("وَهَبَ", "menganugerahkan"), ("الْكِبَرِ", "usia tua"),
                ("سَمِيعُ", "Maha Mendengar"), ("الدُّعَاءِ", "doa")],
         tips=["Jangan berhenti berdoa meski lama", "Tutup setiap karunia dengan pujian",
               "Anak adalah hibah, bukan hak", "Usia bukan penghalang bagi kehendak Allah",
               "Sebut nama orang yang kau syukuri dalam doa", "Yakini Allah mendengar setiap bisikan"],
         msg=("Simpul demi simpul doa terikat", "dan Allah menenunnya menjadi karunia"),
         dalil="Allah Ta’ala berfirman: “Segala puji bagi Allah yang telah menganugerahkan kepadaku di hari tuaku Isma‘il dan Ishaq. Sesungguhnya Rabbku benar-benar Maha Mendengar doa.”",
         src="QS. IBRAHIM: 39", says="", dsize=46,
         virt=[("Sesungguhnya jika kamu bersyukur, pasti Aku akan menambah (nikmat) kepadamu.", "QS. IBRAHIM: 7"),
               ("Doa salah seorang dari kalian akan dikabulkan selama ia tidak tergesa-gesa.", "HR. BUKHARI NO. 6340")],
         when=[("SAAT DOA TERKABUL", "Menutupnya dengan pujian kepada Allah"),
               ("SAAT DIKARUNIAI ANAK", "Menyadari ia adalah hibah dari Allah"),
               ("SAAT LAMA MENANTI", "Mengingat Ibrahim yang menunggu hingga tua")],
         points=["Ibrahim memulai dengan al-hamdu: syukur adalah adab menerima karunia.",
                 "Ia menyebut nama kedua anaknya satu per satu: syukur yang rinci.",
                 "As-Samii‘ mendengar doa, dan pendengaran-Nya berarti pengabulan."],
         reflect="Doa lama apa yang telah Allah kabulkan, dan sudahkah aku memuji-Nya secara khusus?",
         panel=(150, 80, 54, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
NC = 16; X0, X1 = 230, 850; YD = 880; ROWH = 46; NROW = 14
CORD = (246, 232, 206); CORD2 = (214, 196, 166)
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 2761)
    arr = np.array(BG)[None, None] * (0.9 + 0.18 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def knot(d, x, y, w):
    d.ellipse((x - w, y - 12, x + w, y + 12), fill=CORD, outline=CORD2, width=2)
    d.line([(x - w + 4, y), (x + w - 4, y)], fill=CORD2, width=2)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    sw = 4 * math.sin(tt * 0.6)
    sh = layer(); ds = ImageDraw.Draw(sh)
    art = layer(); d = ImageDraw.Draw(art)
    rows = P * NROW * 1.05
    xs = [X0 + (X1 - X0) * k / (NC - 1) for k in range(NC)]
    bottom = YD + 40 + NROW * ROWH
    # tali vertikal (memanjang sesuai progres)
    for k, x in enumerate(xs):
        yend = YD + 40 + rows * ROWH + 40
        xe = x + sw * (yend - YD) / 800
        ds.line([(x + 8, YD + 8), (xe + 8, yend + 8)], fill=(0, 0, 0, 60), width=7)
        d.line([(x, YD), (xe, yend)], fill=CORD, width=6)
    # simpul pola belah ketupat
    for r in range(NROW):
        q = clamp(rows - r)
        if q <= 0: break
        y = YD + 60 + r * ROWH
        mid = NROW / 2
        span = int(abs(r - mid))
        for k in range(r % 2, NC - 1, 2):
            dist = abs((k + 0.5) - (NC - 1) / 2)
            if dist < span * 1.1 - 1 or dist > 8 - (r % 3 == 0) * 2: continue
            x = (xs[k] + xs[k + 1]) / 2 + sw * (y - YD) / 800
            ds.ellipse((x - 22 * q + 6, y - 12 + 6, x + 22 * q + 6, y + 12 + 6), fill=(0, 0, 0, 70))
            knot(d, x, y, 22 * q)
    # rumbai di ujung
    if rows > NROW - 0.5:
        q = clamp((rows - NROW + 0.5) / 0.6)
        for side, cx in ((-1, W / 2 - 150), (1, W / 2 + 150)):
            cx += sw * 1.0
            for j in range(18):
                xx = cx - 40 + j * 4.7
                d.line([(xx, bottom), (xx + side * 4, bottom + 160 * q)], fill=CORD, width=3)
            d.rounded_rectangle((cx - 44, bottom - 14, cx + 44, bottom + 14), 8, fill=ACC)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    c.alpha_composite(sh); c.alpha_composite(art)
    d = ImageDraw.Draw(c)
    # batang kayu & tali gantung
    d.line([(X0 - 30, YD - 120), (W / 2, YD - 200), (X1 + 30, YD - 120)], fill=CORD, width=4)
    d.rounded_rectangle((X0 - 70, YD - 14, X1 + 70, YD + 14), 14, fill=(120, 80, 50), outline=(90, 58, 34), width=3)
    for k, x in enumerate(xs):
        d.ellipse((x - 9, YD - 10, x + 9, YD + 10), outline=CORD, width=4)
    paste(c, radial_glow(380, (255, 220, 170, 70), 1.5), W / 2, 1200, 0.5 + 0.4 * P)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2760, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("bead", "paper"))


CAPTION = make_caption2(E, "🪢", PH,
    "Segala puji bagi Allah yang telah menganugerahkan kepadaku di hari tua Isma'il dan Ishaq. Sesungguhnya Rabbku benar-benar Maha Mendengar doa.",
    "Allah Ta'ala berfirman: \"Segala puji bagi Allah yang telah menganugerahkan kepadaku di hari tuaku Isma'il dan Ishaq. Sesungguhnya Rabbku benar-benar Maha Mendengar doa.\" (QS. Ibrahim: 39)",
    "#nabiibrahim #syukur #doaanak #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 276, "Doa yang Didengar", "di Usia Senja", "wahaba lii ‘alal kibari", INK, ACC, 112, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
