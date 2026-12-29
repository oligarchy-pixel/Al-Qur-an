"""315 · Kebiasaan Nabi: tidak pernah menolak wewangian — “Kaana laa yaruddut thiib” (HR. Bukhari no. 2582); siapa ditawari raihan jangan menolaknya, ringan dibawa dan harum baunya (HR. Muslim no. 2253).
Gaya: Art Nouveau — botol-botol attar kaca berhias lengkung tanaman (whiplash), dengan uap wangi berupa pita-pita berliku yang mengalir lembut dan bunga-bunga stilasi; palet hijau zamrud, emas, dan merah muda pucat."""
from rich3 import *

NAME = "315_laa_yaruddut_thiib"
INK = (40, 56, 48); ACC = (176, 140, 60); BG = (236, 232, 214)
PH = [("كَانَ لَا يَرُدُّ الطِّيبَ", "Kaana laa yaruddut thiib", "Beliau tidak pernah menolak wewangian", 130)]
REPS = 13
E = dict(no=315, title="Tak Pernah Menolak Wewangian", sub="Kebiasaan harum Rasulullah",
         story=[("Anas bin Malik radhiyallahu ‘anhu bercerita", "tentang kebiasaan Nabi shallallahu ‘alaihi wa sallam."),
                ("Bila seseorang menghadiahkan wewangian,", "beliau tidak pernah menolaknya."),
                ("Para sahabat mengenal kehadiran beliau", "dari harumnya yang semerbak.")],
         words=[("كَانَ", "biasa"), ("لَا يَرُدُّ", "tidak menolak"), ("الطِّيبَ", "wewangian"),
                ("رَيْحَانٌ", "bunga harum"), ("طَيِّبُ الرِّيحِ", "harum baunya")],
         tips=["Pakai wewangian saat ke masjid (bagi laki-laki)", "Terima hadiah parfum dengan senang hati",
               "Wangi sebelum shalat Jumat", "Jaga bau badan dan pakaian",
               "Wanita menjaga wangi di dalam rumah", "Harum adalah adab kepada sesama"],
         msg=("Pita wangi dari botol attar", "keharuman yang dicintai Nabi"),
         dalil="Anas bin Malik radhiyallahu ‘anhu berkata: “Nabi shallallahu ‘alaihi wa sallam tidak pernah menolak wewangian.”",
         src="HR. BUKHARI NO. 2582", says="", dsize=46,
         virt=[("Barangsiapa ditawari raihan (bunga harum), janganlah ia menolaknya, karena ia ringan dibawa dan harum baunya.", "HR. MUSLIM NO. 2253"),
               ("Mandi pada hari Jumat wajib bagi setiap yang baligh, dan bersiwak, serta memakai wewangian jika ada.", "HR. BUKHARI NO. 880")],
         when=[("SAAT DIBERI", "Terima, jangan ditolak"),
               ("SEBELUM KE MASJID", "Terutama hari Jumat (bagi laki-laki)"),
               ("SETIAP HARI", "Menjaga kebersihan dan keharuman")],
         points=["Nabi mencintai wewangian dan tidak menolaknya.",
                 "Menerima hadiah parfum menyenangkan hati pemberi.",
                 "Keharuman adalah bagian dari kebersihan dan adab."],
         reflect="Sudahkah aku menghadirkan keharuman saat beribadah dan bertemu orang lain?",
         panel=(240, 236, 220, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
EM = (40, 110, 90); GOLD = (196, 160, 70); ROSE = (220, 160, 170)
_c = {}


def bottle(w, h, col, kind):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w / 2
    if kind == 0:
        d.ellipse((10, h * 0.35, w - 10, h - 6), fill=col + (220,))
        d.rectangle((cx - 18, h * 0.18, cx + 18, h * 0.42), fill=col + (220,))
    elif kind == 1:
        d.polygon([(cx, h * 0.3), (w - 8, h * 0.62), (cx, h - 6), (8, h * 0.62)], fill=col + (220,))
        d.rectangle((cx - 14, h * 0.16, cx + 14, h * 0.34), fill=col + (220,))
    else:
        d.rounded_rectangle((16, h * 0.32, w - 16, h - 6), 30, fill=col + (220,))
        d.rectangle((cx - 16, h * 0.18, cx + 16, h * 0.34), fill=col + (220,))
    # tutup emas berbentuk tetes
    d.ellipse((cx - 22, h * 0.02, cx + 22, h * 0.14), fill=GOLD + (255,))
    d.polygon([(cx - 14, h * 0.1), (cx + 14, h * 0.1), (cx, h * 0.19)], fill=GOLD + (255,))
    # ornamen garis lengkung emas
    for sg in (-1, 1):
        pts = [(cx + sg * (8 + 30 * math.sin(u * 3)), h * (0.45 + 0.45 * u)) for u in np.linspace(0, 1, 30)]
        d.line(pts, fill=GOLD + (255,), width=3, joint="curve")
    d.line([(cx - w * 0.22, h * 0.5), (cx - w * 0.12, h * 0.85)], fill=(255, 255, 255, 120), width=6)
    return im


def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(im)
    # bingkai art nouveau: lengkung whiplash di sudut
    for sg in (-1, 1):
        x0 = W / 2 + sg * 470
        pts = [(x0 - sg * 40 * math.sin(u * 5) * (1 - u), 1730 - 880 * u) for u in np.linspace(0, 1, 80)]
        d.line(pts, fill=EM, width=6, joint="curve")
        for k in range(6):
            u = 0.15 + k * 0.14
            x, y = x0 - sg * 40 * math.sin(u * 5) * (1 - u), 1730 - 880 * u
            d.ellipse((x - sg * 40 - 18, y - 10, x - sg * 40 + 18, y + 10), fill=EM)
    d.arc((W / 2 - 470, 790, W / 2 + 470, 1100), 180, 360, fill=EM, width=6)
    # bunga stilasi
    for (x, y) in [(W / 2, 860), (W / 2 - 300, 900), (W / 2 + 300, 900)]:
        for k in range(5):
            a = k * 2 * math.pi / 5 - math.pi / 2
            d.ellipse((x + 22 * math.cos(a) - 16, y + 22 * math.sin(a) - 16, x + 22 * math.cos(a) + 16, y + 22 * math.sin(a) + 16), fill=ROSE)
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=GOLD)
    # meja marmer
    d.rectangle((90, 1600, W - 90, 1640), fill=(210, 204, 190)); d.rectangle((90, 1640, W - 90, 1660), fill=(180, 172, 158))
    _c["bg"] = im
    _c["b"] = [bottle(220, 390, EM, 0), bottle(196, 440, ROSE, 1), bottle(210, 364, (120, 150, 190), 2)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy()
    xs = [280, 540, 800]
    for k, (b, x) in enumerate(zip(A["b"], xs)):
        sh = blur_shape((200, 40), lambda dd: dd.ellipse((10, 6, 190, 34), fill=255), 8, (80, 70, 50), 110)
        c.alpha_composite(sh, (x - 100, 1584))
        paste(c, b, x, 1600 - b.height / 2, 1)
    # pita uap wangi
    l = layer(); d = ImageDraw.Draw(l)
    n_on = clamp(P / 0.8) * 3
    for k, x in enumerate(xs):
        q = clamp(n_on - k)
        if q <= 0: continue
        top_y = 1600 - A["b"][k].height + 10
        for j in range(3):
            pts = []
            for u in np.linspace(0, 1, 60):
                if u > q: break
                y = top_y - u * 520
                xx = x + (30 + 90 * u + j * 20) * math.sin(u * 4.5 + tt * 0.5 + j * 2.1 + k) + (j - 1) * 30 * u
                pts.append((xx, y))
            col = [EM, ROSE, GOLD][(k + j) % 3]
            for i in range(len(pts) - 1):
                u = i / 59
                d.line([pts[i], pts[i + 1]], fill=col + (int((180 - j * 40) * (1 - u) ** 0.7),), width=max(2, int(9 - j * 2 - 3 * u)))
    c.alpha_composite(l.filter(ImageFilter.GaussianBlur(1.2)))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3150, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "🌸", PH,
    "Beliau tidak pernah menolak wewangian.",
    "Anas bin Malik berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam laa yaruddut thiib.\" (HR. Bukhari no. 2582)",
    "#wewangian #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 315, "Tak Menolak", "Wewangian", "kaana laa yaruddut thiib", INK, ACC, 136, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
