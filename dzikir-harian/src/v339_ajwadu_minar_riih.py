"""339 · Kedermawanan Rasulullah di bulan Ramadhan — “Ajwadu bil khairi minar riihil mursalah” (HR. Bukhari no. 6; Muslim no. 2308); beliau tidak pernah diminta sesuatu lalu berkata “tidak” (HR. Bukhari no. 6034).
Gaya: seni generatif flow field — ribuan butir cahaya emas dan putih terbawa arus angin bergaris lengkung dari kiri ke kanan di langit malam Ramadhan berbulan sabit, menyebar ke deretan rumah kecil di bawah yang jendelanya menyala ketika kebaikan tiba. Tanpa sosok manusia."""
from rich3 import *

NAME = "339_ajwadu_minar_riih"
INK = (236, 236, 246); ACC = (250, 200, 100); BG = (16, 20, 44)
PH = [("أَجْوَدُ بِالْخَيْرِ مِنَ الرِّيحِ الْمُرْسَلَةِ", "Ajwadu bil khairi minar riihil mursalah", "Lebih dermawan dalam kebaikan daripada angin yang berhembus", 80)]
REPS = 12
E = dict(no=339, title="Dermawan Laksana Angin", sub="Kedermawanan Rasulullah di bulan Ramadhan",
         story=[("Ibnu Abbas radhiyallahu ‘anhuma berkata: Rasulullah", "shallallahu ‘alaihi wa sallam adalah manusia paling dermawan."),
                ("Dan beliau paling dermawan di bulan Ramadhan,", "ketika Jibril menemuinya setiap malam untuk tadarus Al-Qur'an."),
                ("Saat itu beliau lebih dermawan dalam kebaikan", "daripada angin yang berhembus — merata, tak pilih kasih.")],
         words=[("أَجْوَدُ", "paling dermawan"), ("بِالْخَيْرِ", "dalam kebaikan"), ("الرِّيحِ", "angin"),
                ("الْمُرْسَلَةِ", "yang dihembuskan"), ("يُدَارِسُهُ", "bertadarus dengannya")],
         tips=["Sedekah setiap hari, walau kecil", "Beri makan orang berbuka",
               "Bantu tanpa ditanya", "Jangan menolak yang meminta",
               "Dermawan dengan ilmu dan waktu", "Perbanyak saat Ramadhan"],
         msg=("Angin tidak memilih rumah", "kebaikan pun begitu"),
         dalil="Ibnu Abbas radhiyallahu ‘anhuma berkata: “Rasulullah shallallahu ‘alaihi wa sallam adalah manusia paling dermawan, dan beliau paling dermawan di bulan Ramadhan saat Jibril menemuinya. Jibril menemuinya setiap malam Ramadhan untuk bertadarus Al-Qur'an. Sungguh Rasulullah lebih dermawan dalam kebaikan daripada angin yang berhembus.”",
         src="HR. BUKHARI NO. 6", says="", dsize=36,
         virt=[("Tidaklah Rasulullah shallallahu ‘alaihi wa sallam diminta sesuatu lalu beliau berkata: tidak.", "HR. BUKHARI NO. 6034"),
               ("Barang siapa memberi makan orang yang berbuka puasa, ia mendapat pahala seperti pahalanya tanpa mengurangi sedikit pun.", "HR. TIRMIDZI NO. 807")],
         when=[("SETIAP HARI", "Sedekah walau sedikit"),
               ("BULAN RAMADHAN", "Lipatgandakan kebaikan"),
               ("SAAT DIMINTA", "Usahakan tidak menolak")],
         points=["Rasulullah adalah manusia paling dermawan.",
                 "Ramadhan adalah musim kedermawanan.",
                 "Kebaikan yang merata seperti angin."],
         reflect="Siapa yang bisa merasakan ‘angin’ kebaikanku hari ini?",
         panel=(24, 30, 60, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
NP = 340
HX = [90, 230, 380, 530, 690, 840, 990]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.clip((yy - 800) / 1100, 0, 1)
    col = np.array([18, 22, 50], np.float32)[None, None] * (1 - g[..., None]) + np.array([60, 40, 90], np.float32)[None, None] * g[..., None]
    c = Image.fromarray(col.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    rng = np.random.default_rng(3391)
    for _ in range(120):
        x, y = rng.uniform(0, W), rng.uniform(820, 1400); r = rng.uniform(1, 2.6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, int(rng.uniform(80, 220))))
    d.ellipse((800, 900, 920, 1020), fill=(255, 236, 170)); d.ellipse((830, 885, 950, 1005), fill=(18, 22, 50))
    _c["sky"] = c
    _c["p"] = np.stack([rng.uniform(0, 1, NP), rng.uniform(0, 1, NP), rng.uniform(0.6, 1.4, NP), rng.uniform(0, 6.28, NP)], 1)
    hs = layer(); dh = ImageDraw.Draw(hs)
    dh.rectangle((0, 1690, W, H), fill=(20, 16, 34, 255))
    for i, x in enumerate(HX):
        h = 90 + (i * 37) % 60
        dh.rectangle((x - 55, 1690 - h, x + 55, 1690), fill=(30, 24, 48, 255))
        if i % 2: dh.pieslice((x - 40, 1690 - h - 50, x + 40, 1690 - h + 30), 180, 360, fill=(30, 24, 48, 255))
        else: dh.polygon([(x - 64, 1690 - h), (x, 1690 - h - 50), (x + 64, 1690 - h)], fill=(30, 24, 48, 255))
    _c["houses"] = hs
    return _c


def pos(p, tt):
    x0, y0, sp, ph = p
    x = ((x0 + tt * 0.022 * sp) % 1.2) - 0.1
    X = x * W
    Y = 1000 + y0 * 600 + 70 * math.sin(X / 210 + ph) + 40 * math.sin(X / 90 + tt * 0.3 + ph) + x * 140
    return X, Y


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["sky"].copy()
    l = layer(); d = ImageDraw.Draw(l)
    dens = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(tt * 0.06))
    hits = [0.0] * len(HX)
    for i, p in enumerate(A["p"]):
        if i > NP * dens: break
        pts = [pos(p, tt - k * 0.5) for k in range(6)]
        gold = i % 3 != 0
        col = (255, 210, 120) if gold else (230, 236, 255)
        for k in range(5):
            a = int(200 * (1 - k / 5))
            if abs(pts[k][0] - pts[k + 1][0]) > 150: break
            d.line([pts[k], pts[k + 1]], fill=col + (a,), width=3 if k == 0 else 2)
        x, y = pts[0]
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=col + (255,))
        if y > 1500:
            j = min(range(len(HX)), key=lambda q: abs(HX[q] - x))
            if abs(HX[j] - x) < 70: hits[j] += 1
    glow = l.filter(ImageFilter.GaussianBlur(5))
    c.alpha_composite(glow); c.alpha_composite(l)
    c.alpha_composite(A["houses"])
    d = ImageDraw.Draw(c)
    for i, x in enumerate(HX):
        h = 90 + (i * 37) % 60
        lit = clamp(0.35 + hits[i] * 0.25)
        wc = tuple(int(60 + (255 - 60) * lit * v) for v in (1, 0.82, 0.5))
        d.rectangle((x - 18, 1690 - h + 26, x + 18, 1690 - h + 66), fill=wc)
        if lit > 0.5: paste(c, radial_glow(60, (255, 210, 130, int(80 * lit)), 1.6), x, 1690 - h + 46, 1)
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3390, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("whoosh", "sparkle"))


CAPTION = make_caption2(E, "🌬️", PH,
    "Lebih dermawan dalam kebaikan daripada angin yang berhembus.",
    "Ibnu Abbas radhiyallahu ‘anhuma berkata: \"Rasulullah shallallahu ‘alaihi wa sallam adalah manusia paling dermawan, dan paling dermawan di bulan Ramadhan... lebih dermawan dalam kebaikan daripada angin yang berhembus.\" (HR. Bukhari no. 6)",
    "#dermawan #ramadhan #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 339, "Dermawan", "Laksana Angin", "ajwadu minar riihil mursalah", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
