"""372 · Mencintai untuk saudara apa yang dicintai untuk diri sendiri — “Laa yu'minu ahadukum hattaa yuhibba li akhiihi maa yuhibbu linafsih” (HR. Bukhari no. 13; Muslim no. 45).
Gaya: lukisan minyak chiaroscuro — ruang gelap dengan deretan lilin di atas rak kayu; satu lilin menyala lalu memiringkan sumbunya untuk menyalakan lilin di sebelahnya, terus berantai, dan nyala lilin pertama tidak berkurang sedikit pun; ruangan perlahan terang keemasan. Tanpa sosok manusia."""
from rich3 import *

NAME = "372_hattaa_yuhibba_li_akhiih"
INK = (246, 232, 206); ACC = (250, 180, 80); BG = (18, 12, 8)
PH = [("حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ", "…hattaa yuhibba li akhiihi maa yuhibbu linafsih", "…hingga ia mencintai untuk saudaranya apa yang ia cintai untuk dirinya", 80)]
REPS = 11
E = dict(no=372, title="Cintai untuk Saudaramu", sub="Cahaya yang dibagi tidak berkurang",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: tidak sempurna iman seseorang", "hingga ia mencintai untuk saudaranya apa yang ia cintai untuk dirinya."),
                ("Para sahabat Anshar membagi rumah dan harta mereka", "kepada saudara Muhajirin yang datang dari Makkah."),
                ("Allah memuji mereka: mereka mengutamakan saudaranya", "atas diri mereka sendiri, walaupun mereka juga membutuhkan.")],
         words=[("يُؤْمِنُ", "beriman (sempurna)"), ("أَحَدُكُمْ", "salah seorang kalian"), ("يُحِبَّ", "mencintai"),
                ("لِأَخِيهِ", "untuk saudaranya"), ("لِنَفْسِهِ", "untuk dirinya")],
         tips=["Doakan saudara dengan doa yang kamu inginkan", "Ikut bergembira atas nikmat orang lain",
               "Bagikan peluang dan ilmu yang bermanfaat", "Perlakukan orang seperti kamu ingin diperlakukan",
               "Hindari iri atas rezeki orang lain", "Beri nasihat dengan tulus"],
         msg=("Satu lilin menyalakan seribu", "nyalanya tetap utuh"),
         dalil="Allah Ta'ala berfirman: “Dan mereka mengutamakan (orang-orang Muhajirin) atas dirinya sendiri, meskipun mereka juga memerlukan. Dan siapa yang dijaga dari kekikiran dirinya, mereka itulah orang-orang yang beruntung.”",
         src="QS. AL-HASYR: 9", says="", dsize=38,
         virt=[("Perumpamaan orang-orang beriman dalam saling mencintai dan menyayangi seperti satu tubuh.", "HR. MUSLIM NO. 2586"),
               ("Agama itu nasihat (ketulusan). Untuk Allah, kitab-Nya, Rasul-Nya, para pemimpin, dan kaum muslimin.", "HR. MUSLIM NO. 55")],
         when=[("SAAT SAUDARA SENANG", "Ikut bergembira"),
               ("SAAT BERDOA", "Sertakan saudaramu"),
               ("SAAT PUNYA KELEBIHAN", "Bagikan")],
         points=["Mencintai kebaikan bagi saudara adalah tanda iman.",
                 "Berbagi tidak mengurangi nikmat.",
                 "Orang beriman bagaikan satu tubuh."],
         reflect="Nikmat apa yang ingin kudapat, dan sudahkah aku mendoakannya untuk saudaraku?",
         panel=(30, 22, 16, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SHELF = 1470
XS = [140, 280, 420, 560, 700, 840, 960]
HS = [210, 170, 240, 190, 220, 160, 200]


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 3721)
    c = Image.fromarray(np.clip(np.stack([20 + 14 * n, 14 + 10 * n, 10 + 6 * n], -1), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    d.rectangle((0, SHELF, W, SHELF + 36), fill=(70, 44, 26))
    d.rectangle((0, SHELF + 36, W, SHELF + 60), fill=(40, 26, 16))
    for x in range(0, W, 90):
        d.line([(x, SHELF + 4), (x + 60, SHELF + 30)], fill=(84, 54, 32), width=1)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.8 if cov else (tt / 40.0) % 1
    c = A["bg"].copy()
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    lit = []
    for i in range(len(XS)):
        on = clamp((cyc - 0.04 - i * 0.1) / 0.05) if i else 1.0
        lit.append(on * (fade if i else 1.0))
    # cahaya ruangan
    total = sum(lit) / len(XS)
    room = Image.new("RGBA", (W, H), (120, 70, 20, int(60 * total)))
    c.alpha_composite(room)
    for i, x in enumerate(XS):
        if lit[i] > 0:
            paste(c, radial_glow(260, (255, 170, 70, int(110 * lit[i])), 1.3), x, SHELF - HS[i] - 40, 1)
    d = ImageDraw.Draw(c)
    for i, (x, h) in enumerate(zip(XS, HS)):
        top = SHELF - h
        d.rounded_rectangle((x - 28, top, x + 28, SHELF), 6, fill=(236, 222, 190), outline=(150, 130, 100))
        d.polygon([(x - 28, top + 6), (x - 10, top + 6), (x - 16, top + 40), (x - 24, top + 30)], fill=(250, 240, 214))
        # sumbu: miring ke kanan saat menyalakan lilin berikut
        lean = 0
        if i < len(XS) - 1:
            u = (cyc - 0.04 - (i + 1) * 0.1)
            if -0.04 < u < 0.06: lean = 0.6 * math.sin(math.pi * clamp((u + 0.04) / 0.1))
        wx, wy = x + 30 * lean, top - 14
        d.line([(x, top), (wx, wy)], fill=(40, 30, 20), width=3)
        if lit[i] > 0:
            fl = 1 + 0.08 * math.sin(tt * 7 + i * 2)
            fh = 54 * fl * lit[i]
            d.ellipse((wx - 13, wy - fh, wx + 13, wy + 6), fill=(255, 190, 80, int(240 * lit[i])))
            d.ellipse((wx - 7, wy - fh * 0.6, wx + 7, wy + 4), fill=(255, 245, 200, int(255 * lit[i])))
            d.ellipse((wx - 4, wy - 6, wx + 4, wy + 4), fill=(120, 160, 255, int(200 * lit[i])))
    d.text((W / 2, 1610), "nyala pertama tetap utuh", font=font("hand", 44), fill=ACC + (int(255 * total),), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3720, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "🕯️", PH,
    "Mencintai untuk saudara apa yang dicintai untuk diri sendiri.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidak sempurna iman salah seorang dari kalian hingga ia mencintai untuk saudaranya apa yang ia cintai untuk dirinya sendiri.\" (HR. Bukhari no. 13; Muslim no. 45)",
    "#ukhuwah #iman #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 372, "Cintai untuk", "Saudaramu", "hattaa yuhibba li akhiih", INK, ACC, 124, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
