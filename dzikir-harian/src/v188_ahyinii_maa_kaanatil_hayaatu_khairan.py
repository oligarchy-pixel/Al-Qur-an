"""188 · “Allaahumma ahyinii maa kaanatil hayaatu khairan lii…” (HR. Al-Bukhari no. 5671, Muslim no. 2680). Gaya: satu pohon di atas bukit melewati empat musim — semi, panas, gugur, dingin — lalu bersemi kembali; perjalanan hidup yang diserahkan kepada Allah."""
from common import *
from rich import *

NAME = "188_ahyinii_maa_kaanatil_hayaatu_khairan"
INK = (40, 40, 48); ACC = (150, 80, 60); BG = (234, 236, 230)
PH = [("اللَّهُمَّ أَحْيِنِي مَا كَانَتِ الْحَيَاةُ خَيْرًا لِي", "Allaahumma ahyinii maa kaanatil hayaatu khairan lii", "Ya Allah, hidupkanlah aku selama kehidupan itu lebih baik bagiku", 82),
      ("وَتَوَفَّنِي إِذَا كَانَتِ الْوَفَاةُ خَيْرًا لِي", "wa tawaffanii idzaa kaanatil wafaatu khairan lii", "dan wafatkanlah aku apabila kematian itu lebih baik bagiku", 86)]
REPS = 4
SEASONS = [((236, 240, 236), (246, 170, 190)), ((226, 238, 246), (90, 160, 80)), ((246, 230, 210), (220, 120, 50)), ((214, 222, 234), None), ((236, 240, 236), (246, 170, 190))]
E = dict(no=188, title="Serahkan Umur kepada Allah", sub="Doa saat hidup terasa sangat berat",
         story=[("Ada masa ketika ujian datang bertubi-tubi,", "hingga terlintas: “Lebih baik aku mati saja…”"),
                ("Rasulullah melarang mengharap kematian", "karena musibah yang menimpa"),
                ("Sebagai gantinya beliau mengajarkan doa,", "menyerahkan panjang-pendek umur kepada Allah")],
         words=[("أَحْيِنِي", "hidupkanlah aku"), ("الْحَيَاةُ", "kehidupan"), ("خَيْرًا لِي", "lebih baik bagiku"),
                ("تَوَفَّنِي", "wafatkanlah aku"), ("الْوَفَاةُ", "kematian")],
         points=["Jangan mengharap mati karena kesulitan dunia.",
                 "Umur panjang orang beriman menambah kebaikan; setiap hari adalah kesempatan.",
                 "Seperti pohon: musim dingin selalu berganti musim semi."],
         msg=("Setiap musim ada akhirnya,", "dan Allah tahu waktu terbaik untukmu"),
         dalil="“Janganlah salah seorang dari kalian mengharapkan kematian karena musibah yang menimpanya. Jika ia terpaksa harus berbuat, hendaklah ia berdoa: ‘Allaahumma ahyinii maa kaanatil hayaatu khairan lii, wa tawaffanii idzaa kaanatil wafaatu khairan lii.’”",
         src="HR. AL-BUKHARI NO. 5671 · MUSLIM NO. 2680", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", panel=(244, 244, 240, 246), dsize=42, dot_y=720)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.1) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
TX, TY = 540, 1570

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(188)
    # cabang rekursif
    br = []; tips = []
    def grow(x, y, a, l, w, dep):
        x2, y2 = x + math.cos(a) * l, y + math.sin(a) * l
        br.append((x, y, x2, y2, w))
        if dep == 0: tips.append((x2, y2)); return
        for da in (-0.45 + rng.uniform(-0.15, 0.15), 0.4 + rng.uniform(-0.15, 0.15)):
            grow(x2, y2, a + da, l * rng.uniform(0.68, 0.8), w * 0.68, dep - 1)
        if rng.random() < 0.4: grow(x2, y2, a + rng.uniform(-0.1, 0.1), l * 0.6, w * 0.6, dep - 1)
    grow(TX, TY, -math.pi / 2, 180, 34, 7)
    _c["br"] = br
    leaves = []
    for x, y in tips:
        for q in range(3): leaves.append((x + rng.normal(0, 22), y + rng.normal(0, 18), rng.uniform(9, 16), rng.uniform(0, 1)))
    _c["leaves"] = leaves
    tree = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tree)
    for x, y, x2, y2, w in br: d.line([(x, y), (x2, y2)], fill=(70, 50, 44), width=max(2, int(w)))
    _c["tree"] = tree
    hill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hill)
    hd.ellipse((-300, TY - 60, W + 300, TY + 900), fill=(255, 255, 255, 255))
    _c["hillm"] = hill.split()[3]
    _c["fall"] = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(20, 50), rng.uniform(0, 6)) for _ in range(70)]
    return _c


def season_at(t):
    if FLAGS["cover"]: return 0.6
    P = prog(t, SEQ)
    return P * 4  # 0..4 (semi, panas, gugur, dingin, semi)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    s = season_at(t); i = min(int(s), 3); f = s - i
    sky = mix(SEASONS[i][0], SEASONS[i + 1][0], f)
    c = vgrad(W, H, [(0, mix(sky, (255, 255, 255), 0.3)), (1, sky)])
    hillc = [(150, 190, 120), (110, 170, 90), (190, 150, 90), (240, 244, 250), (150, 190, 120)]
    hc = mix(hillc[i], hillc[i + 1], f)
    c.paste(hc, (0, 0), A["hillm"])
    c.alpha_composite(A["tree"])
    # daun
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col_a = SEASONS[i][1]; col_b = SEASONS[i + 1][1]
    for x, y, r, th in A["leaves"]:
        if col_a and col_b: col = col_b if th < f else col_a; keep = 1
        elif col_a and not col_b: col = col_a; keep = 1 if th > f else 0
        elif not col_a and col_b: col = col_b; keep = 1 if th < f else 0
        else: keep = 0
        if keep: d.ellipse((x - r, y - r, x + r, y + r), fill=col + (230,))
    # salju di dahan musim dingin
    if 2.6 < s < 4.2:
        k = clamp(1 - abs(s - 3.3) / 0.9)
        for x, y, x2, y2, w in A["br"]:
            if w < 14: d.line([(x, y - 3), (x2, y2 - 3)], fill=(255, 255, 255, int(220 * k)), width=max(2, int(w * 0.5)))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.2)))
    # partikel jatuh (kelopak / daun / salju)
    if not cov:
        P2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(P2)
        kind = i if f < 0.5 else i + 1
        pc = {0: (246, 180, 200), 1: None, 2: (220, 120, 50), 3: (255, 255, 255), 4: (246, 180, 200)}[kind]
        if pc:
            for x0, ph, sp, ws in A["fall"]:
                y = ((ph * H + sp * t) % 1100) + 700
                x = x0 + 30 * math.sin(t * 0.8 + ws)
                r = 6 if kind != 3 else 5
                pd.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=pc + (200,))
            c.alpha_composite(P2.filter(ImageFilter.GaussianBlur(1.5)))
    names = ["MUSIM SEMI", "MUSIM PANAS", "MUSIM GUGUR", "MUSIM DINGIN", "SEMI KEMBALI"]
    if not cov and SEQ[0][0] <= t < T["T1"]:
        paste(c, text_img(names[min(int(s + 0.5), 4)], "sans", 26, ACC, weight=700, track=8), W / 2, 1800, 0.9)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.08)), 0.011, (500, 5000, 0.004), 1881)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 2 else "pop", 1882 + i), st + 0.2, 0.06, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1960)
    return finish(x, s, SEQ)


CAPTION = make_caption(188, "Serahkan Umur kepada Allah", "🌳", PH,
    "Ya Allah, hidupkanlah aku selama kehidupan itu lebih baik bagiku, dan wafatkanlah aku apabila kematian itu lebih baik bagiku.",
    "\"Janganlah salah seorang dari kalian mengharapkan kematian karena musibah yang menimpanya. Jika ia terpaksa harus berbuat, hendaklah ia berdoa: (doa di atas).\" (HR. Al-Bukhari no. 5671, Muslim no. 2680)",
    E["words"], E["points"], "#ujianhidup #putusasa #sabar #umur #harapan")


def cover(im):
    std_cover(im, BG, 188, "Serahkan Umur", "kepada Allah", "doa saat hidup terasa sangat berat", INK, ACC, 110, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
