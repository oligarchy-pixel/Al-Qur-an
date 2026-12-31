"""366 · Shalat tepat waktu — Ibnu Mas'ud bertanya kepada Rasulullah: amal apakah yang paling dicintai Allah? Beliau menjawab: “Ash-shalaatu ‘alaa waqtihaa”, kemudian berbakti kepada orang tua, kemudian jihad di jalan Allah (HR. Bukhari no. 527; Muslim no. 85).
Gaya: jam matahari batu pualam dilihat dari atas dalam cahaya keemasan — bayangan gnomon berputar perlahan dari Subuh hingga Isya; lima penanda waktu (Subuh, Zuhur, Ashar, Maghrib, Isya) bertatahkan kuningan menyala saat bayangan tepat menyentuhnya; langit di sekeliling berubah warna dari fajar, siang, senja, hingga malam berbintang. Tanpa sosok manusia."""
from rich3 import *

NAME = "366_ash_shalaatu_alaa_waqtihaa"
INK = (246, 236, 216); ACC = (240, 190, 90); BG = (26, 30, 50)
PH = [("الصَّلَاةُ عَلَى وَقْتِهَا", "Ash-shalaatu ‘alaa waqtihaa", "Shalat pada waktunya", 112)]
REPS = 14
E = dict(no=366, title="Shalat Tepat Waktu", sub="Amal yang paling dicintai Allah",
         story=[("Abdullah bin Mas'ud bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam:", "“Amal apakah yang paling dicintai Allah?”"),
                ("Beliau menjawab: “Shalat pada waktunya.” “Kemudian apa?”", "“Berbakti kepada kedua orang tua.”"),
                ("“Kemudian apa?” “Jihad di jalan Allah.”", "Shalat tepat waktu beliau sebut paling pertama.")],
         words=[("الصَّلَاةُ", "shalat"), ("عَلَى", "pada"), ("وَقْتِهَا", "waktunya"),
                ("أَحَبُّ", "paling dicintai"), ("الْعَمَلِ", "amal")],
         tips=["Siapkan diri sebelum azan berkumandang", "Pasang pengingat waktu shalat",
               "Hentikan pekerjaan saat azan", "Berwudhu lebih awal",
               "Jadwalkan kegiatan di sela waktu shalat", "Ajak keluarga shalat berjamaah"],
         msg=("Bayangan bergerak, waktu berlalu", "shalat jangan tertinggal"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya shalat itu adalah kewajiban yang ditentukan waktunya atas orang-orang yang beriman.”",
         src="QS. AN-NISA': 103", says="", dsize=46,
         virt=[("Shalat lima waktu, dari Jumat ke Jumat, menghapus dosa-dosa di antaranya selama dosa besar dijauhi.", "HR. MUSLIM NO. 233"),
               ("Perumpamaan shalat lima waktu seperti sungai yang mengalir di depan pintu rumah, ia mandi di sana lima kali sehari.", "HR. MUSLIM NO. 668")],
         when=[("SAAT AZAN", "Tinggalkan kesibukan"),
               ("AWAL WAKTU", "Segerakan shalat"),
               ("SETELAH SHALAT", "Dzikir dan doa")],
         points=["Shalat tepat waktu adalah amal paling dicintai Allah.",
                 "Shalat memiliki waktu yang ditentukan.",
                 "Shalat lima waktu menghapus dosa-dosa kecil."],
         reflect="Shalat mana yang paling sering kutunda, dan bagaimana memperbaikinya?",
         panel=(34, 40, 64, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, R = W / 2, 1345, 280
TIMES = [("SUBUH", 200), ("ZUHUR", 270), ("ASHAR", 315), ("MAGHRIB", 350), ("ISYA", 20)]
SKY = [(0.0, (60, 50, 90)), (0.12, (240, 160, 120)), (0.3, (150, 200, 230)), (0.55, (170, 200, 220)), (0.7, (240, 140, 80)), (0.82, (60, 40, 80)), (1.0, (24, 28, 50))]


def sky_col(u):
    for (a, ca), (b, cb) in zip(SKY, SKY[1:]):
        if a <= u <= b:
            k = (u - a) / (b - a)
            return tuple(int(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
    return SKY[-1][1]


def assets():
    if _c: return _c
    s = int(R * 2 + 40)
    n = value_noise(s, s, 30, 3, 3661); v = value_noise(s, s, 8, 2, 3662)
    marble = 225 + 20 * n - 30 * np.abs(np.sin(v * 12 + n * 3)) ** 8
    yy, xx = np.mgrid[0:s, 0:s]
    rr = np.hypot(xx - s / 2, yy - s / 2)
    a = (rr < R).astype(np.uint8) * 255
    im = Image.fromarray(np.dstack([marble, marble - 4, marble - 12, a]).clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((20, 20, s - 20, s - 20), outline=(170, 140, 90), width=10)
    d.ellipse((50, 50, s - 50, s - 50), outline=(190, 160, 110), width=2)
    for k in range(72):
        th = math.radians(k * 5)
        r0 = R - 34 if k % 6 else R - 60
        d.line([(s / 2 + r0 * math.cos(th), s / 2 + r0 * math.sin(th)), (s / 2 + (R - 22) * math.cos(th), s / 2 + (R - 22) * math.sin(th))], fill=(140, 120, 90), width=2 if k % 6 else 4)
    _c["dial"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    u = 0.4 if cov else (tt / 60.0) % 1
    col = sky_col(u)
    c = Image.new("RGBA", (W, H), col + (255,))
    c.alpha_composite(vgrad(W, H, [(0, col + (255,)), (1, tuple(int(v * 0.6) for v in col) + (255,))]))
    d = ImageDraw.Draw(c)
    night = clamp((u - 0.8) / 0.1) + clamp((0.1 - u) / 0.1)
    if night > 0:
        for k in range(50):
            x = (k * 197) % W; y = 880 + (k * 89) % 900
            tw = 0.5 + 0.5 * math.sin(tt * 2 + k)
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 230, int(200 * night * tw)))
    # cakram jam
    paste(c, radial_glow(R + 60, (0, 0, 0, 90), 1.2), CX + 20, CY + 30, 1)
    paste(c, A["dial"], CX, CY, 1)
    # sudut bayangan: berputar dari 180° (Subuh) hingga 380° (Isya)
    ang = 190 + 200 * u
    shadow_len = R * (0.9 - 0.45 * math.sin(math.pi * clamp((u - 0.12) / 0.6)))
    th = math.radians(ang)
    ex, ey = CX + shadow_len * math.cos(th), CY + shadow_len * math.sin(th)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    pa = (CX + 14 * math.cos(th + math.pi / 2), CY + 14 * math.sin(th + math.pi / 2))
    pb = (CX + 14 * math.cos(th - math.pi / 2), CY + 14 * math.sin(th - math.pi / 2))
    sd.polygon([pa, pb, (ex, ey)], fill=(40, 30, 30, int(150 * (1 - 0.6 * night))))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(c)
    # gnomon
    d.polygon([(CX - 10, CY + 8), (CX + 10, CY + 8), (CX, CY - 100)], fill=(190, 150, 80), outline=(120, 90, 50))
    # penanda waktu
    for name, deg in TIMES:
        dg = deg if deg >= 180 else deg + 360
        hit = max(0, 1 - abs(ang - dg) / 12)
        th2 = math.radians(dg)
        mx, my = CX + (R - 90) * math.cos(th2), CY + (R - 90) * math.sin(th2)
        if hit > 0:
            paste(c, radial_glow(70, ACC + (int(200 * hit),), 1.4), mx, my, 1)
        d.ellipse((mx - 16, my - 16, mx + 16, my + 16), fill=(200, 160, 80) if hit < 0.5 else (255, 220, 120), outline=(120, 90, 50), width=3)
        lx, ly = CX + (R + 56) * math.cos(th2), CY + (R + 56) * math.sin(th2)
        d.text((lx, ly), name, font=font("sans", 26, 800), fill=INK if hit < 0.5 else ACC, anchor="mm")
        if hit > 0.6:
            d.text((W / 2, 1712), f"waktu {name.lower()}, segerakan", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3660, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "🕰️", PH,
    "Amal yang paling dicintai Allah: shalat pada waktunya.",
    "Abdullah bin Mas'ud bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam: \"Amal apakah yang paling dicintai Allah?\" Beliau menjawab: \"Shalat pada waktunya.\" (HR. Bukhari no. 527; Muslim no. 85)",
    "#shalattepatwaktu #shalat #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 366, "Shalat", "Tepat Waktu", "ash-shalaatu ‘alaa waqtihaa", INK, ACC, 132, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
