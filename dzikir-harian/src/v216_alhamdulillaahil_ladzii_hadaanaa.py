"""216 · “Alhamdulillaahil ladzii hadaanaa lihaadzaa, wa maa kunnaa linahtadiya lau laa an hadaanallaah” (QS. Al-A‘raf: 43) — ucapan penghuni surga.
Gaya: art nouveau — bingkai lengkung tanaman bersulur emas; jalan setapak berkelok naik menuju gerbang taman, sungai-sungai mengalir di bawahnya; tiap dzikir menyalakan satu lentera di sepanjang jalan."""
from common import *
from rich2 import *

NAME = "216_alhamdulillaahil_ladzii_hadaanaa"
INK = (40, 50, 44); ACC = (176, 128, 48); BG = (234, 228, 206)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي هَدَانَا لِهَٰذَا", "Alhamdulillaahil ladzii hadaanaa lihaadzaa", "Segala puji bagi Allah yang telah menunjuki kami ke (tempat) ini", 84),
      ("وَمَا كُنَّا لِنَهْتَدِيَ لَوْلَا أَنْ هَدَانَا اللهُ", "wa maa kunnaa linahtadiya lau laa an hadaanallaah", "dan kami tidak akan mendapat petunjuk sekiranya Allah tidak menunjuki kami", 78)]
REPS = 4
E = dict(no=216, title="Pujian Penghuni Surga", sub="Kalimat syukur atas hidayah",
         story=[("Ketika penghuni surga memasuki taman-taman-Nya,", "sungai mengalir di bawah mereka…"),
                ("Allah mencabut segala dendam dari dada mereka.", "Lalu kalimat pertama yang mereka ucapkan:"),
                ("“Segala puji bagi Allah yang menunjuki kami.”", "Mereka sadar: semua itu bukan karena diri mereka")],
         words=[("الْحَمْدُ", "segala puji"), ("هَدَانَا", "menunjuki kami"), ("لِهَٰذَا", "ke (tempat) ini"),
                ("لِنَهْتَدِيَ", "mendapat petunjuk"), ("لَوْلَا", "sekiranya tidak")],
         tips=["Hidayah ini bukan hasil kepandaianku", "Bayangkan mengucapkannya di gerbang surga",
               "Setiap langkah taat adalah petunjuk-Nya", "Mohon agar hidayah ini dijaga hingga akhir"],
         msg=("Bahkan amal baik kita", "adalah hadiah hidayah dari-Nya"),
         dalil="Allah Ta’ala berfirman: “Dan Kami cabut segala macam dendam yang berada di dalam dada mereka; mengalir di bawah mereka sungai-sungai, dan mereka berkata: ‘Segala puji bagi Allah yang telah menunjuki kami kepada (surga) ini. Dan kami sekali-kali tidak akan mendapat petunjuk kalau Allah tidak memberi kami petunjuk.’”",
         src="QS. AL-A‘RAF: 43", says="", dsize=40,
         virt=[("Ucapan penghuni surga saat memasukinya, diabadikan dalam Al-Qur’an.", "QS. AL-A‘RAF: 43"),
               ("Tidak ada seorang pun masuk surga semata karena amalnya, melainkan dengan rahmat Allah.", "HR. BUKHARI NO. 6463")],
         when=[("SETELAH BERHASIL TAAT", "Selesai shalat, khatam Al-Qur’an, atau berhijrah"),
               ("SAAT MENDAPAT HIDAYAH", "Ketika hati tersentuh atau berubah menjadi lebih baik"),
               ("SAAT MERINDUKAN SURGA", "Melatih lisan dengan ucapan penduduknya")],
         points=["Hidayah adalah nikmat terbesar; syukurilah setiap hari.",
                 "Rendah hati: amal kita pun karunia Allah.",
                 "Hati yang bersih dari dendam adalah ciri penghuni surga."],
         reflect="Hidayah apa yang Allah berikan kepadaku tahun ini, yang dulu tak pernah kubayangkan?",
         panel=(240, 236, 218, 248), dot_y=625, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]

PATH = [(540 + 180 * math.sin(u * 3.2) * (1 - u * 0.6), 1800 - 760 * u) for u in [k / 60 for k in range(61)]]
_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (236, 230, 208)), (0.42, (240, 230, 196)), (0.6, (214, 226, 196)), (1, (150, 182, 140))])
    d = ImageDraw.Draw(bg)
    # gerbang
    gx, gy = 540, 1000
    d.rectangle((gx - 120, gy - 40, gx + 120, gy + 60), fill=(250, 236, 190))
    d.pieslice((gx - 120, gy - 160, gx + 120, gy + 80), 180, 360, fill=(250, 236, 190))
    d.arc((gx - 132, gy - 172, gx + 132, gy + 92), 180, 360, fill=ACC, width=8)
    d.line([(gx - 132, gy - 40), (gx - 132, gy + 60)], fill=ACC, width=8); d.line([(gx + 132, gy - 40), (gx + 132, gy + 60)], fill=ACC, width=8)
    # bukit & sungai
    d.polygon([(0, 1100)] + [(x, 1060 + 40 * math.sin(x / 160)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(170, 200, 150))
    d.polygon([(0, 1300)] + [(x, 1270 + 50 * math.sin(x / 130 + 1)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(146, 184, 132))
    for k in range(3):
        y0 = 1420 + k * 130
        pts = [(x, y0 + 30 * math.sin(x / 110 + k)) for x in range(-20, W + 21, 20)]
        d.line(pts, fill=(150, 196, 214), width=34 - k * 6)
    # jalan setapak
    for i in range(len(PATH) - 1):
        u = i / 60; w = 70 * (1 - u * 0.7)
        d.line([PATH[i], PATH[i + 1]], fill=(236, 220, 180), width=int(w))
    # bingkai art nouveau
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    fd.rectangle((0, 0, W, 860), fill=(0, 0, 0, 0))
    for side in (-1, 1):
        x0 = 540 + side * 470
        pts = [(x0 + side * 30 * math.sin(y / 90), y) for y in range(860, 1900, 10)]
        fd.line(pts, fill=ACC + (255,), width=6)
        for k, y in enumerate(range(900, 1880, 70)):
            xx = x0 + side * 30 * math.sin(y / 90)
            fd.ellipse((xx - side * 6 - 30, y - 14, xx - side * 6 + 30, y + 14) if True else None, outline=(120, 150, 100, 255), width=3)
            fd.line([(xx, y), (xx - side * 40, y - 30)], fill=(120, 150, 100, 255), width=3)
    fd.arc((70, 740, W - 70, 1100), 180, 360, fill=ACC + (255,), width=6)
    for k in range(9):
        a = math.radians(190 + k * 20); x = 540 + (W / 2 - 70) * math.cos(a); y = 920 + 180 * math.sin(a)
        fd.ellipse((x - 9, y - 9, x + 9, y + 9), fill=ACC + (255,))
    bg.alpha_composite(fr)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    nl = len(SEQ)
    d = ImageDraw.Draw(c)
    for i in range(nl):
        q = clamp(P * nl - i)
        u = (i + 0.5) / nl * 0.9
        x, y = PATH[int(u * 60)]
        side = -1 if i % 2 else 1
        lx = x + side * (60 * (1 - u * 0.7) + 24); s = 1.7 * (1 - u * 0.55)
        d.line([(lx, y), (lx, y - 70 * s)], fill=(90, 80, 60), width=max(2, int(4 * s)))
        col = mix((120, 110, 90), (255, 214, 120), q)
        d.ellipse((lx - 12 * s, y - 92 * s, lx + 12 * s, y - 64 * s), fill=col)
        if q > 0: paste(c, radial_glow(int(60 * s) + 10, (255, 220, 140, 150), 2), lx, y - 78 * s, q * (0.85 + 0.15 * math.sin(t * 3 + i)))
    gl = 0.3 + 0.7 * P
    paste(c, radial_glow(260, (255, 236, 170, 140), 2), 540, 950, gl)
    # kilau air
    for k in range(10):
        x = (k * 113 + t * 60) % W; y = 1420 + (k % 3) * 130 + 30 * math.sin(x / 110 + k % 3)
        d.line([(x - 14, y), (x + 14, y)], fill=(240, 250, 255), width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (293.7, 0.05)), 0.011, (1200, 5000, 0.006), 2161)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 2162 + i), st + 0.2, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2180)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌿", PH,
    "Segala puji bagi Allah yang telah menunjuki kami ke (tempat) ini, dan kami tidak akan mendapat petunjuk sekiranya Allah tidak menunjuki kami.",
    "Allah Ta'ala berfirman: \"Dan Kami cabut segala macam dendam yang berada di dalam dada mereka; mengalir di bawah mereka sungai-sungai, dan mereka berkata: 'Segala puji bagi Allah yang telah menunjuki kami kepada (surga) ini. Dan kami sekali-kali tidak akan mendapat petunjuk kalau Allah tidak memberi kami petunjuk.'\" (QS. Al-A'raf: 43)",
    "#hidayah #syukur #penghunisurga #doaquran #alhamdulillah")


def cover(im):
    std_cover(im, BG, 216, "Pujian", "Penghuni Surga", "alhamdulillaahil ladzii hadaanaa lihaadzaa", INK, ACC, 130, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
