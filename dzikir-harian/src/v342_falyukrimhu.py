"""342 · Kerapian Rasulullah: merawat rambut dan penampilan — “Man kaana lahu sya‘run falyukrimhu” (HR. Abu Dawud no. 4163); “Sesungguhnya Allah Maha Indah dan mencintai keindahan” (HR. Muslim no. 91); Aisyah menyisir rambut beliau (HR. Bukhari no. 2029).
Gaya: gambar garis kontinu (continuous line) — puluhan garis lengkung kusut seperti rambut yang berantakan; sebuah sisir kayu bergerak perlahan dari kiri ke kanan dan garis-garis di belakangnya menjadi rapi, sejajar, dan berkilau setelah tetes minyak. Tanpa sosok manusia."""
from rich3 import *

NAME = "342_falyukrimhu"
INK = (50, 40, 36); ACC = (170, 110, 50); BG = (248, 242, 234)
PH = [("مَنْ كَانَ لَهُ شَعْرٌ فَلْيُكْرِمْهُ", "Man kaana lahu sya‘run falyukrimhu", "Siapa yang memiliki rambut, hendaklah ia memuliakannya", 92)]
REPS = 12
E = dict(no=342, title="Merawat Rambut dan Penampilan", sub="Allah Maha Indah, mencintai keindahan",
         story=[("Seorang lelaki datang dengan rambut dan janggut kusut.", "Rasulullah shallallahu ‘alaihi wa sallam memberi isyarat agar ia merapikannya."),
                ("Ia kembali dalam keadaan rapi. Beliau bersabda:", "“Bukankah ini lebih baik daripada datang dengan rambut kusut?”"),
                ("Beliau sendiri menyisir dan meminyaki rambutnya,", "dan memulai dari sisi kanan.")],
         words=[("شَعْرٌ", "rambut"), ("فَلْيُكْرِمْهُ", "hendaklah memuliakannya"), ("جَمِيلٌ", "Maha Indah"),
                ("الْجَمَالَ", "keindahan"), ("التَّرَجُّلُ", "menyisir rambut")],
         tips=["Sisir rambut dengan rapi", "Mulai dari sisi kanan",
               "Jaga kebersihan rambut dan badan", "Gunakan minyak atau wewangian halal",
               "Tidak berlebihan dan tidak meniru yang dilarang", "Rapi saat ke masjid dan bertemu orang"],
         msg=("Rapi bukan kesombongan", "melainkan syukur atas nikmat"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Siapa yang memiliki rambut, hendaklah ia memuliakannya (merawatnya).”",
         src="HR. ABU DAWUD NO. 4163", says="", dsize=46,
         virt=[("Sesungguhnya Allah Maha Indah dan mencintai keindahan. Kesombongan adalah menolak kebenaran dan meremehkan manusia.", "HR. MUSLIM NO. 91"),
               ("Nabi menyukai memulai dari kanan ketika memakai sandal, menyisir, bersuci, dan dalam seluruh urusannya.", "HR. BUKHARI NO. 168")],
         when=[("PAGI HARI", "Sisir dan rapikan"),
               ("SEBELUM KE MASJID", "Bersih, rapi, wangi"),
               ("SETIAP HARI", "Mulai dari kanan")],
         points=["Merawat rambut adalah sunnah.",
                 "Allah mencintai keindahan.",
                 "Rapi adalah wujud syukur, bukan sombong."],
         reflect="Apakah penampilanku mencerminkan syukur atas nikmat Allah?",
         panel=(252, 248, 240, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
NL = 34
Y0, Y1 = 1000, 1640


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 3, 3421)
    c = Image.fromarray(np.clip(np.array([244, 236, 224], np.float32)[None, None] * (0.95 + 0.06 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = c
    rng = np.random.default_rng(3422)
    _c["ph"] = rng.uniform(0, 6.28, (NL, 3))
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.9 if cov else (tt / 30.0) % 1
    cx = -150 + (W + 300) * ease(clamp((cyc - 0.08) / 0.7))
    reset = clamp((cyc - 0.92) / 0.08)
    l = layer(); d = ImageDraw.Draw(l)
    xs = np.linspace(40, W - 40, 160)
    for k in range(NL):
        base = Y0 + (Y1 - Y0) * k / (NL - 1)
        p = A["ph"][k]
        mess = 46 * np.sin(xs / 70 + p[0] + tt * 0.2) + 28 * np.sin(xs / 31 + p[1]) + 18 * np.sin(xs / 13 + p[2])
        combed = np.clip((cx - xs) / 120, 0, 1) * (1 - reset)
        ys = base + mess * (1 - combed) + 6 * np.sin(xs / 200 + k * 0.1) * combed
        pts = list(zip(xs, ys))
        col = tuple(int(a + (b - a) * 0.0) for a, b in zip((60, 44, 36), (60, 44, 36)))
        d.line(pts, fill=col + (230,), width=3)
        # kilau minyak pada bagian yang sudah rapi
        if k % 3 == 0:
            sh = [(x, y - 2) for (x, y), cb in zip(pts, combed) if cb > 0.95 and abs((x / W) - 0.5 - 0.2 * math.sin(tt * 0.4)) < 0.12]
            if len(sh) > 1: d.line(sh, fill=(250, 220, 160, 200), width=2)
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    if -140 < cx < W + 140:
        # sisir kayu (vertikal)
        d.rounded_rectangle((cx - 26, Y0 - 90, cx + 26, Y1 + 90), 18, fill=(196, 140, 80), outline=INK, width=4)
        for y in range(int(Y0 - 60), int(Y1 + 70), 22):
            d.line([(cx - 26, y), (cx - 66, y + 4)], fill=(176, 120, 64), width=8)
        d.text((cx, Y0 - 120), "mulai dari kanan", font=font("hand", 32), fill=ACC, anchor="mm") if cx < 400 else None
    # tetes minyak
    if 0.03 < cyc < 0.2:
        u = (cyc - 0.03) / 0.17
        y = 880 + u * 150
        d.ellipse((W - 200 - 12, y - 18, W - 200 + 12, y + 12), fill=(230, 180, 80))
    d.polygon([(W - 230, 840), (W - 170, 840), (W - 186, 870), (W - 214, 870)], fill=(200, 160, 90), outline=INK)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3420, ((65.4, 0.35), (82.4, 0.3), (98, 0.2), (130.8, 0.06)), ("paper", "tick"))


CAPTION = make_caption2(E, "✨", PH,
    "Siapa yang memiliki rambut, hendaklah ia memuliakannya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Siapa yang memiliki rambut, hendaklah ia memuliakannya.\" (HR. Abu Dawud no. 4163)",
    "#rapisunnah #kebersihan #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 342, "Merawat Rambut", "& Penampilan", "falyukrimhu", INK, ACC, 116, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
