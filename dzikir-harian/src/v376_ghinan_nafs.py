"""376 · Kaya hati — “Laisal ghinaa ‘an katsratil ‘aradh, walaakinnal ghinaa ghinan nafs” (HR. Bukhari no. 6446; Muslim no. 1051). Rasulullah tidur di atas tikar, kadang dua bulan tak ada api menyala di rumah beliau, namun hati beliau paling lapang dan paling dermawan.
Gaya: jendela kaca patri (stained glass) — kepingan kaca berwarna dengan garis timah hitam; awalnya jendela berisi tumpukan koin keemasan yang dingin, lalu cahaya matahari dari belakang menembus sebuah hati di tengah jendela dan menerangi seluruh kepingan; lantai di bawah dipenuhi bayangan warna-warni yang bergerak perlahan. Tanpa sosok manusia."""
from rich3 import *

NAME = "376_ghinan_nafs"
INK = (40, 30, 40); ACC = (190, 90, 40); BG = (238, 230, 216)
PH = [("وَلَكِنَّ الْغِنَى غِنَى النَّفْسِ", "Walaakinnal ghinaa ghinan nafs", "Akan tetapi kekayaan (sejati) adalah kaya hati", 108)]
REPS = 13
E = dict(no=376, title="Kaya Hati", sub="Kekayaan sejati ada di dalam jiwa",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: kekayaan bukanlah banyaknya harta,", "akan tetapi kekayaan adalah kaya hati."),
                ("Aisyah radhiyallahu ‘anha bercerita: kadang berlalu dua bulan", "tanpa api menyala di rumah Rasulullah; makanan mereka kurma dan air."),
                ("Namun beliau orang yang paling dermawan,", "memberi seperti orang yang tidak takut miskin.")],
         words=[("لَيْسَ", "bukanlah"), ("الْغِنَى", "kekayaan"), ("كَثْرَةِ", "banyaknya"),
                ("الْعَرَضِ", "harta benda"), ("النَّفْسِ", "jiwa, hati")],
         tips=["Syukuri apa yang ada hari ini", "Kurangi membandingkan diri dengan orang lain",
               "Lihat orang yang di bawahmu dalam urusan dunia", "Berbagi agar hati merasa cukup",
               "Batasi keinginan yang tidak perlu", "Perbanyak dzikir agar hati tenang"],
         msg=("Cahaya di dalam hati", "lebih terang dari kilau emas"),
         dalil="Allah Ta'ala berfirman: “Dan janganlah engkau tujukan pandangan matamu kepada kenikmatan yang telah Kami berikan kepada beberapa golongan dari mereka, sebagai bunga kehidupan dunia... Karunia Tuhanmu lebih baik dan lebih kekal.”",
         src="QS. THAHA: 131", says="", dsize=38,
         virt=[("Sungguh beruntung orang yang masuk Islam, diberi rezeki yang cukup, dan Allah menjadikannya merasa cukup dengan apa yang diberikan-Nya.", "HR. MUSLIM NO. 1054"),
               ("Lihatlah orang yang di bawah kalian dan jangan melihat orang yang di atas kalian, agar kalian tidak meremehkan nikmat Allah.", "HR. MUSLIM NO. 2963")],
         when=[("SAAT INGIN LEBIH", "Ingat nikmat yang ada"),
               ("SAAT MELIHAT ORANG", "Lihat yang di bawah"),
               ("SETIAP MALAM", "Syukur sebelum tidur")],
         points=["Kekayaan sejati adalah hati yang merasa cukup.",
                 "Rasulullah hidup sederhana namun paling dermawan.",
                 "Qana'ah adalah keberuntungan."],
         reflect="Apa yang sudah cukup dalam hidupku, tetapi masih sering kukeluhkan?",
         panel=(244, 238, 226, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
WX0, WX1, WY0, WY1 = 190, 890, 930, 1560
HX, HY = 540, 1250


def in_heart(x, y, s=150):
    u = (x - HX) / s; v = -(y - HY) / s + 0.25
    return (u * u + v * v - 1) ** 3 - u * u * v ** 3 < 0


def assets():
    if _c: return _c
    rng = np.random.default_rng(3761)
    pts = [(rng.uniform(WX0, WX1), rng.uniform(WY0, WY1)) for _ in range(46)]
    # sel Voronoi sederhana pada resolusi rendah
    sw, sh = (WX1 - WX0) // 2, (WY1 - WY0) // 2
    yy, xx = np.mgrid[0:sh, 0:sw]
    X = WX0 + xx * 2; Y = WY0 + yy * 2
    P = np.array(pts)
    dist = (X[..., None] - P[:, 0]) ** 2 + (Y[..., None] - P[:, 1]) ** 2
    lab = dist.argmin(-1)
    pal = [(70, 110, 170), (60, 140, 140), (120, 70, 140), (40, 80, 130), (90, 130, 80), (60, 100, 150)]
    cold = np.zeros((sh, sw, 3), np.float32); warm = np.zeros((sh, sw, 3), np.float32)
    heart = np.zeros((sh, sw), bool)
    for i in range(sh):
        for j in range(sw):
            heart[i, j] = in_heart(X[i, j], Y[i, j])
    for k in range(len(pts)):
        m = lab == k
        cold[m] = pal[k % len(pal)]
        warm[m] = [(250, 190, 80), (240, 140, 70), (250, 220, 120), (220, 110, 80), (250, 170, 60), (240, 200, 140)][k % 6]
    cold[heart] = (150, 40, 50); warm[heart] = (255, 90, 90)
    edge = (np.abs(np.diff(lab, axis=0, prepend=lab[:1])) + np.abs(np.diff(lab, axis=1, prepend=lab[:, :1]))) > 0
    hedge = (np.abs(np.diff(heart.astype(int), axis=0, prepend=heart[:1].astype(int))) + np.abs(np.diff(heart.astype(int), axis=1, prepend=heart[:, :1].astype(int)))) > 0
    E_ = edge | hedge
    def mk(arr):
        a = arr.copy(); a[E_] = (30, 26, 30)
        im = Image.fromarray(a.astype(np.uint8)).resize((WX1 - WX0, WY1 - WY0), Image.NEAREST).convert("RGBA")
        return im
    _c["cold"] = mk(cold); _c["warm"] = mk(warm)
    m = Image.new("L", (WX1 - WX0, WY1 - WY0), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, WX1 - WX0, WY1 - WY0), 0, fill=255)
    ImageDraw.Draw(m).pieslice((0, -200, WX1 - WX0, 400), 180, 360, fill=255)
    arch = Image.new("L", (WX1 - WX0, WY1 - WY0), 0); ad = ImageDraw.Draw(arch)
    ad.rectangle((0, 300, WX1 - WX0, WY1 - WY0), fill=255); ad.ellipse((0, 0, WX1 - WX0, 600), fill=255)
    _c["mask"] = arch
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle((0, 1600, W, H), fill=(200, 190, 176))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.7 if cov else (tt / 40.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    light = ease(clamp((cyc - 0.15) / 0.35)) * (1 - ease(clamp((cyc - 0.92) / 0.08)))
    win = Image.blend(A["cold"], A["warm"], light)
    # bingkai batu
    d.rounded_rectangle((WX0 - 40, WY0 - 40, WX1 + 40, WY1 + 40), 30, fill=(150, 140, 126))
    d.ellipse((WX0 - 40, WY0 - 40, WX1 + 40, WY0 + 640), fill=(150, 140, 126))
    c.paste(win, (WX0, WY0), A["mask"])
    if light > 0:
        paste(c, radial_glow(260, (255, 200, 120, int(150 * light)), 1.3), HX, HY, 1)
    # bayangan warna di lantai
    if light > 0:
        flo = win.resize((14, 3)).resize((W, 200), Image.BILINEAR).filter(ImageFilter.GaussianBlur(12))
        flo.putalpha(int(120 * light))
        c.alpha_composite(flo, (0, 1610))
    d = ImageDraw.Draw(c)
    # koin dingin di bagian bawah jendela saat redup
    if light < 0.6:
        a = int(255 * (1 - light / 0.6))
        for k in range(9):
            x = WX0 + 80 + k * 64; y = WY1 - 40 - (k % 3) * 18
            d.ellipse((x - 26, y - 12, x + 26, y + 12), fill=(150, 140, 100, a), outline=(90, 80, 60, a))
    lab = "banyak harta…" if light < 0.3 else "kaya hati"
    d.text((W / 2, 1650), lab, font=font("hand", 46), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3760, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "💛", PH,
    "Kekayaan sejati adalah kaya hati.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Kekayaan bukanlah dengan banyaknya harta, akan tetapi kekayaan adalah kaya hati.\" (HR. Bukhari no. 6446; Muslim no. 1051)",
    "#qanaah #kayahati #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 376, "Kaya", "Hati", "ghinan nafs", INK, ACC, 140, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
