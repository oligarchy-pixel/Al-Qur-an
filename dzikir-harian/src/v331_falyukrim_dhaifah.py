"""331 · Akhlak Rasulullah: memuliakan tamu — “Falyukrim dhaifah” (HR. Bukhari no. 6135; Muslim no. 48); Khadijah menyifati beliau: “engkau memuliakan tamu” (HR. Bukhari no. 3).
Gaya: nampan tembaga berukir tampak atas — ukiran arabesk melingkar di permukaan tembaga yang berkilau; teko dallah di tengah, cangkir-cangkir kecil terisi satu per satu, mangkuk kurma, uap mengepul perlahan. Tanpa sosok manusia."""
from rich3 import *

NAME = "331_falyukrim_dhaifah"
INK = (60, 34, 20); ACC = (176, 96, 44); BG = (246, 236, 222)
PH = [("فَلْيُكْرِمْ ضَيْفَهُ", "Falyukrim dhaifah", "Hendaklah ia memuliakan tamunya", 136)]
REPS = 16
E = dict(no=331, title="Memuliakan Tamu", sub="Tanda iman kepada Allah dan hari akhir",
         story=[("Sejak sebelum diangkat menjadi Nabi, Rasulullah", "shallallahu ‘alaihi wa sallam dikenal memuliakan tamu."),
                ("Khadijah radhiyallahu ‘anha menghiburnya: “Allah tak akan", "menghinakanmu — engkau menyambung kerabat dan memuliakan tamu.”"),
                ("Beliau mengajarkan: jamuan istimewa sehari semalam,", "dan hak tamu hingga tiga hari.")],
         words=[("فَلْيُكْرِمْ", "hendaklah memuliakan"), ("ضَيْفَهُ", "tamunya"), ("جَائِزَتُهُ", "jamuan istimewanya"),
                ("يَوْمٌ وَلَيْلَةٌ", "sehari semalam"), ("الضِّيَافَةُ", "hak bertamu: tiga hari")],
         tips=["Sambut dengan wajah ceria dan salam", "Sajikan yang terbaik yang ada",
               "Layani sendiri dengan rendah hati", "Ajak berbincang dengan hangat",
               "Antar tamu hingga ke pintu", "Tamu pun menjaga adab dan waktu"],
         msg=("Secangkir yang disuguhkan dengan tulus", "adalah tanda iman"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Barang siapa beriman kepada Allah dan hari akhir, hendaklah ia memuliakan tamunya; jamuan istimewanya sehari semalam, dan bertamu itu tiga hari. Selebihnya adalah sedekah.”",
         src="HR. BUKHARI NO. 6135", says="", dsize=42,
         virt=[("Demi Allah, Allah tidak akan menghinakanmu selamanya: engkau menyambung kerabat, menanggung yang lemah, memberi yang tak punya, dan memuliakan tamu.", "HR. BUKHARI NO. 3"),
               ("Makanan untuk dua orang cukup untuk tiga, dan makanan tiga orang cukup untuk empat.", "HR. BUKHARI NO. 5392")],
         when=[("HARI PERTAMA", "Jamuan istimewa"),
               ("HINGGA 3 HARI", "Hak tamu atas tuan rumah"),
               ("SETELAHNYA", "Bernilai sedekah")],
         points=["Memuliakan tamu adalah tanda iman.",
                 "Rasulullah dikenal dermawan kepada tamu.",
                 "Hidangan sederhana pun berkah bila tulus."],
         reflect="Bagaimana wajahku saat tamu datang tanpa diduga?",
         panel=(250, 242, 230, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, R = W / 2, 1310, 470
CUPS = [(CX + 300 * math.cos(a), CY + 300 * math.sin(a)) for a in [math.radians(d) for d in (-150, -90, -30, 30, 90, 150)]]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 40, 3, 3311)
    # meja kayu gelap
    wood = np.array([86, 56, 38], np.float32)
    grain = 0.85 + 0.1 * np.sin(yy / 9 + 6 * n) + 0.08 * n
    c = Image.fromarray(np.clip(wood[None, None] * grain[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    # nampan tembaga
    r = np.hypot(xx - CX, yy - CY); ang = np.arctan2(yy - CY, xx - CX)
    tray = r < R
    sheen = 0.78 + 0.25 * np.cos(ang * 2 + 0.6) * np.clip(r / R, 0, 1) + 0.06 * n
    cop = np.array([200, 120, 70], np.float32)
    col = cop[None, None] * sheen[..., None]
    # ukiran: cincin & kelopak
    etch = (np.abs(np.sin(r / 6)) < 0.12) & ((r > R - 40) | ((r > 180) & (r < 200)))
    petal = (np.abs(np.sin(ang * 12)) * 60 + 230 > r) & (r > 210) & (r < 290) & (np.abs(np.sin(ang * 12)) * 60 + 225 < r + 6)
    lace = (np.abs(np.sin(ang * 24 + r / 18)) < 0.08) & (r > 300) & (r < R - 50)
    m = etch | petal | lace
    col[m] *= 0.62
    rim = (r > R - 14) & tray
    col[rim] *= 0.75
    img = np.array(c).astype(np.float32)
    img[..., :3] = np.where(tray[..., None], col, img[..., :3])
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    sh = layer(); ImageDraw.Draw(sh).ellipse((CX - R + 20, CY - R + 40, CX + R + 20, CY + R + 40), fill=(20, 10, 4, 120))
    base = Image.fromarray(np.clip(np.array(c), 0, 255).astype(np.uint8)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    tm = Image.fromarray((tray * 255).astype(np.uint8))
    base.paste(out, (0, 0), tm)
    _c["bg"] = base
    # dallah tampak atas
    l = layer(); d = ImageDraw.Draw(l)
    d.ellipse((CX - 120, CY - 120, CX + 120, CY + 120), fill=(220, 180, 90), outline=INK, width=4)
    d.ellipse((CX - 80, CY - 80, CX + 80, CY + 80), fill=(236, 200, 110), outline=INK, width=3)
    d.ellipse((CX - 30, CY - 30, CX + 30, CY + 30), fill=(200, 150, 70), outline=INK, width=3)
    d.polygon([(CX + 110, CY - 20), (CX + 220, CY - 70), (CX + 226, CY - 54), (CX + 116, CY + 18)], fill=(220, 180, 90), outline=INK)
    d.arc((CX - 200, CY - 60, CX - 90, CY + 60), 90, 270, fill=INK, width=10)
    # mangkuk kurma
    bx, by = CX, CY + 300
    d.ellipse((bx - 70, by - 70, bx + 70, by + 70), fill=(240, 232, 214), outline=INK, width=3)
    rng = np.random.default_rng(3312)
    for _ in range(9):
        a = rng.uniform(0, 6.28); rr = rng.uniform(0, 38)
        x, y = bx + rr * math.cos(a), by + rr * math.sin(a)
        d.ellipse((x - 20, y - 12, x + 20, y + 12), fill=(110, 50, 30), outline=(60, 24, 14))
    _c["pot"] = l
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.95 if cov else (tt / 30.0) % 1
    l = layer(); d = ImageDraw.Draw(l)
    cups = [p for p in CUPS if abs(p[1] - (CY + 300)) > 10]
    for k, (x, y) in enumerate(cups):
        d.ellipse((x - 52, y - 52, x + 52, y + 52), fill=(250, 246, 236), outline=INK, width=4)
        d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=(236, 226, 206))
        f = clamp((cyc - 0.08 - k * 0.14) / 0.1)
        if cyc > 0.92: f *= clamp((1 - cyc) / 0.08)
        if f > 0:
            rr = 38 * ease(f)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(196, 150, 70))
            d.ellipse((x - rr * 0.5, y - rr * 0.6, x - rr * 0.1, y - rr * 0.3), fill=(230, 200, 130))
    c.alpha_composite(l)
    c.alpha_composite(A["pot"])
    # uap
    st = layer(); ds = ImageDraw.Draw(st)
    for k in range(5):
        u = (tt * 0.12 + k / 5) % 1
        x = CX - 40 + 20 * k + 30 * math.sin(tt * 0.5 + k)
        y = CY - 40 - u * 380
        ds.ellipse((x - 40 - u * 40, y - 30, x + 40 + u * 40, y + 30), fill=(255, 255, 255, int(70 * (1 - u))))
    c.alpha_composite(st.filter(ImageFilter.GaussianBlur(14)))
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3310, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("drop", "bead"))


CAPTION = make_caption2(E, "☕", PH,
    "Hendaklah ia memuliakan tamunya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Barang siapa beriman kepada Allah dan hari akhir, hendaklah ia memuliakan tamunya.\" (HR. Bukhari no. 6135)",
    "#memuliakantamu #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 331, "Memuliakan", "Tamu", "falyukrim dhaifah", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
