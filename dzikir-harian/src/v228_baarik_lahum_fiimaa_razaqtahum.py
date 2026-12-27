"""228 · Doa untuk tuan rumah yang menjamu: “Allaahumma baarik lahum fiimaa razaqtahum, waghfir lahum warhamhum” (HR. Muslim no. 2042).
Gaya: meja makan keluarga dilihat dari atas (top-down) — piring-piring, roti, mangkuk kurma; lingkaran cahaya keberkahan menyebar dari tengah meja ke setiap kursi."""
from common import *
from rich2 import *

NAME = "228_baarik_lahum_fiimaa_razaqtahum"
INK = (56, 40, 32); ACC = (190, 110, 50); BG = (238, 224, 204)
PH = [("اللَّهُمَّ بَارِكْ لَهُمْ فِيمَا رَزَقْتَهُمْ", "Allaahumma baarik lahum fiimaa razaqtahum", "Ya Allah, berkahilah mereka pada rezeki yang Engkau berikan kepada mereka", 84),
      ("وَاغْفِرْ لَهُمْ وَارْحَمْهُمْ", "waghfir lahum warhamhum", "ampunilah mereka dan rahmatilah mereka", 100)]
REPS = 6
E = dict(no=228, title="Balasan Terbaik untuk Tuan Rumah", sub="Doa Rasulullah setelah dijamu makan",
         story=[("Rasulullah singgah di rumah Busr.", "Keluarga itu menghidangkan makanan dan kurma…"),
                ("Saat beliau hendak pergi, Busr memegang tali kendaraannya:", "“Doakanlah kami, wahai Rasulullah.”"),
                ("Beliau berdoa memohon tiga hal untuk mereka:", "keberkahan rezeki, ampunan, dan rahmat")],
         words=[("بَارِكْ", "berkahilah"), ("لَهُمْ", "untuk mereka"), ("رَزَقْتَهُمْ", "Engkau beri rezeki"),
                ("اغْفِرْ", "ampunilah"), ("ارْحَمْهُمْ", "rahmatilah mereka")],
         tips=["Balas kebaikan dengan doa", "Doakan berkah, bukan sekadar terima kasih",
               "Ampunan untuk mereka, juga untukku", "Rezeki tuan rumah semoga terus mengalir",
               "Hidangan sederhana pun layak didoakan", "Tamu yang mendoakan adalah tamu yang mulia"],
         msg=("Hidangan habis dalam sekejap,", "doa untuk penjamu tetap tinggal"),
         dalil="Dari ‘Abdullah bin Busr radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam singgah di rumah ayahku. Kami menghidangkan makanan dan kurma kepada beliau, lalu beliau makan. Ketika beliau hendak pergi, ayahku memegang tali kendaraannya dan berkata: “Doakanlah kami.” Maka beliau berdoa: “Allaahumma baarik lahum fiimaa razaqtahum, waghfir lahum warhamhum.”",
         src="HR. MUSLIM NO. 2042", says="", dsize=38,
         virt=[("Siapa yang berbuat baik kepadamu, balaslah; jika tak mampu, doakanlah dia.", "HR. ABU DAWUD NO. 1672"),
               ("Memuliakan tamu adalah tanda iman kepada Allah dan hari akhir.", "HR. AL-BUKHARI NO. 6018")],
         when=[("SETELAH DIJAMU", "Sebelum meninggalkan rumah tuan rumah"),
               ("SAAT DIBERI HADIAH", "Mendoakan orang yang memberi"),
               ("UNDANGAN & WALIMAH", "Mendoakan keluarga yang mengundang")],
         points=["Doa adalah hadiah terbaik dari seorang tamu.",
                 "Berkah lebih berharga daripada banyaknya rezeki.",
                 "Biasakan anak-anak mendoakan orang yang memberi."],
         reflect="Siapa orang terakhir yang menjamuku, dan sudahkah aku mendoakannya?",
         panel=(244, 234, 218, 248), dot_y=640, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
CX, CY = 540, 1290
SEATS = [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]

_c = {}
def plate(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 248, 242), outline=(220, 210, 196), width=3)
    d.ellipse((x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7), outline=(232, 224, 212), width=2)


def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), (200, 170, 136, 255)); d = ImageDraw.Draw(bg)
    for k in range(0, W, 120): d.line([(k, 760), (k, H)], fill=(186, 156, 122), width=3)
    # kursi
    for sx, sy in SEATS:
        x = CX + sx * 330; y = CY + sy * 290
        d.rounded_rectangle((x - 70 + sx * 30, y - 70, x + 70 + sx * 30, y + 70), 20, fill=(150, 100, 66))
    # meja
    d.rounded_rectangle((CX - 300, CY - 430, CX + 300, CY + 430), 40, fill=(176, 120, 76))
    d.rounded_rectangle((CX - 270, CY - 400, CX + 270, CY + 400), 30, fill=(240, 232, 214))
    for k in range(-3, 4): d.line([(CX - 270, CY + k * 110), (CX + 270, CY + k * 110)], fill=(230, 220, 200), width=2)
    for sx, sy in SEATS:
        plate(d, CX + sx * 180, CY + sy * 270, 62)
    # mangkuk kurma & roti
    d.ellipse((CX - 80, CY - 80, CX + 80, CY + 80), fill=(210, 150, 90), outline=(160, 100, 60), width=4)
    rng = np.random.default_rng(228)
    for _ in range(12):
        a, r = rng.uniform(0, 6.28), rng.uniform(0, 50)
        x, y = CX + r * math.cos(a), CY + r * math.sin(a)
        d.ellipse((x - 16, y - 10, x + 16, y + 10), fill=(110, 50, 30))
    for y in (CY - 180, CY + 170):
        d.rounded_rectangle((CX - 60, y - 26, CX + 60, y + 26), 26, fill=(214, 160, 96))
        for k in range(3): d.arc((CX - 40 + k * 26, y - 20, CX - 10 + k * 26, y + 20), 300, 60, fill=(236, 190, 120), width=4)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    # gelombang berkah dari tengah ke tiap kursi
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for k in range(3):
        ph = (t * 0.22 + k / 3) % 1
        rr = 80 + ph * 520
        ld.ellipse((CX - rr, CY - rr * 1.3, CX + rr, CY + rr * 1.3), outline=(240, 170, 70, int(200 * (1 - ph) * (0.3 + 0.7 * P))), width=4)
    c.alpha_composite(L)
    paste(c, radial_glow(170, (255, 190, 90, 220), 1.6), CX, CY, 0.4 + 0.6 * P)
    for j, (sx, sy) in enumerate(SEATS):
        q = clamp(P * 6.3 - j)
        if q > 0:
            paste(c, radial_glow(120, (255, 180, 70, 230), 1.6), CX + sx * 180, CY + sy * 270, q * (0.85 + 0.15 * math.sin(t * 2 + j)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (329.6, 0.05)), 0.010, (2000, 6000, 0.002), 2281)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle" if i % 2 else "bead", 2282 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2310)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🍽️", PH,
    "Ya Allah, berkahilah mereka pada rezeki yang Engkau berikan kepada mereka, ampunilah mereka dan rahmatilah mereka.",
    "Dari 'Abdullah bin Busr radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam singgah di rumah ayahku, lalu kami menghidangkan makanan dan kurma. Ketika beliau hendak pergi, ayahku berkata: \"Doakanlah kami.\" Maka beliau berdoa: \"Allaahumma baarik lahum fiimaa razaqtahum, waghfir lahum warhamhum.\" (HR. Muslim no. 2042)",
    "#doauntuktuanrumah #adabbertamu #doasetelahmakan #berkah #sunnahnabi")


def cover(im):
    std_cover(im, BG, 228, "Balasan Terbaik", "untuk Tuan Rumah", "allaahumma baarik lahum fiimaa razaqtahum", INK, ACC, 118, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
