"""391 · Shalat berjamaah 27 derajat — “Shalaatul jamaa‘ati afdhalu min shalaatil fadzdzi bisab‘in wa ‘isyriina darajah” (HR. Bukhari no. 645; Muslim no. 650).
Gaya: ubin geometri Islam — sebuah bintang delapan sudut (khatam) tunggal di tengah, lalu ubin-ubin bintang bertambah satu per satu dalam pola lingkaran hingga 27 bintang saling terhubung membentuk pola girih yang utuh dan bercahaya; penghitung 1 → 27 di sisi. Tanpa sosok manusia."""
from rich3 import *

NAME = "391_shalaatul_jamaah"
INK = (240, 236, 226); ACC = (230, 190, 100); BG = (14, 44, 52)
PH = [("صَلَاةُ الْجَمَاعَةِ أَفْضَلُ مِنْ صَلَاةِ الْفَذِّ", "Shalaatul jamaa‘ati afdhalu min shalaatil fadzdz", "Shalat berjamaah lebih utama (27 derajat) daripada shalat sendirian", 84)]
REPS = 11
E = dict(no=391, title="Berjamaah 27 Derajat", sub="Satu bintang menjadi dua puluh tujuh",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: shalat berjamaah lebih utama", "dua puluh tujuh derajat daripada shalat sendirian."),
                ("Seorang lelaki buta meminta keringanan untuk shalat di rumah.", "Beliau bertanya: apakah engkau mendengar adzan? Ia menjawab: ya."),
                ("Beliau bersabda: “Maka penuhilah.”", "")],
         words=[("صَلَاةُ", "shalat"), ("الْجَمَاعَةِ", "berjamaah"), ("أَفْضَلُ", "lebih utama"),
                ("الْفَذِّ", "sendirian"), ("دَرَجَةً", "derajat")],
         tips=["Berangkat ke masjid saat adzan", "Rapatkan dan luruskan shaf",
               "Ajak keluarga shalat berjamaah di rumah", "Datang lebih awal untuk takbir pertama",
               "Berjalan dengan tenang ke masjid", "Kenali tetangga di shaf masjid"],
         msg=("Satu bintang sendirian", "dua puluh tujuh bersama"),
         dalil="Allah Ta'ala berfirman: “Dan laksanakanlah shalat, tunaikanlah zakat, dan rukuklah beserta orang-orang yang rukuk.”",
         src="QS. AL-BAQARAH: 43", says="", dsize=46,
         virt=[("Siapa yang shalat Isya berjamaah, seakan ia shalat setengah malam; dan siapa yang shalat Subuh berjamaah, seakan ia shalat semalam penuh.", "HR. MUSLIM NO. 656"),
               ("Setiap langkah menuju masjid mengangkat satu derajat dan menghapus satu kesalahan.", "HR. MUSLIM NO. 666")],
         when=[("SUBUH", "Seperti shalat semalam"),
               ("ISYA", "Seperti setengah malam"),
               ("SETIAP WAKTU", "Takbir pertama")],
         points=["Shalat berjamaah 27 derajat lebih utama.",
                 "Setiap langkah ke masjid mengangkat derajat.",
                 "Subuh dan Isya berjamaah sangat utama."],
         reflect="Berapa shalat berjamaah yang kuikuti hari ini?",
         panel=(20, 56, 66, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY = 540, 1300


def positions():
    pos = [(CX, CY)]
    for ring, (n, r) in enumerate(((8, 120), (18, 235))):
        for k in range(n):
            a = -math.pi / 2 + k * 2 * math.pi / n
            pos.append((CX + r * math.cos(a), CY + r * math.sin(a)))
    return pos[:27]


POS = positions()


def star8(d, x, y, r, fill, outline):
    pts = []
    for k in range(16):
        a = k * math.pi / 8
        rr = r if k % 2 == 0 else r * 0.62
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline)
    d.polygon([(x + r * 0.42 * math.cos(a), y + r * 0.42 * math.sin(a)) for a in np.linspace(math.pi / 8, 2 * math.pi + math.pi / 8, 9)[:-1]], outline=outline)


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.85 if cov else (tt / 42.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # pola latar halus
    for i in range(-1, 12):
        for j in range(-1, 9):
            x = j * 140 + (70 if i % 2 else 0); y = 930 + i * 80
            d.line([(x - 30, y), (x + 30, y)], fill=(24, 58, 66), width=2)
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    n = 1 + int(26 * ease(clamp((cyc - 0.1) / 0.7)))
    n = n if fade > 0.3 else 1
    full = n >= 27
    if full:
        paste(c, radial_glow(360, (230, 190, 100, int(80 * fade)), 1.2), CX, CY, 1)
        d = ImageDraw.Draw(c)
    # garis penghubung
    for k in range(1, n):
        x, y = POS[k]
        nb = POS[0] if k <= 8 else POS[1 + int((k - 9) / 18 * 8 + 0.5) % 8]
        d.line([(x, y), nb], fill=ACC + (160,), width=2)
    for k in range(n):
        x, y = POS[k]
        r = 58 if k == 0 else (44 if k <= 8 else 34)
        pulse = 1 + 0.05 * math.sin(tt * 2 + k)
        fill = (30, 110, 120) if k > 0 else (40, 130, 140)
        if full: fill = (40 + k * 3, 130, 130)
        star8(d, x, y, r * pulse, fill, ACC)
    d.text((140, 1640), f"{n}", font=font("sans", 90, 800), fill=ACC, anchor="lm")
    d.text((280, 1650), "derajat" if n > 1 else "sendirian", font=font("sans", 32, 600), fill=INK, anchor="lm")
    if full:
        d.text((W - 120, 1650), "berjamaah", font=font("hand", 44), fill=ACC, anchor="rm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3910, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "🕌", PH,
    "Shalat berjamaah lebih utama dua puluh tujuh derajat daripada shalat sendirian.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Shalat berjamaah lebih utama daripada shalat sendirian dengan dua puluh tujuh derajat.\" (HR. Bukhari no. 645; Muslim no. 650)",
    "#shalatberjamaah #masjid #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 391, "Berjamaah", "27 Derajat", "shalaatul jamaa‘ah", INK, ACC, 130, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
