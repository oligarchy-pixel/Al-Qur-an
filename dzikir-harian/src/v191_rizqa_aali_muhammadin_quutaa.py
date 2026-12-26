"""191 · Doa qana‘ah: “Allaahummaj‘al rizqa aali Muhammadin quutaa” (HR. Al-Bukhari no. 6460, Muslim no. 1055) & “Qad aflaha man aslama…” (HR. Muslim no. 1054). Gaya: lukisan alam benda bernuansa minyak — hidangan sederhana (kurma, roti, segelas air) di meja kayu, diterangi cahaya lilin yang makin hangat."""
from common import *
from rich import *

NAME = "191_rizqa_aali_muhammadin_quutaa"
INK = (250, 240, 222); ACC = (236, 180, 100); BG = (34, 24, 20)
PH = [("اللَّهُمَّ اجْعَلْ رِزْقَ آلِ مُحَمَّدٍ قُوتًا", "Allaahummaj‘al rizqa aali Muhammadin quutaa", "Ya Allah, jadikanlah rezeki keluarga Muhammad secukupnya", 90),
      ("قَدْ أَفْلَحَ مَنْ أَسْلَمَ وَرُزِقَ كَفَافًا", "Qad aflaha man aslama wa ruziqa kafaafaa", "Sungguh beruntung orang yang berislam dan diberi rezeki yang cukup", 88),
      ("وَقَنَّعَهُ اللَّهُ بِمَا آتَاهُ", "wa qanna‘ahullaahu bimaa aataah", "dan Allah menjadikannya merasa cukup dengan apa yang diberikan kepadanya", 100)]
REPS = 3
E = dict(no=191, title="Cukup Itu Kaya", sub="Doa qana‘ah dari Rasulullah",
         story=[("Rumah Rasulullah: dua bulan tanpa api dapur,", "makanan mereka hanya kurma dan air…"),
                ("Padahal beliau bisa meminta gunung menjadi emas,", "namun beliau memilih hidup secukupnya"),
                ("Beliau justru berdoa agar keluarganya", "diberi rezeki “quut” — sekadar cukup")],
         words=[("رِزْقَ", "rezeki"), ("قُوتًا", "secukupnya / sekadar hidup"), ("أَفْلَحَ", "beruntung"),
                ("كَفَافًا", "cukup, tidak berlebih"), ("قَنَّعَهُ", "menjadikannya merasa cukup")],
         points=["Qana‘ah: menerima pemberian Allah dengan lapang dada.",
                 "Kaya sejati adalah kaya hati, bukan banyaknya harta.",
                 "Tetap bekerja keras — qana‘ah bukan malas, tetapi tidak rakus."],
         msg=("Bukan banyaknya yang membahagiakan,", "tetapi hati yang merasa cukup"),
         dalil="Abu Hurairah radhiyallahu ‘anhu berkata: Rasulullah shallallahu ‘alaihi wa sallam berdoa: “Allaahummaj‘al rizqa aali Muhammadin quutaa.” (HR. Al-Bukhari 6460, Muslim 1055)\n\nRasulullah bersabda: “Sungguh beruntung orang yang berislam, diberi rezeki yang cukup, dan Allah menjadikannya merasa cukup dengan apa yang diberikan.” (HR. Muslim 1054)\n\n“Bukanlah kekayaan itu banyaknya harta, tetapi kekayaan adalah kaya hati.” (HR. Al-Bukhari 6446, Muslim 1051)",
         src="AL-BUKHARI 6460, 6446 · MUSLIM 1051, 1054, 1055", says="", panel=(26, 18, 14), dsize=35, dot_y=710)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.1) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
TY = 1430

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(191)
    n = value_noise(W, H, 120, 2, 1911)
    base = np.stack([40 + 20 * n, 28 + 14 * n, 22 + 10 * n], -1)
    bg = Image.fromarray(base.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # meja
    yy, xx = np.mgrid[TY:H, 0:W].astype(np.float32)
    nn = value_noise(W, H - TY, 70, 2, 1912)
    g = np.sin(xx * 0.004 + nn * 6 + yy * 0.001) * 0.5 + 0.5
    tab = np.stack([110 + 40 * g, 70 + 26 * g, 40 + 16 * g], -1) * (0.75 + 0.35 * nn[..., None])
    bg.paste(Image.fromarray(np.clip(tab, 0, 255).astype(np.uint8)), (0, TY))
    d.line([(0, TY), (W, TY)], fill=(150, 104, 64), width=4)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    # piring kurma
    ld.ellipse((150, TY + 30, 590, TY + 170), fill=(70, 50, 40)); ld.ellipse((160, TY + 20, 580, TY + 150), fill=(214, 196, 168))
    ld.ellipse((200, TY + 36, 540, TY + 134), fill=(196, 176, 146))
    for k in range(9):
        x = 250 + (k % 5) * 58 + (k // 5) * 26; y = TY + 70 + (k // 5) * 30 - (k % 2) * 6
        ld.ellipse((x - 30, y - 15, x + 30, y + 15), fill=(96, 40, 24)); ld.ellipse((x - 16, y - 10, x + 2, y - 4), fill=(160, 90, 60))
    # roti
    ld.ellipse((560, TY + 60, 800, TY + 150), fill=(60, 40, 26)); ld.ellipse((570, TY + 40, 790, TY + 132), fill=(206, 150, 86))
    ld.arc((600, TY + 52, 760, TY + 110), 200, 340, fill=(240, 196, 130), width=6)
    # gelas air
    ld.rounded_rectangle((820, TY - 110, 920, TY + 80), 18, fill=(170, 200, 210, 120), outline=(220, 236, 240, 200), width=4)
    ld.rectangle((826, TY - 40, 914, TY + 74), fill=(140, 180, 200, 120))
    ld.line([(840, TY - 100), (840, TY + 60)], fill=(255, 255, 255, 140), width=6)
    _c["food"] = lay.filter(ImageFilter.GaussianBlur(1.2)).crop((140, TY - 130, 940, TY + 180))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    warm = 0.4 + 0.6 * (1.0 if cov else P)
    fl = 1 + (0 if cov else 0.05 * math.sin(t * 9) + 0.03 * math.sin(t * 23))
    cx, cy = 120, TY - 200
    paste(c, radial_glow(int(620 * warm * fl), (255, 180, 90, int(120 * warm)), 1.3), cx, cy)
    paste(c, A["food"], 560, TY + 40, 1.0, 1.22)
    d = ImageDraw.Draw(c)
    # lilin
    d.rectangle((90, TY - 170, 150, TY + 20), fill=(236, 226, 206)); d.ellipse((90, TY - 182, 150, TY - 158), fill=(250, 240, 224))
    d.line([(120, TY - 172), (120, TY - 188)], fill=(40, 30, 20), width=3)
    paste(c, radial_glow(int(40 * fl), (255, 220, 140, 255), 2.2), 120, TY - 214)
    d.ellipse((110, TY - 240, 130, TY - 192), fill=(255, 236, 170))
    # bayang lembut makanan
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(0, 0, 0, int(140 * (1 - warm))))
    c.alpha_composite(sh)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (123.5, 0.3), (146.8, 0.25), (196, 0.08)), 0.011, (300, 3000, 0.003), 1913)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 1914 + i), st + 0.2, 0.07, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1990)
    return finish(x, s, SEQ, (1.6, 0.25))


CAPTION = make_caption(191, "Cukup Itu Kaya: Doa Qana'ah", "🍞", PH,
    "Ya Allah, jadikanlah rezeki keluarga Muhammad secukupnya. Sungguh beruntung orang yang berislam, diberi rezeki yang cukup, dan Allah menjadikannya merasa cukup dengan apa yang diberikan kepadanya.",
    "Rasulullah shallallahu 'alaihi wa sallam berdoa: \"Allaahummaj'al rizqa aali Muhammadin quutaa.\" (HR. Al-Bukhari no. 6460, Muslim no. 1055)\n\"Sungguh beruntung orang yang berislam, diberi rezeki yang cukup, dan Allah menjadikannya merasa cukup…\" (HR. Muslim no. 1054)\n\"Kekayaan adalah kaya hati.\" (HR. Al-Bukhari no. 6446, Muslim no. 1051)",
    E["words"], E["points"], "#qanaah #bersyukur #rezeki #hidupsederhana #kayahati")


def cover(im):
    std_cover(im, BG, 191, "Cukup", "Itu Kaya", "doa qana‘ah dari Rasulullah", INK, ACC, 130, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
