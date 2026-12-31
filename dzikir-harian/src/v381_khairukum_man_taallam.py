"""381 · Sebaik-baik kalian adalah yang belajar dan mengajarkan Al-Qur'an — “Khairukum man ta‘allamal qur'aana wa ‘allamah” (HR. Bukhari no. 5027). Abu ‘Abdirrahman As-Sulami mengajar Al-Qur'an sejak masa ‘Utsman hingga Al-Hajjaj karena hadits ini.
Gaya: seni marmer air (ebru) — tetes-tetes cat jatuh di permukaan air, menyebar menjadi lingkaran berlapis; sebuah jarum menarik garis menembus lingkaran sehingga terbentuk pola bunga tulip; satu pola melahirkan pola baru di sebelahnya (ilmu yang diajarkan menyebar). Tanpa sosok manusia."""
from rich3 import *

NAME = "381_khairukum_man_taallam"
INK = (30, 40, 60); ACC = (190, 60, 70); BG = (236, 232, 222)
PH = [("خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ", "Khairukum man ta‘allamal qur'aana wa ‘allamah", "Sebaik-baik kalian adalah yang belajar Al-Qur'an dan mengajarkannya", 92)]
REPS = 12
E = dict(no=381, title="Belajar & Mengajarkan Al-Qur'an", sub="Ilmu yang diajarkan menyebar indah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: sebaik-baik kalian", "adalah yang belajar Al-Qur'an dan mengajarkannya."),
                ("Abu ‘Abdirrahman As-Sulami mengajarkan Al-Qur'an di masjid Kufah", "selama puluhan tahun karena hadits ini."),
                ("Ia berkata: “Inilah yang membuatku duduk di tempat ini.”", "")],
         words=[("خَيْرُكُمْ", "sebaik-baik kalian"), ("تَعَلَّمَ", "belajar"), ("الْقُرْآنَ", "Al-Qur'an"),
                ("عَلَّمَهُ", "mengajarkannya"), ("الْمَاهِرُ", "yang mahir")],
         tips=["Belajar tajwid kepada guru", "Ajarkan satu ayat kepada anak atau adik",
               "Hafalkan surat pendek bersama keluarga", "Dukung guru ngaji di sekitarmu",
               "Ulangi bacaan setiap hari", "Pahami makna ayat yang dibaca"],
         msg=("Satu tetes ilmu Al-Qur'an", "melahirkan pola-pola kebaikan"),
         dalil="Allah Ta'ala berfirman: “Dan sungguh, telah Kami mudahkan Al-Qur'an untuk peringatan, maka adakah orang yang mau mengambil pelajaran?”",
         src="QS. AL-QAMAR: 17", says="", dsize=46,
         virt=[("Orang yang mahir membaca Al-Qur'an bersama para malaikat yang mulia, dan yang membaca dengan terbata-bata mendapat dua pahala.", "HR. MUSLIM NO. 798"),
               ("Siapa yang menunjukkan kepada kebaikan, maka baginya pahala seperti pahala orang yang mengerjakannya.", "HR. MUSLIM NO. 1893")],
         when=[("SETELAH SUBUH", "Belajar bacaan"),
               ("SORE HARI", "Mengajar anak"),
               ("SETIAP HARI", "Muraja'ah")],
         points=["Belajar dan mengajarkan Al-Qur'an adalah amal terbaik.",
                 "Yang terbata-bata pun mendapat dua pahala.",
                 "Pahala mengajar terus mengalir."],
         reflect="Kepada siapa aku bisa mengajarkan satu ayat minggu ini?",
         panel=(244, 240, 232, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SW, SH = 270, 200   # simulasi pada resolusi rendah, skala 4
X0, Y0 = 0, 940
CENT = [(68, 78), (202, 78), (135, 150)]
COLS = [[(30, 60, 120), (240, 236, 224), (190, 60, 70), (240, 236, 224), (220, 170, 60)],
        [(40, 110, 90), (240, 236, 224), (30, 60, 120), (240, 236, 224), (190, 60, 70)],
        [(190, 60, 70), (240, 236, 224), (220, 170, 60), (240, 236, 224), (40, 110, 90)]]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    _c["xx"], _c["yy"] = xx, yy
    n = value_noise(SW, SH, 30, 2, 3811)
    base = np.stack([200 + 20 * n, 196 + 20 * n, 186 + 16 * n], -1)
    _c["base"] = base.astype(np.float32)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.75 if cov else (tt / 45.0) % 1
    xx, yy = A["xx"], A["yy"]
    img = A["base"].copy()
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    for k, (cx, cy) in enumerate(CENT):
        start = 0.05 + k * 0.28
        g = clamp((cyc - start) / 0.12)
        if g <= 0: continue
        comb = ease(clamp((cyc - start - 0.12) / 0.12))
        # deformasi: jarum ditarik vertikal ke bawah melewati pusat -> bentuk tulip
        dx = xx - cx
        dy = yy - cy
        pull = comb * 34 * np.exp(-(dx ** 2) / 90.0)
        dy2 = dy + pull
        dx2 = dx * (1 + comb * 0.25 * np.clip(-dy2 / 40.0, 0, 1))
        r = np.sqrt(dx2 ** 2 + (dy2 * 1.1) ** 2)
        R = ease(g) * 40 * fade
        rings = len(COLS[k])
        for j in range(rings):
            rr = R * (1 - j / rings)
            m = r < rr
            img[m] = COLS[k][j]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((SW * 4, SH * 4), Image.BICUBIC).convert("RGBA")
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(im, (X0, Y0))
    d = ImageDraw.Draw(c)
    d.rectangle((X0, Y0, X0 + SW * 4 - 1, Y0 + SH * 4 - 1), outline=(120, 100, 80), width=6)
    # jarum
    for k, (cx, cy) in enumerate(CENT):
        start = 0.05 + k * 0.28
        u = (cyc - start - 0.12) / 0.12
        if 0 <= u <= 1:
            nx = X0 + cx * 4; ny = Y0 + (cy - 60 + 90 * ease(u)) * 4
            d.line([(nx, ny - 260), (nx, ny)], fill=(90, 80, 70), width=4)
            d.ellipse((nx - 6, ny - 6, nx + 6, ny + 6), fill=(60, 50, 40))
        # tetes
        ud = (cyc - start) / 0.04
        if 0 <= ud <= 1:
            y = Y0 + 20 + (cy * 4 - 20) * ud
            d.ellipse((X0 + cx * 4 - 10, y - 14, X0 + cx * 4 + 10, y + 14), fill=COLS[k][0])
    n = sum(1 for k in range(3) if cyc > 0.05 + k * 0.28 + 0.24)
    labs = ["belajar", "mengajarkan", "menyebar"]
    if n > 0:
        d.text((W / 2, 1700), " → ".join(labs[:n]).replace("→", "·"), font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3810, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("drop", "sparkle"))


CAPTION = make_caption2(E, "🎨", PH,
    "Sebaik-baik kalian adalah yang belajar Al-Qur'an dan mengajarkannya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sebaik-baik kalian adalah orang yang belajar Al-Qur'an dan mengajarkannya.\" (HR. Bukhari no. 5027)",
    "#alquran #belajarquran #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 381, "Belajar &", "Mengajarkan Al-Qur'an", "khairukum man ta‘allamal qur'aan", INK, ACC, 124, 92)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
