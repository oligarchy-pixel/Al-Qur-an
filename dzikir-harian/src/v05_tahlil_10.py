"""05 · Tahlil 10× (HR. Bukhari 6404, Muslim 2693). Gaya: medali geometri Islami garis emas yang terbangun lapis demi lapis."""
from common import *

NAME = "05_tahlil_10"
NAVY = (10, 22, 48); GOLD = (222, 184, 100); IVORY = (246, 238, 220); TEAL = (80, 170, 170)
AR = "لَا إِلَٰهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ"
LA = "Laa ilaaha illallaahu wahdahu laa syariika lah, lahul mulku wa lahul hamdu, wa huwa 'alaa kulli syai-in qadiir"
ME = "Tidak ada tuhan selain Allah semata, tiada sekutu bagi-Nya. Milik-Nya kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu."
T0, DT, N = 4.0, 7.8, 10
TE = T0 + N * DT
T_FAD = (TE + 0.4, TE + 7.4)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
CX, CY = W / 2, 1150


def star(n, k, R, rot=0):
    pts = [(CX + R * math.cos(rot + 2 * math.pi * i / n - math.pi / 2), CY + R * math.sin(rot + 2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    lines, seen = [], set()
    for s in range(math.gcd(n, k)):
        poly, i = [], s
        while True:
            poly.append(pts[i]); i = (i + k) % n
            if i == s: poly.append(pts[i]); break
        lines.append(poly)
    return lines


def circle(R, n=180):
    return [[(CX + R * math.cos(a), CY + R * math.sin(a)) for a in np.linspace(-math.pi / 2, 1.5 * math.pi, n)]]


def petals(n, R, r, rot=0):
    out = []
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n - math.pi / 2
        cx, cy = CX + R * math.cos(a0), CY + R * math.sin(a0)
        out.append([(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0 + math.pi * 0.35, a0 + math.pi * 1.65, 40)])
    return out


def rays(n, r1, r2, rot=0):
    return [[(CX + r1 * math.cos(a), CY + r1 * math.sin(a)), (CX + r2 * math.cos(a), CY + r2 * math.sin(a))]
            for a in [rot + 2 * math.pi * i / n - math.pi / 2 for i in range(n)]]


LAYERS = [
    star(8, 3, 70) + circle(30),
    star(8, 2, 120, math.pi / 8) + circle(120),
    petals(8, 150, 46),
    star(16, 5, 220) ,
    circle(230) + circle(244),
    petals(16, 270, 34, math.pi / 16),
    star(16, 7, 330, math.pi / 16) + rays(16, 244, 330),
    circle(345) + rays(32, 345, 400) + circle(400),
    petals(32, 410, 20) + circle(430),
    star(8, 3, 470, math.pi / 8) + circle(470),
]
SC = 0.86
LAYERS = [[[(CX + (x - CX) * SC, CY + (y - CY) * SC) for x, y in p] for p in L] for L in LAYERS]
COLS = [GOLD, GOLD, TEAL, GOLD, IVORY, TEAL, GOLD, IVORY, TEAL, GOLD]


def poly_len(p):
    return sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1))


def partial(p, f):
    if f >= 1: return p
    L = poly_len(p) * f; out = [p[0]]; acc = 0
    for i in range(len(p) - 1):
        d = math.dist(p[i], p[i + 1])
        if acc + d >= L:
            u = (L - acc) / d if d else 0
            out.append((p[i][0] + (p[i + 1][0] - p[i][0]) * u, p[i][1] + (p[i + 1][1] - p[i][1]) * u)); break
        out.append(p[i + 1]); acc += d
    return out

_c = {}
def bg():
    if "bg" not in _c:
        im = vgrad(W, H, [(0, (8, 16, 36)), (0.5, (14, 30, 62)), (1, (6, 12, 28))])
        im.alpha_composite(radial_glow(640, (40, 70, 130, 90), 1.5), (int(CX - 640), int(CY - 640)))
        # pola tile samar
        d = ImageDraw.Draw(im, "RGBA")
        for gy in range(-1, 15):
            for gx in range(-1, 9):
                x, y = gx * 140 + (70 if gy % 2 else 0), gy * 140
                pts = [(x + 40 * math.cos(a), y + 40 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)]
                d.line(pts, fill=(60, 90, 150, 40), width=1)
        _c["bg"] = im
    return _c["bg"]


def frame(t):
    c = bg().copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay, "RGBA")
    k = (t - T0) / DT if t >= T0 else -1
    back = 1 - ease(lin(t, T_OUT[1] - 0.2, DUR))
    pre = ease(lin(t, 0.3, 2.0)) * (1 - ease(lin(t, T0 - 0.6, T0)))
    for i, L in enumerate(LAYERS):
        f = ease(lin(k, i, i + 0.75))
        if t > T_OUT[1] - 0.2: f = 1
        if f <= 0:
            if pre > 0 and i == 0:   # pratinjau samar di intro
                for p in L: d.line(p, fill=GOLD + (int(70 * pre),), width=2)
            continue
        a = int(255 * back)
        for p in L:
            q = partial(p, f)
            if len(q) > 1: d.line(q, fill=COLS[i] + (a,), width=3 if i % 3 else 4, joint="curve")
        if 0 < f < 1:   # titik pena
            q = partial(L[0], f)[-1]
            lay.alpha_composite(radial_glow(26, (255, 240, 200, 255), 2), (int(q[0] - 26), int(q[1] - 26)))
    glow = lay.filter(ImageFilter.GaussianBlur(7))
    c.alpha_composite(glow); c.alpha_composite(lay)
    # rotasi pelan tak dipakai (garis tetap tajam); denyut cahaya tengah
    if k > 0:
        paste(c, radial_glow(140, (255, 220, 150, 110), 2), CX, CY, 0.5 + 0.3 * math.sin(t * 2) if back > 0.5 else back * 0.5)

    card_intro(c, t, 5, "Tahlil 10× Sehari", "Pahala seperti memerdekakan empat budak", IVORY, GOLD, y=420)

    ha = window(t, T0 - 0.5, TE + 0.4, 0.5, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        n = min(N, int(k) + 1) if t >= T0 else 1
        paste(c, text_img(AR, "amiri", 66, IVORY, max_w=960, gap=1.5), W / 2, 300, ha)
        paste(c, text_img(LA, "serif", 34, GOLD, max_w=940, weight=600, gap=1.15), W / 2, 545, ha)
        paste(c, text_img(ME, "sans", 25, IVORY, max_w=900, weight=400, gap=1.3), W / 2, 650, ha * 0.75)
        dd = ImageDraw.Draw(c, "RGBA")
        for i in range(N):
            x = W / 2 + (i - 4.5) * 52
            on = i < n
            dd.rounded_rectangle((x - 18, 1722, x + 18, 1730), 4, fill=(GOLD if on else (70, 90, 130)) + (int(255 * ha),))
        pop = 1 + 0.15 * (1 - ease_out(lin(k % 1, 0, 0.5))) if t >= T0 else 1
        paste(c, text_img(f"{n}", "sans", 80, IVORY, weight=500), W / 2 - 34, 1655, ha, pop)
        paste(c, text_img("/ 10", "sans", 36, GOLD, weight=500), W / 2 + 50, 1655, ha)
    card_text(c, t, *T_FAD, "“Barang siapa mengucapkan (tahlil ini) sepuluh kali, maka ia seperti orang yang memerdekakan empat jiwa dari keturunan Nabi Isma‘il ‘alaihissalam.”",
              "HR. BUKHARI 6404 · MUSLIM 2693", IVORY, GOLD, y=520, size=52)
    card_outro(c, t, *T_OUT, IVORY, GOLD, dy=-420)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 60, 400, seed=14, lfo=0.04) * 0.07
    s = np.zeros_like(x)
    for i in range(N):
        place(s, sfx("thump"), T0 + i * DT, 0.45)
        place(s, sfx("pen", i), T0 + i * DT + 0.1, 0.10)
        place(s, sfx("pen", i + 20), T0 + i * DT + 1.1, 0.07)
        place(s, sfx("sparkle", i), T0 + (i + 0.75) * DT, 0.14)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.2)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 2.0, 0.3), np.zeros_like(x), [(T0 + i * DT + 0.2, 'tahlil') for i in range(N)])))


CAPTION = f"""
Tahlil 10× Sehari ✨ Pahala Seperti Memerdekakan 4 Budak
Seri Dzikir Harian #05

{AR}

{LA}

Artinya: "{ME}"

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa mengucapkan: Laa ilaaha illallaahu wahdahu laa syariika lah, lahul mulku wa lahul hamdu wa huwa 'alaa kulli syai-in qadiir sepuluh kali, maka ia seperti orang yang memerdekakan empat jiwa dari keturunan Nabi Isma'il 'alaihissalam." (HR. Bukhari no. 6404 & Muslim no. 2693)

Setiap ucapan menambah satu lapis pola — seperti amal yang tersusun indah sedikit demi sedikit 🤍
Cocok diamalkan pagi & petang atau kapan pun dalam sehari.

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tahlil #laailahaillallah #dzikir #dzikirpagi #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #geometriislam #pengingatdiri
"""


def cover(im):
    a = np.zeros((700, W, 4), np.uint8); a[..., :3] = (8, 16, 36)
    a[..., 3] = np.linspace(250, 0, 700)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 05", "sans", 32, GOLD, weight=700, track=7), W / 2, 170)
    paste(im, text_img("Tahlil 10×", "sans", 130, IVORY, weight=700), W / 2, 330)
    paste(im, text_img("Pahala seperti memerdekakan\nempat budak", "serif", 58, GOLD, weight=600, gap=1.05), W / 2, 500)
    paste(im, radial_glow(400, (8, 16, 36, 245), 0.6), W / 2, CY)
    paste(im, text_img("لَا إِلَٰهَ إِلَّا اللهُ", "amiri", 116, IVORY, shadow=6), W / 2, CY + 4)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE + 0.2, cover, DUR)
