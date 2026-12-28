"""242 · Ucapan Nabi Musa ‘alaihissalam: “Wa ‘ajiltu ilaika rabbi litardhaa” (QS. Thaha: 84) — semangat bersegera menuju Allah demi meraih ridha-Nya.
Gaya: lanskap low-poly (segitiga-segitiga berwarna) — tanah berbatu kelabu perlahan menjadi taman hijau, jalan berkelok merata dan lurus menuju gerbang cahaya di cakrawala."""
from common import *
from rich2 import *

NAME = "242_wa_ajiltu_ilaika_rabbi_litardhaa"
INK = (36, 40, 60); ACC = (210, 110, 70); BG = (236, 232, 240)
PH = [("وَعَجِلْتُ إِلَيْكَ رَبِّ لِتَرْضَىٰ", "Wa ‘ajiltu ilaika rabbi litardhaa", "Dan aku bersegera kepada-Mu, ya Rabbku, agar Engkau ridha", 104)]
REPS = 12
E = dict(no=242, title="Bergegas Menuju Ridha-Nya", sub="Ucapan Nabi Musa saat mendahului kaumnya",
         story=[("Allah menjanjikan pertemuan di bukit Thur.", "Musa berangkat lebih dulu, mendahului kaumnya…"),
                ("Allah bertanya: “Apa yang membuatmu tergesa-gesa", "meninggalkan kaummu, wahai Musa?”"),
                ("Musa menjawab: “Mereka sedang menyusul di belakangku,", "dan aku bersegera kepada-Mu, ya Rabbku, agar Engkau ridha.”")],
         words=[("عَجِلْتُ", "aku bersegera"), ("إِلَيْكَ", "kepada-Mu"), ("رَبِّ", "wahai Rabbku"),
                ("لِتَرْضَىٰ", "agar Engkau ridha")],
         tips=["Bersegera kepada kebaikan, jangan menunda", "Yang dicari dari setiap langkah: ridha Allah",
               "Shalat di awal waktu adalah wujud bergegas", "Jalan yang terjal menjadi ringan karena tujuan",
               "Hati yang rindu tak suka berlambat-lambat", "Mulailah hari ini, bukan nanti"],
         msg=("Langkah tercepat seorang hamba", "adalah langkah menuju ridha Rabbnya"),
         dalil="Allah Ta’ala berfirman: “Mengapa kamu datang lebih cepat daripada kaummu, wahai Musa?” Musa berkata: “Itulah mereka sedang menyusul aku, dan aku bersegera kepada-Mu, ya Rabbku, agar Engkau ridha (kepadaku).”",
         src="QS. THAHA: 83–84", says="", dsize=44,
         virt=[("Dan bersegeralah kamu kepada ampunan dari Rabbmu dan kepada surga yang luasnya seluas langit dan bumi.", "QS. ALI ‘IMRAN: 133"),
               ("Amal yang paling dicintai Allah adalah shalat tepat pada waktunya.", "HR. AL-BUKHARI NO. 527")],
         when=[("SAAT ADZAN BERKUMANDANG", "Bergegas memenuhi panggilan shalat"),
               ("SAAT MALAS BERAMAL", "Mengingat tujuan: ridha Allah"),
               ("SAAT MEMULAI KEBAIKAN", "Jangan menunggu waktu yang sempurna")],
         points=["Bersegera dalam kebaikan adalah sifat para nabi.",
                 "Niat yang lurus: bukan pujian manusia, tetapi ridha Allah.",
                 "Menunda kebaikan sering berarti kehilangannya."],
         reflect="Kebaikan apa yang selama ini kutunda, padahal bisa kulakukan hari ini?",
         panel=(242, 240, 246, 248), dot_y=690, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
GX, GY = 13, 10
X0, Y0, X1, Y1 = -40, 1040, W + 40, 1880

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(2420)
    jit = rng.uniform(-0.35, 0.35, (GY + 1, GX + 1, 2))
    rough = rng.uniform(0, 1, (GY + 1, GX + 1))
    _c.update(jit=jit, rough=rough)
    _c["sky"] = vgrad(W, H, [(0, (236, 230, 244)), (0.5, (250, 210, 196)), (1, (240, 190, 170))])
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    s = ease(P)
    d = ImageDraw.Draw(c)
    paste(c, radial_glow(200, (255, 230, 200, 200), 1.6), 780, 980, 0.8); d = ImageDraw.Draw(c)
    d.ellipse((780, 930, 860, 1010), fill=(255, 240, 220))
    jit, rough = A["jit"], A["rough"]
    pts = np.zeros((GY + 1, GX + 1, 2))
    for j in range(GY + 1):
        for i in range(GX + 1):
            u, v = i / GX, j / GY
            x = X0 + (X1 - X0) * (u + jit[j, i, 0] / GX * (1 if 0 < i < GX else 0))
            yb = Y0 + (Y1 - Y0) * (v + jit[j, i, 1] / GY * (1 if 0 < j < GY else 0))
            # terjal: puncak-puncak tajam; landai: datar perlahan
            hgt = (1 - s) * (rough[j, i] * 150 * (1 - v) ** 0.7 + 40 * math.sin(i * 1.7 + j)) + s * 18 * rough[j, i] * (1 - v)
            pts[j, i] = (x, yb - hgt * (1 if j < GY else 0))
    for j in range(GY):
        for i in range(GX):
            a, b, cc, dd = pts[j, i], pts[j, i + 1], pts[j + 1, i + 1], pts[j + 1, i]
            for k, tri in enumerate(((a, b, cc), (a, cc, dd))):
                ny = (tri[1][1] - tri[0][1]) * (tri[2][0] - tri[0][0]) - (tri[2][1] - tri[0][1]) * (tri[1][0] - tri[0][0])
                light = clamp(0.5 + ny / 9000)
                rocky = mix((110, 96, 110), (170, 150, 160), light)
                grass = mix((120, 170, 120), (170, 210, 150), light)
                depth = j / GY
                col = mix(mix(rocky, grass, s), (240, 200, 190), 0.35 * (1 - depth))
                d.polygon([tuple(p) for p in tri], fill=col)
    # jalan
    road = []
    for j in range(GY + 1):
        v = j / GY
        cx = 540 + (1 - s) * 220 * math.sin(j * 1.9) + 40 * math.sin(j * 0.6)
        wd = 10 + 160 * v
        y = pts[j, GX // 2][1]
        road.append((cx, y, wd))
    left = [(x - w_, y) for x, y, w_ in road]; right = [(x + w_, y) for x, y, w_ in road][::-1]
    d.polygon(left + right, fill=mix((150, 120, 110), (236, 214, 180), s))
    d.line([(x, y) for x, y, _ in road], fill=(255, 250, 240), width=4)
    gx, gy = road[0][0], road[0][1]
    paste(c, radial_glow(160, (255, 236, 190, 220), 1.5), gx, gy - 40, 0.3 + 0.7 * s)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((gx - 34, gy - 110, gx + 34, gy), 30, outline=(255, 246, 220), width=6)
    # cahaya kecil yang bergegas di sepanjang jalan menuju gerbang
    f = (1 - s) * GY * 0.98 + 0.02
    j0 = min(GY - 1, int(f)); u = f - j0
    px = road[j0][0] + (road[j0 + 1][0] - road[j0][0]) * u; py = road[j0][1] + (road[j0 + 1][1] - road[j0][1]) * u
    paste(c, radial_glow(70, (255, 230, 170, 220), 1.5), px, py - 14, 0.9)
    d = ImageDraw.Draw(c); d.ellipse((px - 9, py - 23, px + 9, py - 5), fill=(255, 248, 230))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.4), (123.5, 0.3), (164.8, 0.2), (246.9, 0.05)), 0.011, (800, 3000, 0.003), 2421)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh" if i % 2 else "bead", 2422 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2455)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌄", PH,
    "Dan aku bersegera kepada-Mu, ya Rabbku, agar Engkau ridha.",
    "Allah Ta'ala berfirman: \"Mengapa kamu datang lebih cepat daripada kaummu, wahai Musa?\" Musa berkata: \"Itulah mereka sedang menyusul aku, dan aku bersegera kepada-Mu, ya Rabbku, agar Engkau ridha (kepadaku).\" (QS. Thaha: 83-84)",
    "#nabimusa #bersegera #ridhaallah #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 242, "Bergegas Menuju", "Ridha-Nya", "wa ‘ajiltu ilaika rabbi litardhaa", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
