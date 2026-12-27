"""237 · Doa Rasulullah memohon perlindungan dari fitnah kaya dan fitnah miskin: “Allaahumma innii a‘uudzu bika min fitnatin naar… wa min syarri fitnatil ghinaa, wa a‘uudzu bika min fitnatil faqr” (HR. Al-Bukhari no. 6368, Muslim no. 589).
Gaya: timbangan kuningan klasik di atas kain beludru biru tua — piringan kiri koin emas, piringan kanan mangkuk kosong; timbangan berayun lalu seimbang di tengah, hati di poros."""
from common import *
from rich2 import *

NAME = "237_fitnatil_ghinaa_wa_fitnatil_faqr"
INK = (240, 232, 214); ACC = (220, 180, 90); BG = (18, 26, 52)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ شَرِّ فِتْنَةِ الْغِنَى", "Allaahumma innii a‘uudzu bika min syarri fitnatil ghinaa", "Ya Allah, aku berlindung kepada-Mu dari keburukan fitnah kekayaan", 70),
      ("وَأَعُوذُ بِكَ مِنْ فِتْنَةِ الْفَقْرِ", "wa a‘uudzu bika min fitnatil faqr", "dan aku berlindung kepada-Mu dari fitnah kemiskinan", 96)]
REPS = 5
E = dict(no=237, title="Ujian di Dua Sisi Timbangan", sub="Berlindung dari fitnah kaya dan fitnah miskin",
         story=[("Kekayaan bisa membuat lalai dan sombong.", "Kemiskinan bisa membuat putus asa dan gelap mata…"),
                ("Rasulullah berlindung dari keduanya,", "dalam doa panjang yang beliau baca"),
                ("Yang diminta bukan kaya atau miskin,", "melainkan hati yang selamat di keduanya")],
         words=[("أَعُوذُ", "aku berlindung"), ("شَرِّ", "keburukan"), ("فِتْنَةِ", "fitnah, ujian"),
                ("الْغِنَى", "kekayaan"), ("الْفَقْرِ", "kemiskinan")],
         tips=["Kaya adalah ujian syukur", "Miskin adalah ujian sabar",
               "Harta di tangan, bukan di hati", "Kekurangan tak boleh menjauhkan dari Allah",
               "Kaya yang sejati adalah kaya jiwa", "Seimbangkan dengan qana‘ah"],
         msg=("Bukan banyak atau sedikitnya harta,", "tetapi selamatnya hati di antara keduanya"),
         dalil="Dari ‘Aisyah radhiyallahu ‘anha, bahwa Nabi shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma innii a‘uudzu bika min fitnatin naari wa ‘adzaabin naar, wa fitnatil qabri wa ‘adzaabil qabr, wa syarri fitnatil ghinaa wa syarri fitnatil faqr…”",
         src="HR. AL-BUKHARI NO. 6368 · MUSLIM NO. 589", says="", dsize=38,
         virt=[("Bukanlah kekayaan itu banyaknya harta, tetapi kekayaan adalah kaya jiwa.", "HR. AL-BUKHARI NO. 6446"),
               ("Sesungguhnya setiap umat memiliki fitnah, dan fitnah umatku adalah harta.", "HR. AT-TIRMIDZI NO. 2336")],
         when=[("SAAT DILAPANGKAN", "Agar rezeki tidak melalaikan"),
               ("SAAT DISEMPITKAN", "Agar kesulitan tidak menggoyahkan iman"),
               ("DALAM DOA HARIAN", "Rasulullah biasa membacanya")],
         points=["Kaya dan miskin sama-sama ujian dari Allah.",
                 "Syukur saat lapang, sabar saat sempit.",
                 "Kaya hati lebih berharga daripada kaya harta."],
         reflect="Di sisi timbangan mana aku berada sekarang, dan ujian apa yang sedang kuhadapi?",
         panel=(22, 32, 62, 244), dot_y=650, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
PX, PY = 540, 1080
ARM = 330

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (14, 20, 44)), (0.6, (24, 34, 66)), (1, (10, 16, 36))])
    d = ImageDraw.Draw(bg)
    for k in range(9):
        x = 60 + k * 120
        d.line([(x, 1700), (x + 60, H)], fill=(30, 42, 80), width=40)
    d.rectangle((0, 1700, W, 1712), fill=(40, 54, 96))
    # tiang
    d.polygon([(PX - 130, 1690), (PX + 130, 1690), (PX + 80, 1640), (PX - 80, 1640)], fill=(170, 130, 60))
    d.rectangle((PX - 14, PY, PX + 14, 1645), fill=(190, 150, 70))
    d.rectangle((PX - 6, PY, PX + 2, 1645), fill=(230, 200, 120))
    _c["bg"] = bg
    return _c


def pan(d, x, y, kind, t):
    d.line([(x, y), (x - 110, y + 230)], fill=(200, 160, 80), width=3)
    d.line([(x, y), (x + 110, y + 230)], fill=(200, 160, 80), width=3)
    d.chord((x - 140, y + 200, x + 140, y + 270), 0, 180, fill=(190, 150, 70))
    d.ellipse((x - 140, y + 220, x + 140, y + 250), fill=(220, 186, 100))
    if kind == 0:
        for k in range(9):
            cx = x - 70 + (k % 5) * 34 + (k // 5) * 17; cy = y + 222 - (k // 5) * 16
            d.ellipse((cx - 22, cy - 9, cx + 22, cy + 9), fill=(250, 210, 90), outline=(180, 130, 40))
    else:
        d.chord((x - 70, y + 170, x + 70, y + 250), 0, 180, fill=(160, 110, 80))
        d.ellipse((x - 70, y + 196, x + 70, y + 224), fill=(110, 70, 50))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    # ayunan meredam
    amp = 0.24 * (1 - ease(P)) + 0.01
    ang = amp * math.sin(t * 0.9)
    lx, ly = PX - ARM * math.cos(ang), PY - ARM * math.sin(ang)
    rx, ry = PX + ARM * math.cos(ang), PY + ARM * math.sin(ang)
    d = ImageDraw.Draw(c)
    d.line([(lx, ly), (rx, ry)], fill=(200, 160, 80), width=14)
    d.line([(lx, ly - 4), (rx, ry - 4)], fill=(236, 206, 130), width=4)
    pan(d, lx, ly, 0, t); pan(d, rx, ry, 1, t)
    # hati di poros
    hs = 34 + 6 * math.sin(t * 2) * P
    paste(c, radial_glow(120, (255, 200, 120, 180), 1.6), PX, PY - 40, 0.3 + 0.7 * P)
    d = ImageDraw.Draw(c)
    hx, hy = PX, PY - 40
    d.ellipse((hx - hs, hy - hs * 0.9, hx, hy + hs * 0.1), fill=(230, 90, 90))
    d.ellipse((hx, hy - hs * 0.9, hx + hs, hy + hs * 0.1), fill=(230, 90, 90))
    d.polygon([(hx - hs * 0.97, hy - hs * 0.3), (hx + hs * 0.97, hy - hs * 0.3), (hx, hy + hs * 1.0)], fill=(230, 90, 90))
    # jarum penunjuk
    d.line([(PX, PY), (PX + 180 * math.sin(ang), PY - 180 * math.cos(ang) + 40)], fill=(236, 206, 130), width=5)
    tf = font("sans", 26, 700)
    for txt, x in (("KAYA", lx), ("MISKIN", rx)):
        tw = d.textlength(txt, font=tf); d.text((x - tw / 2, 1590), txt, font=tf, fill=(200, 190, 170))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (800, 3000, 0.003), 2371)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick" if i % 2 else "bead", 2372 + i), st + 0.3, 0.05, (-1) ** i * 0.4)
    rich_sfx2(s, T, E, 2400)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "⚖️", PH,
    "Ya Allah, aku berlindung kepada-Mu dari keburukan fitnah kekayaan, dan aku berlindung kepada-Mu dari fitnah kemiskinan.",
    "Dari 'Aisyah radhiyallahu 'anha, bahwa Nabi shallallahu 'alaihi wa sallam biasa berdoa: \"Allaahumma innii a'uudzu bika min fitnatin naari wa 'adzaabin naar, wa fitnatil qabri wa 'adzaabil qabr, wa syarri fitnatil ghinaa wa syarri fitnatil faqr...\" (HR. Al-Bukhari no. 6368, Muslim no. 589)",
    "#doanabi #fitnahharta #qanaah #syukurdansabar #dzikirharian")


def cover(im):
    std_cover(im, BG, 237, "Ujian di Dua", "Sisi Timbangan", "min syarri fitnatil ghinaa wa fitnatil faqr", INK, ACC, 130, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
