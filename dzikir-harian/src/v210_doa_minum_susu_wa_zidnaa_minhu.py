"""210 · Doa ketika diberi makanan & minum susu: “Allaahumma baarik lanaa fiihi wa ath‘imnaa khairan minhu” / “…wa zidnaa minhu” (HR. Abu Dawud no. 3730, Tirmidzi no. 3455, hasan).
Gaya: ilustrasi tanah liat lembut (clay) — kendi menuang susu ke gelas, roti dan kurma di piring, padang rumput dan sapi di kejauhan; gelas penuh lalu bertambah."""
from common import *
from rich2 import *

NAME = "210_doa_minum_susu_wa_zidnaa_minhu"
INK = (60, 52, 46); ACC = (70, 130, 170); BG = (232, 240, 236)
PH = [("اللَّهُمَّ بَارِكْ لَنَا فِيهِ وَأَطْعِمْنَا خَيْرًا مِنْهُ", "Allaahumma baarik lanaa fiihi wa ath‘imnaa khairan minhu", "Ya Allah, berkahilah kami padanya dan berilah kami makanan yang lebih baik darinya", 76),
      ("اللَّهُمَّ بَارِكْ لَنَا فِيهِ وَزِدْنَا مِنْهُ", "Allaahumma baarik lanaa fiihi wa zidnaa minhu", "Ya Allah, berkahilah kami padanya dan tambahkanlah untuk kami darinya", 84)]
REPS = 4
E = dict(no=210, title="Doa Saat Makan dan Minum Susu", sub="Dua doa pendek, satu untuk makanan, satu untuk susu",
         story=[("Rasulullah mengajarkan doa khusus", "setelah Allah memberi kita rezeki makanan…"),
                ("Untuk makanan: mohon diberi yang lebih baik.", "Untuk susu: mohon ditambah, bukan diganti"),
                ("Sebab tidak ada yang dapat mencukupi", "sebagai makanan sekaligus minuman selain susu")],
         words=[("بَارِكْ", "berkahilah"), ("لَنَا", "untuk kami"), ("فِيهِ", "padanya"),
                ("أَطْعِمْنَا", "berilah kami makan"), ("خَيْرًا", "yang lebih baik"), ("زِدْنَا", "tambahkanlah")],
         tips=["Rezeki ini dari Allah, bukan dari usahaku semata", "Mohon berkah, bukan sekadar kenyang",
               "Ingat mereka yang hari ini belum makan", "Susu: minuman sekaligus makanan, nikmat yang sempurna",
               "Syukuri yang ada sambil memohon yang lebih baik"],
         msg=("Bukan banyaknya yang membuat cukup,", "tetapi berkah dari Allah"),
         dalil="“Barangsiapa diberi makanan oleh Allah, hendaklah ia mengucapkan: ‘Allaahumma baarik lanaa fiihi wa ath‘imnaa khairan minhu.’ Dan barangsiapa diberi minum susu oleh Allah, hendaklah ia mengucapkan: ‘Allaahumma baarik lanaa fiihi wa zidnaa minhu.’ Karena tidak ada sesuatu yang mencukupi (sebagai) makanan dan minuman selain susu.”",
         src="HR. ABU DAWUD NO. 3730 · TIRMIDZI NO. 3455 · HASAN", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", dsize=38,
         virt=[("Susu satu-satunya yang mencukupi sebagai makanan dan minuman.", "HR. ABU DAWUD NO. 3730"),
               ("Susu murni disebut Allah sebagai minuman yang lezat dan nikmat.", "QS. AN-NAHL: 66")],
         when=[("SETELAH DIBERI MAKAN", "Doa pertama, termasuk saat dijamu orang lain"),
               ("SAAT MINUM SUSU", "Doa kedua: mohon ditambah"),
               ("DIAWALI BISMILLAH", "Sebelum makan dan minum, lalu ditutup dengan hamdalah")],
         points=["Setiap rezeki layak disambut dengan doa keberkahan.",
                 "Ada adab khusus untuk nikmat yang istimewa.",
                 "Mengajarkan doa ini kepada anak-anak saat minum susu."],
         reflect="Makanan apa hari ini yang kusantap tanpa sempat mendoakan keberkahannya?",
         panel=(240, 246, 242, 248), dot_y=680, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
GX, GY = 720, 1545     # gelas (dasar)

_c = {}
def soft(shape_fn, size, col, sh=18):
    im = Image.new("RGBA", size, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    shape_fn(d, col)
    hl = Image.new("RGBA", size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
    shape_fn(hd, tuple(min(255, v + 30) for v in col))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (226, 238, 236)), (0.55, (236, 242, 236)), (1, (222, 214, 200))])
    d = ImageDraw.Draw(bg)
    # jendela padang rumput
    d.rounded_rectangle((90, 820, 520, 1180), 40, fill=(190, 222, 240))
    d.ellipse((40, 1020, 600, 1300), fill=(150, 200, 130)); d.rectangle((90, 1100, 520, 1180), fill=(150, 200, 130))
    d.ellipse((270, 1040, 360, 1090), fill=(250, 250, 246)); d.ellipse((340, 1030, 380, 1064), fill=(250, 250, 246))
    d.ellipse((290, 1050, 316, 1072), fill=(60, 50, 50)); d.ellipse((322, 1058, 344, 1074), fill=(60, 50, 50))
    for x in (282, 300, 330, 348): d.line([(x, 1084), (x, 1104)], fill=(250, 250, 246), width=7)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((90, 820, 520, 1180), 40, fill=255)
    win = bg.copy(); bg2 = vgrad(W, H, [(0, (226, 238, 236)), (0.55, (236, 242, 236)), (1, (222, 214, 200))]); bg2.paste(win, (0, 0), m)
    bg = bg2; d = ImageDraw.Draw(bg)
    d.rounded_rectangle((90, 820, 520, 1180), 40, outline=(250, 250, 246), width=16)
    # meja
    d.rounded_rectangle((-40, 1500, W + 40, 1580), 30, fill=(200, 150, 110)); d.rectangle((0, 1560, W, H), fill=(180, 130, 96))
    # piring roti & kurma
    d.ellipse((90, 1440, 430, 1530), fill=(250, 248, 240)); d.ellipse((120, 1452, 400, 1518), fill=(236, 232, 222))
    d.rounded_rectangle((150, 1400, 300, 1480), 40, fill=(220, 160, 90)); d.arc((170, 1410, 280, 1470), 200, 340, fill=(240, 190, 120), width=6)
    for k in range(4): d.ellipse((290 + k * 22, 1462 - (k % 2) * 8, 330 + k * 22, 1490 - (k % 2) * 8), fill=(110, 50, 30))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # tuang setiap frasa kedua (susu); naik bertahap
    lvl = 0.0; pour = 0.0
    for i, (s, e, _) in enumerate(SEQ):
        if i % 2 == 1:
            u = clamp((t - s) / (e - s))
            lvl += u / REPS
            if 0 < u < 1: pour = 1
    if cov: lvl, pour = 0.75, 1
    d = ImageDraw.Draw(c)
    gw, gh = 230, 360
    x0, y0 = GX - gw / 2, GY - gh
    # isi susu
    top = GY - 16 - (gh - 40) * min(1.0, lvl)
    d.polygon([(x0 + 14 + (top - y0) * 0.06, top), (x0 + gw - 14 - (top - y0) * 0.06, top), (x0 + gw - 30, GY - 14), (x0 + 30, GY - 14)], fill=(252, 252, 248))
    d.ellipse((x0 + 14 + (top - y0) * 0.06, top - 10, x0 + gw - 14 - (top - y0) * 0.06, top + 10), fill=(255, 255, 255))
    # gelas
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    gd.polygon([(x0, y0), (x0 + gw, y0), (x0 + gw - 26, GY), (x0 + 26, GY)], outline=(170, 200, 210, 230), width=6)
    gd.ellipse((x0, y0 - 14, x0 + gw, y0 + 14), outline=(170, 200, 210, 230), width=5)
    gd.line([(x0 + 26, y0 + 30), (x0 + 40, GY - 30)], fill=(255, 255, 255, 160), width=8)
    c.alpha_composite(G)
    # kendi miring menuang
    tilt = 62 if pour else 10
    J = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); jd = ImageDraw.Draw(J)
    jd.ellipse((40, 60, 220, 240), fill=(110, 160, 190)); jd.rectangle((90, 20, 170, 100), fill=(110, 160, 190))
    jd.polygon([(170, 24), (214, 10), (176, 50)], fill=(110, 160, 190)); jd.arc((0, 80, 90, 190), 90, 270, fill=(90, 140, 170), width=16)
    jd.ellipse((70, 90, 120, 140), fill=(150, 196, 220))
    Jr = J.resize((360, 360)).rotate(-tilt, resample=Image.BICUBIC, expand=True)
    jx, jy = GX - 230, y0 - 170
    c.alpha_composite(Jr, (int(jx - Jr.width / 2), int(jy - Jr.height / 2)))
    if pour:
        ang = math.radians(tilt); vx, vy = 192 * 360 / 260 - 180, 30 * 360 / 260 - 180
        sx = jx + vx * math.cos(ang) - vy * math.sin(ang); sy = jy + vx * math.sin(ang) + vy * math.cos(ang)
        wob = 4 * math.sin(t * 20)
        d.line([(sx, sy), (GX - 10 + wob, top)], fill=(252, 252, 248), width=14)
        for k in range(3):
            a = t * 9 + k * 2
            d.ellipse((GX - 10 + 30 * math.cos(a) - 6, top - 14 - abs(16 * math.sin(a)) - 6, GX - 10 + 30 * math.cos(a) + 6, top - 14 - abs(16 * math.sin(a)) + 6), fill=(255, 255, 255))
    if lvl >= 0.999:
        paste(c, radial_glow(200, (255, 250, 220, 120), 2), GX, GY - 150, 0.6 + 0.4 * math.sin(t * 2))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((130.8, 0.35), (196, 0.3), (246.9, 0.2), (329.6, 0.06)), 0.010, (2500, 7000, 0.002), 2101)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        if i % 2 == 1:
            for k in range(6): place(s, sfx("drop", 2102 + i * 6 + k), st + 0.3 + k * 0.5, 0.035, 0.2)
        else: place(s, sfx("bead", 2160 + i), st + 0.2, 0.06, -0.2)
    rich_sfx2(s, T, E, 2180)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🥛", PH,
    "Ya Allah, berkahilah kami padanya dan berilah kami makanan yang lebih baik darinya. Ya Allah, berkahilah kami padanya dan tambahkanlah untuk kami darinya.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Barangsiapa diberi makanan oleh Allah, hendaklah ia mengucapkan: Allaahumma baarik lanaa fiihi wa ath'imnaa khairan minhu. Dan barangsiapa diberi minum susu oleh Allah, hendaklah ia mengucapkan: Allaahumma baarik lanaa fiihi wa zidnaa minhu. Karena tidak ada sesuatu yang mencukupi (sebagai) makanan dan minuman selain susu.\" (HR. Abu Dawud no. 3730, Tirmidzi no. 3455, hasan)",
    "#doaminumsusu #doamakan #adabmakan #berkah #doaanak")


def cover(im):
    std_cover(im, BG, 210, "Doa Saat Makan", "& Minum Susu", "allaahumma baarik lanaa fiihi wa zidnaa minhu", INK, ACC, 116, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
