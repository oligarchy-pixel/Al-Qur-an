"""279 · “Allaahummahfazhnii bil islaami qaa’iman, wahfazhnii bil islaami qaa‘idan, wahfazhnii bil islaami raaqidan, wa laa tusymit bii ‘aduwwan wa laa haasidaa” (HR. Al-Hakim no. 1924).
Gaya: jam matahari batu (sundial) di taman — matahari melintas dari pagi ke malam, bayangan jarum bergeser di atas piringan; tiga waktu: berdiri, duduk, berbaring, semuanya dalam penjagaan."""
from rich3 import *

NAME = "279_ihfazhnii_bil_islaam"
INK = (252, 246, 232); ACC = (250, 196, 110); BG = (40, 54, 84)
PH = [("اللَّهُمَّ احْفَظْنِي بِالْإِسْلَامِ قَائِمًا", "Allaahummahfazhnii bil islaami qaa’iman", "Ya Allah, jagalah aku dengan Islam dalam keadaan berdiri", 84),
      ("وَاحْفَظْنِي بِالْإِسْلَامِ قَاعِدًا", "wahfazhnii bil islaami qaa‘idan", "jagalah aku dengan Islam dalam keadaan duduk", 90),
      ("وَاحْفَظْنِي بِالْإِسْلَامِ رَاقِدًا", "wahfazhnii bil islaami raaqidan", "jagalah aku dengan Islam dalam keadaan berbaring", 90),
      ("وَلَا تُشْمِتْ بِي عَدُوًّا وَلَا حَاسِدًا", "wa laa tusymit bii ‘aduwwan wa laa haasidaa", "dan jangan jadikan musuh dan orang yang dengki bergembira atas musibahku", 84)]
REPS = 3
E = dict(no=279, title="Jagalah Aku dengan Islam", sub="Berdiri, duduk, dan berbaring",
         story=[("Nabi shallallahu ‘alaihi wa sallam mengajarkan doa", "yang meliputi seluruh keadaan seorang hamba."),
                ("Saat berdiri bekerja, saat duduk beristirahat,", "dan saat berbaring tidur tanpa daya."),
                ("Di setiap keadaan itu kita memohon satu penjagaan:", "penjagaan dengan Islam…")],
         words=[("احْفَظْنِي", "jagalah aku"), ("قَائِمًا", "berdiri"), ("قَاعِدًا", "duduk"),
                ("رَاقِدًا", "berbaring, tidur"), ("حَاسِدًا", "orang yang dengki")],
         tips=["Islam adalah penjaga terbaik bagi hidupmu", "Jaga Allah, niscaya Dia menjagamu",
               "Mohon keteguhan di setiap keadaan", "Jangan membuka aib dirimu kepada orang dengki",
               "Tidur pun bisa bernilai ibadah dengan niat", "Istiqamah lebih penting dari semangat sesaat"],
         msg=("Bayangan bergeser dari pagi hingga malam", "penjagaan Allah tidak pernah berhenti"),
         dalil="Nabi shallallahu ‘alaihi wa sallam berdoa: “Ya Allah, jagalah aku dengan Islam ketika berdiri, jagalah aku dengan Islam ketika duduk, jagalah aku dengan Islam ketika berbaring, dan jangan Engkau jadikan musuh dan orang yang dengki bergembira atas (musibah)ku.”",
         src="HR. AL-HAKIM NO. 1924", says="", dsize=42,
         virt=[("(Yaitu) orang-orang yang mengingat Allah sambil berdiri, duduk, atau dalam keadaan berbaring.", "QS. ALI ‘IMRAN: 191"),
               ("Jagalah Allah, niscaya Allah menjagamu.", "HR. TIRMIDZI NO. 2516")],
         when=[("PAGI HARI", "Sebelum memulai aktivitas berdiri dan bekerja"),
               ("SAAT BERISTIRAHAT", "Ketika duduk di sela kesibukan"),
               ("SEBELUM TIDUR", "Menyerahkan penjagaan saat tak berdaya")],
         points=["Doa ini mencakup seluruh waktu: tidak ada keadaan tanpa penjagaan Allah.",
                 "Yang diminta adalah dijaga “dengan Islam”: agama adalah benteng diri.",
                 "Syamatah (kegembiraan musuh atas musibah kita) termasuk yang Nabi mintai perlindungan."],
         reflect="Di keadaan apa aku paling sering lalai: saat berdiri, duduk, atau berbaring?",
         panel=(34, 46, 72, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
DX, DY, RX, RY = W / 2, 1450, 330, 120
_c = {}


def lerpc(a, b, q): return tuple(int(a[i] + (b[i] - a[i]) * q) for i in range(3))


def sky_cols(q):
    keys = [(0, (250, 200, 150), (140, 180, 220)), (0.3, (150, 200, 240), (90, 150, 220)), (0.62, (250, 170, 120), (110, 90, 150)), (1, (40, 54, 84), (16, 22, 44))]
    for k in range(len(keys) - 1):
        a, b = keys[k], keys[k + 1]
        if a[0] <= q <= b[0]:
            u = (q - a[0]) / (b[0] - a[0])
            return lerpc(a[1], b[1], u), lerpc(a[2], b[2], u)
    return keys[-1][1], keys[-1][2]


def frame(t):
    cov = FLAGS["cover"]
    P = 0.42 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    lo, hi = sky_cols(P)
    c = vgrad(W, H, [(0, hi + (255,)), (0.75, lo + (255,)), (1, lo + (255,))])
    # matahari / bulan melintas
    ang = math.pi * (1 - clamp(P / 0.8))
    sx, sy = W / 2 + 430 * math.cos(ang), 1180 - 330 * math.sin(ang)
    if P < 0.8:
        paste(c, radial_glow(200, (255, 230, 170, 200), 1.6), sx, sy, 1)
        ImageDraw.Draw(c).ellipse((sx - 46, sy - 46, sx + 46, sy + 46), fill=(255, 240, 200))
    else:
        q = clamp((P - 0.8) * 5)
        d = ImageDraw.Draw(c)
        rs = np.random.default_rng(2791)
        for k in range(50):
            x = rs.uniform(20, W - 20); y = rs.uniform(800, 1260)
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 240, int(200 * q)))
        d.ellipse((800 - 40, 900 - 40, 800 + 40, 900 + 40), fill=(250, 244, 220))
        d.ellipse((800 - 22, 900 - 50, 800 + 58, 900 + 30), fill=hi)
    d = ImageDraw.Draw(c)
    # taman
    gcol = lerpc((120, 160, 100), (40, 60, 52), clamp((P - 0.55) * 2.2))
    d.rectangle((0, 1330, W, H), fill=gcol)
    for k in range(9):
        x = 60 + k * 125
        d.ellipse((x - 70, 1290, x + 70, 1380), fill=tuple(int(v * 0.85) for v in gcol))
    # alas batu
    stone = lerpc((214, 204, 186), (110, 110, 120), clamp((P - 0.55) * 2.2))
    d.rectangle((DX - 120, DY, DX + 120, DY + 230), fill=tuple(int(v * 0.85) for v in stone))
    d.ellipse((DX - RX - 30, DY - RY - 20, DX + RX + 30, DY + RY + 30), fill=tuple(int(v * 0.75) for v in stone))
    d.ellipse((DX - RX, DY - RY, DX + RX, DY + RY), fill=stone, outline=(120, 100, 70), width=4)
    # angka jam
    for k in range(13):
        a = math.pi * k / 12
        x0, y0 = DX - math.cos(a) * RX * 0.86, DY - math.sin(a) * RY * 0.86
        x1, y1 = DX - math.cos(a) * RX * 0.72, DY - math.sin(a) * RY * 0.72
        d.line([(x0, y0), (x1, y1)], fill=(110, 90, 60), width=4 if k % 3 == 0 else 2)
    # tiga penanda keadaan
    labels = [("BERDIRI", 0.18), ("DUDUK", 0.5), ("BERBARING", 0.82)]
    for name, a in labels:
        aa = math.pi * a
        x, y = DX - math.cos(aa) * (RX + 90), DY - math.sin(aa) * (RY + 70) - 10
        on = abs(P - a) < 0.16 or cov
        d.text((x, y), name, font=font("sans", 26, 700), fill=ACC if on else (230, 230, 230), anchor="mm")
    # bayangan jarum
    if P < 0.8:
        sa = ang + math.pi
        lx, ly = DX + math.cos(sa) * RX * 0.8, DY + math.sin(sa) * RY * 0.8 * -1 * -1
        lx, ly = DX - math.cos(ang) * RX * 0.8, DY + math.sin(ang) * RY * 0.5 - RY * 0.2
        d.line([(DX, DY), (lx, ly)], fill=(80, 70, 60, 200), width=12)
    # jarum (gnomon)
    d.polygon([(DX - 8, DY), (DX + 8, DY), (DX + 8, DY - 170), (DX - 8, DY - 20)], fill=(150, 116, 60))
    d.polygon([(DX - 8, DY - 20), (DX - 8, DY), (DX - 140, DY)], fill=(176, 136, 70))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2790, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "🕰️", PH,
    "Ya Allah, jagalah aku dengan Islam dalam keadaan berdiri, jagalah aku dengan Islam dalam keadaan duduk, jagalah aku dengan Islam dalam keadaan berbaring, dan jangan jadikan musuh dan orang yang dengki bergembira atas musibahku.",
    "Nabi shallallahu 'alaihi wa sallam berdoa: \"Allaahummahfazhnii bil islaami qaa-iman, wahfazhnii bil islaami qaa'idan, wahfazhnii bil islaami raaqidan, wa laa tusymit bii 'aduwwan wa laa haasidaa.\" (HR. Al-Hakim no. 1924)",
    "#doaperlindungan #istiqamah #islam #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 279, "Jagalah Aku", "dengan Islam", "allaahummahfazhnii bil islaami", INK, ACC, 128, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
