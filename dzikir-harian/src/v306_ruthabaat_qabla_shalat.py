"""306 · Amalan Nabi: menyegerakan berbuka dengan ruthab/kurma/air — “Kaana yufthiru ‘alaa ruthabaatin qabla an yushalliy” (HR. Abu Dawud no. 2356); “Laa yazaalun naasu bikhairin maa ‘ajjalul fithr” (HR. Bukhari no. 1957).
Gaya: lukisan cat minyak still life — mangkuk tembikar berisi kurma basah, kurma kering, dan secangkir air di atas kain beludru, cahaya senja menyapu dari jendela; sapuan kuas tebal (impasto)."""
from rich3 import *

NAME = "306_ruthabaat_qabla_shalat"
INK = (246, 236, 220); ACC = (226, 160, 80); BG = (36, 24, 20)
PH = [("كَانَ يُفْطِرُ عَلَىٰ رُطَبَاتٍ قَبْلَ أَنْ يُصَلِّيَ", "Kaana yufthiru ‘alaa ruthabaatin qabla an yushalliy", "Beliau berbuka dengan beberapa ruthab sebelum shalat", 64),
      ("لَا يَزَالُ النَّاسُ بِخَيْرٍ مَا عَجَّلُوا الْفِطْرَ", "Laa yazaalun naasu bikhairin maa ‘ajjalul fithr", "Manusia tetap baik selama menyegerakan berbuka", 64)]
REPS = 5
E = dict(no=306, title="Berbuka dengan Kurma", sub="Cara berbuka Rasulullah",
         story=[("Saat matahari terbenam, Nabi shallallahu ‘alaihi wa sallam", "segera berbuka, tidak menunda."),
                ("Beliau berbuka dengan beberapa ruthab (kurma basah).", "Jika tidak ada, dengan tamr (kurma kering)."),
                ("Jika tidak ada juga, beliau meneguk beberapa teguk air,", "lalu berdiri untuk shalat Maghrib.")],
         words=[("يُفْطِرُ", "berbuka"), ("رُطَبَاتٍ", "kurma basah"), ("يُصَلِّيَ", "shalat"),
                ("بِخَيْرٍ", "dalam kebaikan"), ("عَجَّلُوا", "menyegerakan")],
         tips=["Segera berbuka saat matahari terbenam", "Awali dengan kurma basah atau kering",
               "Jika tidak ada, cukup beberapa teguk air", "Berdoa saat berbuka, doa yang mustajab",
               "Berbuka ringan, lalu shalat Maghrib", "Bagikan takjil, raih pahala puasa orang lain"],
         msg=("Tiga butir kurma dan seteguk air", "kesederhanaan yang penuh kebaikan"),
         dalil="Anas bin Malik berkata: “Rasulullah shallallahu ‘alaihi wa sallam berbuka dengan beberapa ruthab sebelum shalat. Jika tidak ada ruthab, maka dengan beberapa tamr. Jika tidak ada, beliau meneguk beberapa teguk air.”",
         src="HR. ABU DAWUD NO. 2356", says="", dsize=42,
         virt=[("Manusia senantiasa dalam kebaikan selama mereka menyegerakan berbuka.", "HR. BUKHARI NO. 1957"),
               ("Barangsiapa memberi makan orang yang berbuka puasa, ia mendapat pahala seperti pahalanya tanpa mengurangi sedikit pun.", "HR. TIRMIDZI NO. 807")],
         when=[("SAAT MAGHRIB TIBA", "Segera, tanpa menunda"),
               ("SEBELUM SHALAT MAGHRIB", "Berbuka ringan dengan kurma atau air"),
               ("SAAT BERBUKA", "Berdoa: dzahabazh zhama-u…")],
         points=["Menyegerakan berbuka adalah tanda kebaikan umat.",
                 "Kurma dan air adalah menu berbuka Nabi yang sederhana.",
                 "Shalat Maghrib tetap didahulukan setelah berbuka ringan."],
         reflect="Apakah berbukaku sudah sederhana seperti berbukanya Nabi?",
         panel=(44, 30, 26, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def strokes(img, box, col, n, seed, L=(18, 40), w=(6, 12), jitter=18, ang=None):
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x = rng.uniform(x0, x1); y = rng.uniform(y0, y1)
        a = rng.uniform(0, math.pi) if ang is None else ang + rng.normal(0, 0.3)
        l = rng.uniform(*L)
        cc = tuple(int(clamp(v + rng.normal(0, jitter), 0, 255)) for v in col)
        d.line([(x - math.cos(a) * l / 2, y - math.sin(a) * l / 2), (x + math.cos(a) * l / 2, y + math.sin(a) * l / 2)], fill=cc + (230,), width=int(rng.uniform(*w)))


def date(img, cx, cy, rx, ry, rot, wet, seed):
    l = Image.new("RGBA", (int(rx * 3), int(rx * 3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(l); c0 = l.width / 2
    base = (140, 60, 30) if wet else (80, 40, 24)
    d.ellipse((c0 - rx, c0 - ry, c0 + rx, c0 + ry), fill=base + (255,))
    strokes(l, (c0 - rx * 0.8, c0 - ry * 0.7, c0 + rx * 0.8, c0 + ry * 0.7), base, 40, seed, (10, 24), (4, 8), 20, 0)
    m = Image.new("L", l.size, 0); ImageDraw.Draw(m).ellipse((c0 - rx, c0 - ry, c0 + rx, c0 + ry), fill=255)
    l.putalpha(Image.fromarray(np.minimum(np.array(l.split()[3]), np.array(m))))
    d = ImageDraw.Draw(l)
    if not wet:
        for k in range(5): d.arc((c0 - rx + k * 6, c0 - ry * 0.6, c0 + rx - k * 4, c0 + ry * 0.7), 200, 330, fill=(50, 24, 14, 160), width=3)
    d.ellipse((c0 - rx * 0.5, c0 - ry * 0.75, c0 + rx * 0.1, c0 - ry * 0.35), fill=(255, 220, 170, 150 if wet else 70))
    l = l.rotate(rot, resample=Image.BICUBIC)
    img.alpha_composite(l, (int(cx - c0), int(cy - c0)))


def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), BG + (255,))
    strokes(im, (0, 780, W, 1450), (60, 40, 30), 2600, 1, (30, 70), (10, 20), 6)
    # jendela cahaya senja di kiri atas
    strokes(im, (60, 840, 360, 1180), (190, 130, 80), 700, 2, (20, 50), (10, 18), 9, 1.2)
    # kain beludru merah
    strokes(im, (0, 1420, W, 1740), (110, 28, 34), 2400, 3, (30, 80), (10, 18), 7, 0.1)
    for k in range(6):
        strokes(im, (k * 190, 1440, k * 190 + 60, 1740), (140, 44, 44), 90, 10 + k, (40, 80), (8, 12), 6, 1.3)
    im = im.filter(ImageFilter.GaussianBlur(1.6))
    d = ImageDraw.Draw(im)
    d.rectangle((60, 840, 360, 1180), outline=(70, 46, 30), width=14)
    d.line([(210, 840), (210, 1180)], fill=(70, 46, 30), width=10); d.line([(60, 1010), (360, 1010)], fill=(70, 46, 30), width=10)
    # mangkuk tembikar
    bx, by = 450, 1450
    sh = blur_shape((560, 80), lambda dd: dd.ellipse((20, 10, 540, 70), fill=255), 18, (10, 4, 4), 160)
    im.alpha_composite(sh, (bx - 280, by - 10))
    d.chord((bx - 250, by - 180, bx + 250, by + 60), 0, 180, fill=(170, 110, 70))
    strokes(im, (bx - 230, by - 50, bx + 230, by + 40), (170, 110, 70), 300, 4, (20, 50), (6, 12), 18, 0)
    d = ImageDraw.Draw(im)
    d.ellipse((bx - 250, by - 110, bx + 250, by - 50), fill=(90, 50, 30))
    d.arc((bx - 250, by - 110, bx + 250, by - 50), 0, 180, fill=(210, 160, 110), width=8)
    # cangkir air
    cx, cy = 820, 1460
    im.alpha_composite(blur_shape((260, 60), lambda dd: dd.ellipse((10, 10, 250, 50), fill=255), 14, (10, 4, 4), 150), (cx - 130, cy - 20))
    d.polygon([(cx - 90, cy - 220), (cx + 90, cy - 220), (cx + 75, cy), (cx - 75, cy)], fill=(200, 200, 190, 255))
    strokes(im, (cx - 80, cy - 210, cx + 75, cy - 10), (190, 196, 190), 160, 5, (14, 30), (4, 8), 14, 1.57)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - 90, cy - 236, cx + 90, cy - 204), fill=(120, 150, 160))
    d.line([(cx - 60, cy - 190), (cx - 52, cy - 30)], fill=(255, 250, 230, 160), width=8)
    _c["bg"] = im
    rng = np.random.default_rng(3061)
    _c["dates"] = [(bx - 180 + k * 72 + rng.normal(0, 6), by - 110 - (k % 2) * 40 + rng.normal(0, 6), rng.uniform(-30, 30), k % 2 == 0) for k in range(6)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.5 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy()
    # kurma: tiga di depan (ruthab) disorot satu-satu
    for k, (x, y, r, wet) in enumerate(A["dates"]):
        date(c, x, y, 60, 40, r, wet, 3062 + k)
    # tiga kurma di atas piring kecil yang diambil satu per satu
    n = 3 - int(clamp(P / 0.85) * 3.999)
    d = ImageDraw.Draw(c)
    d.ellipse((150, 1580, 470, 1680), fill=(200, 190, 170)); d.ellipse((175, 1592, 445, 1668), fill=(225, 216, 196))
    for k in range(3):
        if k < n:
            date(c, 230 + k * 80, 1622, 54, 36, -10 + k * 12, True, 3070 + k)
    # cahaya senja bergerak pelan
    paste(c, radial_glow(420, (255, 170, 90, 70), 1.3), 210 + 40 * math.sin(tt * 0.05), 1000, 1)
    paste(c, radial_glow(300, (255, 190, 120, 40), 1.2), 500, 1380, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3060, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("drop", "thump"))


CAPTION = make_caption2(E, "🌴", PH,
    "Beliau berbuka dengan beberapa ruthab sebelum shalat. · Manusia senantiasa dalam kebaikan selama menyegerakan berbuka.",
    "Anas bin Malik berkata: \"Kaana rasuulullaahi shallallahu 'alaihi wa sallam yufthiru 'alaa ruthabaatin qabla an yushalliy…\" (HR. Abu Dawud no. 2356). Nabi bersabda: \"Laa yazaalun naasu bikhairin maa 'ajjalul fithr.\" (HR. Bukhari no. 1957)",
    "#berbuka #kurma #puasa #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 306, "Berbuka dengan", "Kurma", "yufthiru ‘alaa ruthabaat", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
