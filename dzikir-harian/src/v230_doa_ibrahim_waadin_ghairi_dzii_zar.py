"""230 · Doa Nabi Ibrahim ‘alaihissalam untuk keluarganya di lembah tandus: “Rabbanaa innii askantu min dzurriyyatii bi waadin ghairi dzii zar‘in ‘inda baitikal muharram…” (QS. Ibrahim: 37).
Gaya: lembah gurun datar bernuansa terakota — dari tanah gersang muncul mata air, lalu burung-burung dan kafilah berdatangan, pohon kurma tumbuh berbuah; doa yang terkabul selama ribuan tahun."""
from common import *
from rich2 import *

NAME = "230_doa_ibrahim_waadin_ghairi_dzii_zar"
INK = (60, 36, 26); ACC = (180, 90, 50); BG = (240, 214, 180)
PH = [("رَبَّنَا إِنِّي أَسْكَنْتُ مِنْ ذُرِّيَّتِي بِوَادٍ غَيْرِ ذِي زَرْعٍ عِنْدَ بَيْتِكَ الْمُحَرَّمِ", "Rabbanaa innii askantu min dzurriyyatii bi waadin ghairi dzii zar‘in ‘inda baitikal muharram", "Ya Rabb kami, sungguh aku telah menempatkan sebagian keturunanku di lembah yang tidak bertanaman, di dekat rumah-Mu yang dihormati", 50),
      ("رَبَّنَا لِيُقِيمُوا الصَّلَاةَ فَاجْعَلْ أَفْئِدَةً مِنَ النَّاسِ تَهْوِي إِلَيْهِمْ", "rabbanaa liyuqiimush shalaata faj‘al af-idatam minan naasi tahwii ilaihim", "Ya Rabb kami, agar mereka mendirikan shalat, maka jadikanlah hati sebagian manusia cenderung kepada mereka", 54),
      ("وَارْزُقْهُمْ مِنَ الثَّمَرَاتِ لَعَلَّهُمْ يَشْكُرُونَ", "warzuqhum minats tsamaraati la‘allahum yasykuruun", "dan berilah mereka rezeki dari buah-buahan, mudah-mudahan mereka bersyukur", 72)]
REPS = 2
E = dict(no=230, title="Doa di Lembah Tandus", sub="Nabi Ibrahim menitipkan keluarganya kepada Allah",
         story=[("Ibrahim meninggalkan Hajar dan bayi Isma‘il", "di lembah tanpa air dan tanpa tanaman…"),
                ("“Apakah Allah yang memerintahkanmu?” tanya Hajar.", "“Ya.” “Kalau begitu, Allah tidak akan menyia-nyiakan kami.”"),
                ("Di balik bukit, Ibrahim menghadap ke arah Baitullah dan berdoa.", "Hingga kini, hati manusia terus tertuju ke lembah itu")],
         words=[("أَسْكَنْتُ", "aku tempatkan"), ("ذُرِّيَّتِي", "keturunanku"), ("وَادٍ", "lembah"),
                ("زَرْعٍ", "tanaman"), ("أَفْئِدَةً", "hati-hati"), ("تَهْوِي", "cenderung, rindu")],
         tips=["Titipkan keluarga kepada Allah", "Tujuan utama: agar mereka mendirikan shalat",
               "Allah tidak menyia-nyiakan yang taat", "Doa ayah menjangkau generasi sesudahnya",
               "Rezeki yang diminta: agar bersyukur", "Lembah tandus pun menjadi pusat dunia"],
         msg=("Yang pertama diminta Ibrahim untuk keluarganya", "adalah shalat, baru kemudian rezeki"),
         dalil="Allah Ta’ala berfirman: “Ya Rabb kami, sesungguhnya aku telah menempatkan sebagian keturunanku di lembah yang tidak mempunyai tanam-tanaman di dekat rumah Engkau (Baitullah) yang dihormati. Ya Rabb kami, (yang demikian itu) agar mereka mendirikan shalat, maka jadikanlah hati sebagian manusia cenderung kepada mereka, dan berilah mereka rezeki dari buah-buahan, mudah-mudahan mereka bersyukur.”",
         src="QS. IBRAHIM: 37", says="", dsize=36,
         virt=[("Hajar berkata: “Kalau begitu, Allah tidak akan menyia-nyiakan kami.”", "HR. AL-BUKHARI NO. 3364"),
               ("Buah-buahan dari segala penjuru didatangkan ke tanah haram sebagai rezeki.", "QS. AL-QASHASH: 57")],
         when=[("UNTUK KELUARGA", "Saat menitipkan anak dan istri kepada Allah"),
               ("SAAT MERANTAU", "Ketika berpisah jauh dari keluarga"),
               ("SAAT MENDIDIK ANAK", "Mendahulukan shalat di atas segalanya")],
         points=["Pendidikan keluarga dimulai dari menegakkan shalat.",
                 "Tawakal tidak menghapus usaha; Hajar tetap berlari mencari air.",
                 "Rezeki diminta agar kita menjadi orang yang bersyukur."],
         reflect="Jika aku mendoakan keluargaku malam ini, apa yang pertama kali kuminta?",
         panel=(246, 226, 198, 248), dot_y=780, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
VX, VY = 540, 1400

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (246, 222, 190)), (0.55, (250, 210, 160)), (0.56, (226, 170, 120)), (1, (200, 140, 96))])
    d = ImageDraw.Draw(bg)
    d.ellipse((760, 860, 880, 980), fill=(255, 236, 200))
    for k, (col, y0) in enumerate((((214, 150, 104), 1160), ((196, 130, 88), 1220), ((178, 112, 74), 1280))):
        pts = [(x, y0 + k * 40 - 120 * math.exp(-((x - (180 if k % 2 else 900)) / 220) ** 2) - 30 * math.sin(x / 90 + k)) for x in range(-20, W + 21, 20)]
        d.polygon(pts + [(W + 20, H), (-20, H)], fill=col)
    d.polygon([(0, 1380), (W, 1380), (W, H), (0, H)], fill=(214, 160, 112))
    # kubus sederhana Baitullah di kejauhan
    d.polygon([(VX - 46, 1300), (VX + 46, 1300), (VX + 46, 1386), (VX - 46, 1386)], fill=(40, 30, 28))
    d.rectangle((VX - 46, 1318, VX + 46, 1328), fill=(200, 160, 80))
    _c["bg"] = bg
    return _c


def palm(d, x, y, s, g):
    if g <= 0: return
    h = 200 * s * g
    d.line([(x, y), (x + 8 * s, y - h)], fill=(120, 80, 50), width=max(3, int(14 * s)))
    tx, ty = x + 8 * s, y - h
    for i in range(7):
        a = math.radians(-170 + i * 27)
        L = 110 * s * g
        d.line([(tx, ty), (tx + L * math.cos(a), ty + L * math.sin(a) * 0.6 + 30 * s * g)], fill=(90, 140, 80), width=max(3, int(12 * s)))
    if g > 0.8:
        for k in range(5): d.ellipse((tx - 20 * s + k * 9 * s, ty + 10 * s, tx - 8 * s + k * 9 * s, ty + 26 * s), fill=(170, 70, 40))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    g1 = clamp(P / 0.3); g2 = clamp((P - 0.25) / 0.45); g3 = clamp((P - 0.55) / 0.45)
    # mata air
    if g1 > 0:
        r = 40 + 80 * ease(g1)
        d.ellipse((VX - r * 1.6, 1560 - r * 0.4, VX + r * 1.6, 1560 + r * 0.4), fill=(90, 170, 200))
        d.ellipse((VX - r * 1.2, 1560 - r * 0.28, VX + r * 1.2, 1560 + r * 0.28), fill=(140, 200, 220))
        for k in range(3):
            ph = (t * 0.4 + k / 3) % 1; rr = r * (0.4 + ph)
            d.ellipse((VX - rr * 1.6, 1560 - rr * 0.4, VX + rr * 1.6, 1560 + rr * 0.4), outline=(220, 240, 250, int(160 * (1 - ph))), width=2)
    # burung datang
    if g1 > 0.3:
        for k in range(6):
            ph = (t * 0.05 + k * 0.17) % 1
            x = -60 + (W + 120) * ph if k % 2 else W + 60 - (W + 120) * ph
            y = 1000 + 60 * math.sin(ph * 6 + k) + k * 20
            wv = 14 * math.sin(t * 8 + k)
            d.line([(x - 18, y - wv), (x, y), (x + 18, y - wv)], fill=(80, 50, 40), width=4)
    # kafilah
    if g2 > 0:
        for k in range(5):
            x = -120 + (VX - 250) * ease(g2) - k * 70 + 6 * math.sin(t * 2 + k)
            y = 1470
            d.ellipse((x - 30, y - 30, x + 30, y), fill=(110, 70, 50)); d.ellipse((x + 14, y - 52, x + 34, y - 32), fill=(110, 70, 50))
            d.line([(x + 24, y - 40), (x + 22, y - 20)], fill=(110, 70, 50), width=8)
            for lx in (-18, -6, 10, 22): d.line([(x + lx, y - 4), (x + lx, y + 26)], fill=(110, 70, 50), width=5)
    # kurma tumbuh
    for k, (x, y, s) in enumerate(((250, 1640, 1.0), (830, 1660, 1.1), (140, 1720, 0.8), (950, 1740, 0.8), (640, 1700, 0.7))):
        palm(d, x, y, s, clamp(g3 * 5 - k * 0.8))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (300, 2500, 0.006), 2301)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 3 == 0 else "bead", 2302 + i), st + 0.3, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2330)
    return finish(x, s, SEQ, rv=(2.0, 0.26))


CAPTION = make_caption2(E, "🌴", PH,
    "Ya Rabb kami, sungguh aku telah menempatkan sebagian keturunanku di lembah yang tidak bertanaman, di dekat rumah-Mu yang dihormati. Ya Rabb kami, agar mereka mendirikan shalat, maka jadikanlah hati sebagian manusia cenderung kepada mereka, dan berilah mereka rezeki dari buah-buahan, mudah-mudahan mereka bersyukur.",
    "Allah Ta'ala berfirman: \"Ya Rabb kami, sesungguhnya aku telah menempatkan sebagian keturunanku di lembah yang tidak mempunyai tanam-tanaman di dekat rumah Engkau (Baitullah) yang dihormati. Ya Rabb kami, (yang demikian itu) agar mereka mendirikan shalat, maka jadikanlah hati sebagian manusia cenderung kepada mereka, dan berilah mereka rezeki dari buah-buahan, mudah-mudahan mereka bersyukur.\" (QS. Ibrahim: 37)",
    "#doanabiibrahim #doauntukkeluarga #zamzam #kisahnabi #doaquran")


def cover(im):
    std_cover(im, BG, 230, "Doa di Lembah", "yang Tandus", "rabbanaa innii askantu min dzurriyyatii", INK, ACC, 130, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
