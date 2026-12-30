"""338 · Kesederhanaan Rasulullah: tidur di atas tikar hingga berbekas di lambungnya, lalu bersabda: “Maa lii wa lid dunyaa, maa ana fid dunyaa illaa karaakibin istazhalla tahta syajaratin tsumma raaha wa tarakahaa” (HR. Tirmidzi no. 2377; Ibnu Majah no. 4109); “Jadilah di dunia seperti orang asing atau musafir” (HR. Bukhari no. 6416).
Gaya: teater siluet — layar kertas jingga bercahaya dari belakang, siluet hitam sebatang pohon di padang pasir; seekor unta berpelana datang, beristirahat sejenak di bawah naungan pohon, lalu berangkat lagi menuju cakrawala dan meninggalkan pohon itu. Tanpa sosok manusia."""
from rich3 import *

NAME = "338_karaakibin_istazhalla"
INK = (40, 24, 16); ACC = (210, 100, 30); BG = (250, 232, 200)
PH = [("كَرَاكِبٍ اسْتَظَلَّ تَحْتَ شَجَرَةٍ", "Karaakibin istazhalla tahta syajarah", "Seperti pengendara yang berteduh di bawah pohon", 88)]
REPS = 13
E = dict(no=338, title="Seperti Musafir Berteduh", sub="Kesederhanaan hidup Rasulullah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam tidur di atas tikar", "hingga anyamannya berbekas di lambung beliau."),
                ("Para sahabat berkata: “Wahai Rasulullah,", "bagaimana jika kami buatkan alas yang empuk?”"),
                ("Beliau menjawab: “Apa urusanku dengan dunia? Aku di dunia", "hanyalah seperti pengendara yang berteduh di bawah pohon.”")],
         words=[("رَاكِبٌ", "pengendara"), ("اسْتَظَلَّ", "berteduh"), ("شَجَرَةٌ", "pohon"),
                ("رَاحَ", "lalu pergi"), ("تَرَكَهَا", "meninggalkannya")],
         tips=["Gunakan dunia secukupnya", "Jangan terikat pada barang",
               "Sedekahkan yang tidak terpakai", "Syukuri tempat tidur yang sederhana",
               "Ingat bahwa perjalanan masih panjang", "Siapkan bekal untuk akhirat"],
         msg=("Dunia hanyalah tempat berteduh", "tujuan kita masih di depan"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Apa urusanku dengan dunia? Aku di dunia ini tidak lain hanyalah seperti seorang pengendara yang berteduh di bawah pohon, kemudian ia pergi dan meninggalkannya.”",
         src="HR. TIRMIDZI NO. 2377", says="", dsize=42,
         virt=[("Jadilah engkau di dunia seakan-akan orang asing atau seorang musafir.", "HR. BUKHARI NO. 6416"),
               ("Seandainya dunia di sisi Allah senilai sayap nyamuk, niscaya Dia tidak memberi minum orang kafir seteguk air pun.", "HR. TIRMIDZI NO. 2320")],
         when=[("SAAT INGIN MEMILIKI", "Tanya: perlukah?"),
               ("SAAT BERLEBIH", "Bagikan kepada yang butuh"),
               ("SETIAP MALAM", "Ingat perjalanan akhirat")],
         points=["Rasulullah hidup sederhana walau mampu kaya.",
                 "Dunia hanyalah persinggahan sejenak.",
                 "Zuhud adalah hati yang tidak terikat dunia."],
         reflect="Jika dunia hanya tempat berteduh, mengapa aku membangunnya seakan menetap selamanya?",
         panel=(252, 240, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TX, GY = 560, 1560


def camel(d, x, y, s, step, sit):
    k = INK + (255,)
    h = (1 - sit) * 1.0
    by = y - (150 * h + 70 * sit) * s
    # tubuh & punuk
    d.ellipse((x - 120 * s, by - 50 * s, x + 110 * s, by + 50 * s), fill=k)
    d.ellipse((x - 70 * s, by - 110 * s, x + 30 * s, by + 10 * s), fill=k)
    # pelana
    d.rounded_rectangle((x - 80 * s, by - 132 * s, x + 30 * s, by - 96 * s), 10, fill=k)
    d.line([(x - 70 * s, by - 132 * s), (x - 84 * s, by - 160 * s)], fill=k, width=int(8 * s))
    d.line([(x + 20 * s, by - 132 * s), (x + 34 * s, by - 160 * s)], fill=k, width=int(8 * s))
    # leher & kepala
    d.line([(x + 90 * s, by - 10 * s), (x + 150 * s, by - 110 * s)], fill=k, width=int(34 * s))
    d.ellipse((x + 130 * s, by - 150 * s, x + 210 * s, by - 100 * s), fill=k)
    d.ellipse((x + 136 * s, by - 160 * s, x + 158 * s, by - 136 * s), fill=k)
    # kaki
    if sit < 0.5:
        for i, lx in enumerate((-90, -55, 55, 85)):
            sw = 22 * math.sin(step + (0 if i % 2 else math.pi)) * s * (1 - sit * 2)
            d.line([(x + lx * s, by + 30 * s), (x + lx * s + sw, y)], fill=k, width=int(14 * s))
    else:
        d.ellipse((x - 130 * s, y - 40 * s, x + 120 * s, y + 4 * s), fill=k)
    d.line([(x - 118 * s, by - 10 * s), (x - 140 * s, by + 50 * s)], fill=k, width=int(6 * s))


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - 760) / 1.0, (yy - 1200) / 1.2)
    g = np.clip(1 - r / 1100, 0, 1)
    col = np.array([200, 90, 30], np.float32)[None, None] * (1 - g[..., None]) + np.array([255, 214, 140], np.float32)[None, None] * g[..., None]
    n = value_noise(W, H, 8, 2, 3381)
    col *= (0.95 + 0.07 * n)[..., None]
    c = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    k = INK + (255,)
    # bukit pasir
    pts = [(0, H)] + [(x, GY + 20 * math.sin(x / 180) + 10 * math.sin(x / 60)) for x in range(0, W + 20, 20)] + [(W, H)]
    d.polygon(pts, fill=k)
    far = [(0, GY)] + [(x, GY - 70 - 40 * math.sin(x / 260 + 1)) for x in range(0, W + 20, 20)] + [(W, GY)]
    d.polygon(far, fill=(120, 60, 30, 255))
    d.polygon(pts, fill=k)
    # pohon akasia
    d.line([(TX, GY), (TX + 10, GY - 260)], fill=k, width=28)
    for a, L in ((-0.9, 200), (-0.3, 170), (0.4, 190), (1.0, 150)):
        x1 = TX + 10 + math.sin(a) * L; y1 = GY - 260 - math.cos(a) * L * 0.6
        d.line([(TX + 10, GY - 240), (x1, y1)], fill=k, width=14)
    for x0, w in ((TX - 230, 240), (TX - 60, 260), (TX + 110, 220)):
        d.ellipse((x0, GY - 420, x0 + w, GY - 330), fill=k)
    d.ellipse((TX - 280, GY - 380, TX + 340, GY - 320), fill=k)
    _c["bg"] = c
    # kertas: tekstur & bingkai teater
    fr = layer(); df = ImageDraw.Draw(fr)
    df.rectangle((0, 820, 40, H), fill=(60, 20, 20, 255)); df.rectangle((W - 40, 820, W, H), fill=(60, 20, 20, 255))
    _c["frame"] = fr
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.45 if cov else (tt / 40.0) % 1
    # datang (0–0.3), duduk berteduh (0.3–0.65), pergi (0.65–1)
    if cyc < 0.3:
        u = ease(cyc / 0.3); x = -260 + (TX - 250 + 260) * u; sit = 0; s = 1.0
    elif cyc < 0.65:
        x = TX - 250; sit = ease(clamp((cyc - 0.3) / 0.08)) * (1 - ease(clamp((cyc - 0.57) / 0.08))); s = 1.0
    else:
        u = ease((cyc - 0.65) / 0.35); x = TX - 250 + (1280 - TX) * u; sit = 0; s = 1.0 - 0.45 * u
    step = tt * 3.2 if (cyc < 0.3 or cyc > 0.65) else 0
    l = layer(); d = ImageDraw.Draw(l)
    camel(d, x, GY + 6 - (30 * (1 - s)), s, step, sit)
    c.alpha_composite(l)
    # naungan pohon menggelap saat berteduh
    if 0.3 < cyc < 0.65:
        a = clamp((cyc - 0.3) / 0.1) * clamp((0.65 - cyc) / 0.1)
        paste(c, radial_glow(230, (255, 240, 200, int(40 * a)), 1.6), TX, GY - 350, 1)
    c.alpha_composite(A["frame"])
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3380, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("whoosh", "thump"))


CAPTION = make_caption2(E, "🌳", PH,
    "Seperti pengendara yang berteduh di bawah pohon.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Apa urusanku dengan dunia? Aku di dunia hanyalah seperti pengendara yang berteduh di bawah pohon, kemudian pergi dan meninggalkannya.\" (HR. Tirmidzi no. 2377)",
    "#zuhud #hidupsederhana #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 338, "Seperti Musafir", "Berteduh", "karaakibin istazhalla", INK, ACC, 116, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
