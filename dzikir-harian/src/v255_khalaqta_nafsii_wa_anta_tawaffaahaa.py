"""255 · Doa sebelum tidur: “Allaahumma khalaqta nafsii wa anta tawaffaahaa, laka mamaatuhaa wa mahyaahaa, in ahyaitahaa fahfazhhaa, wa in amattahaa faghfir lahaa, allaahumma innii as-alukal ‘aafiyah” (HR. Muslim no. 2712 — dari Ibnu ‘Umar).
Gaya: chiaroscuro — sebatang lilin di ruang gelap bernuansa lukisan klasik; nyala api bernapas pelan, lelehan lilin turun, lingkar cahaya membesar setiap kali doa diulang."""
from rich3 import *

NAME = "255_khalaqta_nafsii_wa_anta_tawaffaahaa"
INK = (246, 232, 206); ACC = (240, 170, 80); BG = (14, 10, 8)
PH = [("اللَّهُمَّ خَلَقْتَ نَفْسِي وَأَنْتَ تَوَفَّاهَا", "Allaahumma khalaqta nafsii wa anta tawaffaahaa", "Ya Allah, Engkau menciptakan jiwaku dan Engkau yang mewafatkannya", 88),
      ("لَكَ مَمَاتُهَا وَمَحْيَاهَا", "laka mamaatuhaa wa mahyaahaa", "milik-Mu matinya dan hidupnya", 104),
      ("إِنْ أَحْيَيْتَهَا فَاحْفَظْهَا وَإِنْ أَمَتَّهَا فَاغْفِرْ لَهَا", "in ahyaitahaa fahfazhhaa, wa in amattahaa faghfir lahaa", "Jika Engkau menghidupkannya, jagalah ia; jika Engkau mematikannya, ampunilah ia", 72),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَافِيَةَ", "allaahumma innii as-alukal ‘aafiyah", "Ya Allah, aku memohon keselamatan kepada-Mu", 100)]
REPS = 3
E = dict(no=255, title="Hidup dan Matiku Milik-Mu", sub="Doa sebelum tidur yang diajarkan Ibnu ‘Umar",
         story=[("Ibnu ‘Umar memerintahkan seseorang membaca doa ini", "ketika hendak berbaring di tempat tidurnya."),
                ("Orang itu bertanya: “Apakah engkau mendengarnya dari ‘Umar?”", "Ibnu ‘Umar menjawab: “Dari yang lebih baik dari ‘Umar —"),
                ("dari Rasulullah shallallahu ‘alaihi wa sallam.”", "Sebuah doa tentang jiwa yang dititipkan setiap malam.")],
         words=[("خَلَقْتَ", "Engkau menciptakan"), ("تَوَفَّاهَا", "Engkau mewafatkannya"), ("مَمَاتُهَا", "matinya"),
                ("مَحْيَاهَا", "hidupnya"), ("فَاحْفَظْهَا", "jagalah ia"), ("الْعَافِيَةَ", "keselamatan, kesejahteraan")],
         tips=["Jiwa ini pinjaman, bukan milik kita", "Tidurlah dalam keadaan siap bertemu Allah",
               "Mintalah ampunan sebelum memejamkan mata", "Mohon ‘afiyah: keselamatan dunia dan akhirat",
               "Matikan lampu, nyalakan dzikir", "Hidup seperti lilin: menerangi, lalu habis",
               "Tutup hari dengan berserah diri"],
         msg=("Seperti nyala lilin yang dijaga dari angin,", "jiwa kita dijaga oleh Pemiliknya"),
         dalil="Dari ‘Abdullah bin ‘Umar radhiyallahu ‘anhuma, bahwa ia memerintahkan seseorang apabila hendak tidur agar mengucapkan: “Allaahumma khalaqta nafsii wa anta tawaffaahaa, laka mamaatuhaa wa mahyaahaa, in ahyaitahaa fahfazhhaa, wa in amattahaa faghfir lahaa. Allaahumma innii as-alukal ‘aafiyah.” … Ia berkata: “Dari Rasulullah shallallahu ‘alaihi wa sallam.”",
         src="HR. MUSLIM NO. 2712", says="", dsize=38,
         virt=[("Katakanlah: Sesungguhnya shalatku, ibadahku, hidupku dan matiku hanyalah untuk Allah, Rabb semesta alam.", "QS. AL-AN‘AM: 162"),
               ("Tidak ada yang diberikan kepada seseorang yang lebih baik dari ‘afiyah (setelah keyakinan).", "HR. AT-TIRMIDZI NO. 3558 (MAKNA)")],
         when=[("SEBELUM TIDUR", "Saat berbaring di tempat tidur"),
               ("SAAT TERINGAT KEMATIAN", "Menyerahkan hidup dan mati kepada-Nya"),
               ("SAAT SAKIT", "Memohon ‘afiyah dengan penuh harap")],
         points=["Jiwa diciptakan dan diambil oleh Allah, kita hanya penjaganya.",
                 "Dua kemungkinan malam ini: dijaga atau diampuni — keduanya kebaikan.",
                 "Ditutup dengan permohonan ‘afiyah, doa yang paling dicintai."],
         reflect="Jika hidupku seperti lilin, untuk siapa cahayanya kuhabiskan hari ini?",
         panel=(20, 14, 10, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX = W / 2
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 110, 3, 2551)
    arr = np.array((36, 26, 18))[None, None] * (0.7 + 0.5 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    yy, xx = np.mgrid[0:H, 0:W]
    _c["dist"] = np.hypot(xx - CX, (yy - 1180) * 1.1)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.5 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    flick = 1 + 0.03 * math.sin(tt * 2.1) + 0.02 * math.sin(tt * 3.7 + 1)
    R = (430 + 260 * P) * flick
    light = np.clip(1.15 - A["dist"] / R, 0.08, 1.15)
    arr = np.array(A["bg"]).astype(np.float32)
    warm = np.array([1.35, 1.05, 0.7])
    arr[..., :3] = np.clip(arr[..., :3] * light[..., None] * warm * 1.6, 0, 255)
    c = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(c)
    # meja
    d.rectangle((0, 1560, W, H), fill=(52, 34, 22))
    d.rectangle((0, 1556, W, 1566), fill=(96, 66, 40))
    # piring kuningan & lilin
    hgt = 360 - 120 * P
    top = 1520 - hgt
    d.ellipse((CX - 150, 1500, CX + 150, 1560), fill=(150, 110, 50)); d.ellipse((CX - 120, 1505, CX + 120, 1545), fill=(186, 140, 70))
    d.rectangle((CX - 46, top, CX + 46, 1525), fill=(236, 222, 196))
    d.rectangle((CX + 18, top, CX + 46, 1525), fill=(206, 190, 164))
    d.ellipse((CX - 46, top - 12, CX + 46, top + 12), fill=(246, 236, 214))
    # lelehan
    for k, (dx, ln) in enumerate(((-30, 60), (8, 110), (34, 40))):
        L = ln * clamp(P * 1.5 + 0.2 - k * 0.15)
        if L > 2:
            d.rounded_rectangle((CX + dx - 7, top, CX + dx + 7, top + L), 7, fill=(246, 236, 214))
    d.line([(CX, top - 2), (CX, top - 22)], fill=(30, 20, 14), width=4)
    # api
    fx, fy = CX + 2 * math.sin(tt * 1.7), top - 60
    paste(c, radial_glow(220, (255, 170, 70, 120), 1.4), fx, fy, 0.9)
    lay = layer(); dl = ImageDraw.Draw(lay)
    s = flick
    dl.polygon([(fx, fy - 70 * s), (fx + 22, fy - 10), (fx + 16, fy + 30), (fx, fy + 38), (fx - 16, fy + 30), (fx - 22, fy - 10)], fill=(255, 190, 90, 230))
    dl.polygon([(fx, fy - 40 * s), (fx + 11, fy + 6), (fx, fy + 30), (fx - 11, fy + 6)], fill=(255, 246, 210, 255))
    lay = lay.filter(ImageFilter.GaussianBlur(3))
    c.alpha_composite(lay)
    top_g = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top_g, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2550, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.2), (155.6, 0.05)), ("bead", "drop"), noise=(200, 1200, 0.004), rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🕯️", PH,
    "Ya Allah, Engkau menciptakan jiwaku dan Engkau yang mewafatkannya. Milik-Mu matinya dan hidupnya. Jika Engkau menghidupkannya, jagalah ia; dan jika Engkau mematikannya, ampunilah ia. Ya Allah, aku memohon keselamatan (‘afiyah) kepada-Mu.",
    "Dari 'Abdullah bin 'Umar radhiyallahu 'anhuma, bahwa ia memerintahkan seseorang apabila hendak tidur agar mengucapkan: \"Allaahumma khalaqta nafsii wa anta tawaffaahaa, laka mamaatuhaa wa mahyaahaa, in ahyaitahaa fahfazhhaa, wa in amattahaa faghfir lahaa. Allaahumma innii as-alukal 'aafiyah.\" Ia berkata: \"Dari Rasulullah shallallahu 'alaihi wa sallam.\" (HR. Muslim no. 2712)",
    "#doatidur #afiyah #sunnahnabi #renungan #dzikirharian")


def cover(im):
    std_cover(im, BG, 255, "Hidup & Matiku", "Milik-Mu", "allaahumma khalaqta nafsii", INK, ACC, 130, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
