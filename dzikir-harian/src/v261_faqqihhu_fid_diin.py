"""261 · Doa Rasulullah shallallahu ‘alaihi wa sallam untuk Ibnu ‘Abbas: “Allaahumma faqqihhu fid diin” (HR. Al-Bukhari no. 143) dan “Allaahumma ‘allimhul kitaab” (HR. Al-Bukhari no. 75) — doa terbaik untuk anak dan murid.
Gaya: perpustakaan kayu berperspektif satu titik — rak-rak buku tinggi menjulang, buku-buku menyala keemasan satu per satu, tangga kecil dan lampu baca hangat di ujung lorong."""
from rich3 import *

NAME = "261_faqqihhu_fid_diin"
INK = (246, 236, 214); ACC = (240, 190, 100); BG = (34, 22, 16)
PH = [("اللَّهُمَّ فَقِّهْهُ فِي الدِّينِ", "Allaahumma faqqihhu fid diin", "Ya Allah, pahamkanlah dia dalam urusan agama", 108),
      ("اللَّهُمَّ عَلِّمْهُ الْكِتَابَ", "Allaahumma ‘allimhul kitaab", "Ya Allah, ajarkanlah kepadanya Al-Kitab (Al-Qur’an)", 108)]
REPS = 7
E = dict(no=261, title="Doa untuk Si Kecil Penuntut Ilmu", sub="Doa Rasulullah untuk Ibnu ‘Abbas",
         story=[("Ibnu ‘Abbas kecil menyiapkan air wudhu", "untuk Rasulullah shallallahu ‘alaihi wa sallam tanpa diminta."),
                ("Rasulullah bertanya: “Siapa yang meletakkan ini?”", "Lalu beliau mendoakannya: “Ya Allah, pahamkanlah ia dalam agama.”"),
                ("Doa itu terkabul: Ibnu ‘Abbas menjadi", "“Turjumanul Qur’an”, penafsir Al-Qur’an umat ini.")],
         words=[("فَقِّهْهُ", "pahamkanlah dia"), ("الدِّينِ", "agama"), ("عَلِّمْهُ", "ajarkanlah kepadanya"),
                ("الْكِتَابَ", "Al-Kitab, Al-Qur’an"), ("اللَّهُمَّ", "Ya Allah")],
         tips=["Doakan anakmu dengan doa ini setiap hari", "Ganti “hu” dengan “hii” untuk anak perempuan",
               "Hargai kebaikan kecil anak dengan doa", "Doa orang tua untuk anak mustajab",
               "Ajak anak dekat dengan majelis ilmu", "Pemahaman agama adalah tanda kebaikan",
               "Doakan juga murid-murid dan adik-adikmu"],
         msg=("Doa yang tulus untuk seorang anak", "bisa menjadi cahaya bagi seluruh umat"),
         dalil="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma: Nabi shallallahu ‘alaihi wa sallam masuk ke tempat buang hajat, lalu aku meletakkan air wudhu untuk beliau. Beliau bertanya: “Siapa yang meletakkan ini?” Lalu diberitahukan kepada beliau, maka beliau berdoa: “Allaahumma faqqihhu fid diin.”",
         src="HR. AL-BUKHARI NO. 143 · NO. 75", says="", dsize=42,
         virt=[("Barang siapa yang Allah kehendaki kebaikan baginya, niscaya Allah pahamkan ia dalam urusan agama.", "HR. AL-BUKHARI NO. 71 · MUSLIM NO. 1037"),
               ("Tiga doa yang mustajab tanpa diragukan: … doa orang tua untuk anaknya.", "HR. AT-TIRMIDZI NO. 1905 (MAKNA)")],
         when=[("SAAT ANAK BERBUAT BAIK", "Membalas kebaikannya dengan doa"),
               ("SEBELUM ANAK BELAJAR", "Mendoakan pemahaman yang berkah"),
               ("UNTUK MURID & SANTRI", "Doa guru untuk anak didiknya")],
         points=["Fiqih dalam agama adalah pemahaman yang mendalam, bukan sekadar hafalan.",
                 "Rasulullah membalas inisiatif anak kecil dengan doa yang abadi.",
                 "Doa ini boleh dipanjatkan untuk anak, murid, atau diri sendiri."],
         reflect="Kapan terakhir kali aku mendoakan anak atau muridku dengan nama mereka?",
         panel=(30, 20, 14, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
VX, VY = W / 2, 1180  # titik hilang
_c = {}
rng = np.random.default_rng(2611)
BOOKS = []
for side in (-1, 1):
    for shelf in range(6):
        for j in range(14):
            BOOKS.append((side, shelf, j, rng.uniform(0.6, 1.0), tuple(int(v) for v in rng.choice([(120, 40, 36), (40, 70, 90), (70, 90, 50), (150, 110, 50), (90, 50, 80), (60, 40, 30)])), rng.random()))
ORDER = sorted(range(len(BOOKS)), key=lambda k: BOOKS[k][5])


def proj(side, z, yv):
    """z: 0 dekat..1 jauh; yv: -1 atas .. 1 bawah (pada bidang rak)"""
    s = 1 - 0.82 * z
    x = VX + side * 520 * s
    y = VY + yv * 560 * s
    return x, y


def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(bg)
    # lantai & langit-langit
    d.polygon([(0, H), (W, H), (VX + 94, VY + 100), (VX - 94, VY + 100)], fill=(90, 58, 36))
    for k in range(12):
        z = k / 12
        y = VY + 560 * (1 - 0.82 * z) * 1.0
        d.line([(VX - 520 * (1 - 0.82 * z), y), (VX + 520 * (1 - 0.82 * z), y)], fill=(76, 48, 30), width=2)
    d.polygon([(0, 700), (W, 700), (VX + 94, VY - 100), (VX - 94, VY - 100)], fill=(26, 16, 12))
    # dinding ujung
    d.rectangle((VX - 94, VY - 100, VX + 94, VY + 100), fill=(60, 40, 28))
    d.rounded_rectangle((VX - 40, VY - 70, VX + 40, VY + 40), 40, fill=(250, 220, 160))
    # rangka rak dua sisi
    for side in (-1, 1):
        x0, y0 = proj(side, 0, -1); x1, y1 = proj(side, 1, -1); x2, y2 = proj(side, 1, 1); x3, y3 = proj(side, 0, 1)
        d.polygon([(x0, 700 if side else y0), (x1, y1), (x2, y2), (x3, H)], fill=(70, 44, 28))
        for sh in range(7):
            yv = -1 + sh * 2 / 6
            a = proj(side, 0, yv); b = proj(side, 1, yv)
            d.line([a, b], fill=(110, 74, 44), width=6)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.7 if cov else prog(t, SEQ)
    paste(c, radial_glow(260, (255, 210, 140, 140), 1.6), VX, VY - 10, 0.6 + 0.4 * P)
    d = ImageDraw.Draw(c)
    nb = len(BOOKS)
    rank = {k: i for i, k in enumerate(ORDER)}
    glows = []
    for k, (side, shelf, j, hh, col, r) in enumerate(BOOKS):
        z0, z1 = j / 14, (j + 0.8) / 14
        yb = -1 + (shelf + 1) * 2 / 6 - 0.02
        yt = yb - (2 / 6) * 0.82 * hh
        p = [proj(side, z0, yb), proj(side, z1, yb), proj(side, z1, yt), proj(side, z0, yt)]
        lit = clamp(P * nb * 1.1 - rank[k] * 1.0)
        cc = mix(col, (250, 206, 120), 0.65 * lit)
        d.polygon(p, fill=cc, outline=(30, 20, 14))
        if 0 < lit < 1: glows.append(((p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2, lit))
    for gx, gy, l in glows[-6:]:
        paste(c, radial_glow(60, (255, 220, 150, 200), 1.6), gx, gy, 0.8 * (1 - abs(0.5 - l) * 2))
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2610, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("paper", "bead"))


CAPTION = make_caption2(E, "📚", PH,
    "Ya Allah, pahamkanlah dia dalam urusan agama. Ya Allah, ajarkanlah kepadanya Al-Kitab (Al-Qur'an).",
    "Dari Ibnu 'Abbas radhiyallahu 'anhuma: Nabi shallallahu 'alaihi wa sallam masuk ke tempat buang hajat, lalu aku meletakkan air wudhu untuk beliau. Beliau bertanya: \"Siapa yang meletakkan ini?\" Lalu diberitahukan kepada beliau, maka beliau berdoa: \"Allaahumma faqqihhu fid diin.\" (HR. Al-Bukhari no. 143). Dalam riwayat lain: \"Allaahumma 'allimhul kitaab.\" (HR. Al-Bukhari no. 75)",
    "#doauntukanak #ilmu #ibnuabbas #parenting #dzikirharian")


def cover(im):
    std_cover(im, BG, 261, "Doa untuk", "Si Kecil", "allaahumma faqqihhu fid diin", INK, ACC, 130, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
