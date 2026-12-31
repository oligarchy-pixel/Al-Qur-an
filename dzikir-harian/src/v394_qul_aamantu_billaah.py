"""394 · Istiqamah — Sufyan bin ‘Abdillah Ats-Tsaqafi meminta: “Wahai Rasulullah, katakan kepadaku satu ucapan dalam Islam yang tidak akan kutanyakan kepada siapa pun selain engkau.” Beliau bersabda: “Qul aamantu billaahi tsummas taqim” (HR. Muslim no. 38).
Gaya: gasing kayu dan giroskop di atas meja kayu hangat — sebuah gasing berputar tegak dan tenang walau angin (daun-daun beterbangan) dan guncangan kecil datang; poros cahaya lurus di tengahnya; di sisi lain, gasing yang berhenti berputar goyah lalu jatuh, kemudian diputar kembali. Garis-garis gerak halus. Tanpa sosok manusia."""
from rich3 import *

NAME = "394_qul_aamantu_billaah"
INK = (60, 40, 30); ACC = (40, 120, 120); BG = (244, 232, 214)
PH = [("قُلْ آمَنْتُ بِاللهِ ثُمَّ اسْتَقِمْ", "Qul aamantu billaahi tsummas taqim", "Katakanlah: aku beriman kepada Allah, lalu istiqamahlah", 104)]
REPS = 12
E = dict(no=394, title="Istiqamah", sub="Tegak berputar di atas porosnya",
         story=[("Sufyan bin ‘Abdillah berkata: wahai Rasulullah, katakan kepadaku satu ucapan dalam Islam", "yang tidak akan kutanyakan kepada siapa pun selain engkau."),
                ("Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "“Katakanlah: aku beriman kepada Allah, lalu istiqamahlah.”"),
                ("Dua kalimat ringkas yang", "mencakup seluruh agama.")],
         words=[("قُلْ", "katakanlah"), ("آمَنْتُ", "aku beriman"), ("بِاللهِ", "kepada Allah"),
                ("ثُمَّ", "kemudian"), ("اسْتَقِمْ", "istiqamahlah")],
         tips=["Pilih amalan kecil dan rutinkan", "Jaga shalat tepat waktu setiap hari",
               "Bangkit lagi setelah jatuh", "Cari teman yang menguatkan",
               "Berdoa agar diteguhkan hati", "Jangan menambah beban melebihi kemampuan"],
         msg=("Tegak di atas poros iman", "tenang walau angin datang"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya orang-orang yang berkata: Tuhan kami adalah Allah, kemudian mereka tetap istiqamah, maka malaikat-malaikat akan turun kepada mereka: Janganlah kamu takut dan janganlah bersedih hati.”",
         src="QS. FUSHSHILAT: 30", says="", dsize=38,
         virt=[("Amal yang paling dicintai Allah adalah yang terus-menerus walaupun sedikit.", "HR. BUKHARI NO. 6464"),
               ("Wahai Dzat yang membolak-balikkan hati, teguhkanlah hatiku di atas agama-Mu.", "HR. TIRMIDZI NO. 2140")],
         when=[("SETIAP HARI", "Amalan rutin"),
               ("SAAT LEMAH", "Doa keteguhan"),
               ("SETELAH JATUH", "Bangkit kembali")],
         points=["Iman dan istiqamah adalah inti agama.",
                 "Amal sedikit yang rutin lebih dicintai Allah.",
                 "Malaikat menenangkan orang yang istiqamah."],
         reflect="Amalan kecil apa yang akan kujaga terus mulai hari ini?",
         panel=(248, 240, 226, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TABLE = 1560


def top_shape(d, x, y, tilt, spin, scale, col1, col2):
    """gasing: badan kerucut terbalik dengan garis putar; tilt radian"""
    ct, st = math.cos(tilt), math.sin(tilt)
    def P(px, py):  # px, py relatif ujung (0,0), naik ke atas negatif
        return (x + px * ct - py * st, y + px * st + py * ct)
    H_, Wd = 210 * scale, 110 * scale
    body = [P(0, 0), P(Wd, -H_ * 0.55), P(Wd * 0.9, -H_ * 0.7), P(-Wd * 0.9, -H_ * 0.7), P(-Wd, -H_ * 0.55)]
    d.polygon(body, fill=col1)
    d.ellipse([min(P(-Wd, -H_ * 0.62)[0], P(Wd, -H_ * 0.62)[0]) - 2, P(0, -H_ * 0.62)[1] - 22 * scale, max(P(-Wd, -H_ * 0.62)[0], P(Wd, -H_ * 0.62)[0]) + 2, P(0, -H_ * 0.62)[1] + 22 * scale], fill=col2)
    # garis putar
    for k in range(3):
        ph = (spin + k / 3) % 1
        xx = -Wd * 0.85 + ph * Wd * 1.7
        d.line([P(xx * 0.6, -H_ * 0.3), P(xx, -H_ * 0.58)], fill=(255, 240, 210), width=3)
    # tangkai
    d.line([P(0, -H_ * 0.7), P(0, -H_)], fill=(120, 70, 40), width=int(16 * scale))
    return P(0, -H_ * 1.15)


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle((0, TABLE, W, H), fill=(170, 120, 80))
    for y in range(TABLE + 10, H, 26):
        d.line([(0, y), (W, y + 6)], fill=(156, 108, 70), width=2)
    # angin & daun
    for k in range(7):
        u = ((tt * 0.12 + k / 7) % 1)
        x = -60 + u * (W + 120); y = 1060 + 80 * math.sin(k * 1.7 + tt * 0.8) + k * 40
        a = u * 6 + k
        d.ellipse((x - 16, y - 7, x + 16, y + 7), fill=(200, 130, 60, 200))
        d.line([(x - 120, y), (x - 40, y)], fill=(200, 190, 170, 120), width=2)
    # gasing istiqamah: tegak, sedikit presesi
    gx = 380
    wob = 0.03 * math.sin(tt * 1.3)
    tipp = top_shape(d, gx, TABLE - 4, wob, tt * 3.0, 1.2, (40, 120, 120), (230, 190, 90))
    # poros cahaya
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.line([(gx, TABLE), (gx + 0.0, 960)], fill=(240, 180, 60, 200), width=8)
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    c.alpha_composite(glow)
    d = ImageDraw.Draw(c)
    d.ellipse((gx - 80, TABLE - 8, gx + 80, TABLE + 10), fill=(140, 96, 60))
    top_shape(d, gx, TABLE - 4, wob, tt * 3.0, 1.2, (40, 120, 120), (230, 190, 90))
    d.text((gx, 1660), "istiqamah", font=font("hand", 44), fill=ACC, anchor="mm")
    # gasing kedua: melambat, goyah, jatuh, diputar ulang
    cyc = (tt / 14.0) % 1
    gx2 = 780
    if cyc < 0.6:
        tl = 0.05 + 0.45 * (cyc / 0.6) ** 2
        tl *= math.sin(tt * (4 - 3 * cyc))
        top_shape(d, gx2, TABLE - 4, tl, tt * (2.6 - 3 * cyc), 0.9, (170, 80, 60), (240, 200, 120))
        lab = "goyah…"
    elif cyc < 0.85:
        # tergeletak
        top_shape(d, gx2 + 40, TABLE - 50, 1.35, 0, 0.9, (170, 80, 60), (240, 200, 120))
        lab = "jatuh"
    else:
        u = (cyc - 0.85) / 0.15
        top_shape(d, gx2, TABLE - 4, 0.3 * (1 - u) * math.sin(tt * 6), tt * 3, 0.9, (170, 80, 60), (240, 200, 120))
        lab = "bangkit lagi"
    d.text((gx2, 1660), lab, font=font("hand", 40), fill=(170, 80, 60), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3940, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("whoosh", "thump"))


CAPTION = make_caption2(E, "🌀", PH,
    "Katakanlah: aku beriman kepada Allah, lalu istiqamahlah.",
    "Sufyan bin ‘Abdillah berkata: \"Wahai Rasulullah, katakan kepadaku satu ucapan dalam Islam yang tidak akan kutanyakan kepada siapa pun selain engkau.\" Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Katakanlah: aku beriman kepada Allah, kemudian istiqamahlah.\" (HR. Muslim no. 38)",
    "#istiqamah #iman #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 394, "Tetap Tegak", "Istiqamah", "qul aamantu billaahi tsummas taqim", INK, ACC, 118, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
