"""190 · Doa jami‘ yang diajarkan kepada Aisyah: “Allaahumma innii as-aluka minal khairi kullih…” (HR. Ibnu Majah no. 3846; Ahmad; sahih). Gaya: jalan taman berperspektif menuju gerbang berlengkung di kejauhan — lentera di kiri-kanan jalan menyala satu per satu mengikuti tiap kalimat doa, gerbang bercahaya di akhir."""
from common import *
from rich import *

NAME = "190_doa_jami_aisyah"
INK = (250, 244, 232); ACC = (250, 206, 120); BG = (20, 30, 40)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنَ الْخَيْرِ كُلِّهِ عَاجِلِهِ وَآجِلِهِ", "Allaahumma innii as-aluka minal khairi kullihi ‘aajilihi wa aajilih", "Ya Allah, aku memohon kepada-Mu seluruh kebaikan, yang segera maupun yang tertunda", 66),
      ("مَا عَلِمْتُ مِنْهُ وَمَا لَمْ أَعْلَمْ", "maa ‘alimtu minhu wa maa lam a‘lam", "yang aku ketahui maupun yang tidak aku ketahui", 96),
      ("وَأَعُوذُ بِكَ مِنَ الشَّرِّ كُلِّهِ عَاجِلِهِ وَآجِلِهِ", "wa a‘uudzu bika minasy syarri kullihi ‘aajilihi wa aajilih", "Aku berlindung kepada-Mu dari seluruh keburukan, yang segera maupun yang tertunda", 72),
      ("مَا عَلِمْتُ مِنْهُ وَمَا لَمْ أَعْلَمْ", "maa ‘alimtu minhu wa maa lam a‘lam", "yang aku ketahui maupun yang tidak aku ketahui", 96),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْجَنَّةَ وَمَا قَرَّبَ إِلَيْهَا مِنْ قَوْلٍ أَوْ عَمَلٍ", "Allaahumma innii as-alukal jannata wa maa qarraba ilaihaa min qaulin au ‘amal", "Ya Allah, aku memohon surga kepada-Mu dan segala ucapan atau perbuatan yang mendekatkan kepadanya", 52),
      ("وَأَعُوذُ بِكَ مِنَ النَّارِ وَمَا قَرَّبَ إِلَيْهَا مِنْ قَوْلٍ أَوْ عَمَلٍ", "wa a‘uudzu bika minan naari wa maa qarraba ilaihaa min qaulin au ‘amal", "Aku berlindung kepada-Mu dari neraka dan segala ucapan atau perbuatan yang mendekatkan kepadanya", 54),
      ("وَأَسْأَلُكَ أَنْ تَجْعَلَ كُلَّ قَضَاءٍ قَضَيْتَهُ لِي خَيْرًا", "wa as-aluka an taj‘ala kulla qadhaa-in qadhaitahu lii khairaa", "Dan aku memohon agar Engkau jadikan setiap takdir yang Engkau tetapkan untukku sebagai kebaikan", 70)]
REPS = 1
E = dict(no=190, title="Doa yang Merangkum Segalanya", sub="Diajarkan Rasulullah kepada Aisyah",
         story=[("Aisyah ingin berdoa dengan doa terbaik,", "yang singkat namun mencakup semuanya…"),
                ("Rasulullah mengajarkan doa ini kepadanya,", "doa yang disebut “jawaami‘ul kalim”"),
                ("Meminta semua kebaikan — yang kita tahu", "maupun yang tidak pernah terbayang")],
         words=[("الْخَيْرِ كُلِّهِ", "seluruh kebaikan"), ("عَاجِلِهِ", "yang segera"), ("وَآجِلِهِ", "dan yang tertunda"),
                ("مَا قَرَّبَ إِلَيْهَا", "yang mendekatkan kepadanya"), ("قَضَاءٍ", "ketetapan / takdir"), ("خَيْرًا", "sebagai kebaikan")],
         points=["Doa lengkap untuk dunia dan akhirat — cocok dibaca setiap hari.",
                 "Mohon juga amal yang mendekatkan ke surga, bukan hanya surganya.",
                 "Minta agar setiap takdir menjadi baik: ridha dalam suka maupun duka."],
         msg=("Satu doa, satu jalan,", "menuju semua kebaikan"),
         dalil="Dari Aisyah radhiyallahu ‘anha bahwa Rasulullah shallallahu ‘alaihi wa sallam mengajarinya doa ini: “Allaahumma innii as-aluka minal khairi kullihi, ‘aajilihi wa aajilihi, maa ‘alimtu minhu wa maa lam a‘lam…” hingga akhir doa.",
         src="HR. IBNU MAJAH NO. 3846 · AHMAD · SAHIH", says="", panel=(14, 22, 30), dsize=42, dot_y=760)
SEQ, T = plan(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.6)
DUR = T["DUR"]
HZ, VX = 1040, 540

_c = {}
def proj(u, side):
    # u: 0 (dekat) .. 1 (jauh)
    z = 1 + u * 9  # kedalaman
    k = 1 / z
    y = HZ + (H - 40 - HZ) * (k - 0.1) / 0.9
    half = 18 + 400 * (k - 0.1) / 0.9
    return VX + side * half, y, (k - 0.1) / 0.9


def assets():
    if _c: return _c
    rng = np.random.default_rng(190)
    bg = vgrad(W, H, [(0, (10, 16, 32)), (0.5, (30, 44, 70)), (0.52, (50, 70, 70)), (1, (16, 28, 24))])
    d = ImageDraw.Draw(bg)
    for k in range(120):
        x, y = rng.uniform(0, W), rng.uniform(0, 900); r = rng.uniform(0.7, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, int(rng.uniform(90, 220))))
    # jalan
    L = [proj(u, -1)[:2] for u in np.linspace(0, 1, 40)]; R = [proj(u, 1)[:2] for u in np.linspace(1, 0, 40)]
    d.polygon(L + R, fill=(150, 130, 100))
    for u in np.linspace(0.02, 0.98, 30):
        xl, y, s = proj(u, -1); xr, _, _ = proj(u, 1)
        d.line([(xl, y), (xr, y)], fill=(130, 112, 86), width=max(1, int(3 * s)))
    # semak/pohon cemara di sisi
    for u in np.linspace(0.02, 0.95, 16):
        for side in (-1, 1):
            x, y, s = proj(u, side); x += side * (60 + 90 * s)
            h = 60 + 300 * s; w = 20 + 70 * s
            d.polygon([(x - w, y), (x + w, y), (x, y - h)], fill=(20, 50, 36))
    # gerbang
    gx, gy = VX, HZ - 4
    d.rectangle((gx - 70, gy - 150, gx + 70, gy), fill=(40, 40, 50))
    d.pieslice((gx - 70, gy - 220, gx + 70, gy - 80), 180, 360, fill=(40, 40, 50))
    _c["bg"] = bg
    _c["gm"] = (gx, gy)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    gx, gy = A["gm"]
    gl = 1.0 if cov else clamp((t - SEQ[-1][0]) / 3)
    paste(c, radial_glow(int(120 + 260 * gl), (255, 230, 170, int(80 + 170 * gl)), 1.6), gx, gy - 100)
    d = ImageDraw.Draw(c)
    d.rectangle((gx - 46, gy - 140, gx + 46, gy), fill=mix((60, 54, 50), (255, 236, 190), 0.3 + 0.7 * gl))
    d.pieslice((gx - 46, gy - 190, gx + 46, gy - 96), 180, 360, fill=mix((60, 54, 50), (255, 236, 190), 0.3 + 0.7 * gl))
    # lentera: 7 pasang
    n = len(SEQ)
    for i in range(n):
        u = 0.0 + i * 0.09
        on = 1.0 if cov else clamp((t - SEQ[i][0]) / 1.2)
        for side in (-1, 1):
            x, y, s = proj(u, side); x += side * (14 + 20 * s)
            ph = 140 * s + 20
            d.line([(x, y), (x, y - ph)], fill=(30, 26, 24), width=max(2, int(6 * s)))
            ly = y - ph - 14 * s
            if on > 0:
                paste(c, radial_glow(int(30 + 90 * s), (255, 210, 130, int(200 * on)), 1.8), x, ly)
            r = 6 + 16 * s
            d.rounded_rectangle((x - r * 0.7, ly - r, x + r * 0.7, ly + r), int(r * 0.3), fill=mix((60, 50, 40), (255, 226, 150), on), outline=(30, 26, 24), width=max(1, int(3 * s)))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (246.9, 0.08)), 0.011, (1500, 6000, 0.002), 1901)
    s = np.zeros_like(x); rng = np.random.default_rng(1902)
    for k in range(int(DUR / 3)):  # jangkrik
        st = rng.uniform(0, DUR - 1); a = int(st * SR); nn = int(0.3 * SR); uu = np.arange(nn) / SR
        ch = np.sin(2 * np.pi * 4200 * uu) * (np.sin(2 * np.pi * 30 * uu) > 0.3) * np.sin(np.pi * uu / uu[-1]) * 0.002
        if a + nn < len(s): s[a:a + nn, 0] += ch * 0.7; s[a:a + nn, 1] += ch
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1903 + i), st + 0.4, 0.08, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1980)
    return finish(x, s, SEQ)


CAPTION = make_caption(190, "Doa yang Merangkum Segala Kebaikan", "🏮", PH,
    "Ya Allah, aku memohon kepada-Mu seluruh kebaikan, yang segera maupun yang tertunda, yang aku ketahui maupun tidak. Aku berlindung kepada-Mu dari seluruh keburukan, yang segera maupun tertunda, yang aku ketahui maupun tidak. Ya Allah, aku memohon surga dan segala ucapan atau perbuatan yang mendekatkan kepadanya, dan berlindung dari neraka dan segala ucapan atau perbuatan yang mendekatkan kepadanya. Dan aku memohon agar Engkau jadikan setiap takdir yang Engkau tetapkan untukku sebagai kebaikan.",
    "Rasulullah shallallahu 'alaihi wa sallam mengajarkan doa ini kepada Aisyah radhiyallahu 'anha. (HR. Ibnu Majah no. 3846, Ahmad; dinilai sahih)",
    E["words"], E["points"], "#doajami #doaaisyah #doasehari #surga #takdirbaik")


def cover(im):
    std_cover(im, BG, 190, "Doa yang Merangkum", "Segala Kebaikan", "diajarkan Rasulullah kepada Aisyah", INK, ACC, 96, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
