"""202 · “Subhaanakallaahumma rabbanaa wa bihamdika, allaahummaghfir lii” dalam rukuk & sujud (HR. Bukhari no. 817, Muslim no. 484) — pengamalan QS. An-Nashr.
Gaya: lembah gurun saat senja dilihat dari atas — aliran titik-titik cahaya (manusia) berbondong-bondong menuju kota yang bercahaya, makin ramai seiring dzikir."""
from common import *
from rich2 import *

NAME = "202_subhaanakallaahumma_rabbanaa_wa_bihamdika"
INK = (250, 238, 220); ACC = (248, 196, 120); BG = (70, 40, 50)
PH = [("سُبْحَانَكَ اللَّهُمَّ رَبَّنَا وَبِحَمْدِكَ", "Subhaanakallaahumma rabbanaa wa bihamdika", "Mahasuci Engkau ya Allah, Rabb kami, dan dengan memuji-Mu", 84),
      ("اللَّهُمَّ اغْفِرْ لِي", "Allaahummaghfir lii", "Ya Allah, ampunilah aku", 104)]
REPS = 5
E = dict(no=202, title="Tasbih di Puncak Kemenangan", sub="Bacaan rukuk dan sujud yang mengamalkan surat An-Nashr",
         story=[("Ketika surat An-Nashr turun, manusia masuk Islam", "berbondong-bondong setelah Fathu Makkah…"),
                ("Allah memerintahkan: “Bertasbihlah dengan memuji Rabbmu", "dan mohonlah ampunan kepada-Nya.”"),
                ("Sejak itu, Rasulullah memperbanyak bacaan ini", "dalam rukuk dan sujud beliau")],
         words=[("سُبْحَانَكَ", "Mahasuci Engkau"), ("رَبَّنَا", "Rabb kami"), ("بِحَمْدِكَ", "dengan memuji-Mu"),
                ("اغْفِرْ", "ampunilah"), ("لِي", "untukku")],
         tips=["Di puncak keberhasilan pun, kembali bertasbih", "Semua kemenangan datang dari Allah, bukan dari diriku",
               "Merendah dalam sujud, memohon ampun atas kekurangan", "Rasulullah yang maksum pun memohon ampun",
               "Tutup setiap amal dengan istighfar"],
         msg=("Saat menang dan berhasil,", "tasbih dan istighfar yang paling layak"),
         dalil="‘Aisyah radhiyallahu ‘anha berkata: “Rasulullah shallallahu ‘alaihi wa sallam memperbanyak membaca dalam rukuk dan sujudnya: ‘Subhaanakallaahumma rabbanaa wa bihamdika, allaahummaghfir lii,’ beliau mengamalkan (perintah) Al-Qur’an.”\n\nAllah Ta’ala berfirman: “Maka bertasbihlah dengan memuji Rabbmu dan mohonlah ampunan kepada-Nya. Sungguh, Dia Maha Penerima taubat.”",
         src="HR. BUKHARI NO. 817 · MUSLIM NO. 484 · QS. AN-NASHR: 3", says="", dsize=38,
         virt=[("Bacaan yang paling sering Rasulullah ulang di rukuk dan sujud di akhir hayatnya.", "HR. BUKHARI & MUSLIM"),
               ("Wujud nyata mengamalkan perintah Al-Qur’an dalam shalat.", "QS. AN-NASHR: 3")],
         when=[("RUKUK", "Setelah atau bersama “Subhaana rabbiyal ‘azhiim”"),
               ("SUJUD", "Setelah atau bersama “Subhaana rabbiyal a‘laa”"),
               ("SAAT BERHASIL", "Saat urusan selesai atau doa terkabul")],
         points=["Kesuksesan adalah saat paling tepat untuk merendah.",
                 "Shalat menjadi tempat mengamalkan ayat-ayat Al-Qur’an.",
                 "Ibnu ‘Abbas memahami surat ini sebagai tanda dekatnya ajal Nabi."],
         reflect="Saat terakhir kali aku berhasil, apakah aku bertasbih atau berbangga?",
         panel=(56, 30, 42, 244), dot_y=650, tip_y=1740, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.6) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY = 540, 1150
NP = 260

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (60, 36, 56)), (0.45, (150, 80, 70)), (0.62, (200, 120, 80)), (1, (90, 50, 50))])
    d = ImageDraw.Draw(bg)
    n = value_noise(W, H, 110, 2, 2021)
    # bukit-bukit gurun (bayangan)
    for k, (yy, col) in enumerate(((980, (120, 64, 60)), (1150, (100, 52, 52)), (1400, (80, 42, 46)))):
        pts = [(0, H)] + [(x, yy + 60 * math.sin(x / (160 + 40 * k) + k) + 30 * math.sin(x / 70 + k * 2)) for x in range(0, W + 1, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    _c["bg"] = bg
    # kota bercahaya
    city = Image.new("RGBA", (400, 220), (0, 0, 0, 0)); cd = ImageDraw.Draw(city)
    for i, (x, w, h) in enumerate(((60, 50, 70), (110, 40, 100), (150, 70, 60), (220, 44, 120), (264, 60, 80), (320, 40, 64))):
        cd.rectangle((x, 200 - h, x + w, 200), fill=(250, 210, 150))
    cd.ellipse((180, 40, 260, 120), fill=(250, 220, 160)); cd.rectangle((176, 80, 264, 200), fill=(250, 214, 150))
    _c["city"] = city
    rng = np.random.default_rng(2022)
    paths = []
    gates = [(-40, 1250, 120), (-40, 1600, 60), (200, H + 30, -80), (540, H + 30, 0), (880, H + 30, 80), (W + 40, 1600, -60), (W + 40, 1250, -120)]
    for i in range(NP):
        gx, gy, bend = gates[i % len(gates)]
        paths.append((gx + rng.normal(0, 25), gy + rng.normal(0, 25), bend + rng.normal(0, 20), rng.uniform(0, 1), rng.uniform(0.045, 0.06)))
    _c["paths"] = paths
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    crowd = 1.0 if cov else 0.15 + 0.85 * P
    paste(c, radial_glow(420, (255, 220, 160, 140), 2), CX, CY - 20, 0.5 + 0.5 * crowd)
    paste(c, A["city"], CX, CY - 60)
    d = ImageDraw.Draw(c)
    nshow = int(NP * crowd)
    for i, (sx, sy, bend, ph, sp) in enumerate(A["paths"][:nshow]):
        u = (ph + t * sp) % 1.0
        mx, my = (sx + CX) / 2 + bend, (sy + CY) / 2
        x = (1 - u) ** 2 * sx + 2 * (1 - u) * u * mx + u * u * CX
        y = (1 - u) ** 2 * sy + 2 * (1 - u) * u * my + u * u * (CY + 40)
        a = int(255 * min(1, (1 - u) * 4) * min(1, u * 6))
        r = 2.5 + 2.5 * (1 - u)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 190, a))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (138.6, 0.25), (164.8, 0.25), (220, 0.08)), 0.010, (300, 2500, 0.007), 2023)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 2024 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2040)
    return finish(x, s, SEQ, rv=(1.8, 0.25))


CAPTION = make_caption2(E, "🌇", PH,
    "Mahasuci Engkau ya Allah, Rabb kami, dan dengan memuji-Mu. Ya Allah, ampunilah aku.",
    "'Aisyah radhiyallahu 'anha berkata: \"Rasulullah shallallahu 'alaihi wa sallam memperbanyak membaca dalam rukuk dan sujudnya: Subhaanakallaahumma rabbanaa wa bihamdika, allaahummaghfir lii, beliau mengamalkan (perintah) Al-Qur'an.\" (HR. Bukhari no. 817, Muslim no. 484). Allah Ta'ala berfirman: \"Maka bertasbihlah dengan memuji Rabbmu dan mohonlah ampunan kepada-Nya. Sungguh, Dia Maha Penerima taubat.\" (QS. An-Nashr: 3)",
    "#bacaanrukuk #bacaansujud #annashr #tasbih #istighfar")


def cover(im):
    std_cover(im, BG, 202, "Tasbih di Puncak", "Kemenangan", "subhaanakallaahumma rabbanaa wa bihamdika", INK, ACC, 112, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
