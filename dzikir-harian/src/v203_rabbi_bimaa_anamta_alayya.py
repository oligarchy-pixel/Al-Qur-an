"""203 · Doa taubat & janji Nabi Musa: “Rabbi innii zhalamtu nafsii faghfir lii” — “Rabbi bimaa an‘amta ‘alayya falan akuuna zhahiiran lil mujrimiin” (QS. Al-Qashash: 16–17).
Gaya: papan catur isometrik dari marmer — satu bidak putih perlahan meninggalkan barisan bidak gelap menuju petak yang bercahaya."""
from common import *
from rich2 import *

NAME = "203_rabbi_bimaa_anamta_alayya"
INK = (40, 40, 50); ACC = (150, 100, 40); BG = (232, 228, 220)
PH = [("رَبِّ إِنِّي ظَلَمْتُ نَفْسِي فَاغْفِرْ لِي", "Rabbi innii zhalamtu nafsii faghfir lii", "Ya Rabbku, sungguh aku telah menzalimi diriku, maka ampunilah aku", 84),
      ("رَبِّ بِمَا أَنْعَمْتَ عَلَيَّ فَلَنْ أَكُونَ ظَهِيرًا لِلْمُجْرِمِينَ", "Rabbi bimaa an‘amta ‘alayya falan akuuna zhahiiran lil mujrimiin", "Ya Rabbku, demi nikmat yang Engkau anugerahkan kepadaku, aku tidak akan menjadi penolong bagi orang-orang yang berdosa", 56)]
REPS = 4
E = dict(no=203, title="Janji Setia Setelah Diampuni", sub="Taubat Nabi Musa ‘alaihissalam dan tekadnya",
         story=[("Di Mesir, Musa muda melihat dua orang berkelahi,", "lalu menolong kaumnya dengan satu pukulan…"),
                ("Tak disangka, pukulan itu menewaskan lawannya.", "Musa segera menyesal dan memohon ampun"),
                ("Allah mengampuninya. Musa pun berjanji:", "nikmat ini tak akan kugunakan untuk membela kezaliman")],
         words=[("ظَلَمْتُ", "aku menzalimi"), ("نَفْسِي", "diriku"), ("أَنْعَمْتَ", "Engkau beri nikmat"),
                ("ظَهِيرًا", "penolong, pendukung"), ("الْمُجْرِمِينَ", "orang-orang berdosa")],
         tips=["Akui kesalahan tanpa mencari alasan", "Ampunan adalah nikmat, jangan disia-siakan",
               "Kekuatanku amanah, bukan alat untuk menzalimi", "Tinggalkan lingkungan yang menyeret kepada dosa"],
         msg=("Taubat sejati tidak berhenti di lisan,", "ia berubah menjadi tekad dan sikap"),
         dalil="Allah Ta’ala berfirman: “Dia (Musa) berdoa: ‘Ya Rabbku, sungguh aku telah menzalimi diriku sendiri, maka ampunilah aku.’ Maka Dia mengampuninya. Sungguh, Allah Dialah Yang Maha Pengampun, Maha Penyayang. Dia (Musa) berkata: ‘Ya Rabbku, demi nikmat yang telah Engkau anugerahkan kepadaku, aku sekali-kali tidak akan menjadi penolong bagi orang-orang yang berdosa.’”",
         src="QS. AL-QASHASH: 16–17", says="", dsize=38,
         virt=[("Langsung diampuni: “Maka Dia mengampuninya.”", "QS. AL-QASHASH: 16"),
               ("Mengajarkan syukur dengan perbuatan: tidak membantu kezaliman.", "TAFSIR IBNU KATSIR")],
         when=[("SETELAH KHILAF", "Segera, tanpa menunda taubat"),
               ("SAAT DIAJAK ZALIM", "Teguhkan diri dengan janji Nabi Musa"),
               ("SETELAH NIKMAT", "Saat diberi jabatan, kekuatan, atau kemampuan")],
         points=["Bersegera mengakui kesalahan di hadapan Allah.",
                 "Syukur atas nikmat: tidak memakainya untuk maksiat.",
                 "Menjauhi peran sekecil apa pun dalam kezaliman."],
         reflect="Nikmat apa yang Allah beri padaku yang mungkin pernah kupakai untuk keburukan?",
         panel=(240, 236, 228, 248), dot_y=770, tip_y=1760, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
OX, OY, TW, TH = 540, 990, 76, 38


def iso(i, j):
    return OX + (i - j) * TW, OY + (i + j) * TH


_c = {}
def pawn(col, s=1.0):
    w, h = int(90 * s), int(150 * s)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dk = tuple(int(v * 0.7) for v in col)
    d.ellipse((w * 0.1, h * 0.8, w * 0.9, h * 0.98), fill=dk)
    d.polygon([(w * 0.22, h * 0.86), (w * 0.78, h * 0.86), (w * 0.62, h * 0.42), (w * 0.38, h * 0.42)], fill=col)
    d.ellipse((w * 0.26, h * 0.38, w * 0.74, h * 0.48), fill=dk)
    sp = sphere(int(w * 0.24), col, gloss=30)
    im.alpha_composite(sp, (int(w / 2 - sp.width / 2), int(h * 0.12)))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (236, 232, 224)), (1, (210, 204, 196))])
    d = ImageDraw.Draw(bg)
    # sisi papan
    l, b, r = iso(0, 8), iso(8, 8), iso(8, 0)
    d.polygon([l, b, r, (r[0], r[1] + 40), (b[0], b[1] + 40), (l[0], l[1] + 40)], fill=(110, 84, 66))
    for i in range(8):
        for j in range(8):
            pts = [iso(i, j), iso(i + 1, j), iso(i + 1, j + 1), iso(i, j + 1)]
            d.polygon(pts, fill=(238, 230, 214) if (i + j) % 2 == 0 else (120, 100, 90))
    _c["bg"] = bg
    _c["w"] = pawn((240, 236, 226)); _c["k"] = pawn((60, 52, 62))
    return _c


DARK = [(1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3)]
GOAL = (6.5, 6.5)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    m = 0.85 if cov else ease(P)
    # petak cahaya tujuan
    gx, gy = iso(*GOAL)
    paste(c, radial_glow(200, (255, 230, 150, int(90 + 120 * m)), 2), gx, gy, 0.4 + 0.6 * m)
    # posisi bidak putih
    si, sj = 2.5, 2.5
    wi = si + (GOAL[0] - si) * m; wj = sj + (GOAL[1] - sj) * m
    hop = abs(math.sin(m * math.pi * 6)) * 18 * (0 if m >= 1 else 1)
    pieces = [(i + 0.5, j + 0.5, "k") for i, j in DARK] + [(wi, wj, "w")]
    pieces.sort(key=lambda p: p[0] + p[1])
    for i, j, kd in pieces:
        x, y = iso(i, j)
        im = A[kd]
        if kd == "w":
            paste(c, radial_glow(70, (255, 240, 200, 120), 2), x, y - 50, 0.4 + 0.6 * m)
            paste(c, im, x, y - im.height / 2 + 10 - hop)
        else:
            paste(c, im, x, y - im.height / 2 + 10, 1 - 0.35 * m)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (207.7, 0.06)), 0.011, (250, 2000, 0.004), 2031)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 2032 + i), st + 0.2, 0.07, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2050)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "♟️", PH,
    "Ya Rabbku, sungguh aku telah menzalimi diriku, maka ampunilah aku. Ya Rabbku, demi nikmat yang Engkau anugerahkan kepadaku, aku tidak akan menjadi penolong bagi orang-orang yang berdosa.",
    "Allah Ta'ala berfirman: \"Dia (Musa) berdoa: 'Ya Rabbku, sungguh aku telah menzalimi diriku sendiri, maka ampunilah aku.' Maka Dia mengampuninya. Sungguh, Allah Dialah Yang Maha Pengampun, Maha Penyayang. Dia (Musa) berkata: 'Ya Rabbku, demi nikmat yang telah Engkau anugerahkan kepadaku, aku sekali-kali tidak akan menjadi penolong bagi orang-orang yang berdosa.'\" (QS. Al-Qashash: 16–17)",
    "#doanabimusa #taubat #doaquran #istiqamah #alqashash")


def cover(im):
    std_cover(im, BG, 203, "Janji Setia", "Setelah Diampuni", "rabbi bimaa an‘amta ‘alayya", INK, ACC, 120, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
