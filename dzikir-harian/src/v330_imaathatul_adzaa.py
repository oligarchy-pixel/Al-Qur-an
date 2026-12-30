"""330 · Ajaran Rasulullah: menyingkirkan gangguan dari jalan — “Wa tumiithul adzaa ‘anith thariiqi shadaqah” (HR. Bukhari no. 2989; Muslim no. 1009); kisah lelaki yang diampuni karena menyingkirkan dahan berduri dari jalan (HR. Muslim no. 1914).
Gaya: pastel kapur (chalk pastel) di atas kertas gelap — jalan setapak berkelok digores kapur berbutir; dahan berduri melintang di tengah jalan bergeser perlahan ke tepi, lalu bunga-bunga kapur mekar di sepanjang jalan dan cahaya ampunan turun. Tanpa sosok manusia."""
from rich3 import *

NAME = "330_imaathatul_adzaa"
INK = (240, 236, 224); ACC = (250, 190, 90); BG = (34, 38, 44)
PH = [("وَتُمِيطُ الْأَذَى عَنِ الطَّرِيقِ صَدَقَةٌ", "Wa tumiithul adzaa ‘anith thariiqi shadaqah", "Menyingkirkan gangguan dari jalan adalah sedekah", 82)]
REPS = 12
E = dict(no=330, title="Menyingkirkan Duri dari Jalan", sub="Sedekah kecil yang mengantar ampunan",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bercerita:", "seorang lelaki berjalan dan menemukan dahan berduri di jalan."),
                ("Ia menyingkirkannya agar tidak melukai orang lain.", "Amal yang sangat sederhana."),
                ("Allah berterima kasih kepadanya", "dan mengampuni dosa-dosanya.")],
         words=[("تُمِيطُ", "engkau menyingkirkan"), ("الْأَذَى", "gangguan"), ("الطَّرِيقِ", "jalan"),
                ("غُصْنَ شَوْكٍ", "dahan berduri"), ("فَشَكَرَ اللَّهُ لَهُ", "Allah berterima kasih padanya")],
         tips=["Pungut paku, beling, atau duri di jalan", "Buang sampah pada tempatnya",
               "Jangan parkir menghalangi jalan", "Rapikan sandal di depan masjid",
               "Laporkan jalan berlubang", "Niatkan sebagai sedekah"],
         msg=("Satu dahan disingkirkan", "satu pintu ampunan terbuka"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Ketika seorang lelaki berjalan di suatu jalan, ia menemukan dahan berduri di jalan itu lalu menyingkirkannya. Maka Allah berterima kasih kepadanya dan mengampuninya.”",
         src="HR. MUSLIM NO. 1914", says="", dsize=42,
         virt=[("Iman itu tujuh puluh lebih cabang; yang tertinggi Laa ilaaha illallaah, dan yang terendah menyingkirkan gangguan dari jalan.", "HR. MUSLIM NO. 35"),
               ("Aku melihat seorang lelaki bersenang-senang di surga karena sebatang pohon yang ia tebang dari tengah jalan yang mengganggu kaum muslimin.", "HR. MUSLIM NO. 1914")],
         when=[("DI JALAN", "Singkirkan yang membahayakan"),
               ("DI MASJID", "Rapikan yang menghalangi"),
               ("DI LINGKUNGAN", "Jaga kebersihan bersama")],
         points=["Amal kecil bisa menjadi sebab ampunan.",
                 "Menyingkirkan gangguan adalah cabang iman.",
                 "Peduli keselamatan orang lain adalah sedekah."],
         reflect="Apa gangguan kecil di sekitarku yang bisa kusingkirkan hari ini?",
         panel=(44, 48, 56, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def path_x(y):
    return W / 2 + 160 * math.sin((y - 900) / 260)


_NZ = {}


def chalk(im, seed, strength=0.55):
    if seed not in _NZ: _NZ[seed] = value_noise(W, H, 2, 1, seed)
    n = _NZ[seed]
    a = np.array(im.split()[-1]).astype(np.float32) * np.clip(n * 1.6 - strength + 0.6, 0.15, 1)
    im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 3, 3301)
    base = np.array([38, 42, 48], np.float32)
    c = Image.fromarray(np.clip(base[None, None] * (0.85 + 0.25 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = c
    # jalan
    r = layer(); d = ImageDraw.Draw(r)
    rng = np.random.default_rng(3302)
    for y in range(820, H, 6):
        x = path_x(y); w = 120 + (y - 820) * 0.16
        for k in range(3):
            j = rng.uniform(-10, 10)
            d.line([(x - w + j, y), (x + w + j, y + rng.uniform(-3, 3))], fill=(196, 170, 130, 150), width=4)
    for side in (-1, 1):
        pts = [(path_x(y) + side * (120 + (y - 820) * 0.16), y) for y in range(820, H, 10)]
        d.line(pts, fill=(240, 226, 196, 230), width=5)
    _c["road"] = chalk(r, 3303)
    # rumput di kiri-kanan
    g = layer(); dg = ImageDraw.Draw(g)
    for _ in range(420):
        y = rng.uniform(840, H); x = rng.uniform(0, W)
        if abs(x - path_x(y)) < 150 + (y - 820) * 0.16: continue
        h = rng.uniform(14, 34)
        dg.line([(x, y), (x + rng.uniform(-8, 8), y - h)], fill=(110, 170, 110, 200), width=3)
    _c["grass"] = chalk(g, 3304)
    # dahan berduri
    b = Image.new("RGBA", (520, 200), (0, 0, 0, 0)); db = ImageDraw.Draw(b)
    db.line([(30, 120), (200, 90), (330, 110), (490, 70)], fill=(150, 100, 70, 255), width=12, joint="curve")
    db.line([(200, 90), (260, 40)], fill=(150, 100, 70, 255), width=8)
    db.line([(330, 110), (380, 160)], fill=(150, 100, 70, 255), width=8)
    for k in range(18):
        x = 40 + k * 26; y = 120 - k * 2.6
        s = -1 if k % 2 else 1
        db.polygon([(x, y), (x + 8, y + s * 26), (x + 14, y)], fill=(220, 200, 170, 255))
    _c["branch"] = chalk(b.resize((520, 200)).copy(), 3305, 0.4) if False else b
    # bunga-bunga (posisi tetap)
    fl = []
    for _ in range(26):
        y = rng.uniform(900, 1700)
        side = rng.choice([-1, 1])
        x = path_x(y) + side * (150 + (y - 820) * 0.16 + rng.uniform(10, 90))
        fl.append((x, y, rng.uniform(0, 1), [(250, 170, 190), (250, 230, 130), (190, 170, 250), (250, 250, 240)][int(rng.integers(4))]))
    _c["flowers"] = sorted(fl, key=lambda f: -f[1])
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    c.alpha_composite(A["grass"]); c.alpha_composite(A["road"])
    cyc = 0.85 if cov else (tt / 32.0) % 1
    mv = ease(clamp((cyc - 0.12) / 0.3))
    fade = clamp((0.99 - cyc) / 0.06) if not cov else 1
    # dahan bergeser dari tengah jalan ke tepi
    bx = path_x(1400) + mv * 250
    by = 1400 + mv * 60
    rot = mv * 18
    br = A["branch"].rotate(rot, expand=True, resample=Image.BICUBIC)
    paste(c, br, bx, by, 1.0 if cyc > 0.06 else clamp(cyc / 0.06))
    # bunga mekar setelah jalan bersih
    l = layer(); d = ImageDraw.Draw(l)
    bloom = clamp((cyc - 0.45) / 0.35)
    for i, (x, y, ph, col) in enumerate(A["flowers"]):
        u = clamp(bloom * 1.6 - i / len(A["flowers"]) * 0.6) * fade
        if u <= 0: continue
        r = 18 * ease(u)
        a = int(230 * u)
        d.line([(x, y), (x, y + 40)], fill=(110, 170, 110, a), width=3)
        for k in range(5):
            ang = k * 2 * math.pi / 5 + ph * 6
            d.ellipse((x + math.cos(ang) * r - r * 0.6, y + math.sin(ang) * r - r * 0.6,
                       x + math.cos(ang) * r + r * 0.6, y + math.sin(ang) * r + r * 0.6), fill=col + (a,))
        d.ellipse((x - r * 0.4, y - r * 0.4, x + r * 0.4, y + r * 0.4), fill=(250, 200, 80, a))
    c.alpha_composite(chalk(l, 3306, 0.45))
    # cahaya ampunan
    if bloom > 0:
        g = layer(); dg = ImageDraw.Draw(g)
        for k in range(7):
            x = path_x(1000) - 240 + k * 80 + 20 * math.sin(tt * 0.3 + k)
            dg.polygon([(x, 800), (x + 30, 800), (x + 120, 1700), (x + 60, 1700)], fill=(255, 230, 160, int(26 * bloom * fade)))
        c.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3300, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("paper", "sparkle"))


CAPTION = make_caption2(E, "🌿", PH,
    "Menyingkirkan gangguan dari jalan adalah sedekah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Ketika seorang lelaki berjalan, ia menemukan dahan berduri di jalan lalu menyingkirkannya. Maka Allah berterima kasih kepadanya dan mengampuninya.\" (HR. Muslim no. 1914)",
    "#sedekahkecil #cabangiman #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 330, "Menyingkirkan Duri", "dari Jalan", "tumiithul adzaa", INK, ACC, 108, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
