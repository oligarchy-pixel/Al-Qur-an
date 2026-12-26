"""196 · Doa sebelum tidur “Allaahumma aslamtu wajhii ilaik” (HR. Bukhari no. 247, Muslim no. 2710).
Gaya: ilustrasi datar kamar malam — jendela bulan, ranjang, lampu tidur yang meredup seiring dzikir; di akhir cahaya fitrah lembut memenuhi kamar."""
from common import *
from rich2 import *

NAME = "196_doa_tidur_aslamtu_wajhii_ilaik"
INK = (236, 230, 214); ACC = (240, 196, 110); BG = (24, 30, 52)
PH = [("اللَّهُمَّ أَسْلَمْتُ وَجْهِي إِلَيْكَ، وَفَوَّضْتُ أَمْرِي إِلَيْكَ", "Allaahumma aslamtu wajhii ilaik, wa fawwadhtu amrii ilaik", "Ya Allah, aku serahkan wajahku kepada-Mu, dan aku serahkan urusanku kepada-Mu", 72),
      ("وَأَلْجَأْتُ ظَهْرِي إِلَيْكَ، رَغْبَةً وَرَهْبَةً إِلَيْكَ", "wa alja-tu zhahrii ilaik, raghbatan wa rahbatan ilaik", "aku sandarkan punggungku kepada-Mu, dengan penuh harap dan takut kepada-Mu", 76),
      ("لَا مَلْجَأَ وَلَا مَنْجَا مِنْكَ إِلَّا إِلَيْكَ", "laa malja-a wa laa manjaa minka illaa ilaik", "tiada tempat berlindung dan menyelamatkan diri dari-Mu kecuali kepada-Mu", 82),
      ("اللَّهُمَّ آمَنْتُ بِكِتَابِكَ الَّذِي أَنْزَلْتَ، وَبِنَبِيِّكَ الَّذِي أَرْسَلْتَ", "Allaahumma aamantu bikitaabikal ladzii anzalt, wa binabiyyikal ladzii arsalt", "Ya Allah, aku beriman kepada kitab-Mu yang Engkau turunkan, dan kepada Nabi-Mu yang Engkau utus", 66)]
REPS = 2
E = dict(no=196, title="Kalimat Terakhir Sebelum Tidur", sub="Doa yang mengantar tidur di atas fitrah",
         story=[("Al-Bara’ bin ‘Azib diajari doa ini langsung oleh Rasulullah,", "lalu diminta mengulanginya di hadapan beliau…"),
                ("Ia keliru mengucap “wa birasuulika”.", "Nabi membetulkan: “Bukan, wa binabiyyika.”"),
                ("Sebab tidur adalah “kematian kecil”,", "kalimat terakhir sebelum terlelap sangatlah berharga")],
         words=[("أَسْلَمْتُ", "aku serahkan"), ("فَوَّضْتُ", "aku pasrahkan"), ("أَلْجَأْتُ", "aku sandarkan"),
                ("رَغْبَةً", "penuh harap"), ("رَهْبَةً", "penuh takut"), ("مَلْجَأَ", "tempat berlindung")],
         tips=["Lepaskan seluruh beban hari ini, serahkan kepada Allah",
               "Bayangkan: jika ini malam terakhirku, inilah kata terakhirku"],
         msg=("Tidur adalah kematian kecil,", "pastikan kalimat terakhirmu untuk Allah"),
         dalil="“Apabila engkau mendatangi tempat tidurmu, berwudhulah seperti wudhu untuk shalat, kemudian berbaringlah di atas sisi kananmu, lalu ucapkanlah: ‘Allaahumma aslamtu wajhii ilaik…’ Jika engkau meninggal pada malam itu, engkau meninggal di atas fitrah. Dan jadikanlah kalimat itu yang terakhir engkau ucapkan.”",
         src="HR. BUKHARI NO. 247 · MUSLIM NO. 2710", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda kepada Al-Bara’:", dsize=38,
         virt=[("Jika wafat pada malam itu, ia wafat di atas fitrah, yaitu Islam.", "HR. BUKHARI & MUSLIM"),
               ("Dalam riwayat lain: jika bangun pagi, ia mendapatkan kebaikan.", "HR. BUKHARI NO. 6313")],
         when=[("SEBELUM TIDUR", "Berwudhu terlebih dahulu seperti wudhu untuk shalat"),
               ("BERBARING", "Di atas sisi kanan tubuh"),
               ("PALING AKHIR", "Jadikan ucapan terakhir, tanpa obrolan sesudahnya")],
         how="Lafalnya “wa binabiyyika”, sebagaimana Nabi sendiri yang membetulkannya",
         points=["Tidur dalam keadaan suci dan pasrah adalah sunnah yang ringan.",
                 "Menjaga lafal dzikir persis seperti yang diajarkan Nabi.",
                 "Menutup hari dengan tauhid, harap, dan takut kepada Allah."],
         reflect="Jika malam ini malam terakhirku, sudahkah kalimat terakhirku untuk Allah?",
         panel=(20, 24, 44, 244), dot_y=720, tip_y=1730, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (22, 28, 50)), (0.55, (34, 40, 70)), (1, (26, 28, 48))])
    d = ImageDraw.Draw(bg)
    # jendela
    d.rounded_rectangle((120, 860, 520, 1300), 26, fill=(14, 18, 36), outline=(70, 70, 100), width=10)
    rng = np.random.default_rng(196)
    sky = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sky)
    for _ in range(40):
        x, y = rng.uniform(140, 500), rng.uniform(880, 1280); r = rng.uniform(1.2, 3)
        sd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, int(rng.uniform(120, 255))))
    _c["stars"] = sky
    d2 = ImageDraw.Draw(bg)
    # tirai
    for x0, s in ((90, 1), (550, -1)):
        pts = [(x0, 820), (x0 + 110 * s, 820)] + [(x0 + (60 + 30 * math.sin(k / 3)) * s, 820 + k * 40) for k in range(13)] + [(x0, 1340)]
        d2.polygon(pts, fill=(120, 70, 90))
    d2.line([(70, 820), (590, 820)], fill=(150, 130, 110), width=8)
    # lantai & ranjang
    d2.rectangle((0, 1560, W, H), fill=(40, 36, 52))
    d2.rounded_rectangle((300, 1340, 340, 1640), 10, fill=(110, 76, 60))          # kepala ranjang
    d2.rounded_rectangle((300, 1470, 1000, 1600), 22, fill=(90, 66, 58))          # rangka
    d2.rounded_rectangle((330, 1420, 990, 1500), 28, fill=(226, 222, 236))        # kasur
    d2.rounded_rectangle((350, 1380, 520, 1450), 30, fill=(250, 248, 255))        # bantal
    # meja & lampu
    d2.rounded_rectangle((700, 1260, 900, 1290), 8, fill=(110, 76, 60)); d2.rectangle((720, 1290, 880, 1560), fill=(96, 66, 54))
    d2.rectangle((795, 1150, 805, 1262), fill=(180, 170, 150))
    d2.polygon([(740, 1150), (860, 1150), (830, 1080), (770, 1080)], fill=(240, 220, 170))
    _c["bg"] = bg
    # orang berbaring di sisi kanan (menghadap kiblat/penonton), berselimut
    p = Image.new("RGBA", (700, 200), (0, 0, 0, 0)); pd = ImageDraw.Draw(p)
    pd.ellipse((60, 20, 150, 110), fill=(214, 170, 140))                            # kepala
    pd.pieslice((50, 10, 160, 100), 180, 360, fill=(50, 40, 40))                     # rambut
    pd.rounded_rectangle((120, 60, 650, 160), 50, fill=(90, 120, 170))              # selimut
    for k in range(5): pd.arc((150 + k * 100, 70, 260 + k * 100, 170), 200, 340, fill=(70, 100, 150), width=4)
    _c["p"] = p
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    tw = 0.6 + 0.4 * math.sin(t * 0.8)
    c.alpha_composite(fade(A["stars"], 0.5 + 0.5 * P * tw))
    # bulan di jendela
    mx, my = 410, 960 + 30 * (1 - P)
    paste(c, radial_glow(110, (255, 240, 200, 70), 2), mx, my)
    d = ImageDraw.Draw(c)
    d.ellipse((mx - 40, my - 40, mx + 40, my + 40), fill=(250, 240, 210))
    d.ellipse((mx - 22, my - 48, mx + 58, my + 32), fill=(14, 18, 36))
    # lampu meredup
    lamp = 1.0 - 0.85 * P if not cov else 0.5
    paste(c, radial_glow(330, (255, 210, 140, 110), 1.6), 800, 1150, lamp)
    paste(c, A["p"], 650, 1410)
    # napas pelan
    br = 1 + 0.01 * math.sin(t * 1.2)
    # cahaya fitrah di akhir dzikir
    k = 1.0 if cov else clamp((t - T["T1"] + 2) / 3)
    if k > 0:
        paste(c, radial_glow(520, (255, 230, 170, 90), 1.8), 650, 1400, k * br)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (246.9, 0.08)), 0.010, (200, 1800, 0.006), 1961)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 1962 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    place(s, sfx("sparkle", 1980), T["T1"] - 1.5, 0.08)
    rich_sfx2(s, T, E, 1990)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌙", PH,
    "Ya Allah, aku serahkan wajahku kepada-Mu, aku pasrahkan urusanku kepada-Mu, aku sandarkan punggungku kepada-Mu, dengan penuh harap dan takut kepada-Mu. Tiada tempat berlindung dan menyelamatkan diri dari-Mu kecuali kepada-Mu. Ya Allah, aku beriman kepada kitab-Mu yang Engkau turunkan dan kepada Nabi-Mu yang Engkau utus.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Apabila engkau mendatangi tempat tidurmu, berwudhulah seperti wudhu untuk shalat, kemudian berbaringlah di atas sisi kananmu, lalu ucapkanlah (doa ini)... Jika engkau meninggal pada malam itu, engkau meninggal di atas fitrah. Jadikanlah kalimat itu yang terakhir engkau ucapkan.\" (HR. Bukhari no. 247, Muslim no. 2710)",
    "#doatidur #doasebelumtidur #sunnahtidur #fitrah #dzikirmalam")


def cover(im):
    std_cover(im, BG, 196, "Kalimat Terakhir", "Sebelum Tidur", "allaahumma aslamtu wajhii ilaik", INK, ACC, 110, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
