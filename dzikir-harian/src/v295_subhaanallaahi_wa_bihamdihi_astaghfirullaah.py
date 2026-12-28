"""295 · “Subhaanallaahi wa bihamdihi, astaghfirullaaha wa atuubu ilaih” — dzikir yang diperbanyak Nabi shallallahu ‘alaihi wa sallam di akhir hayatnya, pengamalan surat An-Nashr (HR. Muslim no. 484).
Gaya: bunga dandelion — bola biji putih lembut; satu per satu biji terlepas dan melayang terbawa angin, ringan seperti dosa yang diterbangkan oleh istighfar."""
from rich3 import *

NAME = "295_subhaanallaahi_wa_bihamdihi_astaghfirullaah"
INK = (44, 60, 56); ACC = (90, 150, 120); BG = (226, 238, 232)
PH = [("سُبْحَانَ اللهِ وَبِحَمْدِهِ", "Subhaanallaahi wa bihamdihi", "Maha Suci Allah dan dengan memuji-Nya", 112),
      ("أَسْتَغْفِرُ اللهَ وَأَتُوبُ إِلَيْهِ", "astaghfirullaaha wa atuubu ilaih", "aku memohon ampun kepada Allah dan bertaubat kepada-Nya", 104)]
REPS = 7
E = dict(no=295, title="Tasbih dan Istighfar Penutup", sub="Dzikir yang diperbanyak Nabi di akhir hayat",
         story=[("Menjelang akhir hayatnya, Nabi shallallahu ‘alaihi wa sallam", "sering sekali mengucapkan satu dzikir."),
                ("Aisyah bertanya tentangnya. Beliau menjawab:", "“Rabbku mengabarkan bahwa aku akan melihat sebuah tanda.”"),
                ("“Yaitu: Idzaa jaa-a nashrullaahi wal fath…", "maka aku perbanyak tasbih, tahmid, dan istighfar.”")],
         words=[("سُبْحَانَ", "Maha Suci"), ("بِحَمْدِهِ", "dengan memuji-Nya"), ("أَسْتَغْفِرُ", "aku memohon ampun"),
                ("أَتُوبُ", "aku bertaubat"), ("إِلَيْهِ", "kepada-Nya")],
         tips=["Perbanyak dzikir ini di setiap kesempatan", "Tutup setiap keberhasilan dengan tasbih dan istighfar",
               "Semakin dekat akhir, semakin banyak istighfar", "Baca saat selesai dari suatu pekerjaan",
               "Hayati makna surat An-Nashr", "Biarkan dosa terbang dengan taubat yang tulus"],
         msg=("Biji-biji terlepas dan terbang ringan", "begitulah dosa diterbangkan oleh istighfar"),
         dalil="Aisyah radhiyallahu ‘anha berkata: Rasulullah shallallahu ‘alaihi wa sallam memperbanyak ucapan “Subhaanallaahi wa bihamdihi, astaghfirullaaha wa atuubu ilaih” sebelum wafatnya. Beliau bersabda: “Rabbku mengabarkan bahwa aku akan melihat tanda pada umatku; jika aku melihatnya, aku perbanyak ucapan ini.” Yaitu: Idzaa jaa-a nashrullaahi wal fath.",
         src="HR. MUSLIM NO. 484", says="", dsize=38,
         virt=[("Demi Allah, sungguh aku beristighfar kepada Allah dan bertaubat kepada-Nya dalam sehari lebih dari tujuh puluh kali.", "HR. BUKHARI NO. 6307"),
               ("Barangsiapa mengucapkan subhaanallaahi wa bihamdihi seratus kali dalam sehari, dihapuskan dosa-dosanya walaupun seperti buih di lautan.", "HR. BUKHARI NO. 6405 · MUSLIM NO. 2691")],
         when=[("SETELAH MENYELESAIKAN TUGAS", "Menutup keberhasilan dengan tasbih dan istighfar"),
               ("SEPANJANG HARI", "Membasahi lisan dengan dzikir ringan ini"),
               ("DI USIA SENJA", "Memperbanyak persiapan menuju pertemuan dengan Allah")],
         points=["Dzikir ini adalah pengamalan perintah surat An-Nashr: tasbih, tahmid, dan istighfar.",
                 "Nabi yang maksum pun memperbanyak istighfar, terlebih kita.",
                 "Setiap kemenangan dan pencapaian sebaiknya ditutup dengan kembali kepada Allah."],
         reflect="Setelah pencapaian terakhirku, sudahkah aku bertasbih dan beristighfar?",
         panel=(232, 242, 236, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
HX, HY = W / 2 - 60, 1180
NSEED = 90
_c = {}


def seed_img(L):
    im = Image.new("RGBA", (int(L * 2 + 40), int(L * 2 + 40)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = cy = L + 20
    # tangkai biji (mengarah ke bawah dari parasut)
    d.line([(cx, cy), (cx, cy + L)], fill=(250, 250, 244, 220), width=2)
    d.ellipse((cx - 3, cy + L - 4, cx + 3, cy + L + 8), fill=(150, 120, 90, 255))
    # parasut serabut
    for k in range(13):
        a = -math.pi / 2 + (k - 6) * 0.22
        x2, y2 = cx + math.cos(a) * L * 0.55, cy + math.sin(a) * L * 0.55
        d.line([(cx, cy), (x2, y2)], fill=(255, 255, 255, 200), width=1)
        d.ellipse((x2 - 2, y2 - 2, x2 + 2, y2 + 2), fill=(255, 255, 255, 160))
    return im


def assets():
    if _c: return _c
    rng = np.random.default_rng(2951)
    S = []
    for k in range(NSEED):
        z = rng.uniform(-1, 1); a = rng.uniform(0, 2 * math.pi)
        r = math.sqrt(1 - z * z)
        dx, dy = r * math.cos(a), z
        S.append(dict(dx=dx, dy=dy, depth=r * math.sin(a), L=rng.uniform(70, 90), t0=rng.uniform(0, 1),
                      vx=rng.uniform(50, 110), vy=rng.uniform(-50, -10), w=rng.uniform(0, 6.28), sp=rng.uniform(0.5, 1.2)))
    S.sort(key=lambda s: s["t0"])
    _c["S"] = S
    _c["img"] = seed_img(80)
    rng2 = np.random.default_rng(2952)
    _c["grass"] = [(rng2.uniform(-20, W + 20), rng2.uniform(30, 120), rng2.uniform(-0.3, 0.3)) for _ in range(160)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.35 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (0.6, (214, 232, 226, 255)), (1, (240, 236, 214, 255))])
    paste(c, radial_glow(360, (255, 246, 210, 140), 1.3), 860, 980, 1)
    d = ImageDraw.Draw(c)
    # rumput
    for (x, h, lean) in A["grass"]:
        sw = math.sin(tt * 0.8 + x * 0.01) * 8
        d.line([(x, 1780), (x + lean * h + sw, 1780 - h)], fill=(110, 160, 110), width=3)
    # tangkai dandelion
    sway = math.sin(tt * 0.5) * 10
    d.line([(HX + 20, 1780), (HX + 10 + sway * 0.5, 1500), (HX + sway, HY + 10)], fill=(110, 150, 100), width=8, joint="curve")
    # kelopak dasar
    d.ellipse((HX + sway - 18, HY - 12, HX + sway + 18, HY + 22), fill=(150, 130, 90))
    released = clamp(P / 0.88)
    base = A["img"]
    for s in sorted(A["S"], key=lambda s: s["depth"]):
        R = s["L"] * 2.1
        ang = math.atan2(s["dy"], s["dx"])
        ox, oy = HX + sway + s["dx"] * R * 0.15, HY + s["dy"] * R * 0.15
        if s["t0"] > released or cov and s["t0"] > 0.35:
            # masih menempel: digambar sebagai garis radial
            x2, y2 = HX + sway + s["dx"] * R, HY + s["dy"] * R
            al = int(150 + 90 * (s["depth"] + 1) / 2)
            d.line([(ox, oy), (x2, y2)], fill=(255, 255, 255, al), width=2)
            paste(c, radial_glow(18, (255, 255, 255, al), 1.2), x2, y2, 1)
            d = ImageDraw.Draw(c)
        else:
            age = (released - s["t0"]) * DUR * 0.9
            x = HX + sway + s["dx"] * R + s["vx"] * age * s["sp"] * 0.6 + 30 * math.sin(tt * 0.9 + s["w"])
            y = HY + s["dy"] * R + s["vy"] * age * s["sp"] * 0.6 + 14 * math.sin(tt * 1.3 + s["w"])
            if x > W + 100 or y < 760: continue
            rot = math.degrees(0.4 * math.sin(tt + s["w"]))
            im = base.rotate(rot, resample=Image.BICUBIC)
            sc = 1.1 + 0.4 * (s["depth"] + 1) / 2
            im = im.resize((int(im.width * sc), int(im.height * sc)))
            c.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
            d = ImageDraw.Draw(c)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2950, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("whoosh", "bead"))


CAPTION = make_caption2(E, "🌼", PH,
    "Maha Suci Allah dan dengan memuji-Nya; aku memohon ampun kepada Allah dan bertaubat kepada-Nya.",
    "Aisyah berkata: Rasulullah shallallahu 'alaihi wa sallam memperbanyak ucapan \"Subhaanallaahi wa bihamdihi, astaghfirullaaha wa atuubu ilaih\" sebelum wafatnya. (HR. Muslim no. 484). Allah Ta'ala berfirman: \"Maka bertasbihlah dengan memuji Rabbmu dan mohonlah ampunan kepada-Nya. Sungguh, Dia Maha Penerima taubat.\" (QS. An-Nashr: 3)",
    "#istighfar #tasbih #annashr #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 295, "Tasbih dan", "Istighfar Penutup", "subhaanallaahi wa bihamdihi", INK, ACC, 128, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
