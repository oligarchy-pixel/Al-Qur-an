"""368 · Sedekah sembunyi-sembunyi — Di antara tujuh golongan yang dinaungi Allah pada hari tiada naungan selain naungan-Nya: “wa rajulun tashaddaqa bishadaqatin fa akhfaahaa hattaa laa ta‘lama syimaaluhu maa tunfiqu yamiinuh” (HR. Bukhari no. 1423; Muslim no. 1031).
Gaya: diorama 2.5D gang kota malam hari — deretan rumah kecil dengan jendela kuning; sebuah amplop putih meluncur sendiri di sepanjang jalan berbatu, berhenti di depan pintu yang gelap, lalu masuk perlahan lewat celah bawah pintu; jendela rumah itu menyala hangat. Di langit, naungan awan lembut menaungi gang. Tanpa sosok manusia."""
from rich3 import *

NAME = "368_hattaa_laa_ta_lama"
INK = (236, 232, 246); ACC = (250, 210, 110); BG = (20, 22, 44)
PH = [("حَتَّى لَا تَعْلَمَ شِمَالُهُ مَا تُنْفِقُ يَمِينُهُ", "Hattaa laa ta‘lama syimaaluhu maa tunfiqu yamiinuh", "Hingga tangan kirinya tidak tahu apa yang diinfakkan tangan kanannya", 80)]
REPS = 10
E = dict(no=368, title="Sedekah Sembunyi-sembunyi", sub="Hanya Allah yang tahu",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam menyebut tujuh golongan", "yang dinaungi Allah pada hari tiada naungan selain naungan-Nya."),
                ("Salah satunya: seseorang yang bersedekah lalu menyembunyikannya,", "hingga tangan kirinya tidak tahu apa yang diinfakkan tangan kanannya."),
                ("Ia tidak mencari pujian manusia,", "cukup Allah yang melihat dan membalasnya.")],
         words=[("تَصَدَّقَ", "bersedekah"), ("أَخْفَاهَا", "menyembunyikannya"), ("شِمَالُهُ", "tangan kirinya"),
                ("تُنْفِقُ", "menginfakkan"), ("يَمِينُهُ", "tangan kanannya")],
         tips=["Bersedekahlah tanpa memberi tahu siapa pun", "Titipkan lewat perantara yang amanah",
               "Jangan menyebut-nyebut pemberian", "Jaga perasaan dan kehormatan penerima",
               "Luruskan niat hanya untuk Allah", "Biasakan sedekah rahasia rutin"],
         msg=("Amplop tanpa nama", "dicatat oleh Yang Maha Melihat"),
         dalil="Allah Ta'ala berfirman: “Jika kamu menampakkan sedekahmu, itu baik. Dan jika kamu menyembunyikannya dan memberikannya kepada orang-orang fakir, itu lebih baik bagimu, dan Allah akan menghapus sebagian kesalahanmu.”",
         src="QS. AL-BAQARAH: 271", says="", dsize=38,
         virt=[("Sedekah secara sembunyi-sembunyi memadamkan murka Rabb.", "HR. THABRANI, AL-MU'JAM AL-KABIR NO. 8014"),
               ("Wahai orang-orang yang beriman, jangan membatalkan sedekahmu dengan menyebut-nyebutnya dan menyakiti perasaan penerima.", "QS. AL-BAQARAH: 264")],
         when=[("MALAM HARI", "Saat tak ada yang melihat"),
               ("LEWAT PERANTARA", "Tanpa menyebut nama"),
               ("SETIAP SAAT", "Dengan niat ikhlas")],
         points=["Sedekah sembunyi lebih utama dan lebih ikhlas.",
                 "Pelakunya dinaungi Allah pada hari kiamat.",
                 "Jaga kehormatan penerima sedekah."],
         reflect="Kapan terakhir kali aku bersedekah tanpa seorang pun tahu?",
         panel=(28, 30, 58, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
BASE = 1500
HOUSES = [(20, 200, 300, (180, 150, 130), (150, 70, 60)), (230, 190, 360, (160, 170, 190), (70, 90, 130)),
          (430, 220, 320, (200, 180, 150), (120, 80, 60)), (660, 190, 380, (170, 150, 170), (90, 70, 110)),
          (860, 200, 300, (190, 170, 140), (140, 90, 60))]
TARGET = 2


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (16, 18, 40, 255)), (0.55, (30, 32, 66, 255)), (1, (24, 24, 50, 255))]))
    d = ImageDraw.Draw(c)
    for k in range(60):
        x = (k * 211) % W; y = 880 + (k * 67) % 300
        d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=(230, 230, 255, 160))
    d.ellipse((820, 930, 900, 1010), fill=(240, 236, 210))
    d.ellipse((840, 920, 920, 1000), fill=(30, 32, 66))
    # jalan berbatu dengan perspektif
    d.polygon([(0, BASE), (W, BASE), (W, 1660), (0, 1660)], fill=(56, 56, 80))
    for r, y in enumerate(range(BASE + 10, 1660, 28)):
        sc = 1 + (y - BASE) / 160
        for x in range(-40 + (r % 2) * 30, W + 40, int(60 * sc)):
            d.rounded_rectangle((x, y, x + 50 * sc, y + 18 * sc * 0.8), 6, outline=(78, 78, 104), width=2)
    d.rectangle((0, BASE - 8, W, BASE + 2), fill=(90, 86, 110))
    # rumah
    for i, (x, w, h, wall, roof) in enumerate(HOUSES):
        top = BASE - h
        d.rectangle((x, top, x + w, BASE - 8), fill=wall, outline=(40, 40, 60), width=2)
        for yy in range(top + 30, BASE - 8, 28):
            d.line([(x + 4, yy), (x + w - 4, yy)], fill=tuple(int(v * 0.9) for v in wall), width=1)
        d.polygon([(x - 16, top + 2), (x + w + 16, top + 2), (x + w / 2, top - 80)], fill=roof, outline=(40, 30, 40))
        dx = x + w / 2
        d.rounded_rectangle((dx - 32, BASE - 120, dx + 32, BASE - 8), 6, fill=(80, 54, 40), outline=(40, 30, 24), width=3)
        d.ellipse((dx + 16, BASE - 70, dx + 24, BASE - 62), fill=(220, 190, 110))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 30 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.75 if cov else (tt / 32.0) % 1
    # awan naungan
    for k in range(3):
        cx = 180 + k * 340 + 30 * math.sin(tt * 0.2 + k); cy = 1040 + 24 * k
        for j in range(5):
            d.ellipse((cx - 90 + j * 40, cy - 30 - (j % 2) * 18, cx - 10 + j * 40, cy + 30), fill=(70, 74, 120, 140))
    glow = clamp((cyc - 0.62) / 0.1) * (1 - clamp((cyc - 0.95) / 0.05))
    for i, (x, w, h, wall, roof) in enumerate(HOUSES):
        lit = (i != TARGET) and (i % 2 == 0)
        g = glow if i == TARGET else (1.0 if lit else 0.0)
        wc = (int(40 + 210 * g), int(40 + 170 * g), int(60 + 50 * g))
        for wx in ((x + w * 0.28), (x + w * 0.72)):
            wy = BASE - h + 90
            d.rectangle((wx - 26, wy - 30, wx + 26, wy + 30), fill=wc, outline=(40, 30, 40), width=3)
            d.line([(wx, wy - 30), (wx, wy + 30)], fill=(40, 30, 40), width=2)
            d.line([(wx - 26, wy), (wx + 26, wy)], fill=(40, 30, 40), width=2)
            if g > 0:
                paste(c, radial_glow(70, (250, 210, 110, int(100 * g)), 1.4), wx, wy, 1)
        if i == TARGET and glow > 0:
            d.rectangle((x + w / 2 - 30, BASE - 12, x + w / 2 + 30, BASE - 8), fill=(250, 210, 110))
    d = ImageDraw.Draw(c)
    # amplop meluncur di jalan
    x0, w0 = HOUSES[TARGET][0], HOUSES[TARGET][1]
    ex = x0 + w0 / 2; ey = BASE - 18
    u = ease(clamp((cyc - 0.08) / 0.4))
    x = -80 + (ex + 80) * u; y = BASE + 60 - 70 * u + 8 * math.sin(tt * 3) * (1 - u)
    slip = clamp((cyc - 0.5) / 0.12)
    if cyc < 0.62:
        ew, eh = 44, 28 * (1 - 0.85 * slip)
        y = y + 26 * slip
        d.rectangle((x - ew, y - eh, x + ew, y), fill=(250, 250, 244), outline=(180, 170, 160))
        if eh > 8:
            d.line([(x - ew, y - eh), (x, y - eh * 0.4), (x + ew, y - eh)], fill=(190, 180, 170), width=2)
    lab = "tanpa nama…" if cyc < 0.5 else ("diselipkan di bawah pintu" if cyc < 0.66 else "hanya Allah yang tahu")
    d.text((W / 2, 1712), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3680, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("paper", "sparkle"))


CAPTION = make_caption2(E, "✉️", PH,
    "Bersedekah hingga tangan kiri tidak tahu apa yang diberikan tangan kanan.",
    "Rasulullah shallallahu ‘alaihi wa sallam menyebut di antara tujuh golongan yang dinaungi Allah: \"Seseorang yang bersedekah lalu menyembunyikannya, hingga tangan kirinya tidak tahu apa yang diinfakkan tangan kanannya.\" (HR. Bukhari no. 1423; Muslim no. 1031)",
    "#sedekah #ikhlas #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 368, "Sedekah", "Sembunyi-sembunyi", "hattaa laa ta‘lama syimaaluh", INK, ACC, 128, 92)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
