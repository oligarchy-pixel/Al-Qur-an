"""325 · Amalan Rasulullah: menutup shalat malam dengan witir — “Ij‘aluu aakhira shalaatikum bil laili witraa” (HR. Bukhari no. 998; Muslim no. 751); “Sesungguhnya Allah itu witir (Esa) dan mencintai yang witir” (HR. Abu Dawud no. 1416).
Gaya: papan neon di dinding bata malam hari — tabung neon membentuk angka ganjil 1 · 3 · 5 · 7 · 9 · 11 yang menyala bergiliran dengan kedip lembut, di bawah bulan sabit neon. Tanpa sosok manusia."""
from rich3 import *

NAME = "325_witir_penutup_malam"
INK = (236, 232, 250); ACC = (255, 120, 190); BG = (20, 18, 34)
PH = [("اجْعَلُوا آخِرَ صَلَاتِكُمْ بِاللَّيْلِ وِتْرًا", "Ij‘aluu aakhira shalaatikum bil laili witraa", "Jadikanlah akhir shalat malammu witir", 80)]
REPS = 12
E = dict(no=325, title="Witir, Penutup Malam", sub="Shalat ganjil yang dicintai Allah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam tidak pernah", "meninggalkan witir, baik saat di rumah maupun bepergian."),
                ("Kadang beliau witir di awal malam, kadang di tengah,", "dan akhirnya beliau tetapkan di waktu sahur."),
                ("Abu Hurairah radhiyallahu ‘anhu diwasiati beliau:", "witir sebelum tidur, bagi yang khawatir tak bangun.")],
         words=[("اجْعَلُوا", "jadikanlah"), ("آخِرَ", "akhir, penutup"), ("صَلَاتِكُمْ", "shalat kalian"),
                ("بِاللَّيْلِ", "di malam hari"), ("وِتْرًا", "ganjil (witir)")],
         tips=["Minimal satu rakaat, boleh 3, 5, 7, 9, 11", "Waktunya setelah Isya hingga Subuh",
               "Akhir malam lebih utama bagi yang yakin bangun", "Witir sebelum tidur bila khawatir",
               "Baca Al-A‘la, Al-Kafirun, Al-Ikhlas", "Tutup dengan dzikir setelah witir"],
         msg=("Allah Maha Esa", "dan mencintai yang ganjil"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Jadikanlah akhir shalat kalian di malam hari adalah witir.”",
         src="HR. BUKHARI NO. 998", says="", dsize=46,
         virt=[("Sesungguhnya Allah itu witir (Esa) dan mencintai yang witir, maka berwitirlah wahai ahli Al-Qur'an.", "HR. ABU DAWUD NO. 1416"),
               ("Kekasihku berwasiat tiga hal: puasa tiga hari setiap bulan, dua rakaat Dhuha, dan witir sebelum tidur.", "HR. BUKHARI NO. 1178")],
         when=[("SETELAH ISYA", "Waktu witir dimulai"),
               ("SEPERTIGA MALAM", "Waktu paling utama"),
               ("SEBELUM TIDUR", "Bila khawatir tidak bangun")],
         points=["Witir adalah sunnah yang sangat ditekankan.",
                 "Rakaatnya ganjil, minimal satu.",
                 "Jadikan witir penutup shalat malam."],
         reflect="Sudahkah malamku ditutup dengan witir, walau hanya satu rakaat?",
         panel=(34, 30, 54, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
NUMS = ["1", "3", "5", "7", "9", "11"]
POS = [(250, 1260), (540, 1260), (830, 1260), (250, 1520), (540, 1520), (830, 1520)]
COLS = [(255, 120, 190), (120, 220, 255), (180, 255, 140), (255, 200, 90), (200, 140, 255), (255, 140, 110)]


def neon_img(txt, col, size):
    f = font("sans", size, 300)
    w, h = 340, 300
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((w / 2, h / 2), txt, font=f, fill=255, anchor="mm")
    on = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for r, a in ((26, 120), (10, 200), (3, 255)):
        g = Image.new("RGBA", (w, h), col + (0,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, v * a // 160)))
        on.alpha_composite(g)
    core = Image.new("RGBA", (w, h), (255, 255, 255, 0)); core.putalpha(m.filter(ImageFilter.MinFilter(5)).point(lambda v: v * 200 // 255))
    on.alpha_composite(core)
    off = Image.new("RGBA", (w, h), (90, 80, 100, 0)); off.putalpha(m.point(lambda v: v * 120 // 255))
    return on, off


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), (40, 30, 40, 255))
    d = ImageDraw.Draw(c)
    rng = np.random.default_rng(3251)
    for row, y in enumerate(range(800, H, 56)):
        off = 0 if row % 2 == 0 else 70
        for x in range(-140 + off, W, 140):
            v = int(rng.integers(-10, 10))
            d.rectangle((x + 4, y + 4, x + 136, y + 52), fill=(70 + v, 44 + v, 46 + v))
    n = value_noise(W, H, 30, 3, 3252)
    shade = Image.fromarray((np.clip(0.5 + 0.5 * n, 0, 1) * 60).astype(np.uint8))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dark.putalpha(shade)
    c.alpha_composite(dark)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = np.clip(np.hypot((xx - W / 2) / W, (yy - 1350) / 900) * 1.3, 0, 1)
    v = Image.new("RGBA", (W, H), (10, 8, 20, 0)); v.putalpha(Image.fromarray((vig * 200).astype(np.uint8)))
    c.alpha_composite(v)
    _c["wall"] = c
    _c["neon"] = [neon_img(s, col, 210 if len(s) == 1 else 180) for s, col in zip(NUMS, COLS)]
    # bulan sabit neon
    m = Image.new("L", (300, 300), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((60, 60, 240, 240), fill=255); dm.ellipse((110, 40, 280, 210), fill=0)
    m = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5))
    moon = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    for r, a in ((22, 140), (8, 220), (2, 255)):
        g = Image.new("RGBA", (300, 300), (255, 230, 150, 0)); g.putalpha(m.filter(ImageFilter.GaussianBlur(r)).point(lambda vv: min(255, vv * a // 120)))
        moon.alpha_composite(g)
    _c["moon"] = moon
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 70 if cov else t
    c = A["wall"].copy()
    cyc = 0.95 if cov else (tt / 30.0) % 1
    k_on = int(cyc * 6.6)
    for k, ((on, off), (x, y)) in enumerate(zip(A["neon"], POS)):
        paste(c, off, x, y, 1)
        if k < k_on or (k == k_on and k < 6):
            u = 1.0 if k < k_on else (cyc * 6.6) % 1
            flick = 1.0
            if u < 0.35: flick = 1.0 if int(u * 40 + k) % 3 else 0.25
            flick *= 0.92 + 0.08 * math.sin(tt * 7 + k * 2)
            paste(c, on, x, y, flick)
    mf = 0.9 + 0.1 * math.sin(tt * 1.3)
    paste(c, A["moon"], W / 2, 1000, mf)
    d = ImageDraw.Draw(c)
    d.text((W / 2, 1680), "WITIR · GANJIL · PENUTUP MALAM", font=font("sans", 26, 700), fill=(255, 200, 230, 200), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3250, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("sparkle", "tick"))


CAPTION = make_caption2(E, "🌙", PH,
    "Jadikanlah akhir shalat malammu witir.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jadikanlah akhir shalat kalian di malam hari adalah witir.\" (HR. Bukhari no. 998)",
    "#shalatwitir #qiyamullail #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 325, "Witir,", "Penutup Malam", "ij‘aluu aakhira shalaatikum witraa", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
