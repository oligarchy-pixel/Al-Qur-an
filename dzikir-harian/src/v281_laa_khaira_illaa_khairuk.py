"""281 · Doa penawar tathayyur (merasa sial karena burung atau pertanda): “Allaahumma laa khaira illaa khairuk, wa laa thaira illaa thairuk, wa laa ilaaha ghairuk” (HR. Ahmad no. 7045).
Gaya: kawanan burung jalak (murmuration) di langit senja — ribuan titik burung berputar acak, lalu perlahan bergerak serempak membentuk pita yang tenang: semua bergerak dalam takdir Allah."""
from rich3 import *

NAME = "281_laa_khaira_illaa_khairuk"
INK = (252, 240, 230); ACC = (250, 190, 130); BG = (60, 46, 70)
PH = [("اللَّهُمَّ لَا خَيْرَ إِلَّا خَيْرُكَ", "Allaahumma laa khaira illaa khairuk", "Ya Allah, tidak ada kebaikan kecuali kebaikan dari-Mu", 96),
      ("وَلَا طَيْرَ إِلَّا طَيْرُكَ", "wa laa thaira illaa thairuk", "tidak ada kesialan kecuali yang Engkau takdirkan", 100),
      ("وَلَا إِلَٰهَ غَيْرُكَ", "wa laa ilaaha ghairuk", "dan tidak ada ilah selain Engkau", 104)]
REPS = 4
E = dict(no=281, title="Tak Ada Pertanda Selain Takdir-Mu", sub="Penawar rasa sial dan tathayyur",
         story=[("Orang Arab dahulu melepaskan burung sebelum bepergian.", "Jika terbang ke kanan, mereka berangkat."),
                ("Jika ke kiri, mereka membatalkan rencananya.", "Burung dijadikan penentu nasib."),
                ("Nabi shallallahu ‘alaihi wa sallam menghapus keyakinan itu", "dan mengajarkan doa yang meluruskan hati…")],
         words=[("خَيْرَ", "kebaikan"), ("طَيْرَ", "pertanda, kesialan"), ("إِلَّا", "kecuali"),
                ("إِلَٰهَ", "sesembahan yang benar"), ("غَيْرُكَ", "selain Engkau")],
         tips=["Jangan batalkan rencana baik karena pertanda", "Angka, hari, dan warna tidak membawa sial",
               "Sukai kalimat optimis (al-fa’l)", "Tawakal menghapus rasa takut pada pertanda",
               "Lanjutkan langkah setelah membaca doa ini", "Segala yang terjadi ada dalam ketetapan Allah"],
         msg=("Ribuan sayap bergerak serempak", "tak satu pun terbang tanpa ketetapan-Nya"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Barangsiapa yang thiyarah mengurungkan hajatnya, maka ia telah berbuat syirik.” Para sahabat bertanya: “Apa penebusnya?” Beliau bersabda: “Hendaklah ia mengucapkan: Ya Allah, tidak ada kebaikan kecuali kebaikan-Mu, tidak ada kesialan kecuali yang Engkau takdirkan, dan tidak ada ilah selain Engkau.”",
         src="HR. AHMAD NO. 7045", says="", dsize=40,
         virt=[("Tidak ada penularan (dengan sendirinya), tidak ada thiyarah, dan aku menyukai al-fa’l: kalimat yang baik.", "HR. BUKHARI NO. 5776"),
               ("Katakanlah: Tidak akan menimpa kami melainkan apa yang telah ditetapkan Allah bagi kami.", "QS. AT-TAUBAH: 51")],
         when=[("SAAT MERASA SIAL", "Melihat sesuatu yang dianggap pertanda buruk"),
               ("SEBELUM MEMBATALKAN RENCANA", "Karena ragu oleh firasat tanpa dasar"),
               ("SAAT MENDENGAR MITOS", "Meluruskan keyakinan dengan tauhid")],
         points=["Thiyarah (menganggap sial karena pertanda) adalah syirik kecil.",
                 "Penawarnya adalah tauhid: kebaikan dan keburukan hanya dari takdir Allah.",
                 "Islam menyukai optimisme, bukan pesimisme karena tanda-tanda."],
         reflect="Masihkah ada hari, angka, atau kejadian yang diam-diam kuanggap membawa sial?",
         panel=(54, 40, 62, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
NB = 900
_c = {}


def assets():
    if _c: return _c
    _c["sky"] = vgrad(W, H, [(0, (40, 34, 66, 255)), (0.45, (120, 70, 100, 255)), (0.72, (236, 140, 100, 255)), (0.86, (250, 200, 140, 255)), (1, (250, 210, 160, 255))])
    rng = np.random.default_rng(2811)
    _c["u"] = rng.uniform(0, 1, NB); _c["v"] = rng.normal(0, 1, NB); _c["ph"] = rng.uniform(0, 6.28, NB)
    _c["f"] = rng.uniform(0.3, 1.0, NB)
    l = layer(); d = ImageDraw.Draw(l)
    d.polygon([(0, 1600), (120, 1560), (260, 1590), (420, 1540), (600, 1580), (780, 1530), (W, 1570), (W, H), (0, H)], fill=(40, 30, 44))
    for x, sc in ((130, 1.0), (560, 0.7), (930, 1.2)):
        d.rectangle((x - 8 * sc, 1480, x + 8 * sc, 1640), fill=(44, 32, 46))
        for k in range(14):
            a = rng.uniform(0, 6.28); r = rng.uniform(30, 70) * sc
            ox, oy = math.cos(a) * rng.uniform(0, 80) * sc, math.sin(a) * rng.uniform(0, 50) * sc - 60 * sc
            d.ellipse((x + ox - r, 1480 + oy - r * 0.8, x + ox + r, 1480 + oy + r * 0.8), fill=(44, 32, 46))
    d.line([(0, 1480), (W, 1450)], fill=(40, 30, 44), width=3)
    _c["land"] = l
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["sky"].copy()
    paste(c, radial_glow(300, (255, 220, 160, 180), 1.4), W / 2, 1560, 1)
    calm = ease(clamp(P * 1.25))
    u, v, ph, f = A["u"], A["v"], A["ph"], A["f"]
    # posisi acak berputar (kacau)
    cx = W / 2 + 260 * np.sin(tt * 0.31 + ph) * f + 120 * np.sin(tt * 0.9 + u * 9)
    cy = 1150 + 220 * np.cos(tt * 0.27 + ph * 1.3) * f + 90 * np.sin(tt * 0.7 + u * 7)
    # posisi pita tenang (serempak)
    s = u * 2 * math.pi
    rx = W / 2 + 380 * np.sin(s + tt * 0.25)
    ry = 1150 + 150 * np.sin(2 * s + tt * 0.25) + v * (18 + 24 * np.cos(s))
    x = cx * (1 - calm) + rx * calm; y = cy * (1 - calm) + ry * calm
    d = ImageDraw.Draw(c)
    col = (34, 26, 40)
    for i in range(NB):
        r = 2.6 if i % 3 else 3.4
        d.ellipse((x[i] - r, y[i] - r * 0.6, x[i] + r, y[i] + r * 0.6), fill=col)
    c.alpha_composite(A["land"])
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2810, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("whoosh", "tick"))


CAPTION = make_caption2(E, "🐦", PH,
    "Ya Allah, tidak ada kebaikan kecuali kebaikan dari-Mu, tidak ada kesialan kecuali yang Engkau takdirkan, dan tidak ada ilah selain Engkau.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Barangsiapa yang thiyarah mengurungkan hajatnya, maka ia telah berbuat syirik.\" Mereka bertanya: \"Apa penebusnya?\" Beliau bersabda: \"Hendaklah ia mengucapkan: Allaahumma laa khaira illaa khairuk, wa laa thaira illaa thairuk, wa laa ilaaha ghairuk.\" (HR. Ahmad no. 7045)",
    "#tauhid #tawakal #antisial #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 281, "Tak Ada Pertanda", "Selain Takdir-Mu", "laa khaira illaa khairuk", INK, ACC, 112, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
