"""256 · Doa ketika hendak tidur: “Al-hamdu lillaahil ladzii ath‘amanaa wa saqaanaa, wa kafaanaa wa aawaanaa, fakam mimman laa kaafiya lahu wa laa mu’wii” (HR. Muslim no. 2715 — dari Anas bin Malik).
Gaya: kampung rumah panggung kayu isometrik di malam hari — jendela-jendela menyala satu per satu, asap dapur mengepul, lalu lampu-lampu meredup tenang saat penghuninya beristirahat."""
from rich3 import *

NAME = "256_athamanaa_wa_saqaanaa_wa_aawaanaa"
INK = (244, 236, 214); ACC = (250, 196, 96); BG = (18, 28, 46)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا", "Al-hamdu lillaahil ladzii ath‘amanaa wa saqaanaa", "Segala puji bagi Allah yang telah memberi kami makan dan minum", 88),
      ("وَكَفَانَا وَآوَانَا", "wa kafaanaa wa aawaanaa", "mencukupi kami dan memberi kami tempat bernaung", 108),
      ("فَكَمْ مِمَّنْ لَا كَافِيَ لَهُ وَلَا مُؤْوِيَ", "fakam mimman laa kaafiya lahu wa laa mu’wii", "Betapa banyak orang yang tidak memiliki pencukup dan pemberi naungan", 86)]
REPS = 4
E = dict(no=256, title="Yang Memberi Kami Naungan", sub="Doa syukur ketika hendak tidur",
         story=[("Malam tiba. Perut kenyang, dahaga hilang,", "dan ada atap yang menaungi kepala…"),
                ("Rasulullah shallallahu ‘alaihi wa sallam, saat menuju pembaringan,", "memuji Allah atas semua nikmat sederhana itu."),
                ("Lalu beliau mengingat:", "betapa banyak orang yang tak punya tempat berteduh.")],
         words=[("أَطْعَمَنَا", "memberi kami makan"), ("سَقَانَا", "memberi kami minum"), ("كَفَانَا", "mencukupi kami"),
                ("آوَانَا", "memberi kami naungan"), ("مُؤْوِيَ", "pemberi tempat berlindung")],
         tips=["Syukuri atap di atas kepalamu", "Ingat saudara yang tidur tanpa rumah",
               "Habiskan makanan, jangan mubazir", "Bersedekahlah agar orang lain ikut kenyang",
               "Nikmat sederhana adalah nikmat besar", "Tutup hari dengan pujian kepada Allah"],
         msg=("Lampu-lampu kampung padam satu per satu;", "yang tersisa adalah syukur yang menyala"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu, bahwa Rasulullah shallallahu ‘alaihi wa sallam apabila menuju tempat tidurnya mengucapkan: “Al-hamdu lillaahil ladzii ath‘amanaa wa saqaanaa, wa kafaanaa wa aawaanaa, fakam mimman laa kaafiya lahu wa laa mu’wii.”",
         src="HR. MUSLIM NO. 2715", says="", dsize=42,
         virt=[("Dan jika kamu menghitung nikmat Allah, niscaya kamu tidak akan mampu menghitungnya.", "QS. IBRAHIM: 34"),
               ("Barang siapa di pagi hari merasa aman di rumahnya, sehat badannya, dan memiliki makanan hari itu, seakan-akan dunia telah dikumpulkan untuknya.", "HR. AT-TIRMIDZI NO. 2346")],
         when=[("MENJELANG TIDUR", "Saat menuju tempat tidur"),
               ("SETELAH MAKAN MALAM", "Mensyukuri hidangan dan minuman"),
               ("SAAT MELIHAT KEKURANGAN ORANG", "Menumbuhkan syukur dan empati")],
         points=["Empat nikmat disebut: makan, minum, kecukupan, dan tempat tinggal.",
                 "Syukur bertambah dengan mengingat orang yang tidak memilikinya.",
                 "Doa ini menumbuhkan kepedulian sosial sebelum tidur."],
         reflect="Siapa di sekitarku yang malam ini mungkin tidur dalam kekurangan?",
         panel=(16, 24, 40, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
HOUSES = [(250, 1010, 1.0), (640, 960, 0.9), (890, 1150, 0.95), (420, 1260, 1.1), (780, 1420, 1.15), (230, 1520, 1.05), (560, 1600, 1.2)]
_c = {}


def house(d, x, y, s, lit, roofc, wallc):
    w = 120 * s; hh = 90 * s; dp = 70 * s
    # tiang
    for dx in (-w * 0.8, -w * 0.1, w * 0.4, w * 0.9):
        d.line([(x + dx, y), (x + dx, y + 70 * s)], fill=(70, 50, 36), width=int(6 * s))
    # dinding depan (kiri) & samping (kanan) isometrik
    L = [(x - w, y - hh * 0.0), (x, y + dp * 0.5), (x, y - hh + dp * 0.5), (x - w, y - hh)]
    R = [(x, y + dp * 0.5), (x + w, y), (x + w, y - hh), (x, y - hh + dp * 0.5)]
    d.polygon(L, fill=wallc); d.polygon(R, fill=tuple(int(v * 0.78) for v in wallc))
    # atap pelana
    ap = (x - w * 0.5 + w * 0.5, y - hh - 80 * s + dp * 0.25)
    d.polygon([(x - w - 14 * s, y - hh + 6 * s), (x - 10 * s, y - hh + dp * 0.5 + 12 * s), (ap[0] - 10 * s, ap[1] + 10 * s), (x - w * 0.5 - 14 * s, y - hh - 80 * s)], fill=roofc)
    d.polygon([(x - 10 * s, y - hh + dp * 0.5 + 12 * s), (x + w + 14 * s, y - hh + 6 * s), (x + w * 0.5 + 10 * s, y - hh - 86 * s), (ap[0] - 10 * s, ap[1] + 10 * s)], fill=tuple(int(v * 0.8) for v in roofc))
    # jendela
    wc = mix((40, 46, 66), (255, 206, 110), lit)
    for f in (0.3, 0.7):
        px = x - w + w * f; py = y - hh * 0.55 + dp * 0.5 * f
        d.polygon([(px - 16 * s, py - 18 * s), (px + 16 * s, py - 18 * s + 8 * s), (px + 16 * s, py + 18 * s + 8 * s), (px - 16 * s, py + 18 * s)], fill=wc)
    return (x - w * 0.5, y - hh * 0.5)


def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, BG + (255,)), (0.5, (30, 44, 74, 255)), (0.75, (40, 60, 70, 255)), (1, (26, 40, 40, 255))])
    d = ImageDraw.Draw(sky)
    rng = np.random.default_rng(2561)
    for _ in range(90):
        x, y, r = rng.uniform(0, W), rng.uniform(720, 1000), rng.uniform(1, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 240, 220))
    # tanah berumput isometrik
    d.polygon([(-100, 1200), (540, 860), (W + 100, 1200), (W + 100, H), (-100, H)], fill=(34, 58, 50))
    for _ in range(200):
        x, y = rng.uniform(0, W), rng.uniform(1000, H)
        d.line([(x, y), (x + rng.uniform(-4, 4), y - rng.uniform(6, 14))], fill=(50, 84, 62), width=2)
    _c["bg"] = sky
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.7 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    paste(c, radial_glow(70, (255, 246, 210, 255), 2.0), 880, 820, 1.0)
    d = ImageDraw.Draw(c); d.ellipse((860, 800, 900, 840), fill=(255, 248, 226))
    nH = len(HOUSES)
    for k, (x, y, s) in enumerate(sorted(HOUSES, key=lambda h: h[1])):
        on = clamp(P * nH * 1.6 - k)            # menyala
        off = clamp((P - 0.85) / 0.15 * nH - (nH - 1 - k)) * 0.55  # meredup tenang di akhir
        lit = clamp(on - off)
        if lit > 0.05: paste(c, radial_glow(int(110 * s), (255, 190, 90, 110), 1.6), x - 60 * s, y - 50 * s, lit); d = ImageDraw.Draw(c)
        house(d, x, y, s, lit, (120, 60, 40), (150, 106, 70))
        if on > 0.5 and k % 2 == 0:
            sm = layer(); ds = ImageDraw.Draw(sm)
            for j in range(5):
                ph = (tt * 0.18 + j * 0.2 + k * 0.13) % 1
                sx, sy = x + 70 * s + ph * 40, y - 150 * s - ph * 160
                r = 10 + ph * 22
                ds.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(170, 180, 196, int(90 * (1 - ph) * min(1, ph * 5))))
            c.alpha_composite(sm.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(c)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2560, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.2), (174.6, 0.05)), ("pop", "bead"), noise=(1500, 5000, 0.002))


CAPTION = make_caption2(E, "🏡", PH,
    "Segala puji bagi Allah yang telah memberi kami makan dan minum, mencukupi kami, dan memberi kami tempat bernaung. Betapa banyak orang yang tidak memiliki pencukup dan pemberi naungan.",
    "Dari Anas bin Malik radhiyallahu 'anhu, bahwa Rasulullah shallallahu 'alaihi wa sallam apabila menuju tempat tidurnya mengucapkan: \"Al-hamdu lillaahil ladzii ath'amanaa wa saqaanaa, wa kafaanaa wa aawaanaa, fakam mimman laa kaafiya lahu wa laa mu'wii.\" (HR. Muslim no. 2715)",
    "#doatidur #syukur #alhamdulillah #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 256, "Yang Memberi", "Kami Naungan", "al-hamdu lillaahil ladzii aawaanaa", INK, ACC, 140, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
