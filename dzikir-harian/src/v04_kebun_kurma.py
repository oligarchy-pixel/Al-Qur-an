"""04 · Subhanallahil 'azhim wa bihamdihi (HR. Tirmidzi 3464). Gaya: ilustrasi kebun kurma yang tumbuh satu per satu."""
from common import *
from common import _fft_filter

NAME = "04_kebun_kurma_surga"
DEEP = (34, 62, 40); GOLD = (196, 140, 40); CREAM = (255, 250, 232)
AR = "سُبْحَانَ اللهِ الْعَظِيمِ وَبِحَمْدِهِ"
LA = "Subhaanallaahil 'azhiimi wa bihamdih"
ME = "Mahasuci Allah Yang Mahaagung, dan dengan memuji-Nya"
T0, DT, N = 3.4, 2.7, 33
TE = T0 + N * DT
T_MSG = (TE + 0.4, TE + 4.6)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 6.8)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
GROUND = 1080

rng = np.random.default_rng(21)
ROWS = [(1150, 0.30, 9), (1250, 0.42, 8), (1380, 0.58, 7), (1540, 0.78, 5), (1720, 1.0, 4)]
SPOTS = []
for y, s, n in ROWS:
    xs = np.linspace(80, W - 80, n) + rng.normal(0, 25, n)
    for x in xs:
        SPOTS.append([x, y + rng.normal(0, 12), s * (0.9 + rng.random() * 0.2), int(rng.integers(3)), bool(rng.random() < 0.5), 0])
grow_order = rng.permutation(N)
for k, i in enumerate(grow_order):
    SPOTS[i][5] = k


def palm_sprite(variant, flip):
    Wp, Hp = 620, 900
    im = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    r = np.random.default_rng(variant + 3)
    bend = (variant - 1) * 50
    top = (Wp / 2 + bend, 300)
    # batang
    segs = 16
    for i in range(segs):
        a, b = i / segs, (i + 1) / segs
        xa = Wp / 2 + bend * a ** 2; xb = Wp / 2 + bend * b ** 2
        ya = Hp - 10 - (Hp - 310) * a; yb = Hp - 10 - (Hp - 310) * b
        wa = 34 - 14 * a
        d.polygon([(xa - wa, ya), (xa + wa, ya), (xb + wa - 2, yb), (xb - wa + 2, yb)], fill=(120, 80, 45) if i % 2 else (140, 95, 55))
        d.line([(xa - wa, ya), (xa + wa, ya)], fill=(95, 62, 35), width=3)
    # pelepah
    for k in range(9):
        ang = -math.pi / 2 + (k - 4) * 0.38 + r.normal(0, 0.05)
        L = 250 + r.random() * 60
        col = (52 + k * 6, 128 + k * 4, 60) if k % 2 else (40, 105, 50)
        pts_up, pts_dn = [], []
        for j in range(13):
            u = j / 12
            droop = u * u * 160
            x = top[0] + math.cos(ang) * L * u
            y = top[1] + math.sin(ang) * L * u + droop
            nx, ny = -math.sin(ang), math.cos(ang)
            w_ = 26 * math.sin(math.pi * min(1, u * 1.15))
            pts_up.append((x + nx * w_, y + ny * w_)); pts_dn.append((x - nx * w_, y - ny * w_))
        d.polygon(pts_up + pts_dn[::-1], fill=col)
        d.line([((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(pts_up, pts_dn)], fill=(30, 80, 38), width=3)
    # tandan kurma
    for k in range(14):
        x = top[0] + r.normal(0, 26); y = top[1] + 30 + abs(r.normal(0, 20))
        d.ellipse((x - 9, y - 12, x + 9, y + 12), fill=(196, 96, 40) if k % 3 else (170, 70, 30))
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im

_c = {}
def assets():
    if _c: return _c
    for v in range(3):
        for f in (False, True):
            _c[("palm", v, f)] = palm_sprite(v, f)
    sky = vgrad(W, H, [(0, (255, 242, 205)), (0.35, (250, 225, 160)), (0.56, (210, 225, 160)), (1, (120, 170, 90))])
    sky.alpha_composite(radial_glow(520, (255, 255, 235, 230), 1.5), (W // 2 - 520, 560 - 520))
    d = ImageDraw.Draw(sky, "RGBA")
    xs = np.arange(0, W + 10, 10)
    d.polygon([(x, 1010 + 30 * math.sin(x / 140)) for x in xs] + [(W, H), (0, H)], fill=(150, 190, 100, 255))
    d.polygon([(x, GROUND + 25 * math.sin(x / 200 + 2)) for x in xs] + [(W, H), (0, H)], fill=(118, 170, 80, 255))
    # sungai berkelok
    pts_l, pts_r = [], []
    for j in range(60):
        u = j / 59; y = GROUND + 20 + u * (H - GROUND)
        x = W / 2 + 260 * math.sin(u * 3.2 + 0.4) * (0.3 + u)
        w_ = 8 + 110 * u
        pts_l.append((x - w_, y)); pts_r.append((x + w_, y))
    d.polygon(pts_l + pts_r[::-1], fill=(150, 215, 225, 255))
    d.line(pts_l, fill=(235, 250, 240, 255), width=3)
    _c["bg"] = sky
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    d = ImageDraw.Draw(c, "RGBA")
    # kilau air
    rr = np.random.default_rng(int(t * 6))
    for _ in range(18):
        u = rr.random(); y = GROUND + 20 + u * (H - GROUND)
        x = W / 2 + 260 * math.sin(u * 3.2 + 0.4) * (0.3 + u) + rr.normal(0, 30 * u)
        d.line([(x - 14 * u - 4, y), (x + 14 * u + 4, y)], fill=(255, 255, 255, 170), width=2)
    k = (t - T0) / DT if t >= T0 else -1
    back = ease(lin(t, T_OUT[1] - 0.2, DUR))
    for x, y, s, v, f, idx in sorted(SPOTS, key=lambda p: p[1]):
        g = ease_out(lin(k, idx, idx + 0.7)) if back < 1 else 0
        g = back_out(lin(k, idx, idx + 0.8), 1.4) * (1 - back)
        if g <= 0.01:
            d.ellipse((x - 14 * s, y - 5 * s, x + 14 * s, y + 5 * s), fill=(90, 130, 60, 120))
            continue
        sway = math.sin(t * 1.3 + x) * 0.0
        d.ellipse((x - 120 * s * g, y - 18 * s, x + 120 * s * g, y + 18 * s), fill=(60, 100, 40, 90))
        paste(c, A[("palm", v, f)], x, y + 8 * s, 1.0, s * 0.62 * g, anchor="b")
        if 0 < k - idx < 1.0:  # kilau saat tumbuh
            paste(c, radial_glow(int(90 * s) + 10, (255, 250, 200, 200), 2), x, y - 330 * s * 0.62, 1 - (k - idx))

    card_intro(c, t, 4, "Satu Kalimat,\nSatu Pohon Kurma", "Subhanallahil 'azhim wa bihamdihi", DEEP, GOLD, y=520)

    ha = window(t, T0 - 0.4, TE + 0.5, 0.4, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        paste(c, text_img(AR, "amiri_b", 96, DEEP), W / 2, 260, ha)
        paste(c, text_img(LA, "serif", 46, GOLD, weight=700), W / 2, 390, ha)
        paste(c, text_img(ME, "sans", 28, DEEP, weight=500), W / 2, 445, ha * 0.85)
        n = min(N, int(k) + 1) if t >= T0 else 0
        pill = Image.new("RGBA", (420, 120), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
        pd.rounded_rectangle((0, 0, 419, 119), 60, fill=(255, 252, 238, 235))
        paste(c, pill, W / 2, 600, ha)
        pop = 1 + 0.12 * (1 - ease_out(lin(k % 1, 0, 0.5))) if t >= T0 else 1
        paste(c, text_img(str(n), "sans", 78, DEEP, weight=700), W / 2 - 95, 598, ha, pop)
        paste(c, text_img("pohon kurma\ndi surga", "sans", 28, GOLD, weight=600, align="left", gap=1.05), W / 2 + 75, 600, ha)
    a = window(t, *T_MSG, 0.7, 0.6)
    if a > 0:
        paste(c, text_img("33 pohon kurma di surga", "serif", 74, DEEP, weight=700), W / 2, 450, a)
        paste(c, text_img("hanya dalam waktu sekitar satu menit", "sans", 34, GOLD, weight=600), W / 2, 545, a)
    card_text(c, t, *T_FAD, "“Barang siapa mengucapkan subhanallahil ‘azhim wa bihamdihi, ditanamkan untuknya satu pohon kurma di surga.”",
              "HR. TIRMIDZI NO. 3464 · SHAHIH (AL-ALBANI)", DEEP, GOLD, y=560, size=56)
    card_outro(c, t, *T_OUT, DEEP, GOLD, dy=-420)
    watermark(c, col=(255, 255, 255))
    return c


def birds(d, seed=6):
    n = int(d * SR); out = np.zeros(n, np.float32); r = np.random.default_rng(seed)
    t0 = 0.5
    while t0 < d - 1:
        for j in range(int(r.integers(2, 5))):
            L = int(0.09 * SR); tt = np.arange(L) / SR
            f = 3200 + 1400 * np.sin(np.pi * tt / tt[-1]) * (1 if r.random() < .5 else -0.6) + r.normal(0, 200)
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1])
            i = int((t0 + j * 0.13) * SR); out[i:i + L] += s[: n - i] if i + L > n else s
        t0 += 2.5 + r.random() * 4
    return np.stack([out * 0.8, np.roll(out, 400)], 1)


def audio():
    x = noise_bed(DUR, 100, 900, seed=4, lfo=0.07) * 0.06 + noise_bed(DUR, 1800, 7000, seed=9, lfo=0.3, depth=0.3) * 0.05
    x += birds(DUR) * 0.06
    s = np.zeros_like(x)
    for i in range(N):
        place(s, sfx("thump"), T0 + i * DT, 0.35)
        place(s, sfx("sparkle", i), T0 + i * DT + 0.05, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.2)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.2, 0.2), np.zeros_like(x), [(T0 + i * DT + 0.1, 'subhanallahilazhim') for i in range(N)])))


CAPTION = f"""
Satu Kalimat, Satu Pohon Kurma di Surga 🌴
Seri Dzikir Harian #04

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa mengucapkan subhanallahil 'azhim wa bihamdihi, ditanamkan untuknya satu pohon kurma di surga." (HR. Tirmidzi no. 3464, dishahihkan Syaikh Al-Albani)

33 kali = 33 pohon kurma, hanya sekitar 1 menit ⏱️
Ucapkan sambil menunggu, di perjalanan, atau sebelum tidur — kebunmu di surga terus bertambah, in syaa Allah.

💾 Simpan · 📤 Bagikan ke teman, biar ikut menanam
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#subhanallahilazhim #dzikir #dzikirharian #amalanharian #kebunsurga #pohonkurma #sunnah #muslim #islam #reelsislami #pengingatdiri #amalanringan
"""


def cover(im):
    a = np.zeros((780, W, 4), np.uint8); a[..., :3] = (255, 246, 215)
    a[..., 3] = np.linspace(240, 0, 780)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 04", "sans", 32, GOLD, weight=700, track=7), W / 2, 180)
    paste(im, text_img("Satu Kalimat,\nSatu Pohon Kurma\ndi Surga", "serif", 104, DEEP, weight=700, gap=0.98), W / 2, 420)
    paste(im, text_img(AR, "amiri_b", 78, DEEP), W / 2, 680)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, T0 + 26.5 * DT, cover, DUR)
