"""288 · Doa ketika meletakkan jenazah ke liang lahat: “Bismillaahi wa ‘alaa sunnati rasuulillaah” (HR. Abu Dawud no. 3213).
Gaya: sketsa arang di kertas abu — goresan demi goresan menggambar pemakaman yang hening: bukit, pohon tua, deretan nisan sederhana, dan gundukan tanah baru."""
from rich3 import *

NAME = "288_alaa_sunnati_rasuulillaah"
INK = (40, 40, 42); ACC = (120, 90, 60); BG = (226, 224, 218)
PH = [("بِسْمِ اللهِ", "Bismillaahi", "Dengan nama Allah", 124),
      ("وَعَلَىٰ سُنَّةِ رَسُولِ اللهِ", "wa ‘alaa sunnati rasuulillaah", "dan di atas sunnah Rasulullah", 108)]
REPS = 7
E = dict(no=288, title="Mengantar ke Liang Lahat", sub="Doa saat meletakkan jenazah",
         story=[("Saat jenazah diturunkan ke dalam kubur,", "suasana menjadi sangat hening."),
                ("Tangan-tangan yang membaringkannya", "mengucapkan kalimat yang diajarkan Nabi shallallahu ‘alaihi wa sallam."),
                ("Dengan nama Allah ia dibaringkan,", "di atas sunnah Rasulullah ia diantarkan…")],
         words=[("بِسْمِ", "dengan nama"), ("عَلَىٰ", "di atas"), ("سُنَّةِ", "sunnah, tuntunan"),
                ("رَسُولِ", "utusan"), ("اللهِ", "Allah")],
         tips=["Ikut mengantar jenazah hingga dikuburkan", "Ucapkan doa ini saat membaringkan jenazah",
               "Hadapkan jenazah ke arah kiblat", "Doakan keteguhan baginya setelah dikubur",
               "Ziarah kubur mengingatkan akan akhirat", "Persiapkan bekal sebelum giliran kita tiba"],
         msg=("Goresan demi goresan menjadi sunyi", "kita semua akan kembali kepada-Nya"),
         dalil="Ibnu Umar radhiyallahu ‘anhuma berkata: Apabila Nabi shallallahu ‘alaihi wa sallam meletakkan mayit ke dalam kubur, beliau mengucapkan: “Bismillaahi wa ‘alaa sunnati rasuulillaah.”",
         src="HR. ABU DAWUD NO. 3213", says="", dsize=44,
         virt=[("Barangsiapa menyaksikan jenazah hingga dishalatkan, baginya satu qirath; dan barangsiapa menyaksikannya hingga dikuburkan, baginya dua qirath — seperti dua gunung yang besar.", "HR. BUKHARI NO. 1325 · MUSLIM NO. 945"),
               ("Dari bumi (tanah) itulah Kami menjadikan kamu, kepadanya Kami akan mengembalikan kamu, dan darinya Kami akan mengeluarkan kamu pada kali yang lain.", "QS. THAHA: 55")],
         when=[("SAAT MENURUNKAN JENAZAH", "Diucapkan oleh yang membaringkannya di liang lahat"),
               ("SAAT MENGANTAR JENAZAH", "Mengiringi dengan doa dan perenungan"),
               ("SAAT ZIARAH KUBUR", "Mengingat kematian dan akhirat")],
         points=["Kalimat ini meneguhkan bahwa jenazah dikuburkan dengan nama Allah dan sesuai sunnah.",
                 "Mengantar jenazah hingga dikubur berpahala dua qirath, seperti dua gunung.",
                 "Kuburan adalah tempat singgah pertama menuju negeri akhirat."],
         reflect="Jika hari ini aku yang diantar, bekal apa yang sudah kusiapkan?",
         panel=(232, 230, 224, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def jit(rng, pts, j):
    return [(x + rng.normal(0, j), y + rng.normal(0, j)) for x, y in pts]


def build():
    rng = np.random.default_rng(2881)
    S = []  # (titik, lebar, alpha)

    def stroke(pts, w=3, a=200, j=1.5, n=2):
        for _ in range(n):
            S.append((jit(rng, pts, j), w, a))
    # tanah & bukit
    for k in range(3):
        y0 = 1440 + k * 6
        stroke([(x, y0 + 30 * math.sin(x / 260 + k)) for x in range(-20, W + 40, 60)], 3, 170, 2, 1)
    stroke([(x, 1250 + 90 * math.sin(x / 300 + 1.2) + 40 * math.sin(x / 90)) for x in range(-20, W + 40, 50)], 2, 110, 1.5, 2)
    # arsiran tanah
    for k in range(140):
        x = rng.uniform(-20, W); y = rng.uniform(1470, 1720)
        stroke([(x, y), (x + rng.uniform(30, 90), y + rng.uniform(-6, 6))], 2, 70, 1, 1)
    for k in range(60):
        x = rng.uniform(-20, W); y = rng.uniform(1290, 1430)
        stroke([(x, y), (x + rng.uniform(20, 60), y - rng.uniform(8, 20))], 2, 45, 1, 1)
    # pohon tua
    tx, ty = 230, 1450

    def branch(x, y, ang, L, depth):
        if depth == 0 or L < 14: return
        x2, y2 = x + math.cos(ang) * L, y - math.sin(ang) * L
        stroke([(x, y), ((x + x2) / 2 + rng.normal(0, 4), (y + y2) / 2), (x2, y2)], max(1, depth), 210, 1.2, 1 + (depth > 4))
        branch(x2, y2, ang + rng.uniform(0.2, 0.55), L * rng.uniform(0.68, 0.8), depth - 1)
        branch(x2, y2, ang - rng.uniform(0.2, 0.55), L * rng.uniform(0.68, 0.8), depth - 1)
    for k in range(4):
        stroke([(tx - 14 + k * 9, ty), (tx - 8 + k * 6, ty - 160)], 3, 220, 2, 1)
    branch(tx, ty - 160, math.pi / 2 + 0.1, 120, 7)
    # nisan-nisan
    for (x, y, s) in [(520, 1380, 0.8), (660, 1390, 0.75), (800, 1375, 0.8), (930, 1395, 0.7), (600, 1470, 1.0), (840, 1480, 0.95)]:
        w, h = 30 * s, 110 * s
        pts = [(x - w, y), (x - w, y - h)] + [(x + w * math.cos(a), y - h - w * math.sin(a) * 0.6) for a in np.linspace(math.pi, 0, 7)] + [(x + w, y)]
        stroke(pts, 3, 220, 1.2, 2)
        for k in range(5):
            yy = y - h * 0.2 - k * h * 0.14
            stroke([(x + w * 0.2, yy), (x + w * 0.9, yy - 8)], 2, 120, 1, 1)
    # gundukan tanah baru (depan)
    mx, my = W / 2 + 40, 1640
    stroke([(mx - 300 + k * 30, my - 70 * math.sin(math.pi * k / 20)) for k in range(21)], 4, 230, 1.5, 3)
    stroke([(mx - 300, my), (mx + 300, my)], 3, 180, 2, 2)
    for k in range(60):
        x = mx - 280 + rng.uniform(0, 560); top = my - 70 * math.sin(math.pi * (x - mx + 300) / 600)
        y = rng.uniform(min(top + 6, my - 8), my - 4)
        stroke([(x, y), (x + rng.uniform(8, 22), y + rng.uniform(-4, 4))], 2, 140, 0.8, 1)
    # nisan gundukan baru
    stroke([(mx - 14, my - 60), (mx - 14, my - 180), (mx + 14, my - 180), (mx + 14, my - 60)], 4, 240, 1, 2)
    stroke([(mx + 120, my - 30), (mx + 120, my - 120), (mx + 140, my - 120), (mx + 140, my - 30)], 3, 200, 1, 2)
    # arsiran langit
    for k in range(40):
        x = rng.uniform(0, W); y = rng.uniform(860, 1150)
        stroke([(x, y), (x + rng.uniform(60, 160), y - rng.uniform(10, 30))], 2, 50, 2, 1)
    # burung kecil
    for (bx, by) in [(760, 980), (820, 1010)]:
        stroke([(bx - 18, by - 6), (bx, by + 4), (bx + 18, by - 8)], 2, 180, 0.5, 1)
    return S


def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 2, 2882)
    arr = np.array(BG)[None, None] * (0.95 + 0.07 * n[..., None])
    _c["paper"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["S"] = build()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["paper"].copy()
    S = A["S"]
    n = int(len(S) * clamp(P / 0.85))
    l = layer(); d = ImageDraw.Draw(l)
    for k in range(n):
        pts, w, a = S[k]
        d.line(pts, fill=(36, 34, 34, a), width=w, joint="curve")
    c.alpha_composite(l.filter(ImageFilter.GaussianBlur(0.8)))
    if 0 < n < len(S) and not cov:
        x, y = S[n - 1][0][-1]
        paste(c, radial_glow(20, (60, 50, 40, 120), 1.5), x, y, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2880, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("pen", "paper"))


CAPTION = make_caption2(E, "🤍", PH,
    "Dengan nama Allah dan di atas sunnah Rasulullah.",
    "Ibnu Umar berkata: Apabila Nabi shallallahu 'alaihi wa sallam meletakkan mayit ke dalam kubur, beliau mengucapkan: \"Bismillaahi wa 'alaa sunnati rasuulillaah.\" (HR. Abu Dawud no. 3213)",
    "#jenazah #mengingatkematian #sunnahnabi #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 288, "Mengantar ke", "Liang Lahat", "bismillaahi wa ‘alaa sunnati rasuulillaah", INK, ACC, 128, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
