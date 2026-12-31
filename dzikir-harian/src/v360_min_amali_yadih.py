"""360 · Bekerja dengan tangan sendiri — “Maa akala ahadun tha‘aaman qaththu khairan min an ya'kula min ‘amali yadih, wa inna nabiyyallaahi Daawuda kaana ya'kulu min ‘amali yadih” (HR. Bukhari no. 2072). Rasulullah pernah menggembala kambing penduduk Makkah dengan upah beberapa qirath (HR. Bukhari no. 2262) dan berdagang dengan jujur.
Gaya: bengkel pandai besi — ruang gelap diterangi tungku jingga; cincin-cincin besi dipanaskan, dipukul di atas landasan dengan percikan bunga api, lalu dikaitkan satu per satu membentuk anyaman baju zirah yang berkilau, mengenang Nabi Dawud yang ahli membuat baju besi. Tanpa sosok manusia."""
from rich3 import *

NAME = "360_min_amali_yadih"
INK = (246, 230, 206); ACC = (250, 150, 60); BG = (22, 16, 14)
PH = [("خَيْرًا مِنْ أَنْ يَأْكُلَ مِنْ عَمَلِ يَدِهِ", "…khairan min an ya'kula min ‘amali yadih", "…lebih baik daripada makan dari hasil kerja tangannya sendiri", 80)]
REPS = 10
E = dict(no=360, title="Bekerja dengan Tangan Sendiri", sub="Makanan terbaik adalah hasil kerja sendiri",
         story=[("Di masa mudanya, Rasulullah shallallahu ‘alaihi wa sallam menggembala kambing", "milik penduduk Makkah dengan upah beberapa qirath."),
                ("Beliau juga berdagang hingga ke negeri Syam,", "dan dikenal sebagai pedagang yang jujur dan tepercaya."),
                ("Beliau bersabda: Nabi Dawud ‘alaihis salaam makan dari hasil kerja tangannya,", "padahal ia seorang raja.")],
         words=[("أَكَلَ", "makan"), ("طَعَامًا", "makanan"), ("خَيْرًا", "lebih baik"),
                ("عَمَلِ", "kerja"), ("يَدِهِ", "tangannya")],
         tips=["Niatkan bekerja sebagai ibadah", "Kerjakan dengan tekun dan rapi",
               "Pilih pekerjaan yang halal", "Jangan malu dengan pekerjaan sederhana",
               "Ajarkan anak keterampilan", "Mulai dengan basmalah, akhiri dengan syukur"],
         msg=("Cincin demi cincin dikaitkan", "kerja keras menjadi kemuliaan"),
         dalil="Allah Ta'ala berfirman: “Dan sungguh, telah Kami berikan kepada Dawud karunia dari Kami... dan Kami lunakkan besi untuknya. (Kami berfirman), buatlah baju besi yang besar-besar dan ukurlah anyamannya, dan kerjakanlah kebajikan.”",
         src="QS. SABA': 10–11", says="", dsize=36,
         virt=[("Tidaklah Allah mengutus seorang nabi melainkan ia pernah menggembala kambing.", "HR. BUKHARI NO. 2262"),
               ("Apabila shalat telah dilaksanakan, bertebaranlah kalian di bumi dan carilah karunia Allah, dan ingatlah Allah banyak-banyak.", "QS. AL-JUMU'AH: 10")],
         when=[("PAGI HARI", "Berangkat dengan doa"),
               ("SAAT BEKERJA", "Jujur dan tekun"),
               ("SAAT GAJIAN", "Syukur dan sedekah")],
         points=["Hasil tangan sendiri adalah makanan terbaik.",
                 "Para nabi bekerja dan menggembala.",
                 "Bekerja halal adalah ibadah."],
         reflect="Sudahkah aku bekerja dengan niat ibadah dan cara yang halal?",
         panel=(34, 26, 22, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
AX, AY = 330, 1500           # landasan
MAIL_X0, MAIL_Y0, RS = 560, 1010, 68
MC, MR = 6, 10


def ring(d, x, y, r, col, w=6, a=255):
    d.ellipse((x - r, y - r, x + r, y + r), outline=col + (a,), width=w)
    d.arc((x - r + 3, y - r + 3, x + r - 3, y + r - 3), 200, 280, fill=(255, 250, 230, int(a * 0.8)), width=2)


def assets():
    if _c: return _c
    n = value_noise(W, H, 10, 2, 3601)
    base = np.stack([30 + 14 * n, 22 + 10 * n, 18 + 8 * n], -1)
    c = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # dinding bata gelap
    for row, y in enumerate(range(860, 1300, 50)):
        off = (row % 2) * 60
        for x in range(-60 + off, W, 120):
            d.rectangle((x + 3, y + 3, x + 117, y + 47), outline=(44, 32, 26), width=2)
    # tungku
    d.rounded_rectangle((40, 1150, 260, 1500), 30, fill=(60, 40, 30), outline=(20, 14, 10), width=4)
    d.ellipse((80, 1260, 220, 1400), fill=(20, 12, 8))
    # landasan
    d.polygon([(AX - 150, AY), (AX + 170, AY), (AX + 120, AY + 50), (AX - 100, AY + 50)], fill=(70, 70, 80), outline=(20, 20, 26))
    d.rectangle((AX - 50, AY + 50, AX + 70, AY + 180), fill=(60, 60, 70))
    d.polygon([(AX - 110, AY + 180), (AX + 130, AY + 180), (AX + 150, AY + 220), (AX - 130, AY + 220)], fill=(50, 50, 60))
    d.rectangle((0, AY + 220, W, H), fill=(30, 22, 18))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 150 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # bara tungku
    fl = 0.7 + 0.3 * math.sin(tt * 3) * math.sin(tt * 1.7)
    paste(c, radial_glow(200, (255, 130, 40, int(150 * fl)), 1.4), 150, 1330, 1)
    d.ellipse((96, 1290, 204, 1390), fill=(255, int(140 + 60 * fl), 50))
    # jumlah cincin terpasang
    total = MC * MR
    per = 5.0
    nring = min(total, int(tt / per * 3) + 8) if not cov else total - 6
    ph = (tt % per) / per
    # anyaman zirah
    for k in range(nring):
        r, cc = divmod(k, MC)
        x = MAIL_X0 + cc * RS * 0.9 + (r % 2) * RS * 0.45
        y = MAIL_Y0 + r * RS * 0.55
        sh = 0.5 + 0.5 * math.sin(tt * 0.8 - x / 90 - y / 140)
        col = (int(140 + 70 * sh), int(140 + 66 * sh), int(150 + 60 * sh))
        ring(d, x, y, RS * 0.45, col, 6)
    # cincin panas di landasan dan palu
    hot = (255, 150, 60) if ph < 0.6 else (200, 180, 160)
    ring(d, AX + 10, AY - 14, 28, hot, 8)
    if ph < 0.6:
        paste(c, radial_glow(60, (255, 140, 40, 160), 1.5), AX + 10, AY - 14, 1)
    hit = (ph * 3) % 1
    ang = -1.2 + 1.1 * (ease_in(clamp(hit / 0.3)) if hit < 0.3 else 1 - ease(clamp((hit - 0.3) / 0.7)))
    hx, hy = AX + 220, AY - 60
    ex, ey = hx + 200 * math.cos(math.pi + ang), hy + 200 * math.sin(math.pi + ang)
    d.line([(hx, hy), (ex, ey)], fill=(110, 76, 44), width=14)
    d.polygon([(ex - 30, ey - 22), (ex + 30, ey - 22), (ex + 30, ey + 22), (ex - 30, ey + 22)], fill=(90, 90, 100), outline=(30, 30, 36))
    # percikan bunga api saat memukul
    if hit < 0.45 and ph < 0.6:
        for k in range(14):
            u = clamp((hit - 0.28) / 0.17 + k * 0.01)
            if u <= 0: continue
            a = k * 0.45 - 3.0
            sx = AX + 10 + math.cos(a) * 160 * u; sy = AY - 20 + math.sin(a) * 120 * u + 140 * u * u
            d.line([(sx, sy), (sx - math.cos(a) * 14, sy - math.sin(a) * 14)], fill=(255, 210, 120, int(255 * (1 - u))), width=3)
    d.text((MAIL_X0 + MC * RS * 0.45, MAIL_Y0 + MR * RS * 0.55 + 50), f"cincin terkait: {nring}", font=font("mono", 22), fill=(220, 190, 150), anchor="mm")
    d.text((W / 2, 1720), "dari hasil kerja tangan sendiri", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3600, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("thump", "tick"))


CAPTION = make_caption2(E, "⚒️", PH,
    "Tidak ada makanan yang lebih baik daripada hasil kerja tangannya sendiri.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidaklah seseorang memakan makanan yang lebih baik daripada makan dari hasil kerja tangannya sendiri. Dan Nabi Allah Dawud makan dari hasil kerja tangannya.\" (HR. Bukhari no. 2072)",
    "#bekerja #rezekihalal #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 360, "Bekerja dengan", "Tangan Sendiri", "min ‘amali yadih", INK, ACC, 112, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
