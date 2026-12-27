"""239 · Doa Ibnu ‘Abbas yang diriwayatkan dari Rasulullah: “Allaahumma qanni‘nii bimaa razaqtanii, wa baarik lii fiihi, wakhluf ‘alaa kulli ghaa-ibatin lii bikhair” (HR. Al-Hakim no. 1878; dishahihkan Al-Hakim, disepakati Adz-Dzahabi).
Gaya: dapur mungil bergaya pixel art hangat — semangkuk sup sederhana di meja, uap mengepul, kucing tidur, jendela hujan; lampu-lampu kecil menyala satu per satu: cukup, berkah, dan pengganti yang lebih baik."""
from common import *
from rich2 import *

NAME = "239_qanninii_bimaa_razaqtanii"
INK = (60, 40, 30); ACC = (210, 110, 60); BG = (250, 232, 200)
PH = [("اللَّهُمَّ قَنِّعْنِي بِمَا رَزَقْتَنِي", "Allaahumma qanni‘nii bimaa razaqtanii", "Ya Allah, jadikanlah aku merasa cukup dengan apa yang Engkau rezekikan kepadaku", 100),
      ("وَبَارِكْ لِي فِيهِ", "wa baarik lii fiih", "dan berkahilah aku di dalamnya", 120),
      ("وَاخْلُفْ عَلَى كُلِّ غَائِبَةٍ لِي بِخَيْرٍ", "wakhluf ‘alaa kulli ghaa-ibatin lii bikhair", "dan gantilah setiap yang hilang dariku dengan kebaikan", 92)]
REPS = 4
E = dict(no=239, title="Cukup, Berkah, dan Ganti yang Baik", sub="Doa qana‘ah dari Ibnu ‘Abbas",
         story=[("Semangkuk sup sederhana di malam hujan.", "Tidak mewah, tetapi hangat dan cukup…"),
                ("Ibnu ‘Abbas biasa berdoa memohon tiga hal:", "rasa cukup, keberkahan, dan pengganti yang baik"),
                ("Karena yang membuat hidup lapang", "bukan banyaknya, tetapi cukupnya")],
         words=[("قَنِّعْنِي", "jadikan aku merasa cukup"), ("رَزَقْتَنِي", "Engkau beri rezeki"), ("بَارِكْ", "berkahilah"),
                ("اخْلُفْ", "gantilah"), ("غَائِبَةٍ", "yang hilang, yang jauh"), ("بِخَيْرٍ", "dengan kebaikan")],
         tips=["Cukup itu nikmat yang mahal", "Yang sedikit tapi berkah lebih baik",
               "Setiap yang hilang, Allah gantikan", "Bandingkan dengan yang di bawah, bukan di atas",
               "Syukuri isi mangkuk hari ini", "Qana‘ah adalah kekayaan yang tak habis"],
         msg=("Bahagia bukan saat memiliki banyak,", "tetapi saat merasa cukup"),
         dalil="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma, bahwa ia biasa berdoa: “Allaahumma qanni‘nii bimaa razaqtanii, wa baarik lii fiihi, wakhluf ‘alaa kulli ghaa-ibatin lii bikhair (Ya Allah, jadikanlah aku merasa cukup dengan rezeki yang Engkau berikan, berkahilah aku di dalamnya, dan gantilah setiap yang hilang dariku dengan kebaikan).”",
         src="HR. AL-HAKIM NO. 1878", says="", dsize=38,
         virt=[("Sungguh beruntung orang yang masuk Islam, diberi rezeki yang cukup, dan Allah menjadikannya qana‘ah.", "HR. MUSLIM NO. 1054"),
               ("Lihatlah orang yang di bawahmu, jangan melihat yang di atasmu; itu lebih layak agar kamu tidak meremehkan nikmat Allah.", "HR. MUSLIM NO. 2963")],
         when=[("SAAT MAKAN", "Mensyukuri hidangan yang ada"),
               ("SAAT KEHILANGAN", "Memohon ganti yang lebih baik"),
               ("SAAT IRI MELIHAT ORANG", "Menenangkan hati dengan qana‘ah")],
         points=["Qana‘ah adalah ridha dengan pembagian Allah.",
                 "Berkah membuat yang sedikit menjadi cukup.",
                 "Kehilangan adalah peluang mendapat ganti yang lebih baik."],
         reflect="Nikmat sederhana apa hari ini yang sebenarnya sudah lebih dari cukup?",
         panel=(252, 240, 220, 248), dot_y=660, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
PX = 12   # ukuran piksel

_c = {}
def R(d, x, y, w, h, col):
    d.rectangle((x * PX, y * PX, (x + w) * PX - 1, (y + h) * PX - 1), fill=col)


def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(bg)
    # dinding & lantai (grid 90 x 160)
    R(d, 0, 66, 90, 70, (236, 200, 160))
    for k in range(0, 90, 6): R(d, k, 66, 1, 70, (226, 188, 148))
    R(d, 0, 136, 90, 24, (150, 100, 70))
    for k in range(0, 90, 10): R(d, k, 136, 1, 24, (130, 86, 60))
    # jendela
    R(d, 31, 84, 28, 20, (110, 80, 60)); R(d, 33, 86, 24, 16, (60, 80, 120))
    R(d, 44, 86, 2, 16, (110, 80, 60)); R(d, 33, 93, 24, 2, (110, 80, 60))
    # rak
    R(d, 64, 104, 22, 2, (120, 80, 56))
    for k, col in enumerate(((200, 80, 60), (230, 180, 70), (90, 140, 100))):
        R(d, 66 + k * 7, 98, 5, 6, col)
    R(d, 4, 104, 22, 2, (120, 80, 56))
    for k, col in enumerate(((220, 220, 210), (200, 120, 80), (230, 180, 70))):
        R(d, 6 + k * 7, 99, 5, 5, col)
    # meja
    R(d, 14, 116, 62, 4, (140, 90, 60)); R(d, 18, 120, 4, 16, (120, 76, 50)); R(d, 68, 120, 4, 16, (120, 76, 50))
    # mangkuk
    R(d, 36, 108, 18, 2, (250, 240, 220)); R(d, 37, 110, 16, 3, (240, 230, 210)); R(d, 39, 113, 12, 2, (230, 220, 200))
    R(d, 38, 107, 14, 1, (210, 140, 70))
    # roti
    R(d, 58, 110, 10, 5, (210, 150, 80)); R(d, 59, 109, 8, 1, (230, 180, 110))
    # kucing tidur
    R(d, 20, 130, 12, 5, (90, 90, 100)); R(d, 30, 128, 5, 4, (90, 90, 100)); R(d, 30, 127, 1, 1, (90, 90, 100)); R(d, 34, 127, 1, 1, (90, 90, 100))
    R(d, 17, 133, 4, 2, (90, 90, 100))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    g = [0.0, 0.0, 0.0]
    for i, (s, e, _) in enumerate(SEQ): g[i % 3] += clamp((t - s) / (e - s)) / REPS
    if cov: g = [1, 1, 1]
    # hujan di jendela (sedikit, lambat)
    for k in range(8):
        x = 34 + (k * 3) % 23; y = 86 + int((t * 6 + k * 5) % 15)
        R(d, x, y, 1, 2, (150, 170, 210))
    # uap
    for k in range(3):
        ph = (t * 0.25 + k / 3) % 1
        x = 42 + k * 3 + int(2 * math.sin(t + k)); y = 106 - int(ph * 12)
        if ph < 0.85: R(d, x, y, 1, 2, (255, 255, 255))
    # tiga lampu gantung menyala bergiliran
    labs = ["CUKUP", "BERKAH", "GANTI YANG BAIK"]
    tf = font("mono", 24, 700)
    for k in range(3):
        x = 12 + k * 31
        R(d, x + 2, 66, 1, 6, (90, 70, 50))
        q = min(1, g[k])
        col = mix((120, 110, 100), (255, 214, 120), q)
        R(d, x, 72, 5, 3, col); R(d, x + 1, 75, 3, 1, col)
        if q > 0:
            paste(c, radial_glow(70, (255, 210, 120, 160), 1.6), (x + 2.5) * PX, 74 * PX, q * (0.85 + 0.15 * math.sin(t * 2 + k)))
            d = ImageDraw.Draw(c)
        # meter
        R(d, x - 4, 78, 13, 2, (200, 170, 140)); (int(13 * q) > 0) and R(d, x - 4, 78, int(13 * q), 2, (210, 110, 60))
        tw = d.textlength(labs[k], font=tf); d.text(((x + 2.5) * PX - tw / 2, 80 * PX), labs[k], font=tf, fill=INK)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (1200, 5000, 0.004), 2391)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pop" if i % 3 else "tick", 2392 + i), st + 0.3, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2420)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🍲", PH,
    "Ya Allah, jadikanlah aku merasa cukup dengan apa yang Engkau rezekikan kepadaku, berkahilah aku di dalamnya, dan gantilah setiap yang hilang dariku dengan kebaikan.",
    "Dari Ibnu 'Abbas radhiyallahu 'anhuma, bahwa ia biasa berdoa: \"Allaahumma qanni'nii bimaa razaqtanii, wa baarik lii fiihi, wakhluf 'alaa kulli ghaa-ibatin lii bikhair.\" (HR. Al-Hakim no. 1878)",
    "#qanaah #doarezeki #berkah #syukur #dzikirharian")


def cover(im):
    std_cover(im, BG, 239, "Cukup, Berkah,", "dan Ganti yang Baik", "allaahumma qanni‘nii bimaa razaqtanii", INK, ACC, 122, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
