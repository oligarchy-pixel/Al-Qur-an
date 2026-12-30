"""332 · Wasiat Rasulullah tentang tetangga — “Maa zaala Jibriilu yuushiinii bil jaar” (HR. Bukhari no. 6014; Muslim no. 2624); “Jika engkau memasak kuah, perbanyaklah airnya dan perhatikan tetanggamu” (HR. Muslim no. 2625).
Gaya: ilustrasi mid-century modern (gaya 1950-an) — deretan rumah beratap miring dengan warna mustard, teal, salmon, dan bentuk bintang “atomik”; semangkuk sup berpindah dari satu rumah ke rumah lain di sepanjang garis putus-putus, jendela-jendela menyala hangat. Tanpa sosok manusia."""
from rich3 import *

NAME = "332_yuushiinii_bil_jaar"
INK = (40, 46, 52); ACC = (214, 110, 70); BG = (246, 238, 220)
PH = [("مَا زَالَ جِبْرِيلُ يُوصِينِي بِالْجَارِ", "Maa zaala Jibriilu yuushiinii bil jaar", "Jibril terus berwasiat kepadaku tentang tetangga", 86)]
REPS = 12
E = dict(no=332, title="Wasiat tentang Tetangga", sub="Hingga dikira akan menjadi ahli waris",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "Jibril terus-menerus berwasiat kepadaku tentang tetangga."),
                ("Begitu seringnya, hingga aku mengira", "tetangga akan dijadikan ahli waris."),
                ("Kepada Abu Dzar beliau berpesan: jika memasak kuah,", "perbanyak airnya, dan bagikan kepada tetanggamu.")],
         words=[("مَا زَالَ", "terus-menerus"), ("يُوصِينِي", "berwasiat kepadaku"), ("بِالْجَارِ", "tentang tetangga"),
                ("مَرَقَةً", "kuah, sup"), ("وَتَعَاهَدْ", "dan perhatikanlah")],
         tips=["Bagikan sebagian masakan", "Tegur sapa dan senyum setiap bertemu",
               "Jenguk tetangga yang sakit", "Jaga suara dan kebisingan",
               "Bantu saat mereka kesulitan", "Jangan mengganggu dengan lisan dan tangan"],
         msg=("Semangkuk kuah yang dibagi", "menghangatkan satu kampung"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Jibril terus-menerus berwasiat kepadaku tentang tetangga, hingga aku mengira bahwa ia akan menjadikannya ahli waris.”",
         src="HR. BUKHARI NO. 6014", says="", dsize=44,
         virt=[("Wahai Abu Dzar, jika engkau memasak kuah, perbanyaklah airnya dan perhatikanlah tetanggamu.", "HR. MUSLIM NO. 2625"),
               ("Barang siapa beriman kepada Allah dan hari akhir, hendaklah ia berbuat baik kepada tetangganya.", "HR. MUSLIM NO. 48")],
         when=[("SAAT MEMASAK", "Lebihkan untuk tetangga"),
               ("SETIAP HARI", "Sapa dan doakan kebaikan"),
               ("SAAT SUSAH", "Hadir dan membantu")],
         points=["Hak tetangga sangat ditekankan oleh Jibril.",
                 "Berbagi makanan menumbuhkan kasih sayang.",
                 "Tidak mengganggu tetangga adalah tanda iman."],
         reflect="Kapan terakhir kali aku mengirim sesuatu untuk tetanggaku?",
         panel=(250, 244, 230, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
HOUSES = [(150, 1240, (230, 180, 70)), (400, 1200, (70, 160, 160)), (660, 1250, (230, 130, 110)), (910, 1210, (120, 150, 90)),
          (270, 1560, (90, 120, 170)), (540, 1590, (230, 180, 70)), (810, 1560, (70, 160, 160))]


def star(d, x, y, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.25
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col)


def house(d, x, base, col, k):
    w = 190; h = 150
    roofs = [((x - w / 2 - 20, base - h), (x + w / 2 + 20, base - h - 70)),
             ((x - w / 2 - 20, base - h - 70), (x + w / 2 + 20, base - h))]
    a, b = roofs[k % 2]
    d.polygon([(x - w / 2, base), (x - w / 2, base - h), (x + w / 2, base - h), (x + w / 2, base)], fill=col, outline=INK)
    d.polygon([(a[0], a[1]), (b[0], b[1]), (b[0], base - h), (a[0], base - h)], fill=(250, 244, 230), outline=INK)
    d.polygon([(a[0], a[1]), (b[0], b[1]), (b[0], b[1] + 16), (a[0], a[1] + 16)], fill=INK)
    d.rectangle((x + 30, base - 90, x + 70, base), fill=(250, 244, 230), outline=INK)
    d.line([(x - w / 2 - 30, base), (x + w / 2 + 30, base)], fill=INK, width=4)


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), (240, 228, 200, 255))
    d = ImageDraw.Draw(c)
    d.ellipse((620, 860, 1020, 1060), fill=(236, 214, 170))
    d.rectangle((0, 1320, W, H), fill=(214, 200, 160))
    d.rectangle((0, 1640, W, H), fill=(198, 186, 146))
    rng = np.random.default_rng(3321)
    for _ in range(14):
        star(d, rng.uniform(40, W - 40), rng.uniform(860, 1060), rng.uniform(10, 22), (220, 120, 80))
    # pohon bulat mid-century
    for x, y in ((40, 1300), (1040, 1620), (40, 1640)):
        d.line([(x, y), (x, y - 90)], fill=INK, width=6)
        d.ellipse((x - 46, y - 190, x + 46, y - 70), fill=(110, 150, 90), outline=INK, width=3)
    for k, (x, b, col) in enumerate(HOUSES): house(d, x, b, col, k)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    l = layer(); d = ImageDraw.Draw(l)
    order = [0, 1, 2, 3, 6, 5, 4]
    pts = [(HOUSES[i][0] - 40, HOUSES[i][1] - 60) for i in order]
    cyc = 0.5 if cov else (tt / 42.0) % 1
    seg = cyc * (len(pts) - 1)
    si = min(len(pts) - 2, int(seg)); u = ease(seg - si)
    # jendela menyala untuk rumah yang telah dikunjungi
    for j, i in enumerate(order):
        x, b, _ = HOUSES[i]
        lit = j <= si + (1 if u > 0.9 else 0)
        wc = (255, 220, 120, 255) if lit else (90, 100, 110, 255)
        d.rectangle((x - 70, b - 120, x - 10, b - 66), fill=wc, outline=INK)
        d.line([(x - 40, b - 120), (x - 40, b - 66)], fill=INK, width=2)
        if lit:
            paste(l, radial_glow(60, (255, 220, 140, 70), 1.6), x - 40, b - 92, 1)
    # garis putus-putus perjalanan
    for j in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[j], pts[j + 1]
        n = int(math.hypot(x1 - x0, y1 - y0) / 22)
        for s in range(n):
            if s % 2: continue
            a0 = s / n; a1 = (s + 1) / n
            arc = lambda a: (x0 + (x1 - x0) * a, y0 + (y1 - y0) * a - 80 * math.sin(math.pi * a))
            d.line([arc(a0), arc(a1)], fill=ACC + (200,), width=4)
    # mangkuk sup
    (x0, y0), (x1, y1) = pts[si], pts[si + 1]
    bx = x0 + (x1 - x0) * u; by = y0 + (y1 - y0) * u - 80 * math.sin(math.pi * u) - 30
    d.chord((bx - 46, by - 30, bx + 46, by + 40), 0, 180, fill=(250, 250, 244), outline=INK, width=3)
    d.ellipse((bx - 46, by - 4, bx + 46, by + 14), fill=(230, 150, 70), outline=INK, width=2)
    for k in (-18, 0, 18):
        y = by - 30 - 8 * math.sin(tt * 3 + k)
        d.arc((bx + k - 8, y - 26, bx + k + 8, y), 100, 260, fill=INK + (160,), width=3)
    c.alpha_composite(l)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3320, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("pop", "paper"))


CAPTION = make_caption2(E, "🏘️", PH,
    "Jibril terus berwasiat kepadaku tentang tetangga.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jibril terus-menerus berwasiat kepadaku tentang tetangga, hingga aku mengira ia akan menjadikannya ahli waris.\" (HR. Bukhari no. 6014)",
    "#tetangga #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 332, "Wasiat tentang", "Tetangga", "yuushiinii bil jaar", INK, ACC, 116, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
