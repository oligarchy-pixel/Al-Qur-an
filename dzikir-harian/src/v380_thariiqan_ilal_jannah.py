"""380 · Jalan ilmu menuju surga — “Man salaka thariiqan yaltamisu fiihi ‘ilman sahhalallaahu lahu thariiqan ilal jannah” (HR. Muslim no. 2699; Tirmidzi no. 2646).
Gaya: buku pop-up kertas — sebuah buku terbuka di atas meja; halaman-halaman kertas berdiri berlapis (bukit, pohon, rak buku kecil, menara masjid); sebuah jalan setapak kertas berkelok dari depan ke belakang, dan sebuah lentera kecil berjalan di atasnya; setiap kali lentera melewati batu pijakan berlabel ilmu, potongan kertas berikutnya berdiri, hingga gerbang taman kertas di ujung terbuka. Tanpa sosok manusia."""
from rich3 import *

NAME = "380_thariiqan_ilal_jannah"
INK = (52, 44, 40); ACC = (60, 130, 110); BG = (238, 232, 220)
PH = [("مَنْ سَلَكَ طَرِيقًا يَلْتَمِسُ فِيهِ عِلْمًا سَهَّلَ اللهُ لَهُ طَرِيقًا إِلَى الْجَنَّةِ", "Man salaka thariiqan yaltamisu fiihi ‘ilman sahhalallaahu lahu thariiqan ilal jannah", "Siapa menempuh jalan untuk mencari ilmu, Allah mudahkan baginya jalan menuju surga", 50)]
REPS = 7
E = dict(no=380, title="Jalan Ilmu Menuju Surga", sub="Setiap langkah belajar dimudahkan Allah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: siapa menempuh jalan mencari ilmu,", "Allah mudahkan baginya jalan menuju surga."),
                ("Jabir bin Abdillah radhiyallahu ‘anhu menempuh perjalanan sebulan", "ke Syam hanya untuk mendengar satu hadits."),
                ("Malaikat membentangkan sayapnya untuk penuntut ilmu,", "karena ridha dengan apa yang ia lakukan.")],
         words=[("سَلَكَ", "menempuh"), ("طَرِيقًا", "jalan"), ("يَلْتَمِسُ", "mencari"),
                ("عِلْمًا", "ilmu"), ("سَهَّلَ", "memudahkan")],
         tips=["Hadiri majelis ilmu secara rutin", "Baca satu halaman buku agama setiap hari",
               "Catat dan ulangi pelajaran", "Bertanya kepada yang lebih tahu",
               "Amalkan ilmu yang sudah dipelajari", "Luruskan niat belajar karena Allah"],
         msg=("Setiap langkah mencari ilmu", "membuka halaman menuju surga"),
         dalil="Allah Ta'ala berfirman: “Niscaya Allah akan mengangkat (derajat) orang-orang yang beriman di antaramu dan orang-orang yang diberi ilmu beberapa derajat.”",
         src="QS. AL-MUJADILAH: 11", says="", dsize=44,
         virt=[("Sesungguhnya para malaikat membentangkan sayap-sayapnya untuk penuntut ilmu karena ridha dengan apa yang ia lakukan.", "HR. ABU DAWUD NO. 3641"),
               ("Siapa yang Allah kehendaki kebaikan baginya, Allah pahamkan ia dalam urusan agama.", "HR. BUKHARI NO. 71")],
         when=[("PAGI HARI", "Waktu terbaik belajar"),
               ("DI MAJELIS", "Dengar dan catat"),
               ("SETELAH BELAJAR", "Amalkan")],
         points=["Mencari ilmu adalah jalan menuju surga.",
                 "Malaikat ridha kepada penuntut ilmu.",
                 "Pemahaman agama tanda kebaikan dari Allah."],
         reflect="Langkah ilmu apa yang akan kutempuh minggu ini?",
         panel=(244, 240, 230, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
# jalan: titik-titik dari depan (bawah) ke belakang (atas)
PATH = [(540, 1640), (380, 1560), (600, 1470), (760, 1390), (520, 1310), (360, 1240), (560, 1170), (700, 1110), (540, 1050)]
STONES = [(1, "membaca"), (3, "mencatat"), (5, "bertanya"), (7, "mengamalkan")]


def pop(d, kind, x, y, s, col):
    """potongan kertas berdiri, s=0..1 (tinggi)"""
    if s <= 0: return
    if kind == "tree":
        d.rectangle((x - 6, y - 60 * s, x + 6, y), fill=(140, 100, 70))
        d.ellipse((x - 46, y - 60 * s - 70 * s, x + 46, y - 60 * s + 10 * s), fill=col)
    elif kind == "hill":
        d.chord((x - 180, y - 160 * s, x + 180, y + 160 * s), 180, 360, fill=col)
    elif kind == "shelf":
        d.rectangle((x - 60, y - 110 * s, x + 60, y), fill=(170, 120, 80))
        for k in range(3):
            yy = y - 110 * s + (k + 0.2) * 36 * s
            for j in range(5):
                d.rectangle((x - 54 + j * 22, yy, x - 38 + j * 22, yy + 28 * s), fill=[(200, 80, 60), (60, 110, 160), (220, 180, 60), (70, 140, 100), (150, 90, 150)][(j + k) % 5])
    elif kind == "minaret":
        d.rectangle((x - 18, y - 200 * s, x + 18, y), fill=col)
        d.polygon([(x - 26, y - 200 * s), (x + 26, y - 200 * s), (x, y - 250 * s)], fill=(60, 130, 110))
        d.rectangle((x - 26, y - 150 * s, x + 26, y - 140 * s), fill=(200, 190, 170))
    elif kind == "gate":
        d.rectangle((x - 110, y - 160 * s, x - 86, y), fill=col); d.rectangle((x + 86, y - 160 * s, x + 110, y), fill=col)
        d.arc((x - 110, y - 260 * s, x + 110, y - 60 * s), 180, 360, fill=col, width=24)


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.86 if cov else (tt / 42.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # buku terbuka
    d.polygon([(40, 1700), (540, 1730), (540, 1000), (60, 960)], fill=(250, 246, 236), outline=(170, 150, 120))
    d.polygon([(1040, 1700), (540, 1730), (540, 1000), (1020, 960)], fill=(246, 240, 228), outline=(170, 150, 120))
    d.line([(540, 1000), (540, 1730)], fill=(190, 170, 140), width=3)
    d.polygon([(40, 1700), (540, 1730), (1040, 1700), (1040, 1716), (540, 1748), (40, 1716)], fill=(150, 100, 70))
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    prog = ease(clamp(cyc / 0.82)) * (len(PATH) - 1)
    def rise(i):
        return ease(clamp((prog - i + 1.2) / 1.0)) * fade
    # latar berlapis (belakang ke depan)
    pop(d, "hill", 300, 1150, rise(6) * 0.7, (190, 214, 180))
    pop(d, "hill", 780, 1170, rise(5) * 0.6, (170, 204, 170))
    pop(d, "minaret", 860, 1120, rise(7), (240, 234, 220))
    pop(d, "gate", 540, 1080, rise(8), (90, 150, 120))
    pop(d, "shelf", 230, 1330, rise(4), None)
    pop(d, "tree", 820, 1300, rise(3), (110, 170, 120))
    pop(d, "tree", 200, 1480, rise(2), (130, 180, 120))
    pop(d, "tree", 860, 1540, rise(1), (110, 160, 110))
    # jalan setapak
    pts = []
    for i in range(len(PATH) - 1):
        for k in range(12):
            u = k / 12
            pts.append((PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * u, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * u))
    pts.append(PATH[-1])
    for j, (x, y) in enumerate(pts):
        w = 34 * (0.5 + 0.5 * (y - 1000) / 700)
        d.ellipse((x - w, y - w * 0.4, x + w, y + w * 0.4), fill=(214, 196, 164))
    for (i, lab) in STONES:
        x, y = PATH[i]
        on = prog >= i
        d.ellipse((x - 30, y - 12, x + 30, y + 12), fill=(120, 170, 150) if on else (180, 170, 150), outline=INK)
        d.text((x + 44, y - 4), lab, font=font("hand", 32), fill=ACC if on else (150, 140, 130), anchor="lm")
    # lentera
    i0 = int(min(prog, len(PATH) - 1.001)); u = prog - i0
    lx = PATH[i0][0] + (PATH[i0 + 1][0] - PATH[i0][0]) * u
    ly = PATH[i0][1] + (PATH[i0 + 1][1] - PATH[i0][1]) * u - 40
    paste(c, radial_glow(90, (255, 210, 120, int(170 * fade)), 1.4), lx, ly, 1)
    d = ImageDraw.Draw(c)
    d.rectangle((lx - 14, ly - 20, lx + 14, ly + 20), fill=(255, 230, 150, int(255 * fade)), outline=(120, 80, 40, int(255 * fade)), width=3)
    d.arc((lx - 12, ly - 38, lx + 12, ly - 14), 180, 360, fill=(120, 80, 40, int(255 * fade)), width=3)
    if rise(8) > 0.6:
        d.text((540, 1000), "taman surga", font=font("hand", 40), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3800, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("paper", "pop"))


CAPTION = make_caption2(E, "📖", PH,
    "Siapa menempuh jalan mencari ilmu, Allah mudahkan baginya jalan menuju surga.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Siapa yang menempuh jalan untuk mencari ilmu, Allah mudahkan baginya jalan menuju surga.\" (HR. Muslim no. 2699; Tirmidzi no. 2646)",
    "#ilmu #menuntutilmu #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 380, "Jalan Ilmu", "Menuju Surga", "thariiqan ilal jannah", INK, ACC, 124, 118)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
