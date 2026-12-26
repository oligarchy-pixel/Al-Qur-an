"""208 · Doa “Allaahumma innii as-aluka fi‘lal khairaat, wa tarkal munkaraat, wa hubbal masaakiin…” (HR. Tirmidzi no. 3235, hasan shahih) — dari hadits mimpi Rasulullah.
Gaya: mosaik zellige — ubin-ubin berglasir zamrud, terakota, dan kunyit tersusun satu per satu membentuk hati besar seiring dzikir."""
from common import *
from rich2 import *

NAME = "208_doa_filal_khairaat_hubbal_masaakiin"
INK = (40, 44, 48); ACC = (176, 84, 52); BG = (240, 234, 222)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ فِعْلَ الْخَيْرَاتِ، وَتَرْكَ الْمُنْكَرَاتِ", "Allaahumma innii as-aluka fi‘lal khairaat, wa tarkal munkaraat", "Ya Allah, aku memohon kepada-Mu (taufik) mengerjakan kebaikan dan meninggalkan kemungkaran", 64),
      ("وَحُبَّ الْمَسَاكِينِ، وَأَنْ تَغْفِرَ لِي وَتَرْحَمَنِي", "wa hubbal masaakiin, wa an taghfira lii wa tarhamanii", "mencintai orang-orang miskin, serta agar Engkau mengampuni dan merahmatiku", 70),
      ("وَإِذَا أَرَدْتَ فِتْنَةَ قَوْمٍ فَتَوَفَّنِي غَيْرَ مَفْتُونٍ", "wa idzaa aradta fitnata qaumin fatawaffanii ghaira maftuun", "dan jika Engkau menghendaki fitnah pada suatu kaum, wafatkanlah aku tanpa terfitnah", 66),
      ("أَسْأَلُكَ حُبَّكَ وَحُبَّ مَنْ يُحِبُّكَ", "as-aluka hubbaka wa hubba man yuhibbuk", "aku memohon cinta-Mu dan cinta orang yang mencintai-Mu", 84),
      ("وَحُبَّ عَمَلٍ يُقَرِّبُ إِلَىٰ حُبِّكَ", "wa hubba ‘amalin yuqarribu ilaa hubbik", "dan cinta kepada amal yang mendekatkan kepada cinta-Mu", 84)]
REPS = 2
E = dict(no=208, title="Doa dari Mimpi Rasulullah", sub="“Ini benar, maka pelajarilah dan ajarkanlah”",
         story=[("Suatu pagi Rasulullah terlambat keluar untuk shalat Subuh,", "lalu bercerita kepada para sahabat…"),
                ("Dalam mimpinya, Allah mengajarkan kepada beliau", "sebuah doa yang indah dan menyeluruh"),
                ("Beliau berpesan: “Sesungguhnya ini benar,", "maka pelajarilah dan ajarkanlah.”")],
         words=[("فِعْلَ", "mengerjakan"), ("الْخَيْرَاتِ", "kebaikan-kebaikan"), ("الْمُنْكَرَاتِ", "kemungkaran"),
                ("الْمَسَاكِينِ", "orang miskin"), ("مَفْتُونٍ", "terfitnah"), ("يُقَرِّبُ", "mendekatkan")],
         tips=["Kebaikan apa yang bisa kulakukan hari ini?", "Siapa orang kecil yang bisa kubantu?"],
         msg=("Cinta kepada Allah tumbuh", "dari amal dan kasih kepada sesama"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam menceritakan mimpinya, lalu bersabda: Allah berfirman: “Wahai Muhammad, apabila engkau shalat, ucapkanlah: ‘Allaahumma innii as-aluka fi‘lal khairaat, wa tarkal munkaraat, wa hubbal masaakiin…’” Kemudian Rasulullah bersabda: “Sesungguhnya ini benar, maka pelajarilah dan ajarkanlah.”",
         src="HR. TIRMIDZI NO. 3235 · HASAN SHAHIH", says="", dsize=38,
         virt=[("Diajarkan Allah kepada Rasulullah, dan beliau menegaskan: “Ini benar.”", "HR. TIRMIDZI NO. 3235"),
               ("Rasulullah memerintahkan untuk mempelajari dan mengajarkannya.", "HR. TIRMIDZI NO. 3235")],
         when=[("DALAM SHALAT", "Sebagaimana perintah dalam hadits: “apabila engkau shalat”"),
               ("SEBELUM SALAM", "Sebagai doa di akhir tasyahud"),
               ("SAAT FITNAH", "Ketika zaman terasa penuh ujian")],
         points=["Kebaikan dan meninggalkan maksiat sama-sama butuh pertolongan Allah.",
                 "Mencintai orang miskin adalah jalan menuju rahmat.",
                 "Pelajari doa ini, lalu ajarkan kepada keluarga."],
         reflect="Kapan terakhir kali aku benar-benar mencintai dan menolong orang miskin?",
         panel=(244, 238, 228, 248), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
TS = 42; GX, GY = 540, 1250
PAL = [(30, 120, 110), (180, 80, 52), (214, 160, 60), (240, 236, 224), (40, 70, 110)]

_c = {}
_HM = Image.new("L", (W, H), 0)
ImageDraw.Draw(_HM).polygon([(540 + 29 * 16 * math.sin(a) ** 3, 1250 - 29 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) - 40)
                             for a in np.linspace(0, 2 * math.pi, 400)], fill=255)
_HA = np.asarray(_HM)


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (244, 238, 226)), (1, (226, 216, 200))])
    d = ImageDraw.Draw(bg)
    tiles = []
    rng = np.random.default_rng(208)
    for gy in range(-12, 12):
        for gx in range(-11, 12):
            cx, cy = GX + gx * TS, GY + gy * TS
            if 0 <= cy < H and _HA[int(cy), int(cx)] > 0:
                dist = math.hypot(gx, (gy + 2) * 1.1)
                ring = int(dist / 1.6)
                col = PAL[3] if (gx + gy) % 4 == 0 and ring % 2 == 0 else PAL[[0, 1, 2, 4][ring % 4]]
                tiles.append((dist + rng.uniform(0, 4), cx, cy, col))
    tiles.sort()
    _c["tiles"] = tiles
    _c["bg"] = bg
    sp = {}
    for col in PAL:
        im = Image.new("RGBA", (TS - 4, TS - 4), (0, 0, 0, 0)); td = ImageDraw.Draw(im)
        td.rounded_rectangle((0, 0, TS - 5, TS - 5), 5, fill=col)
        td.polygon([(4, 4), (TS - 12, 4), (4, TS - 12)], fill=tuple(min(255, int(v * 1.15 + 20)) for v in col))
        td.ellipse((8, 7, 15, 14), fill=(255, 255, 255, 140))
        sp[col] = im
    _c["sp"] = sp
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    tiles = A["tiles"]; n = len(tiles)
    shown = P * n
    for i, (_, cx, cy, col) in enumerate(tiles):
        q = clamp(shown - i * 1.0 + 1) if not cov else 1
        if q <= 0: break
        im = A["sp"][col]
        sc = 0.6 + 0.4 * back_out(clamp(q))
        paste(c, im, cx, cy - 20 * (1 - ease_out(q)), clamp(q * 1.5), sc)
    if P >= 0.999:
        paste(c, radial_glow(420, (255, 230, 170, 70), 2), GX, GY, 0.6 + 0.4 * math.sin(t * 1.2))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (146.8, 0.3), (220, 0.2), (293.7, 0.05)), 0.010, (400, 3000, 0.003), 2081)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("bead", 2082 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
        for k in range(3): place(s, sfx("tick", 2100 + i * 3 + k), st + 1.0 + k * 1.3, 0.025, (k - 1) * 0.4)
    rich_sfx2(s, T, E, 2140)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🧩", PH,
    "Ya Allah, aku memohon kepada-Mu (taufik) mengerjakan kebaikan, meninggalkan kemungkaran, mencintai orang-orang miskin, dan agar Engkau mengampuni dan merahmatiku. Jika Engkau menghendaki fitnah pada suatu kaum, wafatkanlah aku tanpa terfitnah. Aku memohon cinta-Mu, cinta orang yang mencintai-Mu, dan cinta kepada amal yang mendekatkan kepada cinta-Mu.",
    "Rasulullah shallallahu 'alaihi wa sallam menceritakan mimpinya: Allah berfirman, \"Wahai Muhammad, apabila engkau shalat, ucapkanlah: (doa ini).\" Kemudian Rasulullah bersabda: \"Sesungguhnya ini benar, maka pelajarilah dan ajarkanlah.\" (HR. Tirmidzi no. 3235, hasan shahih)",
    "#doakebaikan #cintaallah #doadalamshalat #fitnah #doarasulullah")


def cover(im):
    std_cover(im, BG, 208, "Doa dari", "Mimpi Rasulullah", "as-aluka fi‘lal khairaat wa tarkal munkaraat", INK, ACC, 120, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
