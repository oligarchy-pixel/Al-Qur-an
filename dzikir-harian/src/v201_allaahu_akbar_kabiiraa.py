"""201 · “Allaahu akbar kabiiraa, walhamdulillaahi katsiiraa, wa subhaanallaahi bukratan wa ashiilaa” (HR. Muslim no. 601).
Gaya: lapisan awan pastel bertingkat yang tersibak satu demi satu ke kiri dan kanan — pintu-pintu langit terbuka di atas seorang hamba yang shalat di puncak bukit."""
from common import *
from rich2 import *

NAME = "201_allaahu_akbar_kabiiraa"
INK = (52, 50, 84); ACC = (196, 104, 120); BG = (240, 230, 240)
PH = [("اللهُ أَكْبَرُ كَبِيرًا", "Allaahu akbar kabiiraa", "Allah Mahabesar dengan sebesar-besarnya", 100),
      ("وَالْحَمْدُ لِلَّهِ كَثِيرًا", "walhamdulillaahi katsiiraa", "segala puji bagi Allah dengan pujian yang banyak", 100),
      ("وَسُبْحَانَ اللهِ بُكْرَةً وَأَصِيلًا", "wa subhaanallaahi bukratan wa ashiilaa", "Mahasuci Allah di waktu pagi dan petang", 92)]
REPS = 3
E = dict(no=201, title="Kalimat yang Membuka Pintu Langit", sub="Rasulullah kagum mendengarnya",
         story=[("Suatu hari saat shalat berjamaah bersama Rasulullah,", "seorang sahabat mengucapkan kalimat pujian…"),
                ("Seusai shalat, beliau bertanya: “Siapa yang mengucapkannya?”", "“Aku, wahai Rasulullah.”"),
                ("“Aku kagum padanya,", "dibukakan baginya pintu-pintu langit.”")],
         words=[("أَكْبَرُ", "Mahabesar"), ("كَبِيرًا", "sebesar-besarnya"), ("كَثِيرًا", "yang banyak"),
                ("سُبْحَانَ", "Mahasuci"), ("بُكْرَةً", "waktu pagi"), ("أَصِيلًا", "waktu petang")],
         tips=["Allah lebih besar dari semua yang kukhawatirkan", "Pujian yang banyak untuk nikmat yang tak terhitung",
               "Bayangkan pintu-pintu langit terbuka untuk kalimat ini"],
         msg=("Kalimat sederhana dari hati yang tulus", "dapat membuka pintu-pintu langit"),
         dalil="Ibnu ‘Umar berkata: Ketika kami shalat bersama Rasulullah, seorang laki-laki mengucapkan: ‘Allaahu akbar kabiiraa, walhamdulillaahi katsiiraa, wa subhaanallaahi bukratan wa ashiilaa.’ Rasulullah bersabda: “Aku kagum dengannya, dibukakan baginya pintu-pintu langit.” Ibnu ‘Umar berkata: “Aku tidak pernah meninggalkannya sejak mendengar Rasulullah mengatakan itu.”",
         src="HR. MUSLIM NO. 601", says="", dsize=37,
         virt=[("Dibukakan baginya pintu-pintu langit.", "HR. MUSLIM NO. 601"),
               ("Ibnu ‘Umar tak pernah meninggalkannya sejak mendengar sabda itu.", "HR. MUSLIM NO. 601")],
         when=[("AWAL SHALAT", "Sebagai salah satu doa iftitah setelah takbiratul ihram"),
               ("PAGI & PETANG", "Sesuai maknanya: bukratan wa ashiilaa"),
               ("KAPAN SAJA", "Sebagai dzikir pujian di sela aktivitas")],
         points=["Pujian yang tulus kepada Allah dicintai dan diangkat ke langit.",
                 "Meneladani Ibnu ‘Umar: mengamalkan sunnah begitu mendengarnya.",
                 "Variasikan doa iftitah agar shalat lebih hidup."],
         reflect="Sunnah apa yang sudah kudengar, tetapi belum juga kuamalkan?",
         panel=(246, 240, 246, 248), dot_y=650, tip_y=1740, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.6) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
NL = 6

_c = {}
def cloud_band(w, h, col, seed):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    top, bot = 70, h - 60
    d.rectangle((60, top, w, bot), fill=col)
    for i in range(int(w / 70) + 2):                      # puncak bergumpal
        x = i * 70 + rng.uniform(-20, 20); r = rng.uniform(50, 85)
        d.ellipse((x - r, top - r * 0.75 + 20, x + r, top + r * 0.75 + 20), fill=col)
    for i in range(int(w / 90) + 2):                      # dasar bergumpal
        x = i * 90 + rng.uniform(-20, 20) + 40; r = rng.uniform(40, 60)
        d.ellipse((x - r, bot - r * 0.6, x + r, bot + r * 0.6), fill=col)
    for yy in range(top, bot + 1, 50):                    # tepi dalam bergumpal
        r = rng.uniform(45, 65)
        d.ellipse((60 - r, yy - r * 0.7, 60 + r, yy + r * 0.7), fill=col)
    return im


def assets():
    if _c: return _c
    _c["bg"] = vgrad(W, H, [(0, (252, 240, 236)), (0.5, (246, 222, 226)), (1, (230, 214, 236))])
    cols = [mix((250, 236, 240), (180, 170, 214), k / (NL - 1)) for k in range(NL)]
    bands = []
    for k in range(NL):
        y = 760 + k * 150
        b = cloud_band(W // 2 + 240, 330, cols[k] + (255,), 2010 + k)
        # tepi tengah bergelombang: bundaran di sisi dalam
        bands.append((y, b, b.transpose(Image.FLIP_LEFT_RIGHT)))
    _c["bands"] = bands
    hill = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); hd = ImageDraw.Draw(hill)
    hd.ellipse((-200, 120, W + 200, 700), fill=(150, 130, 170))
    # sosok shalat (berdiri, tangan bersedekap)
    px, py = W // 2, 150
    hd.ellipse((px - 22, py - 110, px + 22, py - 66), fill=(70, 60, 100))
    hd.polygon([(px - 34, py - 60), (px + 34, py - 60), (px + 44, py + 10), (px - 44, py + 10)], fill=(70, 60, 100))
    hd.rounded_rectangle((px - 40, py - 66, px + 40, py - 54), 6, fill=(70, 60, 100))
    _c["hill"] = hill
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    o = 0.7 if cov else P
    # tiang cahaya
    M = Image.new("L", (W, H), 0); md = ImageDraw.Draw(M)
    wd = 40 + 260 * o
    md.polygon([(W / 2 - 30, 1660), (W / 2 + 30, 1660), (W / 2 + wd, 700), (W / 2 - wd, 700)], fill=int(60 + 150 * o))
    Lp = Image.new("RGBA", (W, H), (255, 250, 222, 255)); Lp.putalpha(M.filter(ImageFilter.GaussianBlur(22)))
    c.alpha_composite(Lp)
    paste(c, radial_glow(360, (255, 246, 210, 200), 2), W / 2, 720, 0.3 + 0.7 * o)
    # lapisan awan dari atas (jauh) ke bawah (dekat): tersibak bergiliran
    for k, (y, bl, br) in enumerate(A["bands"]):
        kk = clamp((o - (NL - 1 - k) / NL) * NL * 1.1)
        sh = (W / 2) * (0.5 + 0.12 * k / NL) * ease(kk)
        drift = 8 * math.sin(t * 0.4 + k)
        c.alpha_composite(br, (int(-240 - sh + drift + 40), int(y)))
        c.alpha_composite(bl, (int(W / 2 - 40 + sh - drift), int(y)))
    paste(c, A["hill"], W / 2, H - 200 + 10)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((130.8, 0.35), (164.8, 0.3), (196, 0.25), (261.6, 0.1)), 0.010, (400, 3000, 0.004), 2011)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle" if i % 3 == 2 else "bead", 2012 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    for k in range(NL): place(s, sfx("whoosh", 2030 + k), SEQ[0][0] + (T["T1"] - SEQ[0][0]) * (k + 0.5) / NL, 0.04)
    rich_sfx2(s, T, E, 2040)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "☁️", PH,
    "Allah Mahabesar dengan sebesar-besarnya, segala puji bagi Allah dengan pujian yang banyak, Mahasuci Allah di waktu pagi dan petang.",
    "Ibnu 'Umar berkata: Ketika kami shalat bersama Rasulullah, seorang laki-laki mengucapkan kalimat ini. Rasulullah bersabda: \"Aku kagum dengannya, dibukakan baginya pintu-pintu langit.\" Ibnu 'Umar berkata: \"Aku tidak pernah meninggalkannya sejak mendengar Rasulullah mengatakan itu.\" (HR. Muslim no. 601)",
    "#doaiftitah #allahuakbarkabira #pintulangit #dzikirpujian #sunnahshalat")


def cover(im):
    std_cover(im, BG, 201, "Kalimat yang Membuka", "Pintu Langit", "allaahu akbar kabiiraa", INK, ACC, 96, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
