"""384 · Allah malu menolak tangan yang menengadah — “Inna rabbakum tabaaraka wa ta‘aalaa hayiyyun kariim, yastahyii min ‘abdihi idzaa rafa‘a yadaihi ilaihi an yarudda humaa shifran” (HR. Abu Dawud no. 1488; Tirmidzi no. 3556).
Gaya: lukisan miniatur Persia — taman berdinding dengan pohon cemara, bunga, dan kolam bersudut; warna datar lapis lazuli, emas, dan merah karmin dengan bingkai ornamen; dua cawan kosong di tepi kolam menengadah ke langit, lalu hujan emas turun dan mengisi keduanya hingga melimpah. Tanpa sosok manusia."""
from rich3 import *

NAME = "384_inna_rabbakum_hayiyyun"
INK = (60, 30, 30); ACC = (40, 70, 150); BG = (244, 232, 204)
PH = [("إِنَّ رَبَّكُمْ حَيِيٌّ كَرِيمٌ", "Inna rabbakum hayiyyun kariim", "Sesungguhnya Tuhan kalian Maha Pemalu lagi Maha Pemurah", 112)]
REPS = 13
E = dict(no=384, title="Allah Malu Menolak Doa", sub="Tangan yang menengadah tak kembali hampa",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: sesungguhnya Tuhan kalian Maha Pemalu lagi Maha Pemurah.", ""),
                ("Allah malu kepada hamba-Nya yang mengangkat kedua tangan kepada-Nya", "untuk mengembalikannya dalam keadaan kosong."),
                ("Doa yang dikabulkan bisa disegerakan, disimpan untuk akhirat,", "atau dijadikan penolak keburukan yang setara.")],
         words=[("رَبَّكُمْ", "Tuhan kalian"), ("حَيِيٌّ", "Maha Pemalu"), ("كَرِيمٌ", "Maha Pemurah"),
                ("رَفَعَ يَدَيْهِ", "mengangkat kedua tangannya"), ("صِفْرًا", "kosong")],
         tips=["Angkat kedua tangan saat berdoa", "Awali dengan pujian dan shalawat",
               "Yakin doa akan dikabulkan", "Jangan tergesa-gesa minta hasil",
               "Berdoa di waktu mustajab", "Makan dari yang halal"],
         msg=("Cawan yang menengadah", "tak pernah kembali kosong"),
         dalil="Allah Ta'ala berfirman: “Dan apabila hamba-hamba-Ku bertanya kepadamu tentang Aku, maka sesungguhnya Aku dekat. Aku mengabulkan permohonan orang yang berdoa apabila dia berdoa kepada-Ku.”",
         src="QS. AL-BAQARAH: 186", says="", dsize=40,
         virt=[("Tidaklah seorang muslim berdoa dengan doa yang tidak mengandung dosa dan memutus silaturahim, melainkan Allah beri salah satu dari tiga: disegerakan, disimpan untuk akhirat, atau dihindarkan dari keburukan.", "HR. AHMAD NO. 11133"),
               ("Doa kalian akan dikabulkan selama tidak tergesa-gesa dengan berkata: aku sudah berdoa tetapi belum dikabulkan.", "HR. BUKHARI NO. 6340")],
         when=[("SEPERTIGA MALAM", "Waktu turunnya rahmat"),
               ("ANTARA ADZAN-IQAMAH", "Doa tak ditolak"),
               ("SAAT SUJUD", "Paling dekat")],
         points=["Allah malu menolak tangan yang menengadah.",
                 "Setiap doa pasti berbuah kebaikan.",
                 "Jangan tergesa-gesa dalam berdoa."],
         reflect="Doa apa yang sudah lama kuhentikan karena merasa belum dikabulkan?",
         panel=(248, 240, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GOLD = (214, 170, 70); LAPIS = (40, 70, 150); CARM = (170, 40, 50)
CUPS = [(380, 1500), (700, 1500)]


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # bingkai ornamen
    d.rectangle((40, 930, W - 40, 1700), fill=GOLD)
    d.rectangle((54, 944, W - 54, 1686), fill=CARM)
    d.rectangle((70, 960, W - 70, 1670), fill=(230, 220, 190))
    for x in range(60, W - 40, 40):
        d.ellipse((x - 5, 932, x + 5, 942), fill=CARM); d.ellipse((x - 5, 1688, x + 5, 1698), fill=CARM)
    # langit
    d.rectangle((70, 960, W - 70, 1210), fill=(60, 100, 170))
    d.ellipse((780, 990, 860, 1070), fill=(240, 220, 150))
    # dinding taman
    d.rectangle((70, 1180, W - 70, 1240), fill=(220, 180, 140))
    for x in range(80, W - 70, 60):
        d.rectangle((x, 1166, x + 30, 1182), fill=(220, 180, 140))
    # rumput
    d.rectangle((70, 1240, W - 70, 1670), fill=(80, 130, 80))
    for k in range(60):
        x = 90 + (k * 157) % 900; y = 1260 + (k * 89) % 390
        col = [(240, 200, 80), (230, 90, 90), (250, 250, 240)][k % 3]
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col)
        d.line([(x, y + 6), (x, y + 16)], fill=(40, 90, 50), width=2)
    # cemara
    for x in (140, 940):
        d.polygon([(x, 1000), (x - 46, 1240), (x + 46, 1240)], fill=(30, 80, 60))
        d.line([(x, 1040), (x, 1230)], fill=(20, 60, 40), width=2)
    # kolam bersudut
    d.polygon([(260, 1330), (820, 1330), (880, 1420), (200, 1420)], fill=LAPIS, outline=GOLD)
    for k in range(6):
        d.line([(280 + k * 100, 1350), (320 + k * 100, 1350)], fill=(150, 180, 230), width=3)
    _c["bg"] = c
    return _c


def cup(d, x, y, fill):
    d.polygon([(x - 70, y - 70), (x + 70, y - 70), (x + 46, y + 10), (x - 46, y + 10)], fill=GOLD, outline=INK)
    d.rectangle((x - 12, y + 10, x + 12, y + 44), fill=GOLD, outline=INK)
    d.rectangle((x - 40, y + 44, x + 40, y + 56), fill=GOLD, outline=INK)
    if fill > 0:
        top = y + 4 - 70 * fill
        w = 46 + 24 * fill
        d.polygon([(x - w, top), (x + w, top), (x + 46, y + 6), (x - 46, y + 6)], fill=(250, 220, 110))
        d.ellipse((x - w, top - 8, x + w, top + 8), fill=(255, 236, 150))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.72 if cov else (tt / 40.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    fade = 1 - ease(clamp((cyc - 0.93) / 0.07))
    rain = clamp((cyc - 0.2) / 0.05) * fade
    fill = ease(clamp((cyc - 0.25) / 0.45)) * fade
    for k in range(40):
        if rain <= 0: break
        x = 110 + (k * 211) % 860
        u = (tt * 0.5 + k * 0.137) % 1
        y = 990 + u * 520
        near = min(abs(x - CUPS[0][0]), abs(x - CUPS[1][0]))
        if near < 90 or k % 3 == 0:
            d.line([(x, y), (x, y + 18)], fill=GOLD + (int(230 * rain),), width=3)
            d.ellipse((x - 4, y + 16, x + 4, y + 24), fill=(255, 230, 140, int(230 * rain)))
    for (x, y) in CUPS:
        cup(d, x, y, fill)
        if fill > 0.98:
            for s in (-1, 1):
                ph = (tt * 0.8) % 1
                d.ellipse((x + s * (60 + 20 * ph) - 5, y - 60 + 90 * ph - 5, x + s * (60 + 20 * ph) + 5, y - 60 + 90 * ph + 5), fill=(255, 230, 140))
    if fill > 0.9:
        paste(c, radial_glow(140, (255, 220, 140, 90), 1.4), 540, 1470, 1)
    d = ImageDraw.Draw(c)
    lab = "menengadah…" if fill < 0.05 else ("diisi rahmat" if fill < 0.98 else "melimpah, tak kembali hampa")
    d.rounded_rectangle((W / 2 - 230, 1606, W / 2 + 230, 1656), 22, fill=(248, 240, 220))
    d.text((W / 2, 1631), lab, font=font("hand", 38), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3840, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("drop", "sparkle"))


CAPTION = make_caption2(E, "🤲", PH,
    "Allah malu mengembalikan tangan hamba-Nya dalam keadaan kosong.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya Tuhan kalian Tabaaraka wa Ta'aalaa Maha Pemalu lagi Maha Pemurah. Dia malu kepada hamba-Nya yang mengangkat kedua tangan kepada-Nya untuk mengembalikannya dalam keadaan kosong.\" (HR. Abu Dawud no. 1488; Tirmidzi no. 3556)",
    "#doa #adabberdoa #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 384, "Allah Malu", "Menolak Doa", "inna rabbakum hayiyyun kariim", INK, ACC, 124, 118)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
