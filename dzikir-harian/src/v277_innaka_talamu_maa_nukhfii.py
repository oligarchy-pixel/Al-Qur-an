"""277 · Doa Nabi Ibrahim ‘alaihissalam: “Rabbanaa innaka ta‘lamu maa nukhfii wa maa nu‘lin, wa maa yakhfaa ‘alallaahi min syai’in fil ardhi wa laa fis samaa’” (QS. Ibrahim: 38).
Gaya: pindaian sinar-X biru — empat benda tertutup (amplop, kotak, kerang, segumpal tanah) disapu garis pemindai; di bawah garis tampak isi tersembunyi: surat, hati, mutiara, dan biji yang bertunas."""
from rich3 import *

NAME = "277_innaka_talamu_maa_nukhfii"
INK = (226, 240, 250); ACC = (110, 200, 250); BG = (10, 20, 34)
PH = [("رَبَّنَا إِنَّكَ تَعْلَمُ مَا نُخْفِي وَمَا نُعْلِنُ", "Rabbanaa innaka ta‘lamu maa nukhfii wa maa nu‘lin", "Wahai Rabb kami, sesungguhnya Engkau mengetahui apa yang kami sembunyikan dan apa yang kami tampakkan", 76),
      ("وَمَا يَخْفَىٰ عَلَى اللهِ مِنْ شَيْءٍ", "wa maa yakhfaa ‘alallaahi min syai’in", "dan tidak ada sesuatu pun yang tersembunyi bagi Allah", 90),
      ("فِي الْأَرْضِ وَلَا فِي السَّمَاءِ", "fil ardhi wa laa fis samaa’", "baik di bumi maupun di langit", 100)]
REPS = 4
E = dict(no=277, title="Engkau Tahu yang Tersembunyi", sub="Doa Nabi Ibrahim di lembah tandus",
         story=[("Ibrahim meninggalkan istri dan anaknya", "di lembah tanpa tanaman, dekat Baitullah."),
                ("Ia berdoa untuk mereka, untuk kota itu,", "dan untuk keturunannya yang menegakkan shalat."),
                ("Di tengah doanya ia mengakui:", "tak satu pun isi hati yang tersembunyi dari Allah…")],
         words=[("تَعْلَمُ", "Engkau mengetahui"), ("نُخْفِي", "kami sembunyikan"), ("نُعْلِنُ", "kami tampakkan"),
                ("يَخْفَىٰ", "tersembunyi"), ("السَّمَاءِ", "langit")],
         tips=["Perbaiki isi hati sebelum penampilan", "Allah tahu keperluanmu sebelum kau ucapkan",
               "Ikhlaskan amal yang tidak dilihat orang", "Jangan merasa aman saat berbuat dosa sendirian",
               "Ceritakan keluh kesahmu kepada Yang Maha Tahu", "Rahasia baik akan Allah tampakkan pada waktunya"],
         msg=("Tak ada lapisan yang menghalangi pandangan-Nya", "maka perbaikilah yang tersembunyi"),
         dalil="Allah Ta’ala berfirman: “Ya Rabb kami, sesungguhnya Engkau mengetahui apa yang kami sembunyikan dan apa yang kami tampakkan; dan tidak ada sesuatu pun yang tersembunyi bagi Allah, baik yang ada di bumi maupun yang ada di langit.”",
         src="QS. IBRAHIM: 38", says="", dsize=44,
         virt=[("Sesungguhnya Allah tidak melihat rupa dan harta kalian, tetapi Dia melihat hati dan amal kalian.", "HR. MUSLIM NO. 2564"),
               ("Sesungguhnya Dia mengetahui rahasia dan yang lebih tersembunyi.", "QS. THAHA: 7")],
         when=[("SAAT SENDIRIAN", "Mengingat Allah melihat yang tak dilihat orang"),
               ("SAAT SULIT MENGUNGKAPKAN", "Cukup bagimu Allah Yang Maha Tahu isi hati"),
               ("SAAT BERAMAL", "Menjaga keikhlasan dari pandangan manusia")],
         points=["Ibrahim tidak merinci kebutuhannya: Allah sudah mengetahuinya.",
                 "Ilmu Allah meliputi yang lahir dan batin, yang di bumi dan di langit.",
                 "Kesadaran ini melahirkan ihsan: beribadah seakan melihat-Nya."],
         reflect="Apa yang kusembunyikan dari manusia tetapi tidak mungkin kusembunyikan dari Allah?",
         panel=(14, 28, 46, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CELLS = [(290, 1060), (790, 1060), (290, 1470), (790, 1470)]
XR = (120, 210, 250)
_c = {}


def outer(i):
    im = layer(); d = ImageDraw.Draw(im)
    x, y = CELLS[i]
    if i == 0:
        d.rectangle((x - 170, y - 110, x + 170, y + 110), fill=(232, 220, 196))
        d.polygon([(x - 170, y - 110), (x, y + 10), (x + 170, y - 110)], fill=(214, 200, 172))
        d.ellipse((x - 26, y - 16, x + 26, y + 36), fill=(170, 40, 40))
    elif i == 1:
        d.rectangle((x - 150, y - 120, x + 150, y + 120), fill=(196, 140, 90))
        d.rectangle((x - 18, y - 120, x + 18, y + 120), fill=(200, 60, 70))
        d.rectangle((x - 150, y - 18, x + 150, y + 18), fill=(200, 60, 70))
    elif i == 2:
        d.ellipse((x - 160, y - 100, x + 160, y + 110), fill=(214, 190, 170))
        for k in range(7):
            d.line([(x, y + 100), (x - 150 + k * 50, y - 80)], fill=(176, 150, 130), width=5)
    else:
        d.ellipse((x - 180, y - 60, x + 180, y + 120), fill=(110, 80, 56))
        d.ellipse((x - 140, y - 90, x + 140, y + 60), fill=(130, 96, 66))
    return im


def inner(i):
    im = layer(); d = ImageDraw.Draw(im)
    x, y = CELLS[i]
    ol = XR + (110,); hi = (210, 240, 255, 230)
    if i == 0:
        d.rectangle((x - 170, y - 110, x + 170, y + 110), outline=ol, width=4)
        d.rectangle((x - 130, y - 80, x + 130, y + 80), outline=hi, width=4)
        for k in range(5): d.line([(x - 100, y - 50 + k * 25), (x + 100 - (k % 2) * 40, y - 50 + k * 25)], fill=hi, width=4)
    elif i == 1:
        d.rectangle((x - 150, y - 120, x + 150, y + 120), outline=ol, width=4)
        hp = [(x + 70 * 16 * math.sin(a) ** 3 / 16, y - 70 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in np.linspace(0, 6.28, 60)]
        d.polygon(hp, outline=hi, fill=(150, 220, 255, 90)); d.line(hp + [hp[0]], fill=hi, width=5)
    elif i == 2:
        d.ellipse((x - 160, y - 100, x + 160, y + 110), outline=ol, width=4)
        d.ellipse((x - 36, y - 26, x + 36, y + 46), fill=(220, 245, 255, 240))
    else:
        d.ellipse((x - 180, y - 60, x + 180, y + 120), outline=ol, width=4)
        d.ellipse((x - 30, y + 10, x + 30, y + 50), outline=hi, width=4)
        d.line([(x, y + 10), (x, y - 70)], fill=hi, width=5)
        d.ellipse((x - 50, y - 100, x, y - 60), outline=hi, width=4); d.ellipse((x, y - 110, x + 50, y - 70), outline=hi, width=4)
        for k in range(4): d.line([(x, y + 50), (x - 60 + k * 40, y + 100)], fill=ol, width=3)
    return im


def assets():
    if _c: return _c
    _c["o"] = [outer(i) for i in range(4)]; _c["i"] = [inner(i).filter(ImageFilter.GaussianBlur(1)) for i in range(4)]
    g = layer(); d = ImageDraw.Draw(g)
    for x in range(0, W, 60): d.line([(x, 800), (x, 1750)], fill=(40, 80, 120, 50), width=1)
    for y in range(800, 1750, 60): d.line([(0, y), (W, y)], fill=(40, 80, 120, 50), width=1)
    _c["grid"] = g
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c.alpha_composite(A["grid"])
    period = 7.0
    sy = 870 + (tt % period) / period * 860 if not cov else 1500
    n_obj = min(4, int(P * 4.4) + 1)
    revealed = layer()
    for i in range(n_obj):
        o = A["o"][i]; inn = A["i"][i]
        c.alpha_composite(o)
    # area di atas garis pindai menjadi sinar-X
    xr = Image.new("RGBA", (W, H), (8, 26, 44, 255))
    xr.alpha_composite(A["grid"])
    for i in range(n_obj): xr.alpha_composite(A["i"][i])
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 800, W, int(sy)), fill=255)
    if P > 0.95 or cov:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 800, W, H), fill=255)
    c.paste(xr, (0, 0), m)
    if not cov:
        d = ImageDraw.Draw(c)
        paste(c, radial_glow(60, (140, 220, 255, 160), 1.5), W / 2, sy, 1, scale=1)
        band = blur_shape((W, 60), lambda dd: dd.rectangle((0, 24, W, 36), fill=255), 8, (150, 225, 255), 230)
        c.alpha_composite(band, (0, int(sy) - 30))
        d.line([(0, sy), (W, sy)], fill=(220, 245, 255), width=2)
    d = ImageDraw.Draw(c)
    for k, (x, y) in enumerate(CELLS):
        d.text((x - 170, y + 150), ["SURAT", "HATI", "MUTIARA", "BENIH"][k] if k < n_obj else "", font=font("mono", 22), fill=(110, 170, 210))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2770, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("sparkle", "tick"))


CAPTION = make_caption2(E, "🩻", PH,
    "Wahai Rabb kami, sesungguhnya Engkau mengetahui apa yang kami sembunyikan dan apa yang kami tampakkan; dan tidak ada sesuatu pun yang tersembunyi bagi Allah, baik di bumi maupun di langit.",
    "Allah Ta'ala berfirman: \"Ya Rabb kami, sesungguhnya Engkau mengetahui apa yang kami sembunyikan dan apa yang kami tampakkan; dan tidak ada sesuatu pun yang tersembunyi bagi Allah, baik yang ada di bumi maupun yang ada di langit.\" (QS. Ibrahim: 38)",
    "#nabiibrahim #ikhlas #muraqabah #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 277, "Engkau Tahu yang", "Tersembunyi", "innaka ta‘lamu maa nukhfii", INK, ACC, 112, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
