"""345 · Sunnah Rasulullah menyambut bayi: mentahnik dengan kurma, memberi nama yang baik, dan mendoakan keberkahan — “Fahannakahu bitamratin wa da‘aa lahu bil barakah” (HR. Bukhari no. 5467; Muslim no. 2145); “Nama yang paling dicintai Allah adalah Abdullah dan Abdurrahman” (HR. Muslim no. 2132).
Gaya: seni quilling (gulungan kertas) — pita-pita kertas warna pastel tergulung menjadi spiral, kelopak, dan tetesan, tersusun satu per satu membentuk karangan bunga melingkar; di tengah sebutir kurma dari gulungan kertas cokelat, lalu kartu nama kecil bertuliskan “Ibrahim” muncul, dan gulungan-gulungan berkilau sebagai doa keberkahan. Episode penutup batch. Tanpa sosok manusia."""
from rich3 import *

NAME = "345_hannakahu_bitamrah"
INK = (80, 60, 70); ACC = (200, 120, 140); BG = (252, 246, 244)
PH = [("فَحَنَّكَهُ بِتَمْرَةٍ وَدَعَا لَهُ بِالْبَرَكَةِ", "Fahannakahu bitamratin wa da‘aa lahu bil barakah", "Beliau mentahniknya dengan kurma dan mendoakan keberkahan baginya", 80)]
REPS = 12
E = dict(no=345, title="Menyambut Kelahiran Bayi", sub="Tahnik, nama yang baik, dan doa keberkahan",
         story=[("Abu Musa al-Asy‘ari radhiyallahu ‘anhu dikaruniai seorang putra.", "Ia membawanya kepada Rasulullah shallallahu ‘alaihi wa sallam."),
                ("Beliau menamainya Ibrahim, lalu mentahniknya:", "mengunyah sebutir kurma dan mengusapkannya ke langit-langit mulut bayi."),
                ("Kemudian beliau mendoakan keberkahan untuknya,", "dan menyerahkannya kembali kepada ayahnya.")],
         words=[("حَنَّكَهُ", "mentahniknya"), ("بِتَمْرَةٍ", "dengan sebutir kurma"), ("دَعَا لَهُ", "mendoakannya"),
                ("بِالْبَرَكَةِ", "dengan keberkahan"), ("فَسَمَّاهُ", "lalu menamainya")],
         tips=["Bersyukur dan memuji Allah atas kelahiran", "Tahnik dengan kurma",
               "Pilih nama yang baik maknanya", "Doakan keberkahan untuk bayi",
               "Aqiqah pada hari ketujuh", "Ucapkan selamat dengan doa yang baik"],
         msg=("Setiap bayi disambut", "dengan manis, nama baik, dan doa"),
         dalil="Abu Musa radhiyallahu ‘anhu berkata: “Aku dikaruniai seorang anak laki-laki, lalu aku membawanya kepada Nabi shallallahu ‘alaihi wa sallam. Beliau menamainya Ibrahim, mentahniknya dengan sebutir kurma, dan mendoakan keberkahan untuknya.”",
         src="HR. BUKHARI NO. 5467", says="", dsize=40,
         virt=[("Sesungguhnya nama kalian yang paling dicintai Allah adalah Abdullah dan Abdurrahman.", "HR. MUSLIM NO. 2132"),
               ("Setiap anak tergadai dengan aqiqahnya, disembelih pada hari ketujuh, dicukur, dan diberi nama.", "HR. ABU DAWUD NO. 2838")],
         when=[("SAAT LAHIR", "Syukur, tahnik, dan doa"),
               ("HARI KETUJUH", "Aqiqah, cukur, dan nama"),
               ("SEPANJANG HIDUP", "Doakan anak dalam setiap sujud")],
         points=["Rasulullah menyambut bayi dengan penuh kasih.",
                 "Nama yang baik adalah doa dan hak anak.",
                 "Doa keberkahan menyertai awal kehidupan."],
         reflect="Doa apa yang ingin kubisikkan untuk anak-anak kita hari ini?",
         panel=(254, 250, 248, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY = W / 2, 1300
PAL = [(244, 170, 180), (250, 210, 150), (170, 210, 190), (190, 180, 230), (250, 236, 180), (160, 200, 230)]


def coil(size, col, kind, seed):
    s = size; im = Image.new("RGBA", (s * 2 + 8, s * 2 + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s + 4
    dk = tuple(int(v * 0.72) for v in col)
    if kind == 0:   # spiral rapat
        d.ellipse((c - s, c - s, c + s, c + s), fill=col, outline=dk, width=3)
        pts = []
        for k in range(300):
            a = k * 0.13; r = s * (k / 300)
            pts.append((c + r * math.cos(a), c + r * math.sin(a)))
        d.line(pts, fill=dk, width=2)
    elif kind == 1:  # tetesan
        pts = [(c + s * math.sin(a) * (1 - math.cos(a)) * 0.9, c - s * math.cos(a) * 1.0) for a in np.linspace(0, 2 * math.pi, 60)]
        d.polygon(pts, fill=col, outline=dk)
        pts2 = []
        for k in range(200):
            a = k * 0.16; r = s * 0.55 * (k / 200)
            pts2.append((c + r * math.cos(a), c + s * 0.3 + r * math.sin(a)))
        d.line(pts2, fill=dk, width=2)
    else:            # mata (marquise)
        d.ellipse((c - s, c - s * 0.5, c + s, c + s * 0.5), fill=col, outline=dk, width=3)
        for k in range(1, 4):
            d.ellipse((c - s * k / 4, c - s * 0.5 * k / 4, c + s * k / 4, c + s * 0.5 * k / 4), outline=dk, width=2)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].point(lambda v: v // 3))
    out = Image.new("RGBA", (im.width + 10, im.height + 10), (0, 0, 0, 0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)), (8, 8)); out.alpha_composite(im, (2, 2))
    return out


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 3451)
    c = Image.fromarray(np.clip(np.array([250, 242, 238], np.float32)[None, None] * (0.96 + 0.05 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = c
    items = []
    rng = np.random.default_rng(3452)
    for ring, (R, cnt, sz) in enumerate(((380, 22, 40), (300, 16, 32), (225, 12, 26))):
        for k in range(cnt):
            a = k / cnt * 2 * math.pi + ring * 0.2
            kind = (k + ring) % 3
            im = coil(sz, PAL[(k + ring * 2) % len(PAL)], kind, k)
            if kind != 0: im = im.rotate(-math.degrees(a) - 90, expand=True, resample=Image.BICUBIC)
            items.append((CX + R * math.cos(a), CY + R * math.sin(a), im))
    _c["items"] = items
    # kurma quilling
    dm = Image.new("RGBA", (260, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(dm)
    d.ellipse((20, 30, 240, 170), fill=(140, 70, 40), outline=(80, 36, 20), width=4)
    for k in range(1, 6):
        d.ellipse((20 + k * 18, 30 + k * 11, 240 - k * 18, 170 - k * 11), outline=(100, 50, 26), width=3)
    d.arc((60, 50, 200, 110), 200, 320, fill=(200, 130, 90), width=5)
    _c["date"] = dm
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 140 if cov else t
    c = A["bg"].copy()
    items = A["items"]
    n = len(items)
    show = clamp((tt - 4) / 100.0) * n
    for k, (x, y, im) in enumerate(items):
        u = clamp(show - k)
        if u <= 0: continue
        sc = 0.6 + 0.4 * back_out(u)
        paste(c, im, x, y + (1 - u) * 20, u, sc)
    dt = clamp((tt - 40) / 6)
    if dt > 0:
        paste(c, A["date"], CX, CY - 30, dt, 0.8 + 0.2 * ease(dt))
    d = ImageDraw.Draw(c)
    nm = clamp((tt - 70) / 6)
    if nm > 0:
        a = int(255 * nm)
        d.rounded_rectangle((CX - 130, CY + 70, CX + 130, CY + 140), 20, fill=(255, 255, 255, a), outline=ACC + (a,), width=3)
        d.text((CX, CY + 105), "Ibrahim", font=font("serif", 46, 700), fill=INK + (a,), anchor="mm")
        d.line([(CX + 130, CY + 105), (CX + 180, CY + 60)], fill=ACC + (a,), width=3)
    # kilau doa keberkahan
    if tt > 100 or cov:
        for k in range(10):
            ph = (tt * 0.3 + k * 0.37) % 1
            a = math.sin(ph * math.pi)
            ang = k * 0.628 + tt * 0.05
            x = CX + 440 * math.cos(ang); y = CY + 440 * math.sin(ang)
            paste(c, radial_glow(26, (255, 230, 170, int(200 * a)), 1.6), x, y, 1)
    if tt > 100 or cov:
        d.text((CX, CY + 480), "baarakallaahu laka", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3450, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("paper", "sparkle"))


CAPTION = make_caption2(E, "👶", PH,
    "Beliau mentahniknya dengan kurma dan mendoakan keberkahan baginya.",
    "Abu Musa radhiyallahu ‘anhu berkata: \"Aku dikaruniai seorang anak laki-laki, lalu aku membawanya kepada Nabi shallallahu ‘alaihi wa sallam. Beliau menamainya Ibrahim, mentahniknya dengan sebutir kurma, dan mendoakan keberkahan untuknya.\" (HR. Bukhari no. 5467)",
    "#tahnik #namabaik #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 345, "Menyambut", "Kelahiran Bayi", "fahannakahu bitamrah", INK, ACC, 124, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
