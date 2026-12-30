"""337 · Pola makan Rasulullah: tidak memenuhi perut — “Fa tsulutsun litha‘aamihi wa tsulutsun lisyaraabihi wa tsulutsun linafasih” (HR. Tirmidzi no. 2380; Ibnu Majah no. 3349); “Mukmin makan dengan satu usus” (HR. Bukhari no. 5393).
Gaya: seni pasir dalam botol kaca (sand art) — corong menuang pasir berwarna terakota (makanan) mengisi sepertiga bawah, lalu pasir biru (minuman) sepertiga tengah; sepertiga atas dibiarkan kosong, hanya butir-butir udara yang berputar lembut (napas). Tanpa sosok manusia."""
from rich3 import *

NAME = "337_tsulutsun_lithaaamih"
INK = (60, 44, 34); ACC = (60, 130, 170); BG = (248, 242, 232)
PH = [("فَثُلُثٌ لِطَعَامِهِ وَثُلُثٌ لِشَرَابِهِ وَثُلُثٌ لِنَفَسِهِ", "Fa tsulutsun litha‘aamihi wa tsulutsun lisyaraabihi wa tsulutsun linafasih", "Sepertiga untuk makanan, sepertiga untuk minuman, sepertiga untuk napas", 70)]
REPS = 11
E = dict(no=337, title="Sepertiga untuk Makanan", sub="Perut yang tidak dipenuhi",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam dan keluarganya", "sering melewati hari dengan makanan yang sangat sederhana."),
                ("Beliau bersabda: tidak ada wadah yang lebih buruk", "yang dipenuhi anak Adam daripada perutnya."),
                ("Cukuplah beberapa suap untuk menegakkan punggung;", "jika harus lebih, sepertiga makanan, sepertiga minum, sepertiga napas.")],
         words=[("ثُلُثٌ", "sepertiga"), ("لِطَعَامِهِ", "untuk makanannya"), ("لِشَرَابِهِ", "untuk minumannya"),
                ("لِنَفَسِهِ", "untuk napasnya"), ("لُقَيْمَاتٌ", "beberapa suap")],
         tips=["Berhenti sebelum kenyang", "Makan perlahan, kunyah dengan baik",
               "Ambil secukupnya di piring", "Tidak makan sebelum lapar",
               "Minum di sela makan seperlunya", "Sisakan ruang untuk bernapas lega"],
         msg=("Perut yang lapang", "hati yang ringan untuk ibadah"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Tidaklah anak Adam memenuhi wadah yang lebih buruk daripada perutnya. Cukuplah bagi anak Adam beberapa suap yang menegakkan punggungnya. Jika harus, maka sepertiga untuk makanannya, sepertiga untuk minumannya, dan sepertiga untuk napasnya.”",
         src="HR. TIRMIDZI NO. 2380", says="", dsize=38,
         virt=[("Orang mukmin makan dengan satu usus, sedangkan orang kafir makan dengan tujuh usus.", "HR. BUKHARI NO. 5393"),
               ("Makanan untuk satu orang cukup untuk dua, makanan dua orang cukup untuk empat.", "HR. MUSLIM NO. 2059")],
         when=[("SEBELUM MAKAN", "Niatkan untuk kuat beribadah"),
               ("SAAT MAKAN", "Ingat sepertiga"),
               ("SEBELUM KENYANG", "Berhenti dan bersyukur")],
         points=["Kenyang berlebihan memberatkan ibadah.",
                 "Nabi mengajarkan porsi yang seimbang.",
                 "Makan secukupnya adalah syukur dan kesehatan."],
         reflect="Apakah aku berhenti makan saat cukup, atau saat sudah tak sanggup lagi?",
         panel=(250, 246, 238, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, BOT, TOPY, BW = W / 2 - 110, 1700, 1040, 290


def bottle_poly():
    pts = []
    for k in range(41):
        y = TOPY + (BOT - TOPY) * k / 40
        u = (y - TOPY) / (BOT - TOPY)
        w = BW * (0.42 if u < 0.12 else 0.42 + 0.58 * clamp((u - 0.12) / 0.14) ** 0.6)
        pts.append((CX - w, y))
    right = [(2 * CX - x, y) for x, y in reversed(pts)]
    return pts + right


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 50, 3, 3371)
    c = Image.fromarray(np.clip(np.array([236, 224, 206], np.float32)[None, None] * (0.94 + 0.08 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    d.rectangle((0, 1700, W, H), fill=(204, 184, 156))
    d.ellipse((CX - 330, 1680, CX + 330, 1730), fill=(170, 150, 124))
    _c["bg"] = c
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(bottle_poly(), fill=255)
    _c["mask"] = m
    # tekstur pasir
    g = value_noise(W, H, 1.5, 1, 3372)
    _c["grain"] = g
    _c["yy"] = yy; _c["xx"] = xx
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.8 if cov else (tt / 40.0) % 1
    inner_top = TOPY + (BOT - TOPY) * 0.26
    H3 = (BOT - inner_top) / 3
    f1 = ease(clamp((cyc - 0.05) / 0.3)); f2 = ease(clamp((cyc - 0.4) / 0.3))
    reset = clamp((cyc - 0.93) / 0.07)
    y1 = BOT - H3 * f1; y2 = BOT - H3 - H3 * f2
    yy = A["yy"]; xx = A["xx"]; g = A["grain"]
    wave = 8 * np.sin(xx / 40 + 1.3)
    sand = np.zeros((H, W, 4), np.float32)
    l1 = (yy > y1 + wave) & (yy < BOT)
    l2 = (yy > y2 + wave * 0.7) & (yy <= y1 + wave) if f2 > 0 else np.zeros_like(l1)
    c1 = np.array([196, 104, 60], np.float32); c2 = np.array([90, 150, 200], np.float32)
    sand[l1, :3] = c1 * (0.85 + 0.3 * g[l1])[:, None]
    sand[l2, :3] = c2 * (0.85 + 0.3 * g[l2])[:, None]
    sand[..., 3] = (l1 | l2) * 255 * (1 - reset)
    sm = Image.fromarray(sand.astype(np.uint8))
    clip = Image.new("RGBA", (W, H), (0, 0, 0, 0)); clip.paste(sm, (0, 0), A["mask"])
    c.alpha_composite(clip)
    d = ImageDraw.Draw(c)
    # udara (napas) di sepertiga atas
    air = layer(); da = ImageDraw.Draw(air)
    for k in range(18):
        a = tt * 0.4 + k * 0.7
        x = CX + (BW * 0.7) * math.sin(a * 0.7 + k) * 0.8
        y = inner_top + 30 + (H3 - 60) * (0.5 + 0.45 * math.sin(a * 0.5 + k * 1.7))
        r = 6 + 4 * math.sin(a + k)
        da.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 150))
    clip2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); clip2.paste(air, (0, 0), A["mask"])
    c.alpha_composite(clip2)
    # aliran pasir dari corong
    if 0.05 < cyc < 0.7:
        col = (196, 104, 60) if cyc < 0.38 else (90, 150, 200)
        yt = y1 if cyc < 0.38 else y2
        for k in range(30):
            y = TOPY - 80 + (yt - TOPY + 80) * ((k / 30 + tt * 1.5) % 1)
            d.ellipse((CX - 4 + 3 * math.sin(k), y - 3, CX + 4 + 3 * math.sin(k), y + 3), fill=col)
    d.polygon([(CX - 70, TOPY - 160), (CX + 70, TOPY - 160), (CX + 10, TOPY - 70), (CX - 10, TOPY - 70)], fill=(230, 220, 200), outline=INK)
    # kaca botol
    poly = bottle_poly()
    d.line(poly + [poly[0]], fill=INK, width=4)
    d.line([(CX - BW * 0.75, 1300), (CX - BW * 0.75, 1640)], fill=(255, 255, 255, 180), width=10)
    # label sepertiga
    f = font("hand", 42)
    for i, (lab, col) in enumerate((("sepertiga napas", (120, 120, 130)), ("sepertiga minum", ACC), ("sepertiga makan", (176, 86, 50)))):
        y = inner_top + H3 * (i + 0.5)
        d.line([(CX + BW + 10, y), (CX + BW + 40, y)], fill=INK, width=2)
        d.text((CX + BW + 50, y), lab, font=f, fill=col, anchor="lm")
    for i in range(1, 3):
        y = inner_top + H3 * i
        for x in range(int(CX - BW), int(CX + BW), 24): d.line([(x, y), (x + 12, y)], fill=INK + (120,), width=2)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3370, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("paper", "bead"))


CAPTION = make_caption2(E, "⏳", PH,
    "Sepertiga untuk makanan, sepertiga untuk minuman, sepertiga untuk napas.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidaklah anak Adam memenuhi wadah yang lebih buruk daripada perutnya... sepertiga untuk makanannya, sepertiga untuk minumannya, dan sepertiga untuk napasnya.\" (HR. Tirmidzi no. 2380)",
    "#polamakansunnah #sehatalanabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 337, "Sepertiga untuk", "Makanan", "tsulutsun litha‘aamih", INK, ACC, 116, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
