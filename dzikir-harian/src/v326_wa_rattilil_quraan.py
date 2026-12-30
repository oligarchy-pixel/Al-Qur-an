"""326 · Amalan Rasulullah: membaca Al-Qur'an dengan tartil dan panjang — Allah Ta'ala berfirman “Wa rattilil qur'aana tartiilaa” (QS. Al-Muzzammil: 4); Anas ditanya tentang bacaan Nabi: “Kaanat maddaa” — beliau memanjangkan bismillaah, ar-rahmaan, ar-rahiim (HR. Bukhari no. 5046).
Gaya: layar osiloskop CRT hijau fosfor — kisi ukur, gelombang suara panjang yang mengalun pelan dan memanjang (madd) bergulir dari kanan ke kiri dengan jejak cahaya memudar; tiga segmen berlabel bismillaah · ar-rahmaan · ar-rahiim. Tanpa suara AI, tanpa sosok manusia."""
from rich3 import *

NAME = "326_wa_rattilil_quraan"
INK = (220, 250, 226); ACC = (120, 255, 150); BG = (10, 22, 16)
PH = [("وَرَتِّلِ الْقُرْآنَ تَرْتِيلًا", "Wa rattilil qur'aana tartiilaa", "Dan bacalah Al-Qur'an dengan tartil", 104)]
REPS = 14
E = dict(no=326, title="Membaca dengan Tartil", sub="Bacaan Rasulullah yang panjang dan jelas",
         story=[("Anas bin Malik radhiyallahu ‘anhu ditanya:", "“Bagaimana bacaan Rasulullah shallallahu ‘alaihi wa sallam?”"),
                ("Ia menjawab: “Bacaan beliau panjang.”", "Lalu ia membaca bismillaahir rahmaanir rahiim."),
                ("Beliau memanjangkan bismillaah, memanjangkan ar-rahmaan,", "dan memanjangkan ar-rahiim — huruf demi huruf, jelas.")],
         words=[("وَرَتِّلِ", "dan bacalah perlahan"), ("تَرْتِيلًا", "dengan tartil"), ("مَدًّا", "panjang"),
                ("يَمُدُّ", "beliau memanjangkan"), ("حَرْفًا حَرْفًا", "huruf demi huruf")],
         tips=["Baca perlahan, jangan terburu-buru", "Penuhi hak mad dan tajwidnya",
               "Berhenti di akhir ayat", "Hayati makna setiap ayat",
               "Perindah suara dengan wajar", "Lebih baik sedikit tapi tartil"],
         msg=("Tartil bukan soal cepat selesai", "tapi soal sampai ke hati"),
         dalil="Anas bin Malik radhiyallahu ‘anhu ditanya tentang bacaan Nabi shallallahu ‘alaihi wa sallam. Ia menjawab: “Bacaan beliau panjang.” Lalu ia membaca bismillaahir rahmaanir rahiim; beliau memanjangkan bismillaah, memanjangkan ar-rahmaan, dan memanjangkan ar-rahiim.",
         src="HR. BUKHARI NO. 5046", says="", dsize=38,
         virt=[("Dikatakan kepada ahli Al-Qur'an: bacalah, naiklah, dan bacalah dengan tartil sebagaimana engkau membacanya di dunia; kedudukanmu di akhir ayat yang engkau baca.", "HR. TIRMIDZI NO. 2914"),
               ("Ummu Salamah menyifati bacaan Nabi: dijelaskan huruf demi huruf.", "HR. TIRMIDZI NO. 2923")],
         when=[("SETIAP TILAWAH", "Perlahan dan jelas"),
               ("SHALAT MALAM", "Bacaan panjang penuh penghayatan"),
               ("SAAT MENGAJAR", "Contohkan tartil kepada anak")],
         points=["Allah memerintahkan membaca dengan tartil.",
                 "Bacaan Nabi panjang dan jelas.",
                 "Tartil membantu menghayati makna."],
         reflect="Apakah aku membaca Al-Qur'an untuk mengejar khatam, atau untuk memahaminya?",
         panel=(16, 34, 24, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SX0, SY0, SX1, SY1 = 90, 1000, W - 90, 1560
LABELS = ["bismillaah", "ar-rahmaan", "ar-rahiim"]


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), (26, 30, 28, 255))
    d = ImageDraw.Draw(c)
    # rangka instrumen
    d.rounded_rectangle((40, 900, W - 40, 1840), 36, fill=(52, 58, 54), outline=(90, 100, 92), width=4)
    d.rounded_rectangle((SX0 - 14, SY0 - 14, SX1 + 14, SY1 + 14), 30, fill=(6, 14, 10))
    # kenop
    for i, x in enumerate((200, 420, 660, 880)):
        d.ellipse((x - 46, 1640, x + 46, 1732), fill=(30, 34, 32), outline=(120, 130, 122), width=3)
        a = -0.8 + i * 0.5
        d.line([(x, 1686), (x + 36 * math.cos(a), 1686 + 36 * math.sin(a))], fill=(200, 210, 200), width=5)
        d.text((x, 1764), ["MADD", "TEMPO", "JELAS", "HATI"][i], font=font("sans", 20, 700), fill=(170, 180, 170), anchor="mm")
    _c["body"] = c
    g = layer(); dg = ImageDraw.Draw(g)
    for x in np.linspace(SX0, SX1, 11): dg.line([(x, SY0), (x, SY1)], fill=(60, 140, 80, 90), width=1)
    for y in np.linspace(SY0, SY1, 9): dg.line([(SX0, y), (SX1, y)], fill=(60, 140, 80, 90), width=1)
    dg.line([(SX0, (SY0 + SY1) / 2), (SX1, (SY0 + SY1) / 2)], fill=(80, 180, 100, 140), width=2)
    _c["grid"] = g
    # kilau kaca
    gl = Image.new("L", (W, H), 0); ImageDraw.Draw(gl).ellipse((SX0 - 200, SY0 - 300, SX1 - 200, SY0 + 200), fill=40)
    _c["glare"] = gl.filter(ImageFilter.GaussianBlur(60))
    return _c


def wave(xs, t):
    # tiga "kata" panjang: amplop lebar dengan getaran halus (madd)
    out = np.zeros_like(xs)
    L = 1.0 / 3
    for k in range(3):
        u = (xs - k * L) / L
        env = np.clip(np.sin(np.clip((u - 0.1) / 0.8, 0, 1) * math.pi), 0, 1) ** 1.2
        carrier = np.sin(xs * 120 + t * 2) * (0.8 + 0.2 * np.sin(xs * 9 + t * 0.7))
        out += env * carrier * (0.75 + 0.15 * k)
    return out


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["body"].copy()
    c.alpha_composite(A["grid"])
    # gelombang bergulir pelan; jejak memudar
    l = Image.new("L", (W, H), 0); d = ImageDraw.Draw(l)
    shift = (tt * 0.02) % 1
    xs = np.linspace(0, 1, 500)
    amp = (SY1 - SY0) * 0.36; mid = (SY0 + SY1) / 2
    for trail, a in ((0.0, 255),):
        ys = wave((xs + shift + trail) % 1, tt - trail * 50)
        pts = [(SX0 + x * (SX1 - SX0), mid - y * amp) for x, y in zip(xs, ys)]
        d.line(pts, fill=a, width=4)
    glow = Image.new("RGBA", (W, H), (120, 255, 150, 0)); glow.putalpha(l.filter(ImageFilter.GaussianBlur(10)))
    core = Image.new("RGBA", (W, H), (210, 255, 220, 0)); core.putalpha(l)
    c.alpha_composite(glow); c.alpha_composite(core)
    # label tiap segmen mengikuti gulungan
    d = ImageDraw.Draw(c)
    f = font("sans", 28, 700)
    for k, lab in enumerate(LABELS):
        x0 = ((k / 3 + 1 / 6) - shift) % 1
        X = SX0 + x0 * (SX1 - SX0)
        if SX0 + 80 < X < SX1 - 80:
            d.text((X, SY1 - 40), lab, font=f, fill=(150, 255, 170, 220), anchor="mm")
            d.line([(X - 60, SY1 - 70), (X + 60, SY1 - 70)], fill=(150, 255, 170, 160), width=2)
    d.text((SX0 + 20, SY0 + 26), "MADD · TARTIIL", font=font("sans", 22, 700), fill=(150, 255, 170, 200), anchor="lm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.82, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3260, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "sparkle"))


CAPTION = make_caption2(E, "📖", PH,
    "Dan bacalah Al-Qur'an dengan tartil.",
    "Allah Ta'ala berfirman: \"Wa rattilil qur'aana tartiilaa.\" (QS. Al-Muzzammil: 4). Anas radhiyallahu ‘anhu berkata tentang bacaan Nabi: \"Bacaan beliau panjang.\" (HR. Bukhari no. 5046)",
    "#tartil #tilawah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 326, "Membaca dengan", "Tartil", "kaanat maddaa", INK, ACC, 116, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
