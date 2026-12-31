"""367 · Amal yang kontinu walau sedikit — “Ahabbul a‘maali ilallaahi adwamuhaa wa in qall” (HR. Bukhari no. 6464; Muslim no. 783). Aisyah radhiyallahu ‘anha berkata: amal Rasulullah itu terus-menerus; apabila beliau mengerjakan suatu amal, beliau menetapinya (HR. Muslim no. 746).
Gaya: penampang gua kapur dengan pencahayaan senter biru-hijau — tetes air jatuh satu per satu dengan ritme tenang; setiap tetes meninggalkan sedikit mineral sehingga stalaktit di atas dan stalagmit di bawah tumbuh perlahan hingga akhirnya bersatu menjadi tiang kokoh; penghitung tetesan di sudut. Tanpa sosok manusia."""
from rich3 import *

NAME = "367_adwamuhaa_wa_in_qall"
INK = (226, 240, 236); ACC = (120, 220, 200); BG = (14, 26, 30)
PH = [("أَحَبُّ الْأَعْمَالِ إِلَى اللهِ أَدْوَمُهَا وَإِنْ قَلَّ", "Ahabbul a‘maali ilallaahi adwamuhaa wa in qall", "Amal yang paling dicintai Allah adalah yang terus-menerus walau sedikit", 78)]
REPS = 10
E = dict(no=367, title="Sedikit tapi Kontinu", sub="Tetes demi tetes membentuk tiang",
         story=[("Aisyah radhiyallahu ‘anha menceritakan amal Rasulullah shallallahu ‘alaihi wa sallam:", "“Amal beliau terus-menerus.”"),
                ("Apabila beliau mengerjakan suatu amal, beliau menetapinya.", "Bila terlewat shalat malam, beliau menggantinya di siang hari."),
                ("Beliau bersabda: “Kerjakanlah amal sesuai kemampuan kalian,", "karena Allah tidak bosan sampai kalian sendiri yang bosan.”")],
         words=[("أَحَبُّ", "paling dicintai"), ("الْأَعْمَالِ", "amal-amal"), ("أَدْوَمُهَا", "yang paling kontinu"),
                ("وَإِنْ", "walaupun"), ("قَلَّ", "sedikit")],
         tips=["Pilih amal kecil yang sanggup dirutinkan", "Tetapkan waktu yang sama setiap hari",
               "Catat dan pantau konsistensi amal", "Jangan memberatkan diri di awal",
               "Ganti amal yang terlewat bila bisa", "Tambah perlahan setelah terbiasa"],
         msg=("Tetes kecil yang tak berhenti", "lebih kuat dari banjir sesaat"),
         dalil="Allah Ta'ala berfirman: “Dan sembahlah Tuhanmu sampai yakin (ajal) datang kepadamu.”",
         src="QS. AL-HIJR: 99", says="", dsize=46,
         virt=[("Wahai manusia, kerjakanlah amal sesuai kemampuan kalian, karena Allah tidak bosan sampai kalian sendiri yang bosan.", "HR. BUKHARI NO. 5861"),
               ("Amal Rasulullah itu terus-menerus. Apabila beliau mengerjakan suatu amal, beliau menetapinya.", "HR. MUSLIM NO. 746")],
         when=[("SETIAP PAGI", "Dzikir pagi yang singkat"),
               ("SETIAP MALAM", "Dua rakaat sebelum tidur"),
               ("SETIAP HARI", "Satu halaman Al-Qur'an")],
         points=["Allah mencintai amal yang kontinu.",
                 "Sedikit yang rutin lebih baik dari banyak yang terputus.",
                 "Beramallah sesuai kemampuan."],
         reflect="Amal kecil apa yang akan kurutinkan mulai hari ini?",
         panel=(22, 38, 44, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TOPY, BOTY = 980, 1660
COLS = [(300, 0.0), (560, 0.33), (820, 0.66)]
DPER = 2.4    # detik per tetes


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 4, 3671); m = value_noise(W, H, 12, 2, 3672)
    rock = np.stack([40 + 30 * n + 10 * m, 46 + 30 * n + 10 * m, 46 + 26 * n + 8 * m], -1)
    c = Image.fromarray(np.clip(rock, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # rongga gua
    cave = Image.new("L", (W, H), 0); cd = ImageDraw.Draw(cave)
    pts_top = [(x, TOPY + 30 * math.sin(x / 90) + 20 * math.sin(x / 37)) for x in range(-20, W + 40, 20)]
    pts_bot = [(x, BOTY + 20 * math.sin(x / 70 + 1) + 14 * math.sin(x / 29)) for x in range(W + 40, -40, -20)]
    cd.polygon(pts_top + pts_bot, fill=255)
    cave = cave.filter(ImageFilter.GaussianBlur(6))
    inner = Image.new("RGBA", (W, H), (14, 30, 34, 255))
    inner.alpha_composite(vgrad(W, H, [(0, (10, 22, 26, 255)), (0.6, (20, 46, 50, 255)), (1, (12, 26, 30, 255))]))
    c = Image.composite(inner, c, cave)
    d = ImageDraw.Draw(c)
    d.line(pts_top, fill=(70, 90, 90), width=3)
    d.line(pts_bot, fill=(70, 90, 90), width=3)
    # genangan
    d.ellipse((120, BOTY - 18, 980, BOTY + 26), fill=(30, 70, 76))
    _c["bg"] = c
    return _c


def stal(d, x, y, length, down, col):
    w = 18 + length * 0.12
    if down:
        d.polygon([(x - w, y), (x + w, y), (x + 4, y + length), (x - 4, y + length)], fill=col, outline=(120, 140, 130))
        for k in range(1, 5):
            yy = y + length * k / 5
            d.line([(x - w * (1 - k / 5) - 2, yy), (x + w * (1 - k / 5) + 2, yy)], fill=(150, 170, 160), width=1)
    else:
        d.polygon([(x - w * 1.3, y), (x + w * 1.3, y), (x + 6, y - length), (x - 6, y - length)], fill=col, outline=(120, 140, 130))
        for k in range(1, 5):
            yy = y - length * k / 5
            d.line([(x - w * 1.3 * (1 - k / 5) - 2, yy), (x + w * 1.3 * (1 - k / 5) + 2, yy)], fill=(150, 170, 160), width=1)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = DUR * 0.8 if cov else t
    c = A["bg"].copy()
    # cahaya senter
    paste(c, radial_glow(420, (80, 200, 190, 60), 1.3), 560, 1300, 1)
    d = ImageDraw.Draw(c)
    grow = clamp(tt / (DUR * 0.92))
    gap = BOTY - TOPY - 40
    for i, (x, off) in enumerate(COLS):
        g = clamp(0.08 + grow * (1.0 - 0.1 * i))
        up = gap * 0.55 * g; dn = gap * 0.45 * g
        if g >= 0.999:
            up, dn = gap * 0.55 + 6, gap * 0.45 + 6
        col = (200, 210, 196)
        stal(d, x, TOPY + 20, up, True, col)
        stal(d, x, BOTY - 6, dn, False, (190, 200, 186))
        # tetes
        tip_y = TOPY + 20 + up; land_y = BOTY - 6 - dn
        if land_y - tip_y > 20:
            ph = ((tt / DPER) + off) % 1
            if ph < 0.35:
                r = 4 + 6 * ph / 0.35
                d.ellipse((x - r, tip_y - 2, x + r, tip_y + r * 1.6), fill=(170, 230, 230))
            else:
                v = (ph - 0.35) / 0.65
                y = tip_y + (land_y - tip_y) * min(1, ease_in(v * 1.3))
                if v * 1.3 < 1:
                    d.ellipse((x - 6, y, x + 6, y + 14), fill=(170, 230, 230))
                else:
                    s = (v * 1.3 - 1) / 0.3
                    if s < 1:
                        d.ellipse((x - 30 * s, land_y - 6 * s, x + 30 * s, land_y + 6 * s), outline=(170, 230, 230, int(255 * (1 - s))), width=2)
                        for k in (-1, 1):
                            d.ellipse((x + k * 20 * s - 3, land_y - 26 * math.sin(math.pi * s) - 3, x + k * 20 * s + 3, land_y - 26 * math.sin(math.pi * s) + 3), fill=(170, 230, 230, int(255 * (1 - s))))
        if g >= 0.999:
            paste(c, radial_glow(90, (140, 240, 220, 120), 1.4), x, (TOPY + BOTY) / 2, 1)
    drops = int(tt / DPER * 3)
    d.text((W - 60, 1700), f"tetes: {drops:,}".replace(",", "."), font=font("mono", 26), fill=INK, anchor="rm")
    lab = "sedikit…" if grow < 0.4 else ("tapi terus-menerus…" if grow < 0.85 else "menjadi tiang yang kokoh")
    d.text((70, 1700), lab, font=font("hand", 42), fill=ACC, anchor="lm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3670, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("drop", "tick"))


CAPTION = make_caption2(E, "💧", PH,
    "Amal yang paling dicintai Allah adalah yang terus-menerus walau sedikit.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Amal yang paling dicintai Allah adalah yang paling terus-menerus walaupun sedikit.\" (HR. Bukhari no. 6464; Muslim no. 783)",
    "#istiqamah #amalkontinu #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 367, "Sedikit", "tapi Kontinu", "adwamuhaa wa in qall", INK, ACC, 132, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
