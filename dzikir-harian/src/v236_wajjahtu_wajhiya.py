"""236 · Doa iftitah Rasulullah: “Wajjahtu wajhiya lilladzii fatharas samaawaati wal ardha haniifan wa maa ana minal musyrikiin. Inna shalaatii wa nusukii wa mahyaaya wa mamaatii lillaahi rabbil ‘aalamiin…” (HR. Muslim no. 771).
Gaya: ladang bunga matahari ilustrasi flat pastel — kepala-kepala bunga yang tertunduk perlahan berpaling menghadap cahaya pagi, satu per satu."""
from common import *
from rich2 import *

NAME = "236_wajjahtu_wajhiya"
INK = (50, 44, 30); ACC = (210, 130, 30); BG = (250, 240, 214)
PH = [("وَجَّهْتُ وَجْهِيَ لِلَّذِي فَطَرَ السَّمَاوَاتِ وَالْأَرْضَ حَنِيفًا", "Wajjahtu wajhiya lilladzii fatharas samaawaati wal ardha haniifaa", "Aku hadapkan wajahku kepada (Allah) Yang menciptakan langit dan bumi, dengan lurus", 62),
      ("وَمَا أَنَا مِنَ الْمُشْرِكِينَ", "wa maa ana minal musyrikiin", "dan aku bukanlah termasuk orang-orang musyrik", 98),
      ("إِنَّ صَلَاتِي وَنُسُكِي وَمَحْيَايَ وَمَمَاتِي لِلَّهِ رَبِّ الْعَالَمِينَ", "inna shalaatii wa nusukii wa mahyaaya wa mamaatii lillaahi rabbil ‘aalamiin", "sesungguhnya shalatku, ibadahku, hidupku, dan matiku hanya untuk Allah, Rabb semesta alam", 58),
      ("لَا شَرِيكَ لَهُ وَبِذَلِكَ أُمِرْتُ وَأَنَا مِنَ الْمُسْلِمِينَ", "laa syariika lahu wa bidzaalika umirtu wa ana minal muslimiin", "tiada sekutu bagi-Nya; dengan itulah aku diperintah, dan aku termasuk orang-orang yang berserah diri", 64)]
REPS = 2
E = dict(no=236, title="Menghadapkan Wajah kepada-Nya", sub="Doa pembuka shalat Rasulullah",
         story=[("Setiap kali takbiratul ihram,", "Rasulullah membuka shalatnya dengan ikrar ini…"),
                ("Sebuah janji: wajahku, shalatku,", "hidup dan matiku, semuanya untuk Allah"),
                ("Seperti bunga yang berpaling ke arah cahaya,", "hati diajak menghadap hanya kepada-Nya")],
         words=[("وَجَّهْتُ", "aku hadapkan"), ("فَطَرَ", "menciptakan"), ("حَنِيفًا", "lurus, condong pada kebenaran"),
                ("نُسُكِي", "ibadahku"), ("مَحْيَايَ", "hidupku"), ("مَمَاتِي", "matiku")],
         tips=["Bukan hanya wajah yang menghadap, tapi hati", "Shalatku untuk Allah semata",
               "Hidup dan mati, semuanya milik-Nya", "Lurus, tanpa sekutu",
               "Perbarui ikrar setiap kali takbir", "Aku hamba yang berserah diri",
               "Tinggalkan dunia sejenak di belakangmu", "Menghadap cahaya, bayangan di belakang"],
         msg=("Ke mana pun hidup membawa,", "hadapkan wajahmu kepada Allah"),
         dalil="Dari ‘Ali bin Abi Thalib radhiyallahu ‘anhu: Apabila Rasulullah shallallahu ‘alaihi wa sallam berdiri untuk shalat, beliau membaca: “Wajjahtu wajhiya lilladzii fatharas samaawaati wal ardha haniifan wa maa ana minal musyrikiin. Inna shalaatii wa nusukii wa mahyaaya wa mamaatii lillaahi rabbil ‘aalamiin, laa syariika lahu wa bidzaalika umirtu wa ana minal muslimiin…”",
         src="HR. MUSLIM NO. 771", says="", dsize=36,
         virt=[("Katakanlah: Sesungguhnya shalatku, ibadahku, hidupku, dan matiku hanyalah untuk Allah.", "QS. AL-AN‘AM: 162"),
               ("Sesungguhnya aku menghadapkan wajahku kepada Yang menciptakan langit dan bumi.", "QS. AL-AN‘AM: 79")],
         when=[("DOA IFTITAH", "Setelah takbiratul ihram, sebelum Al-Fatihah"),
               ("SHALAT MALAM", "Rasulullah membacanya dalam qiyamul lail"),
               ("SAAT MEMBARUI NIAT", "Mengingat untuk siapa kita hidup")],
         points=["Shalat dimulai dengan ikrar tauhid.",
                 "Seluruh hidup, bukan hanya shalat, dipersembahkan untuk Allah.",
                 "Hanif: lurus dan condong kepada kebenaran."],
         reflect="Ke mana “wajah” hatiku paling sering menghadap di luar shalat?",
         panel=(252, 246, 228, 248), dot_y=790, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
SX, SY = 860, 920
FL = [(130, 1240, 0.75), (330, 1200, 0.7), (560, 1230, 0.75), (780, 1260, 0.7), (960, 1220, 0.72),
      (230, 1440, 0.95), (480, 1420, 1.0), (720, 1450, 0.95), (930, 1430, 0.9),
      (140, 1650, 1.05), (400, 1640, 1.1), (660, 1660, 1.05), (920, 1640, 1.05)]

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (252, 236, 200)), (0.55, (250, 216, 170)), (0.62, (220, 200, 140)), (1, (120, 150, 80))])
    d = ImageDraw.Draw(bg)
    for k, col in enumerate(((190, 190, 130), (160, 170, 100))):
        pts = [(x, 1150 + k * 40 - 40 * math.sin(x / 200 + k * 2)) for x in range(-20, W + 21, 20)]
        d.polygon(pts + [(W + 20, H), (-20, H)], fill=col)
    _c["bg"] = bg
    return _c


def flower(d, x, y, s, face, t, k):
    # face: 0 tertunduk (menghadap bawah-kiri), 1 menghadap matahari
    stem_top = (x + 10 * s * math.sin(t * 0.8 + k), y - 230 * s)
    d.line([(x, y + 300 * s), stem_top], fill=(80, 120, 60), width=int(12 * s))
    d.ellipse((x - 50 * s, y + 40 * s, x + 6 * s, y + 70 * s), fill=(100, 150, 70))
    d.ellipse((x - 6 * s, y + 110 * s, x + 56 * s, y + 140 * s), fill=(100, 150, 70))
    ang = math.atan2(SY - stem_top[1], SX - stem_top[0])
    droop = math.radians(110)
    a = droop + (ang - droop) * face
    cx = stem_top[0] + 24 * s * math.cos(a); cy = stem_top[1] + 24 * s * math.sin(a)
    sq = 0.35 + 0.65 * face   # pipih saat menunduk
    R = 56 * s
    for i in range(14):
        pa = 2 * math.pi * i / 14
        px, py = math.cos(pa) * R, math.sin(pa) * R
        rx, ry = px * sq * abs(math.cos(a - math.pi / 2)) + px * (1 - abs(math.cos(a - math.pi / 2))), py
        qx, qy = cx + rx * 1.0, cy + ry * (0.5 + 0.5 * face)
        d.ellipse((qx - 19 * s, qy - 19 * s, qx + 19 * s, qy + 19 * s), fill=mix((220, 170, 50), (250, 200, 50), face))
    rr = 34 * s
    d.ellipse((cx - rr * (0.5 + 0.5 * face), cy - rr * (0.5 + 0.5 * face), cx + rr * (0.5 + 0.5 * face), cy + rr * (0.5 + 0.5 * face)), fill=(110, 70, 30))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    paste(c, radial_glow(300, (255, 230, 160, 200), 1.6), SX, SY, 0.5 + 0.5 * P)
    d = ImageDraw.Draw(c)
    d.ellipse((SX - 70, SY - 70, SX + 70, SY + 70), fill=(255, 238, 190))
    for k in range(12):
        a = 2 * math.pi * k / 12 + t * 0.05
        d.line([(SX + 90 * math.cos(a), SY + 90 * math.sin(a)), (SX + 120 * math.cos(a), SY + 120 * math.sin(a))], fill=(250, 210, 140), width=5)
    order = sorted(range(len(FL)), key=lambda i: -FL[i][0])
    for rank, i in enumerate(order):
        pass
    for i, (x, y, s) in enumerate(FL):
        rank = order.index(i)
        f = ease(clamp(P * (len(FL) + 2) * 0.9 - rank))
        flower(d, x, y, s, f, t, i)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (293.7, 0.05)), 0.010, (2000, 6000, 0.002), 2361)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead" if i % 2 else "sparkle", 2362 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2390)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌻", PH,
    "Aku hadapkan wajahku kepada Allah Yang menciptakan langit dan bumi dengan lurus, dan aku bukanlah termasuk orang-orang musyrik. Sesungguhnya shalatku, ibadahku, hidupku, dan matiku hanya untuk Allah, Rabb semesta alam. Tiada sekutu bagi-Nya; dengan itulah aku diperintah, dan aku termasuk orang-orang yang berserah diri.",
    "Dari 'Ali bin Abi Thalib radhiyallahu 'anhu: Apabila Rasulullah shallallahu 'alaihi wa sallam berdiri untuk shalat, beliau membaca: \"Wajjahtu wajhiya lilladzii fatharas samaawaati wal ardha haniifan wa maa ana minal musyrikiin. Inna shalaatii wa nusukii wa mahyaaya wa mamaatii lillaahi rabbil 'aalamiin, laa syariika lahu wa bidzaalika umirtu wa ana minal muslimiin...\" (HR. Muslim no. 771)",
    "#doaiftitah #wajjahtu #shalat #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 236, "Menghadapkan", "Wajah kepada-Nya", "wajjahtu wajhiya lilladzii fatharas samaawaati", INK, ACC, 130, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
