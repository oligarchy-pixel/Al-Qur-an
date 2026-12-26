"""212 · Doa Nabi Yusuf ‘alaihissalam: “…tawaffanii musliman wa alhiqnii bish shaalihiin” (QS. Yusuf: 101).
Gaya: langit malam biru-emas — sebelas bintang, matahari, dan bulan dari mimpi Yusuf muncul satu per satu, berbaris melengkung lalu “bersujud”, di atas siluet istana Mesir."""
from common import *
from rich2 import *

NAME = "212_doa_nabi_yusuf_tawaffanii_musliman"
INK = (240, 236, 220); ACC = (236, 196, 110); BG = (14, 30, 52)
PH = [("رَبِّ قَدْ آتَيْتَنِي مِنَ الْمُلْكِ وَعَلَّمْتَنِي مِنْ تَأْوِيلِ الْأَحَادِيثِ", "Rabbi qad aataitanii minal mulki wa ‘allamtanii min ta’wiilil ahaadiits", "Ya Rabbku, Engkau telah memberiku sebagian kekuasaan dan mengajarkanku sebagian takwil mimpi", 52),
      ("فَاطِرَ السَّمَاوَاتِ وَالْأَرْضِ، أَنْتَ وَلِيِّي فِي الدُّنْيَا وَالْآخِرَةِ", "Faathiras samaawaati wal ardh, anta waliyyii fid dunyaa wal aakhirah", "Wahai Pencipta langit dan bumi, Engkaulah pelindungku di dunia dan di akhirat", 56),
      ("تَوَفَّنِي مُسْلِمًا وَأَلْحِقْنِي بِالصَّالِحِينَ", "tawaffanii musliman wa alhiqnii bish shaalihiin", "wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang saleh", 80)]
REPS = 3
E = dict(no=212, title="Doa Yusuf di Puncak Kejayaan", sub="Doa Nabi Yusuf setelah mimpinya menjadi nyata",
         story=[("Saat kecil Yusuf bermimpi: sebelas bintang,", "matahari, dan bulan bersujud kepadanya…"),
                ("Ia dibuang ke sumur, dijual, difitnah, dipenjara,", "hingga akhirnya menjadi pembesar Mesir"),
                ("Ketika keluarganya datang dan mimpi itu menjadi nyata,", "Yusuf tidak meminta dunia, ia meminta wafat sebagai muslim")],
         words=[("الْمُلْكِ", "kekuasaan"), ("تَأْوِيلِ", "takwil, tafsir"), ("فَاطِرَ", "Pencipta"),
                ("وَلِيِّي", "pelindungku"), ("تَوَفَّنِي", "wafatkanlah aku"), ("أَلْحِقْنِي", "gabungkanlah aku")],
         tips=["Semua nikmat yang kumiliki adalah pemberian-Nya", "Allah Pelindungku di dunia dan di akhirat",
               "Akhir hidup lebih penting daripada puncak hidup"],
         msg=("Setinggi apa pun kedudukanmu,", "mohonlah akhir yang baik"),
         dalil="Allah Ta’ala berfirman: “Ya Rabbku, sungguh Engkau telah menganugerahkan kepadaku sebagian kekuasaan dan telah mengajarkan kepadaku sebagian takwil mimpi. (Wahai) Pencipta langit dan bumi, Engkaulah pelindungku di dunia dan di akhirat, wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang yang saleh.”",
         src="QS. YUSUF: 101", says="", dsize=40,
         virt=[("Doa seorang nabi di puncak kejayaan: bersyukur lalu memohon husnul khatimah.", "QS. YUSUF: 101"),
               ("Nabi Ibrahim dan Ya‘qub pun berwasiat: jangan mati kecuali sebagai muslim.", "QS. AL-BAQARAH: 132")],
         when=[("SAAT BERHASIL", "Ketika cita-cita tercapai atau doa terkabul"),
               ("SAAT BERSYUKUR", "Menyebut nikmat-nikmat Allah satu per satu"),
               ("SETIAP HARI", "Terutama bagian “tawaffanii musliman”")],
         points=["Syukur dimulai dengan menyebut nikmat secara rinci.",
                 "Kesuksesan dunia tidak membuat lupa akhirat.",
                 "Rindu berkumpul bersama orang-orang saleh."],
         reflect="Jika semua impianku tercapai, apakah aku masih merindukan akhir yang baik?",
         panel=(12, 26, 46, 244), dot_y=770, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY, R = 540, 1260, 360

_c = {}
def star_img(r):
    im = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = r * 2
    pts = [(c + (r if i % 2 == 0 else r * 0.42) * math.cos(math.pi * i / 5 - math.pi / 2), c + (r if i % 2 == 0 else r * 0.42) * math.sin(math.pi * i / 5 - math.pi / 2)) for i in range(10)]
    im.alpha_composite(radial_glow(r * 2, (255, 230, 160, 120), 2))
    d.polygon(pts, fill=(250, 220, 140))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 22, 44)), (0.6, (22, 44, 76)), (0.75, (60, 60, 90)), (1, (30, 30, 50))])
    d = ImageDraw.Draw(bg); rng = np.random.default_rng(212)
    for _ in range(120):
        x, y = rng.uniform(0, W), rng.uniform(0, 1500); r = rng.uniform(0.6, 1.8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(230, 230, 255, int(rng.uniform(50, 160))))
    # siluet istana
    sil = (16, 18, 32)
    d.rectangle((0, 1660, W, H), fill=sil)
    for x, w, h in ((60, 140, 160), (220, 90, 240), (330, 420, 200), (770, 90, 240), (880, 160, 150)):
        d.rectangle((x, 1660 - h, x + w, 1660), fill=sil)
    for x in (265, 815): d.polygon([(x - 50, 1420), (x + 50, 1420), (x, 1340)], fill=sil)
    d.polygon([(330, 1460), (750, 1460), (700, 1400), (380, 1400)], fill=sil)
    for k in range(9): d.rectangle((350 + k * 46, 1480, 368 + k * 46, 1560), fill=(40, 40, 60))
    _c["bg"] = bg
    _c["star"] = star_img(22)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    bow = 1.0 if cov else clamp((t - T["T1"] + 3) / 2.5)
    d = ImageDraw.Draw(c)
    # 13 benda langit: 11 bintang + matahari + bulan, melengkung
    n = 13
    for i in range(n):
        q = clamp(P * n * 1.05 - i)
        if q <= 0: continue
        a = math.pi * (0.08 + 0.84 * i / (n - 1))
        x = CX - R * math.cos(a); y = CY - R * 0.9 * math.sin(a)
        y += 60 * bow * math.sin(a)      # merunduk ke bawah saat "sujud"
        tw = 0.8 + 0.2 * math.sin(t * 2 + i)
        if i == 0:
            paste(c, radial_glow(70, (255, 210, 120, 200), 1.6), x, y, q)
            d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(255, 210, 110, int(255 * q)))
        elif i == n - 1:
            paste(c, radial_glow(56, (220, 230, 255, 160), 1.6), x, y, q)
            d.ellipse((x - 28, y - 28, x + 28, y + 28), fill=(236, 236, 220, int(255 * q)))
            d.ellipse((x - 14, y - 34, x + 42, y + 22), fill=mix((22, 44, 76), (14, 30, 52), 0.5) + (int(255 * q),))
        else:
            paste(c, A["star"], x, y, q * tw, 0.6 + 0.4 * back_out(q))
    # cahaya ke istana
    if bow > 0:
        paste(c, radial_glow(300, (255, 220, 150, 90), 2), CX, 1470, bow)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.4), (123.5, 0.3), (164.8, 0.2), (246.9, 0.05)), 0.011, (300, 1800, 0.004), 2121)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 2122 + i), st + 0.2, 0.05, (-1) ** i * 0.3)
    place(s, sfx("whoosh", 2140), T["T1"] - 3, 0.08)
    rich_sfx2(s, T, E, 2150)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "🌟", PH,
    "Ya Rabbku, sungguh Engkau telah menganugerahkan kepadaku sebagian kekuasaan dan telah mengajarkan kepadaku sebagian takwil mimpi. Wahai Pencipta langit dan bumi, Engkaulah pelindungku di dunia dan di akhirat. Wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang yang saleh.",
    "Allah Ta'ala berfirman: \"Ya Rabbku, sungguh Engkau telah menganugerahkan kepadaku sebagian kekuasaan dan telah mengajarkan kepadaku sebagian takwil mimpi. (Wahai) Pencipta langit dan bumi, Engkaulah pelindungku di dunia dan di akhirat, wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang yang saleh.\" (QS. Yusuf: 101)",
    "#doanabiyusuf #husnulkhatimah #doaquran #kisahnabi #syukur")


def cover(im):
    std_cover(im, BG, 212, "Doa Nabi Yusuf", "di Puncak Kejayaan", "tawaffanii musliman wa alhiqnii bish shaalihiin", INK, ACC, 116, 100)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
