"""217 · Doa istri ‘Imran (ibunda Maryam): “Rabbi innii nadzartu laka maa fii bathnii muharraran fataqabbal minnii, innaka antas samii‘ul ‘aliim” (QS. Ali ‘Imran: 35).
Gaya: cat air lembut — sebutir benih di dalam lingkaran cahaya tumbuh menjadi tunas, lalu pohon kurma kecil berbuah (Maryam kelak dinaungi pohon kurma, QS. Maryam: 25)."""
from common import *
from rich2 import *

NAME = "217_doa_istri_imran_fataqabbal_minnii"
INK = (58, 52, 70); ACC = (170, 100, 120); BG = (246, 240, 236)
PH = [("رَبِّ إِنِّي نَذَرْتُ لَكَ مَا فِي بَطْنِي مُحَرَّرًا", "Rabbi innii nadzartu laka maa fii bathnii muharraran", "Ya Rabbku, sungguh aku bernazar kepada-Mu: anak yang dalam kandunganku menjadi hamba yang mengabdi (kepada-Mu)", 74),
      ("فَتَقَبَّلْ مِنِّي، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ", "fataqabbal minnii, innaka antas samii‘ul ‘aliim", "maka terimalah dariku; sungguh Engkaulah Yang Maha Mendengar, Maha Mengetahui", 80)]
REPS = 4
E = dict(no=217, title="Doa Seorang Ibu untuk Buah Hatinya", sub="Istri ‘Imran mempersembahkan anaknya untuk Allah",
         story=[("Istri ‘Imran lama merindukan seorang anak.", "Ketika akhirnya mengandung, ia bernazar…"),
                ("“Anak ini kupersembahkan untuk-Mu, ya Allah.”", "Ternyata yang lahir seorang putri: Maryam"),
                ("Allah menerimanya dengan penerimaan yang baik,", "dan menumbuhkannya dengan pertumbuhan yang baik")],
         words=[("نَذَرْتُ", "aku bernazar"), ("بَطْنِي", "kandunganku"), ("مُحَرَّرًا", "dibebaskan untuk mengabdi"),
                ("فَتَقَبَّلْ", "maka terimalah"), ("السَّمِيعُ", "Maha Mendengar"), ("الْعَلِيمُ", "Maha Mengetahui")],
         tips=["Anak adalah titipan, bukan milikku", "Niatkan anak untuk menjadi hamba Allah",
               "Doa sebelum lahir menjadi pondasi hidupnya", "Yang terpenting adalah diterima oleh Allah"],
         msg=("Doa seorang ibu hari ini", "bisa menjadi kemuliaan berabad-abad"),
         dalil="Allah Ta’ala berfirman: “(Ingatlah) ketika istri ‘Imran berkata: ‘Ya Rabbku, sesungguhnya aku bernazar kepada-Mu, anak yang dalam kandunganku menjadi hamba yang saleh dan berkhidmat (di Baitul Maqdis). Karena itu terimalah (nazar itu) dariku. Sesungguhnya Engkaulah Yang Maha Mendengar lagi Maha Mengetahui.’”",
         src="QS. ALI ‘IMRAN: 35", says="", dsize=38,
         virt=[("Allah menerimanya dengan baik dan menumbuhkannya dengan baik.", "QS. ALI ‘IMRAN: 37"),
               ("Maryam menjadi wanita pilihan di atas wanita seluruh alam.", "QS. ALI ‘IMRAN: 42")],
         when=[("SAAT MENGANDUNG", "Mendoakan janin sejak dalam kandungan"),
               ("SAAT BERAMAL", "“Fataqabbal minnii” setelah setiap amal"),
               ("SAAT MENDIDIK ANAK", "Menyerahkan hasil pendidikan kepada Allah")],
         how="Bagian “Rabbanaa taqabbal minnaa…” juga diucapkan Ibrahim saat membangun Ka‘bah (QS. Al-Baqarah: 127)",
         points=["Mendidik anak dimulai dari niat dan doa orang tua.",
                 "Selalu memohon agar amal diterima, bukan sekadar dikerjakan.",
                 "Allah Maha Mendengar bisikan hati seorang ibu."],
         reflect="Amal apa yang sudah kukerjakan, tetapi belum pernah kumohonkan agar diterima?",
         panel=(248, 244, 240, 248), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY, CR = 540, 1300, 360

_c = {}
def wash(size, col, seed, blur=30):
    rng = np.random.default_rng(seed)
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    w, h = size
    for _ in range(14):
        x, y = rng.uniform(w * 0.2, w * 0.8), rng.uniform(h * 0.2, h * 0.8); r = rng.uniform(w * 0.12, w * 0.3)
        d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=int(rng.uniform(60, 120)))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", size, col + (255,)); im.putalpha(m)
    return im


def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,))
    bg.alpha_composite(wash((W, 900), (236, 200, 210), 2171, 50), (0, 0))
    bg.alpha_composite(wash((W, 700), (200, 220, 236), 2172, 50), (0, 1200))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((CX - CR, CY - CR, CX + CR, CY + CR), fill=200)
    m = m.filter(ImageFilter.GaussianBlur(14))
    ci = Image.new("RGBA", (W, H), (252, 236, 214, 255)); ci.putalpha(m); bg.alpha_composite(ci)
    ImageDraw.Draw(bg).ellipse((CX - CR, CY - CR, CX + CR, CY + CR), outline=(210, 170, 150), width=3)
    _c["bg"] = bg
    gm = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(gm)
    gd.ellipse((CX - CR + 2, CY - CR + 2, CX + CR - 2, CY + CR - 2), fill=255)
    gd.rectangle((0, 0, W, CY + CR * 0.62 + 8), fill=0)
    gd.ellipse((CX - CR, CY + CR * 0.62 - 24, CX + CR, CY + CR * 0.62 + 40), fill=255)
    hm = Image.new("L", (W, H), 0); ImageDraw.Draw(hm).ellipse((CX - CR + 2, CY - CR + 2, CX + CR - 2, CY + CR - 2), fill=255)
    gm = Image.fromarray(np.minimum(np.array(gm), np.array(hm)))
    gr = vgrad(W, H, [(0, (196, 160, 120)), (0.7, (196, 160, 120)), (0.85, (176, 138, 100)), (1, (160, 124, 90))]); gr.putalpha(gm)
    _c["ground"] = gr
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.95 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    gy = CY + CR * 0.62
    c.alpha_composite(A["ground"])
    # benih -> tunas -> pohon kurma
    g1 = clamp(P / 0.2); g2 = clamp((P - 0.15) / 0.45); g3 = clamp((P - 0.55) / 0.4)
    d.ellipse((CX - 18, gy - 4, CX + 18, gy + 22), fill=(130, 84, 50))
    if g1 > 0:
        paste(c, radial_glow(60, (255, 230, 160, 160), 2), CX, gy, g1)
    hgt = 40 * g1 + 300 * ease(g2)
    if hgt > 2:
        pts = [(CX + 10 * math.sin(k / 6) * (k / 20), gy - hgt * k / 20) for k in range(21)]
        for k in range(20):
            wv = 8 + 22 * g2 * (1 - k / 28)
            d.line([pts[k], pts[k + 1]], fill=(150, 110, 70), width=int(wv))
            if g2 > 0.3 and k % 2 == 0: d.line([(pts[k][0] - wv / 2, pts[k][1]), (pts[k][0] + wv / 2, pts[k][1] - 4)], fill=(120, 84, 54), width=2)
        tx, ty = pts[-1]
        nf = 2 + int(6 * g2)
        sway = 3 * math.sin(t * 0.8)
        for i in range(nf):
            an = math.radians(-160 + i * (140 / max(1, nf - 1)) + sway)
            L = (60 + 190 * g2) * (0.85 + 0.15 * math.sin(i))
            ex, ey = tx + L * math.cos(an), ty + L * math.sin(an) * 0.8 + L * 0.25
            mx, my = (tx + ex) / 2, (ty + ey) / 2 - 30 * g2
            d.line([(tx, ty), (mx, my), (ex, ey)], fill=(110, 160, 110), width=max(5, int(12 * g2)), joint="curve")
            for k in range(1, 6):
                u = k / 6; px = tx + (ex - tx) * u; py = ty + (ey - ty) * u - 30 * g2 * math.sin(u * math.pi)
                d.line([(px, py), (px + 28 * g2 * math.cos(an + 1.2), py + 32 * g2)], fill=(130, 180, 120), width=6)
                d.line([(px, py), (px + 28 * g2 * math.cos(an - 1.2), py + 32 * g2)], fill=(130, 180, 120), width=6)
        if g3 > 0:
            for k in range(14):
                a = k * 0.9; r = 24 + (k % 4) * 10
                x, y = tx + r * math.cos(a) * 0.9, ty + 26 + r * 0.5 * abs(math.sin(a))
                rr = 13 * back_out(clamp(g3 * 14 - k))
                if rr > 0: d.ellipse((x - rr, y - rr * 1.2, x + rr, y + rr * 1.2), fill=(170, 80, 40))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (329.6, 0.05)), 0.010, (1500, 6000, 0.003), 2173)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 2 else "sparkle", 2174 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2190)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌱", PH,
    "Ya Rabbku, sungguh aku bernazar kepada-Mu: anak yang dalam kandunganku menjadi hamba yang mengabdi kepada-Mu, maka terimalah dariku. Sungguh Engkaulah Yang Maha Mendengar, Maha Mengetahui.",
    "Allah Ta'ala berfirman: \"(Ingatlah) ketika istri 'Imran berkata: 'Ya Rabbku, sesungguhnya aku bernazar kepada-Mu, anak yang dalam kandunganku menjadi hamba yang saleh dan berkhidmat (di Baitul Maqdis). Karena itu terimalah (nazar itu) dariku. Sesungguhnya Engkaulah Yang Maha Mendengar lagi Maha Mengetahui.'\" (QS. Ali 'Imran: 35)",
    "#doaibuhamil #doauntukanak #maryam #doaquran #parenting")


def cover(im):
    std_cover(im, BG, 217, "Doa Seorang Ibu", "untuk Buah Hatinya", "fataqabbal minnii innaka antas samii‘ul ‘aliim", INK, ACC, 112, 100)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
