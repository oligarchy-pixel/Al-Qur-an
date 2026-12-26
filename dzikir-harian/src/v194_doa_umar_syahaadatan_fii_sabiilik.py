"""194 · Doa ‘Umar bin Al-Khaththab: “Allaahummarzuqnii syahaadatan fii sabiilik, waj‘al mautii fii baladi rasuulik” (HR. Al-Bukhari no. 1890) & keutamaan memohon syahid dengan jujur (HR. Muslim no. 1909). Gaya: cat air basah — kebun kurma di senja hari, sapuan warna meresap perlahan, langit berganti ungu dan bintang bermunculan."""
from common import *
from rich import *

NAME = "194_doa_umar_syahaadatan_fii_sabiilik"
INK = (255, 248, 238); ACC = (255, 210, 150); BG = (60, 40, 60)
PH = [("اللَّهُمَّ ارْزُقْنِي شَهَادَةً فِي سَبِيلِكَ", "Allaahummarzuqnii syahaadatan fii sabiilik", "Ya Allah, anugerahkanlah kepadaku mati syahid di jalan-Mu", 94),
      ("وَاجْعَلْ مَوْتِي فِي بَلَدِ رَسُولِكَ", "waj‘al mautii fii baladi rasuulik", "dan jadikanlah kematianku di negeri Rasul-Mu", 100)]
REPS = 5
E = dict(no=194, title="Doa ‘Umar Memohon Husnul Khatimah", sub="Syahid di jalan Allah, wafat di kota Rasulullah",
         story=[("‘Umar bin Al-Khaththab, khalifah yang adil,", "selalu memanjatkan doa yang tampak mustahil…"),
                ("Syahid itu di medan perang yang jauh,", "sedangkan Madinah adalah kota yang aman"),
                ("Allah mengabulkan keduanya:", "ia syahid ketika shalat Subuh di Madinah")],
         words=[("ارْزُقْنِي", "anugerahkanlah kepadaku"), ("شَهَادَةً", "mati syahid"), ("فِي سَبِيلِكَ", "di jalan-Mu"),
                ("مَوْتِي", "kematianku"), ("بَلَدِ رَسُولِكَ", "negeri Rasul-Mu")],
         points=["Mohonlah husnul khatimah dengan jujur dan sungguh-sungguh.",
                 "Siapa yang memohon syahid dengan jujur, Allah sampaikan ke derajat syuhada.",
                 "Persiapkan akhir hidup dengan amal terbaik setiap hari."],
         msg=("Doa yang tampak mustahil,", "mudah bagi Allah untuk mengabulkannya"),
         dalil="Dari ‘Umar radhiyallahu ‘anhu, ia berdoa: “Allaahummarzuqnii syahaadatan fii sabiilik, waj‘al mautii fii baladi rasuulik.” (HR. Al-Bukhari no. 1890)\n\nRasulullah shallallahu ‘alaihi wa sallam bersabda: “Barangsiapa memohon mati syahid kepada Allah dengan jujur, Allah akan menyampaikannya ke derajat para syuhada, meskipun ia wafat di atas tempat tidurnya.” (HR. Muslim no. 1909)",
         src="HR. AL-BUKHARI NO. 1890 · MUSLIM NO. 1909", says="", panel=(40, 28, 42), dsize=38, dot_y=700)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
HZ = 1540

_c = {}
def wash(stops, seed):
    base = vgrad(W, H, stops)
    n = value_noise(W // 4, H // 4, 26, 3, seed)
    nn = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    arr = np.asarray(base).astype(np.float32); arr[..., :3] *= (0.86 + 0.24 * nn[..., None])
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def palm(d, x, y, h, col, rng):
    pts = []
    for k in range(20):
        f = k / 19; pts.append((x + 30 * math.sin(f * 1.6) * (h / 500), y - h * f))
    for k in range(len(pts) - 1): d.line([pts[k], pts[k + 1]], fill=col, width=max(4, int(h / 30 * (1 - k / 25))))
    tx, ty = pts[-1]
    for a in range(9):
        an = -math.pi / 2 + (a - 4) * 0.42 + rng.uniform(-0.08, 0.08); L = h * 0.42
        fr = [(tx + math.cos(an) * L * f + (L * 0.25 * f * f if an > -math.pi / 2 else -L * 0.25 * f * f) * 0, ty + math.sin(an) * L * f + 0.55 * L * f * f) for f in np.linspace(0, 1, 12)]
        for q in range(len(fr) - 1): d.line([fr[q], fr[q + 1]], fill=col, width=max(3, int(h / 45 * (1 - q / 12))))
    for q in range(6): d.ellipse((tx - 16 + q * 5, ty + 6 + (q % 2) * 10, tx - 4 + q * 5, ty + 20 + (q % 2) * 10), fill=col)


def assets():
    if _c: return _c
    rng = np.random.default_rng(194)
    _c["dusk"] = wash([(0, (110, 70, 120)), (0.45, (240, 140, 110)), (0.62, (255, 200, 140)), (1, (120, 80, 70))], 1941)
    _c["night"] = wash([(0, (20, 18, 50)), (0.45, (70, 50, 100)), (0.62, (160, 90, 110)), (1, (50, 34, 46))], 1942)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    col = (40, 24, 34, 255)
    d.polygon([(0, HZ)] + [(x, HZ - 20 * math.sin(x * 0.01)) for x in range(0, W + 10, 20)] + [(W, HZ), (W, H), (0, H)], fill=col)
    # kubah & menara generik di kejauhan
    for q in range(3):
        yb = HZ + 90 + q * 90
        d.polygon([(0, yb)] + [(x, yb - 26 * math.sin(x * 0.006 + q * 2)) for x in range(0, W + 10, 20)] + [(W, H), (0, H)], fill=(52 + q * 10, 32 + q * 6, 44 + q * 6, 255))
    for cx, r in ((300, 50), (380, 34)):
        d.rectangle((cx - r, HZ - r * 1.4, cx + r, HZ), fill=(70, 44, 60)); d.pieslice((cx - r, HZ - r * 2.4, cx + r, HZ - r * 0.4), 180, 360, fill=(70, 44, 60))
    d.rectangle((452, HZ - 190, 466, HZ), fill=(70, 44, 60)); d.polygon([(448, HZ - 190), (459, HZ - 230), (470, HZ - 190)], fill=(70, 44, 60))
    for x, h in ((80, 520), (210, 380), (560, 460), (720, 560), (880, 420), (1000, 500), (640, 300)):
        palm(d, x, HZ + 40 + rng.uniform(0, 80), h, col, rng)
    _c["sil"] = L.filter(ImageFilter.GaussianBlur(1.0))
    _c["stars"] = [(rng.uniform(0, W), rng.uniform(0, 900), rng.uniform(0.8, 2.2), rng.uniform(0, 1)) for _ in range(140)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = prog(t, SEQ)
    k = 0.35 if cov else clamp(P * 1.1)
    c = Image.blend(A["dusk"], A["night"], k)
    sy = HZ - 110 + 150 * k
    paste(c, radial_glow(300, (255, 220, 160, int(200 * (1 - k))), 1.4), 540, sy)
    d = ImageDraw.Draw(c); d.ellipse((480, sy - 60, 600, sy + 60), fill=(255, 226, 170, int(255 * (1 - k * 0.8))))
    if k > 0.2:
        S = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
        for x, y, r, th in A["stars"]:
            if th < (k - 0.2) / 0.8:
                tw = 0.7 + 0.3 * math.sin(t * 2 + x)
                sd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, int(220 * tw)))
        c.alpha_composite(S)
    c.alpha_composite(A["sil"])
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((92.5, 0.4), (138.6, 0.3), (185, 0.2), (220, 0.08)), 0.011, (150, 1200, 0.006), 1943)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 1944 + i), st + 0.2, 0.06, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 2020)
    return finish(x, s, SEQ, (1.8, 0.26))


CAPTION = make_caption(194, "Doa 'Umar Memohon Husnul Khatimah", "🌴", PH,
    "Ya Allah, anugerahkanlah kepadaku mati syahid di jalan-Mu, dan jadikanlah kematianku di negeri Rasul-Mu.",
    "'Umar bin Al-Khaththab radhiyallahu 'anhu berdoa dengan doa ini. (HR. Al-Bukhari no. 1890) Allah mengabulkannya: beliau syahid saat shalat Subuh di Madinah.\nRasulullah bersabda: \"Barangsiapa memohon mati syahid kepada Allah dengan jujur, Allah akan menyampaikannya ke derajat para syuhada, meskipun ia wafat di atas tempat tidurnya.\" (HR. Muslim no. 1909)",
    E["words"], E["points"], "#doaumar #husnulkhatimah #syahid #madinah #sahabatnabi")


def cover(im):
    std_cover(im, BG, 194, "Doa ‘Umar", "Husnul Khatimah", "syahid di jalan-Mu, wafat di kota Rasul-Mu", INK, ACC, 120, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
