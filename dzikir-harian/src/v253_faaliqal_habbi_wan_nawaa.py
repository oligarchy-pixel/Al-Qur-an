"""253 · Doa sebelum tidur: “Allaahumma rabbas samaawaatis sab‘i wa rabbal ‘arsyil ‘azhiim … faaliqal habbi wan nawaa … antal awwalu falaisa qablaka syai’, wa antal aakhiru falaisa ba‘daka syai’ … iqdhi ‘annad daina wa aghninaa minal faqr” (HR. Muslim no. 2713 — potongan).
Gaya: penampang tanah (time-lapse) — sebutir biji dan sebiji kurma di dalam tanah perlahan merekah, akar menjalar, tunas menembus permukaan menuju tujuh lapis langit bergradasi."""
from rich3 import *

NAME = "253_faaliqal_habbi_wan_nawaa"
INK = (248, 244, 232); ACC = (250, 206, 110); BG = (30, 40, 70)
PH = [("اللَّهُمَّ رَبَّ السَّمَاوَاتِ السَّبْعِ وَرَبَّ الْعَرْشِ الْعَظِيمِ", "Allaahumma rabbas samaawaatis sab‘i wa rabbal ‘arsyil ‘azhiim", "Ya Allah, Rabb langit yang tujuh dan Rabb ‘Arsy yang agung", 72),
      ("رَبَّنَا وَرَبَّ كُلِّ شَيْءٍ فَالِقَ الْحَبِّ وَالنَّوَى", "rabbanaa wa rabba kulli syai’, faaliqal habbi wan nawaa", "Rabb kami dan Rabb segala sesuatu, Yang membelah butir tumbuhan dan biji buah", 76),
      ("أَنْتَ الْأَوَّلُ فَلَيْسَ قَبْلَكَ شَيْءٌ وَأَنْتَ الْآخِرُ فَلَيْسَ بَعْدَكَ شَيْءٌ", "antal awwalu falaisa qablaka syai’, wa antal aakhiru falaisa ba‘daka syai’", "Engkaulah Yang Awal, tiada sesuatu pun sebelum-Mu; Engkaulah Yang Akhir, tiada sesuatu pun sesudah-Mu", 50),
      ("اقْضِ عَنَّا الدَّيْنَ وَأَغْنِنَا مِنَ الْفَقْرِ", "iqdhi ‘annad daina wa aghninaa minal faqr", "Lunasilah utang kami dan cukupkanlah kami dari kefakiran", 84)]
REPS = 2
E = dict(no=253, title="Yang Membelah Biji", sub="Doa sebelum tidur yang diajarkan kepada Fathimah",
         story=[("Fathimah datang meminta seorang pembantu", "kepada Rasulullah shallallahu ‘alaihi wa sallam…"),
                ("Beliau mengajarkan doa ini untuk dibaca", "ketika berbaring di tempat tidur."),
                ("Dari langit yang tujuh hingga biji yang terbelah di tanah —", "semuanya dalam genggaman Rabb yang Awal dan Akhir.")],
         words=[("فَالِقَ", "Yang membelah"), ("الْحَبِّ", "butir tumbuhan"), ("النَّوَى", "biji buah (kurma)"),
                ("الْأَوَّلُ", "Yang Awal"), ("الْآخِرُ", "Yang Akhir"), ("اقْضِ", "lunasilah")],
         tips=["Baca saat berbaring di sisi kanan", "Renungkan biji yang tumbuh tanpa terlihat",
               "Serahkan utang dan kebutuhan kepada-Nya", "Allah Awal dan Akhir — kita hanya sementara",
               "Tidur dengan hati yang bertauhid", "Usaha tetap jalan, doa menyertai"],
         msg=("Biji yang terkubur pun dibelah-Nya;", "apalagi urusan hamba yang berdoa"),
         dalil="Dari Abu Hurairah radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam memerintahkan kami apabila hendak tidur untuk berbaring di sisi kanan, lalu mengucapkan: “Allaahumma rabbas samaawaati wa rabbal ardhi wa rabbal ‘arsyil ‘azhiim, rabbanaa wa rabba kulli syai’, faaliqal habbi wan nawaa … antal awwalu falaisa qablaka syai’ … iqdhi ‘annad daina wa aghninaa minal faqr.”",
         src="HR. MUSLIM NO. 2713", says="", dsize=36,
         virt=[("Sesungguhnya Allah menumbuhkan butir tumbuh-tumbuhan dan biji buah-buahan.", "QS. AL-AN‘AM: 95"),
               ("Dialah Yang Awal dan Yang Akhir, Yang Zhahir dan Yang Bathin; dan Dia Maha Mengetahui segala sesuatu.", "QS. AL-HADID: 3")],
         when=[("SEBELUM TIDUR", "Berbaring di sisi kanan"),
               ("SAAT TERLILIT UTANG", "Memohon pelunasan dari Allah"),
               ("SAAT MERASA KURANG", "Memohon kecukupan dari-Nya")],
         points=["Doa ini mengumpulkan tauhid rububiyah dan asma’ wa shifat.",
                 "Allah yang menumbuhkan biji mampu melapangkan rezeki.",
                 "Utang dan kefakiran disebut khusus: keduanya beban hati."],
         reflect="Biji apa yang sedang kutanam dalam hidupku — dan sudahkah kuserahkan tumbuhnya kepada Allah?",
         panel=(26, 36, 62, 244), dot_y=730, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
GY = 1250
_c = {}


def assets():
    if _c: return _c
    bands = [(30, 40, 70), (44, 56, 98), (62, 78, 128), (88, 104, 156), (122, 136, 180), (166, 170, 200), (212, 196, 196)]
    sky = Image.new("RGBA", (W, GY), bands[0] + (255,)); d = ImageDraw.Draw(sky)
    for i, col in enumerate(bands):
        y0 = 760 + i * (GY - 760) / 7
        d.rectangle((0, y0, W, GY), fill=col)
    n = value_noise(W, H - GY, 50, 3, 2531)
    soil = np.array((92, 60, 40))[None, None] * (0.8 + 0.35 * n[..., None])
    yy = np.mgrid[0:H - GY, 0:W][0]
    soil *= (1 - 0.35 * yy / (H - GY))[..., None]
    soil = Image.fromarray(np.clip(soil, 0, 255).astype(np.uint8)).convert("RGBA")
    bg = Image.new("RGBA", (W, H), BG + (255,)); bg.alpha_composite(sky); bg.alpha_composite(soil, (0, GY))
    d = ImageDraw.Draw(bg)
    rng = np.random.default_rng(2532)
    for _ in range(70):
        x, y, r = rng.uniform(0, W), rng.uniform(GY + 30, H), rng.uniform(4, 12)
        d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(120, 96, 76))
    d.rectangle((0, GY - 6, W, GY + 8), fill=(70, 110, 60))
    _c["bg"] = bg
    return _c


def plant(d, c, bx, by, q, col_leaf, seed, kurma=False):
    rng = np.random.default_rng(seed)
    crack = clamp(q * 4)
    # biji
    w, h = (34, 50) if kurma else (26, 36)
    col = (110, 70, 40) if kurma else (210, 180, 120)
    d.ellipse((bx - w, by - h, bx + w, by + h), fill=col)
    if crack > 0:
        d.line([(bx, by - h), (bx + 6 * crack, by), (bx, by + h)], fill=(40, 26, 18), width=4)
    # akar
    rq = clamp(q * 2.2 - 0.25)
    if rq > 0:
        for k in range(5):
            a0 = math.pi / 2 + (k - 2) * 0.45
            pts = [(bx, by + h * 0.6)]
            L = 260 * rq * (0.6 + 0.4 * rng.random())
            for j in range(1, 14):
                u = j / 13
                pts.append((bx + math.cos(a0 + 0.3 * math.sin(u * 5 + k)) * L * u, by + h * 0.6 + math.sin(a0) * L * u))
            d.line(pts, fill=(236, 220, 190), width=max(1, int(5 - k % 3)))
    # batang
    sq = clamp(q * 1.6 - 0.35)
    if sq > 0:
        total = (by - h) - (GY - 330)
        top = (by - h) - total * ease(sq)
        pts = [(bx + 14 * math.sin((by - y) / 60), y) for y in np.linspace(by - h, top, 30)]
        d.line(pts, fill=(110, 170, 80), width=9)
        if top < GY - 40:
            for k in range(5):
                yy = GY - 50 - k * 60
                if yy < top + 15: break
                s_ = 1 if k % 2 else -1
                L = 80 * clamp((yy - top) / 120)
                xx = bx + 14 * math.sin((by - yy) / 60)
                d.polygon([(xx, yy), (xx + s_ * L * 0.5, yy - L * 0.55), (xx + s_ * L, yy - L * 0.35), (xx + s_ * L * 0.55, yy + 4)], fill=col_leaf)
            if sq > 0.97:
                paste(c, radial_glow(60, (255, 240, 200, 200), 1.6), pts[-1][0], pts[-1][1], (sq - 0.97) / 0.03)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    paste(c, radial_glow(200, (255, 236, 190, 120), 1.6), W / 2, 920, 0.4 + 0.6 * P)
    d = ImageDraw.Draw(c)
    plant(d, c, 330, 1520, P, (120, 190, 90), 2533)
    plant(d, c, 750, 1600, clamp(P * 1.05 - 0.08), (90, 160, 70), 2534, kurma=True)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2530, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("drop", "pop"), rv=(2.2, 0.28))


CAPTION = make_caption2(E, "🌱", PH,
    "Ya Allah, Rabb langit yang tujuh dan Rabb 'Arsy yang agung, Rabb kami dan Rabb segala sesuatu, Yang membelah butir tumbuhan dan biji buah. Engkaulah Yang Awal, tiada sesuatu pun sebelum-Mu; Engkaulah Yang Akhir, tiada sesuatu pun sesudah-Mu. Lunasilah utang kami dan cukupkanlah kami dari kefakiran.",
    "Dari Abu Hurairah radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam memerintahkan kami apabila hendak tidur untuk berbaring di sisi kanan, lalu mengucapkan doa ini (potongan): \"Allaahumma rabbas samaawaati wa rabbal ardhi wa rabbal 'arsyil 'azhiim, rabbanaa wa rabba kulli syai', faaliqal habbi wan nawaa ... iqdhi 'annad daina wa aghninaa minal faqr.\" (HR. Muslim no. 2713)",
    "#doasebelumtidur #tauhid #rezeki #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 253, "Yang Membelah", "Biji", "faaliqal habbi wan nawaa", INK, ACC, 130, 160)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
