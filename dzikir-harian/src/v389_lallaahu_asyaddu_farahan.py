"""389 · Allah lebih gembira dengan taubat hamba-Nya — perumpamaan seorang musafir yang kehilangan untanya beserta bekal di padang tandus, lalu tertidur putus asa; ketika bangun, untanya berdiri di sisinya. “Lallaahu asyaddu farahan bitaubati ‘abdihi” (HR. Muslim no. 2747; Bukhari no. 6309).
Gaya: gurun malam dengan siluet — bukit pasir bergelombang di bawah langit penuh bintang dan bulan sabit; sebuah pohon tunggal dan tikar kecil yang ditinggalkan; seekor unta dengan pelana dan kantong bekal berjalan pelan dari cakrawala, kembali hingga berlutut di samping pohon, lalu fajar merekah. Tanpa sosok manusia."""
from rich3 import *

NAME = "389_lallaahu_asyaddu_farahan"
INK = (240, 232, 220); ACC = (250, 190, 110); BG = (16, 18, 40)
PH = [("لَلَّهُ أَشَدُّ فَرَحًا بِتَوْبَةِ عَبْدِهِ", "Lallaahu asyaddu farahan bitaubati ‘abdih", "Sungguh Allah lebih gembira dengan taubat hamba-Nya", 100)]
REPS = 12
E = dict(no=389, title="Allah Gembira dengan Taubat", sub="Seperti yang menemukan untanya kembali",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: sungguh Allah lebih gembira dengan taubat hamba-Nya", "daripada seseorang yang kehilangan untanya di padang tandus."),
                ("Bekal makan dan minumnya ada di atas unta itu. Ia putus asa,", "lalu berbaring di bawah pohon menunggu ajal."),
                ("Ketika terbangun, untanya berdiri di sisinya.", "Ia memegang tali kekangnya dengan sangat gembira.")],
         words=[("أَشَدُّ", "lebih sangat"), ("فَرَحًا", "gembira"), ("بِتَوْبَةِ", "dengan taubat"),
                ("عَبْدِهِ", "hamba-Nya"), ("رَاحِلَتَهُ", "kendaraannya (unta)")],
         tips=["Jangan menunda taubat", "Akui kesalahan kepada Allah dengan jujur",
               "Menyesal dan berhenti dari dosa", "Bertekad tidak mengulanginya",
               "Kembalikan hak orang yang dizalimi", "Perbanyak istighfar setiap hari"],
         msg=("Pintu taubat selalu terbuka", "Allah menyambut yang kembali"),
         dalil="Allah Ta'ala berfirman: “Katakanlah: Wahai hamba-hamba-Ku yang melampaui batas terhadap diri mereka sendiri! Janganlah kamu berputus asa dari rahmat Allah. Sesungguhnya Allah mengampuni dosa-dosa semuanya.”",
         src="QS. AZ-ZUMAR: 53", says="", dsize=38,
         virt=[("Allah membentangkan tangan-Nya di malam hari untuk menerima taubat orang yang berbuat dosa di siang hari, hingga matahari terbit dari barat.", "HR. MUSLIM NO. 2759"),
               ("Setiap anak Adam pernah bersalah, dan sebaik-baik orang yang bersalah adalah yang bertaubat.", "HR. TIRMIDZI NO. 2499")],
         when=[("SETELAH KHILAF", "Segera kembali"),
               ("WAKTU SAHUR", "Istighfar"),
               ("SETIAP HARI", "Seratus kali taubat")],
         points=["Allah sangat gembira dengan taubat hamba-Nya.",
                 "Jangan pernah putus asa dari rahmat Allah.",
                 "Sebaik-baik orang yang bersalah adalah yang bertaubat."],
         reflect="Dosa apa yang selama ini membuatku ragu untuk kembali kepada Allah?",
         panel=(26, 28, 56, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TREE = (300, 1520)


def camel(d, x, y, s, step, kneel, col):
    leg = 120 * s * (1 - 0.6 * kneel)
    by = y - leg
    # kaki
    for i, dx in enumerate((-60, -40, 50, 70)):
        sw = 14 * s * math.sin(step + i * math.pi / 2) * (1 - kneel)
        d.line([(x + dx * s, by), (x + dx * s + sw, y)], fill=col, width=int(10 * s))
    # badan + punuk
    d.ellipse((x - 90 * s, by - 50 * s, x + 90 * s, by + 20 * s), fill=col)
    d.ellipse((x - 40 * s, by - 100 * s, x + 30 * s, by - 20 * s), fill=col)
    # pelana dan kantong bekal
    d.rectangle((x - 30 * s, by - 96 * s, x + 20 * s, by - 80 * s), fill=(170, 60, 50))
    d.ellipse((x - 70 * s, by - 50 * s, x - 30 * s, by + 4 * s), fill=(120, 90, 60))
    d.ellipse((x + 20 * s, by - 50 * s, x + 60 * s, by + 4 * s), fill=(120, 90, 60))
    # leher dan kepala (menghadap kiri)
    d.line([(x - 80 * s, by - 20 * s), (x - 120 * s, by - 100 * s)], fill=col, width=int(26 * s))
    d.ellipse((x - 160 * s, by - 122 * s, x - 108 * s, by - 90 * s), fill=col)
    d.line([(x + 88 * s, by - 20 * s), (x + 100 * s, by + 20 * s)], fill=col, width=int(6 * s))
    # tali kekang terjuntai
    d.line([(x - 150 * s, by - 100 * s), (x - 170 * s, by - 20 * s)], fill=(170, 60, 50), width=int(3 * s))


def assets():
    if _c: return _c
    rng = np.random.default_rng(3891)
    _c["stars"] = [(rng.uniform(0, W), rng.uniform(900, 1300), rng.uniform(1, 3), rng.uniform(0, 6)) for _ in range(90)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.78 if cov else (tt / 44.0) % 1
    dawn = ease(clamp((cyc - 0.72) / 0.18)) * (1 - ease(clamp((cyc - 0.95) / 0.05)))
    sky_top = tuple(int(BG[i] * (1 - dawn) + (60, 50, 100)[i] * dawn) for i in range(3))
    sky_bot = tuple(int((40, 40, 80)[i] * (1 - dawn) + (250, 170, 120)[i] * dawn) for i in range(3))
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, 560, [(0, sky_top + (255,)), (1, sky_bot + (255,))]), (0, 880))
    d = ImageDraw.Draw(c)
    for (x, y, r, ph) in A["stars"]:
        a = int(255 * (0.5 + 0.5 * math.sin(tt * 1.3 + ph)) * (1 - dawn))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, a))
    mc = tuple(int(sky_top[i] + (sky_bot[i] - sky_top[i]) * 0.27) for i in range(3))
    d.ellipse((800, 990, 880, 1070), fill=(250, 240, 200)); d.ellipse((818, 980, 898, 1060), fill=mc)
    # bukit pasir
    for k, (yb, col) in enumerate(((1360, (60, 50, 70)), (1430, (90, 70, 80)), (1500, (130, 96, 90)))):
        colk = tuple(int(col[i] * (1 + 0.6 * dawn)) for i in range(3))
        pts = [(x, yb + 40 * math.sin(x / (180 + k * 40) + k * 2)) for x in range(0, W + 20, 20)]
        d.polygon(pts + [(W, H), (0, H)], fill=tuple(min(255, v) for v in colk))
    # pohon dan tikar
    d.line([(TREE[0], TREE[1]), (TREE[0] - 10, TREE[1] - 170)], fill=(30, 24, 30), width=12)
    for a in (-0.9, -0.4, 0.3, 0.8):
        d.line([(TREE[0] - 10, TREE[1] - 160), (TREE[0] - 10 + 110 * math.sin(a), TREE[1] - 160 - 70 * math.cos(a))], fill=(30, 24, 30), width=6)
    d.ellipse((TREE[0] - 120, TREE[1] - 270, TREE[0] + 100, TREE[1] - 180), fill=(36, 50, 40))
    d.polygon([(TREE[0] + 20, TREE[1] + 10), (TREE[0] + 160, TREE[1] + 10), (TREE[0] + 140, TREE[1] + 40), (TREE[0] + 0, TREE[1] + 40)], fill=(150, 60, 60))
    # unta kembali dari cakrawala
    walk = ease(clamp((cyc - 0.05) / 0.6))
    kneel = ease(clamp((cyc - 0.66) / 0.08)) * (1 - ease(clamp((cyc - 0.95) / 0.05)))
    s = 0.35 + 0.65 * walk
    cx = 980 - (980 - (TREE[0] + 300)) * walk
    cy = 1380 + (TREE[1] + 40 - 1380) * walk
    col = tuple(int(v) for v in (40 + 120 * dawn, 32 + 80 * dawn, 36 + 50 * dawn))
    if cyc < 0.95:
        camel(d, cx, cy, s, tt * 3 if walk < 1 else 0, kneel, col)
    if kneel > 0.5:
        paste(c, radial_glow(160, (255, 210, 140, int(110 * kneel)), 1.4), cx - 60, cy - 100, 1)
    d = ImageDraw.Draw(c)
    lab = "putus asa di padang tandus…" if walk < 0.3 else ("ia kembali…" if kneel < 0.5 else "Allah lebih gembira")
    d.text((W / 2, 1700), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3890, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("whoosh", "sparkle"))


CAPTION = make_caption2(E, "🐪", PH,
    "Sungguh Allah lebih gembira dengan taubat hamba-Nya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sungguh Allah lebih gembira dengan taubat hamba-Nya ketika ia bertaubat kepada-Nya daripada salah seorang dari kalian yang berada di atas untanya di padang tandus, lalu unta itu lepas darinya, padahal makanan dan minumannya ada di atasnya...\" (HR. Muslim no. 2747)",
    "#taubat #rahmatallah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 389, "Allah Gembira", "dengan Taubat", "lallaahu asyaddu farahan", INK, ACC, 118, 118)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
