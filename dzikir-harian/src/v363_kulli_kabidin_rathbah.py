"""363 · Kasih sayang kepada hewan — Rasulullah menceritakan seorang lelaki yang kehausan turun ke sumur dan minum; ia melihat seekor anjing menjilati tanah karena haus, lalu turun lagi, mengisi sepatu kulitnya dengan air, menggigitnya sambil memanjat, dan memberi minum anjing itu. Allah berterima kasih kepadanya dan mengampuninya. “Fii kulli kabidin rathbatin ajr” (HR. Bukhari no. 2363; Muslim no. 2244).
Gaya: ilustrasi buku pelajaran antik berpotongan melintang — sumur digambar dalam penampang tanah berlapis (tanah, pasir, batu, air) dengan arsiran dan label; sepatu kulit diturunkan dengan tali, terisi air, ditarik naik, lalu seekor anjing kurus di permukaan minum; rumput dan bunga tumbuh di sekitar sumur sebagai tanda ampunan. Tanpa sosok manusia."""
from rich3 import *

NAME = "363_kulli_kabidin_rathbah"
INK = (70, 56, 40); ACC = (60, 120, 140); BG = (240, 230, 206)
PH = [("فِي كُلِّ كَبِدٍ رَطْبَةٍ أَجْرٌ", "Fii kulli kabidin rathbatin ajr", "Pada setiap makhluk yang bernyawa ada pahala", 108)]
REPS = 12
E = dict(no=363, title="Memberi Minum Hewan", sub="Setiap makhluk hidup ada pahalanya",
         story=[("Seorang lelaki kehausan dalam perjalanan, lalu turun ke sumur dan minum.", "Saat naik, ia melihat seekor anjing menjilati tanah karena haus."),
                ("Ia turun lagi, mengisi sepatu kulitnya dengan air,", "menggigitnya sambil memanjat, lalu memberi minum anjing itu."),
                ("Rasulullah shallallahu ‘alaihi wa sallam bersabda: Allah berterima kasih kepadanya", "dan mengampuninya. Pada setiap makhluk yang bernyawa ada pahala.")],
         words=[("كُلِّ", "setiap"), ("كَبِدٍ", "hati, jiwa"), ("رَطْبَةٍ", "yang basah (hidup)"),
                ("أَجْرٌ", "pahala"), ("سَقَى", "memberi minum")],
         tips=["Sediakan air minum untuk burung dan kucing", "Beri makan hewan yang kelaparan",
               "Jangan membebani hewan melebihi kemampuannya", "Rawat hewan peliharaan dengan baik",
               "Jangan menyakiti hewan untuk hiburan", "Ajari anak menyayangi makhluk Allah"],
         msg=("Seteguk air untuk makhluk kecil", "ampunan yang besar dari Allah"),
         dalil="Allah Ta'ala berfirman: “Dan tidak ada satu makhluk melata pun di bumi melainkan Allah yang menjamin rezekinya. Dia mengetahui tempat kediamannya dan tempat penyimpanannya.”",
         src="QS. HUD: 6", says="", dsize=42,
         virt=[("Sesungguhnya Allah mewajibkan berbuat baik (ihsan) terhadap segala sesuatu.", "HR. MUSLIM NO. 1955"),
               ("Bertakwalah kepada Allah dalam urusan hewan-hewan yang tidak dapat berbicara ini.", "HR. ABU DAWUD NO. 2548")],
         when=[("MUSIM KEMARAU", "Letakkan wadah air"),
               ("MELIHAT HEWAN LAPAR", "Beri makan secukupnya"),
               ("SETIAP HARI", "Rawat dengan kasih")],
         points=["Berbuat baik kepada hewan berpahala.",
                 "Amal kecil bisa mendatangkan ampunan.",
                 "Islam memerintahkan ihsan kepada semua makhluk."],
         reflect="Makhluk kecil apa di sekitarku yang bisa kutolong hari ini?",
         panel=(246, 238, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
WX, GY, WD = 400, 1230, 90      # sumur: pusat x, permukaan tanah, setengah lebar
LAYERS = [(GY, 1340, (176, 140, 96), "TANAH"), (1340, 1460, (214, 190, 140), "PASIR"), (1460, 1580, (150, 140, 130), "BATU"), (1580, 1720, (110, 160, 190), "AIR")]


def hatch(d, box, col, step=14, ang=1):
    x0, y0, x1, y1 = box
    for k in range(int(x0 - (y1 - y0)), int(x1), step):
        d.line([(k, y1), (k + (y1 - y0) * ang, y0)], fill=col, width=1)


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 3, 3631)
    c = Image.fromarray(np.clip(np.array([236, 224, 198], np.float32)[None, None] * (0.95 + 0.05 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    for y0, y1, col, lab in LAYERS:
        d.rectangle((0, y0, W, y1), fill=col)
        hatch(d, (0, y0, W, y1), tuple(int(v * 0.8) for v in col), 16)
        d.line([(0, y0), (W, y0)], fill=INK, width=2)
        d.text((W - 40, (y0 + y1) / 2), lab, font=font("serif", 30, 700), fill=INK, anchor="rm")
    # lubang sumur
    d.rectangle((WX - WD, GY, WX + WD, 1700), fill=(60, 50, 44))
    d.rectangle((WX - WD, 1620, WX + WD, 1700), fill=(80, 140, 180))
    for y in range(GY, 1620, 40):
        d.line([(WX - WD, y), (WX - WD + 18, y)], fill=(120, 110, 100), width=3)
        d.line([(WX + WD - 18, y), (WX + WD, y)], fill=(120, 110, 100), width=3)
    # bibir sumur batu
    for k in range(-2, 3):
        d.rounded_rectangle((WX - WD - 40 + (k + 2) * 30 * 0, GY - 50, WX + WD + 40, GY), 8, fill=(170, 160, 150), outline=INK, width=2)
    d.line([(WX - WD - 30, GY - 50), (WX - WD - 30, GY - 170)], fill=(110, 80, 50), width=8)
    d.line([(WX + WD + 30, GY - 50), (WX + WD + 30, GY - 170)], fill=(110, 80, 50), width=8)
    d.line([(WX - WD - 40, GY - 170), (WX + WD + 40, GY - 170)], fill=(110, 80, 50), width=10)
    # label gaya buku pelajaran
    d.text((80, 935), "Gbr. 1 — Penampang sumur di jalan gurun", font=font("serif", 30, 600), fill=INK, anchor="lm")
    _c["bg"] = c
    return _c


def dog(d, x, y, drink, tt):
    col = (150, 110, 70)
    d.ellipse((x - 70, y - 50, x + 50, y), fill=col, outline=INK, width=2)
    hx = x + 60; hy = y - 50 + drink * 40
    d.ellipse((hx - 26, hy - 22, hx + 26, hy + 18), fill=col, outline=INK, width=2)
    d.polygon([(hx + 16, hy - 4), (hx + 46, hy + 4), (hx + 18, hy + 14)], fill=col, outline=INK)
    d.polygon([(hx - 16, hy - 20), (hx - 6, hy - 42), (hx + 2, hy - 18)], fill=(120, 84, 50))
    for k in (-56, -30, 10, 34):
        d.line([(x + k, y - 6), (x + k, y + 40)], fill=INK, width=6)
    d.line([(x - 70, y - 36), (x - 104, y - 70 - 8 * math.sin(tt * 4) * drink)], fill=INK, width=6)
    if drink > 0.5:
        d.ellipse((hx + 30, hy + 14, hx + 70, hy + 28), fill=(110, 170, 200))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.8 if cov else (tt / 40.0) % 1
    # sepatu kulit: turun 0.05-0.3, terisi 0.3-0.4, naik 0.4-0.6, dituang 0.6-0.75
    if cyc < 0.3: sy = GY - 150 + (1640 - GY + 150) * ease(clamp((cyc - 0.05) / 0.25))
    elif cyc < 0.4: sy = 1640
    elif cyc < 0.6: sy = 1640 - (1640 - GY + 150) * ease((cyc - 0.4) / 0.2)
    else: sy = GY - 150
    full = clamp((cyc - 0.3) / 0.1) * (1 - clamp((cyc - 0.62) / 0.1))
    pour = 0.6 < cyc < 0.75
    sxx = WX if not pour else WX + 150 * ease(clamp((cyc - 0.6) / 0.05))
    d.line([(WX, GY - 170), (sxx, sy - 40)], fill=(150, 120, 80), width=3)
    tilt = 0.6 if pour else 0
    shoe = [(-40, -30), (10, -30), (14, 10), (50, 16), (52, 34), (-40, 34)]
    pts = [(sxx + x * math.cos(tilt) - y * math.sin(tilt), sy + x * math.sin(tilt) + y * math.cos(tilt)) for x, y in shoe]
    d.polygon(pts, fill=(120, 76, 40), outline=INK)
    if full > 0.3:
        d.ellipse((sxx - 34, sy - 34, sxx + 6, sy - 22), fill=(110, 170, 200))
    if pour:
        for k in range(6):
            u = ((tt * 2 + k / 6) % 1)
            d.ellipse((sxx + 50 + u * 30 - 5, sy + 20 + u * 60 - 5, sxx + 50 + u * 30 + 5, sy + 20 + u * 60 + 5), fill=(110, 170, 200))
    drink = clamp((cyc - 0.62) / 0.1)
    dog(d, 760, GY - 10, drink, tt)
    # tanah dijilat (haus) sebelum minum
    if cyc < 0.6:
        d.text((760, GY - 130), "haus…", font=font("hand", 40), fill=INK, anchor="mm")
    # tumbuhan & bunga tanda ampunan
    grow = ease(clamp((cyc - 0.75) / 0.15)) * (1 - ease(clamp((cyc - 0.95) / 0.05)))
    if grow > 0:
        for k, gx in enumerate((150, 220, 600, 680, 920, 990)):
            h = 70 * grow * (0.7 + 0.3 * (k % 2))
            d.line([(gx, GY), (gx, GY - h)], fill=(70, 130, 70), width=5)
            d.ellipse((gx - 6 - 10, GY - h * 0.5 - 8, gx - 6 + 10, GY - h * 0.5 + 8), fill=(90, 150, 80))
            d.ellipse((gx - 14 * grow, GY - h - 14 * grow, gx + 14 * grow, GY - h + 14 * grow), fill=[(240, 120, 120), (250, 210, 90), (240, 160, 200)][k % 3], outline=INK)
        d.text((W / 2, 1000), "Allah berterima kasih kepadanya dan mengampuninya", font=font("hand", 36), fill=ACC + (int(255 * grow),), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3630, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("drop", "paper"))


CAPTION = make_caption2(E, "🐕", PH,
    "Pada setiap makhluk yang bernyawa ada pahala.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda tentang lelaki yang memberi minum anjing yang kehausan: \"Allah berterima kasih kepadanya dan mengampuninya.\" Para sahabat bertanya apakah berbuat baik kepada hewan berpahala. Beliau bersabda: \"Pada setiap makhluk yang bernyawa ada pahala.\" (HR. Bukhari no. 2363)",
    "#sayanghewan #ihsan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 363, "Memberi Minum", "Hewan", "fii kulli kabidin rathbatin ajr", INK, ACC, 116, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
