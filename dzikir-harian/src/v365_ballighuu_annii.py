"""365 · Sampaikan dariku walau satu ayat — “Ballighuu ‘annii walau aayah” (HR. Bukhari no. 3461). Pada haji wada' Rasulullah bersabda: “Hendaklah yang hadir menyampaikan kepada yang tidak hadir, karena bisa jadi orang yang disampaikan lebih paham daripada yang mendengar langsung” (HR. Bukhari no. 67).
Gaya: lukisan botani cat air di kertas krem — sebatang dandelion digambar dengan garis tinta halus dan label Latin-Indonesia; angin lembut menerbangkan benih-benih berpayung; tiap benih mendarat dan tumbuh menjadi dandelion kecil yang kemudian ikut menerbangkan benihnya, menggambarkan ilmu yang disampaikan berantai. Tanpa sosok manusia."""
from rich3 import *

NAME = "365_ballighuu_annii"
INK = (60, 64, 50); ACC = (200, 140, 40); BG = (246, 242, 228)
PH = [("بَلِّغُوا عَنِّي وَلَوْ آيَةً", "Ballighuu ‘annii walau aayah", "Sampaikanlah dariku walau satu ayat", 112)]
REPS = 13
E = dict(no=365, title="Sampaikan Walau Satu Ayat", sub="Ilmu yang disampaikan terus tumbuh",
         story=[("Pada haji wada', di hadapan para sahabat, Rasulullah shallallahu ‘alaihi wa sallam berpesan:", "“Hendaklah yang hadir menyampaikan kepada yang tidak hadir.”"),
                ("“Bisa jadi orang yang disampaikan lebih paham", "daripada orang yang mendengar langsung.”"),
                ("Para sahabat pun menyebar ke berbagai negeri,", "membawa ayat dan hadits hingga sampai kepada kita hari ini.")],
         words=[("بَلِّغُوا", "sampaikanlah"), ("عَنِّي", "dariku"), ("وَلَوْ", "walaupun"),
                ("آيَةً", "satu ayat"), ("الشَّاهِدُ", "yang hadir")],
         tips=["Bagikan satu ayat yang kamu pahami hari ini", "Pastikan kebenaran sebelum menyampaikan",
               "Sampaikan dengan lembut dan bijak", "Mulai dari keluarga dan teman dekat",
               "Amalkan dulu apa yang kamu sampaikan", "Sebut sumbernya dengan jelas"],
         msg=("Satu benih ilmu diterbangkan", "tumbuh menjadi ladang kebaikan"),
         dalil="Allah Ta'ala berfirman: “Serulah (manusia) kepada jalan Tuhanmu dengan hikmah dan pengajaran yang baik, dan berdebatlah dengan mereka dengan cara yang lebih baik.”",
         src="QS. AN-NAHL: 125", says="", dsize=44,
         virt=[("Siapa yang menunjukkan kepada kebaikan, maka ia mendapat pahala seperti pahala orang yang mengerjakannya.", "HR. MUSLIM NO. 1893"),
               ("Semoga Allah memberi cahaya pada wajah orang yang mendengar hadits dariku, lalu menghafal dan menyampaikannya.", "HR. TIRMIDZI NO. 2656")],
         when=[("SETELAH BELAJAR", "Ulangi dan sampaikan"),
               ("DI RUMAH", "Ajarkan kepada keluarga"),
               ("DI MEDIA SOSIAL", "Bagikan yang sahih")],
         points=["Setiap muslim bisa menyampaikan walau satu ayat.",
                 "Pahala mengalir dari ilmu yang disebarkan.",
                 "Sampaikan yang sahih dengan cara yang bijak."],
         reflect="Ayat apa yang bisa kusampaikan kepada orang lain hari ini?",
         panel=(250, 248, 238, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
MX, MY = 260, 1110        # kepala dandelion utama
GROUND = 1640
SPOTS = [(560, GROUND), (760, GROUND - 6), (930, GROUND + 4), (680, GROUND + 6), (1010, GROUND - 4)]


def seed(d, x, y, s, a, ang=0):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    d.line([P(0, 0), P(0, -34 * s)], fill=INK + (a,), width=2)
    d.ellipse((P(0, 4 * s)[0] - 3 * s, P(0, 4 * s)[1] - 5 * s, P(0, 4 * s)[0] + 3 * s, P(0, 4 * s)[1] + 5 * s), fill=(140, 110, 70, a))
    for k in range(9):
        th = -math.pi / 2 + (k - 4) * 0.28
        d.line([P(0, -34 * s), P(16 * s * math.cos(th), -34 * s + 16 * s * math.sin(th))], fill=(120, 120, 110, a), width=1)


def puff(d, x, y, r, a, left=1.0):
    n = int(48 * left)
    for k in range(n):
        th = k / 48 * 2 * math.pi
        d.line([(x, y), (x + r * math.cos(th), y + r * math.sin(th))], fill=(150, 150, 140, a), width=1)
        d.ellipse((x + r * math.cos(th) - 3, y + r * math.sin(th) - 3, x + r * math.cos(th) + 3, y + r * math.sin(th) + 3), fill=(250, 250, 244, a), outline=(160, 160, 150, a))
    d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(170, 140, 80, a))


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 3651)
    c = Image.fromarray(np.clip(np.array(BG, np.float32)[None, None] * (0.95 + 0.06 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    wash = value_noise(W, 300, 3, 2, 3652)
    g = np.zeros((300, W, 4), np.uint8); g[..., 0] = 150; g[..., 1] = 190; g[..., 2] = 120; g[..., 3] = (60 + 60 * wash).astype(np.uint8)
    c.alpha_composite(Image.fromarray(g, "RGBA"), (0, GROUND - 30))
    d = ImageDraw.Draw(c)
    # batang & daun utama, gaya botani
    pts = [(MX + 20 * math.sin(u * 2.5) , MY + u * (GROUND - MY)) for u in np.linspace(0, 1, 30)]
    d.line(pts, fill=(90, 120, 70), width=6)
    for side, yy in ((-1, GROUND - 120), (1, GROUND - 60), (-1, GROUND - 30)):
        leaf = [(MX, yy), (MX + side * 60, yy - 50), (MX + side * 150, yy - 70), (MX + side * 100, yy - 20)]
        d.polygon(leaf, fill=(110, 150, 80, 200), outline=INK)
        for k in range(3):
            d.line([(MX + side * (40 + k * 30), yy - 30 - k * 8), (MX + side * (50 + k * 30), yy - 50 - k * 8)], fill=INK, width=1)
    f = font("serif", 26, 500)
    d.line([(MX + 110, MY - 60), (MX + 220, MY - 110)], fill=INK, width=1)
    d.text((MX + 230, MY - 110), "Taraxacum — bunga yang menyebar", font=f, fill=INK, anchor="lm")
    d.text((80, 945), "Pl. XII  ·  satu benih, banyak tumbuh", font=font("serif", 28, 600), fill=INK, anchor="lm")
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 50 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.55 if cov else (tt / 40.0) % 1
    left = 1 - 0.7 * ease(clamp((cyc - 0.05) / 0.4))
    if cyc > 0.92: left = 0.3 + 0.7 * ease((cyc - 0.92) / 0.08)
    puff(d, MX, MY, 90, 230, left)
    # benih terbang menuju tempat tumbuh
    for k, (tx, ty) in enumerate(SPOTS):
        st = 0.05 + k * 0.06
        u = clamp((cyc - st) / 0.28)
        if 0 < u < 1:
            x = MX + (tx - MX) * u + 30 * math.sin(u * 7 + k)
            y = MY + (ty - 40 - MY) * u - 160 * math.sin(math.pi * u)
            seed(d, x, y, 1.8, 240, 0.3 * math.sin(tt * 2 + k))
        # tumbuh
        g = ease(clamp((cyc - st - 0.3) / 0.2)) * (1 - ease(clamp((cyc - 0.94) / 0.06)))
        if g > 0:
            h = 200 * g * (0.7 + 0.1 * k)
            d.line([(tx, ty), (tx + 8 * math.sin(k), ty - h)], fill=(90, 120, 70), width=4)
            d.polygon([(tx, ty - 10), (tx + 40, ty - 40 * g), (tx + 10, ty - 6)], fill=(110, 150, 80))
            if g < 0.75:
                rr = 26 * g / 0.75
                d.ellipse((tx - rr, ty - h - rr, tx + rr, ty - h + rr), fill=(245, 200, 60), outline=INK)
            else:
                puff(d, tx + 8 * math.sin(k), ty - h, 50 * g, 220)
    # benih generasi kedua terbang keluar layar
    for k in range(8):
        u = clamp((cyc - 0.7 - k * 0.02) / 0.22)
        if 0 < u < 1:
            sx, sy = SPOTS[k % 5]
            seed(d, sx + 600 * u, sy - 200 - 300 * u + 40 * math.sin(u * 9 + k), 1.4, int(240 * (1 - u)), 0.4)
    # garis angin
    for k in range(4):
        u = ((tt * 0.15 + k * 0.25) % 1)
        x0 = -200 + u * (W + 400); y0 = 1000 + k * 140
        d.arc((x0, y0, x0 + 260, y0 + 60), 200, 340, fill=(170, 170, 150, 140), width=2)
    lab = "disampaikan…" if cyc < 0.4 else ("tumbuh…" if cyc < 0.7 else "lalu disampaikan lagi")
    d.text((W / 2 + 140, 1270), lab, font=font("hand", 46), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3650, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("whoosh", "sparkle"))


CAPTION = make_caption2(E, "🌼", PH,
    "Sampaikanlah dariku walau satu ayat.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sampaikanlah dariku walau satu ayat.\" (HR. Bukhari no. 3461)",
    "#dakwah #ilmu #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 365, "Sampaikan", "Walau Satu Ayat", "ballighuu ‘annii walau aayah", INK, ACC, 124, 108)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
