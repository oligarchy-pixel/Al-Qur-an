"""234 · Doa perlindungan dari kematian yang buruk: “Allaahumma innii a‘uudzu bika minal hadmi, wa a‘uudzu bika minat taraddii, wa a‘uudzu bika minal gharaqi wal hariiqi wal haram…” (HR. Abu Dawud no. 1552, An-Nasa’i no. 5531; shahih).
Gaya: poster piktogram keselamatan — delapan ikon bahaya (runtuh, jatuh, tenggelam, terbakar, pikun, bisikan setan, lari dari jihad, sengatan) satu per satu dilindungi perisai."""
from common import *
from rich2 import *

NAME = "234_auudzu_bika_minal_hadmi_wat_taraddii"
INK = (32, 36, 44); ACC = (30, 130, 110); BG = (244, 238, 226)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَدْمِ، وَأَعُوذُ بِكَ مِنَ التَّرَدِّي", "Allaahumma innii a‘uudzu bika minal hadmi, wa a‘uudzu bika minat taraddii", "Ya Allah, aku berlindung kepada-Mu dari tertimpa reruntuhan, dan dari jatuh dari ketinggian", 56),
      ("وَأَعُوذُ بِكَ مِنَ الْغَرَقِ وَالْحَرِيقِ وَالْهَرَمِ", "wa a‘uudzu bika minal gharaqi wal hariiqi wal haram", "aku berlindung kepada-Mu dari tenggelam, terbakar, dan usia pikun", 68),
      ("وَأَعُوذُ بِكَ أَنْ يَتَخَبَّطَنِيَ الشَّيْطَانُ عِنْدَ الْمَوْتِ", "wa a‘uudzu bika an yatakhabbathaniyasy syaithaanu ‘indal maut", "aku berlindung kepada-Mu dari disesatkan setan ketika menjelang wafat", 60),
      ("وَأَعُوذُ بِكَ أَنْ أَمُوتَ فِي سَبِيلِكَ مُدْبِرًا، وَأَعُوذُ بِكَ أَنْ أَمُوتَ لَدِيغًا", "wa a‘uudzu bika an amuuta fii sabiilika mudbiran, wa a‘uudzu bika an amuuta ladiighaa", "aku berlindung kepada-Mu dari mati dalam keadaan lari dari jalan-Mu, dan dari mati karena sengatan", 48)]
REPS = 2
E = dict(no=234, title="Berlindung dari Akhir yang Buruk", sub="Doa Rasulullah memohon keselamatan hingga akhir hayat",
         story=[("Rasulullah tidak hanya meminta hidup yang baik.", "Beliau juga memohon perlindungan dari akhir yang buruk…"),
                ("Reruntuhan, jatuh, tenggelam, terbakar,", "usia pikun, hingga bisikan setan di saat terakhir"),
                ("Doa yang mengajarkan bahwa keselamatan", "dari awal hingga akhir hanya di tangan Allah")],
         words=[("الْهَدْمِ", "reruntuhan"), ("التَّرَدِّي", "jatuh dari ketinggian"), ("الْغَرَقِ", "tenggelam"),
                ("الْحَرِيقِ", "terbakar"), ("الْهَرَمِ", "pikun, tua renta"), ("مُدْبِرًا", "berpaling, lari")],
         tips=["Keselamatan bukan karena kehati-hatianku semata", "Mohon akhir hidup yang baik",
               "Di saat terakhir, setan berusaha menyesatkan", "Jagalah aku hingga napas terakhir",
               "Usaha tetap: berhati-hati di jalan dan di rumah", "Husnul khatimah adalah cita-cita terbesar",
               "Allah Maha Pelindung dari segala bahaya", "Ajarkan doa ini kepada keluarga"],
         msg=("Bukan seberapa lama kita hidup,", "tetapi bagaimana kita mengakhirinya"),
         dalil="Dari Abul Yasar radhiyallahu ‘anhu, bahwa Rasulullah shallallahu ‘alaihi wa sallam berdoa: “Allaahumma innii a‘uudzu bika minal hadmi, wa a‘uudzu bika minat taraddii, wa a‘uudzu bika minal gharaqi wal hariiqi wal haram, wa a‘uudzu bika an yatakhabbathaniyasy syaithaanu ‘indal maut, wa a‘uudzu bika an amuuta fii sabiilika mudbiran, wa a‘uudzu bika an amuuta ladiighaa.”",
         src="HR. ABU DAWUD NO. 1552 · AN-NASA’I NO. 5531", says="", dsize=34,
         virt=[("Amal-amal itu tergantung pada penutupnya.", "HR. AL-BUKHARI NO. 6607"),
               ("Siapa yang akhir ucapannya laa ilaaha illallaah, ia masuk surga.", "HR. ABU DAWUD NO. 3116")],
         when=[("PAGI & PETANG", "Memohon perlindungan untuk hari itu"),
               ("SEBELUM BEPERGIAN", "Saat akan menempuh perjalanan"),
               ("SAAT TAKUT BENCANA", "Banjir, kebakaran, atau gempa")],
         points=["Waspada dan berusaha, lalu bertawakal kepada Allah.",
                 "Husnul khatimah dipersiapkan dengan istiqamah setiap hari.",
                 "Setan tidak berhenti menggoda hingga akhir hayat."],
         reflect="Seandainya hari ini adalah hari terakhirku, apakah aku siap?",
         panel=(248, 244, 236, 248), dot_y=780, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
LAB = ["RUNTUH", "JATUH", "TENGGELAM", "TERBAKAR", "PIKUN", "BISIKAN", "BERPALING", "SENGATAN"]
OWN = [0, 0, 1, 1, 1, 2, 3, 3]   # frasa yang melindungi ikon
TW_, TH_ = 230, 250


def icon(d, k, x, y, col):
    if k == 0:
        for r in range(3):
            for c_ in range(3 - r):
                d.rectangle((x - 60 + c_ * 40 + r * 20, y + 30 - r * 30, x - 24 + c_ * 40 + r * 20, y + 54 - r * 30), fill=col)
        d.rectangle((x + 40, y - 60, x + 70, y - 40), fill=col); d.rectangle((x + 10, y - 80, x + 36, y - 62), fill=col)
    elif k == 1:
        d.polygon([(x - 80, y - 60), (x - 10, y - 60), (x - 10, y + 70), (x - 80, y + 70)], fill=col)
        d.line([(x + 40, y - 50), (x + 40, y + 40)], fill=col, width=10); d.polygon([(x + 18, y + 30), (x + 62, y + 30), (x + 40, y + 66)], fill=col)
    elif k == 2:
        for j in range(3):
            pts = [(x - 80 + i * 10, y - 30 + j * 34 + 12 * math.sin(i * 0.8)) for i in range(17)]
            d.line(pts, fill=col, width=9)
    elif k == 3:
        d.polygon([(x, y - 80), (x + 50, y), (x + 36, y + 56), (x - 36, y + 56), (x - 50, y), (x - 14, y - 30)], fill=col)
    elif k == 4:
        d.line([(x - 10, y - 70), (x + 20, y + 70)], fill=col, width=12); d.arc((x - 50, y - 90, x + 10, y - 40), 180, 360, fill=col, width=12)
    elif k == 5:
        d.rounded_rectangle((x - 70, y - 60, x + 70, y + 30), 26, fill=col); d.polygon([(x - 30, y + 26), (x - 50, y + 70), (x + 4, y + 26)], fill=col)
        d.line([(x - 40, y - 16), (x - 20, y - 34), (x, y - 16), (x + 20, y - 34), (x + 40, y - 16)], fill=BG, width=7)
    elif k == 6:
        d.line([(x + 60, y), (x - 50, y)], fill=col, width=14); d.polygon([(x - 80, y), (x - 40, y - 34), (x - 40, y + 34)], fill=col)
    else:
        pts = [(x - 70 + i * 9, y + 30 * math.sin(i * 0.6)) for i in range(16)]
        d.line(pts, fill=col, width=14); d.ellipse((pts[-1][0] - 14, pts[-1][1] - 14, pts[-1][0] + 14, pts[-1][1] + 14), fill=col)


def frame(t):
    c = Image.new("RGBA", (W, H), BG + (255,)); cov = FLAGS["cover"]
    d = ImageDraw.Draw(c)
    prot = [0.0] * 4
    for i, (s, e, _) in enumerate(SEQ):
        prot[i % 4] += clamp((t - s) / (e - s)) / REPS
    if cov: prot = [1, 1, 0.5, 0]
    tf = font("sans", 24, 700)
    for k in range(8):
        col_i, row = k % 4, k // 4
        x = 150 + col_i * 260; y = 1110 + row * 330
        q = min(1, prot[OWN[k]] * 2) if k not in (3, 4) else min(1, prot[OWN[k]] * 2 - (k - 2) * 0.33 + 0.33)
        q = clamp(q)
        bgc = mix((246, 190, 70), (210, 236, 226), q)
        d.rounded_rectangle((x - TW_ / 2 + 8, y - TH_ / 2, x + TW_ / 2 - 8, y + TH_ / 2), 22, fill=bgc)
        icon(d, k, x, y - 20, mix(INK, (120, 150, 140), q))
        tw = d.textlength(LAB[k], font=tf); d.text((x - tw / 2, y + 80), LAB[k], font=tf, fill=INK)
        if q > 0:
            s_ = 0.6 + 0.4 * back_out(q)
            sx, sy = x + 70, y - 90
            pts = [(sx, sy - 36 * s_), (sx + 30 * s_, sy - 24 * s_), (sx + 26 * s_, sy + 14 * s_), (sx, sy + 38 * s_), (sx - 26 * s_, sy + 14 * s_), (sx - 30 * s_, sy - 24 * s_)]
            d.polygon(pts, fill=ACC, outline=(250, 250, 246))
            d.line([(sx - 12 * s_, sy), (sx - 2 * s_, sy + 12 * s_), (sx + 14 * s_, sy - 12 * s_)], fill=(250, 250, 246), width=5)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.010, (1500, 5000, 0.002), 2341)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for k in range(2): place(s, sfx("pop", 2342 + i * 2 + k), st + 0.6 + k * (en - st) / 2.4, 0.05, (-1) ** k * 0.3)
    rich_sfx2(s, T, E, 2370)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🛡️", PH,
    "Ya Allah, aku berlindung kepada-Mu dari tertimpa reruntuhan, dari jatuh dari ketinggian, dari tenggelam, terbakar, dan usia pikun. Aku berlindung kepada-Mu dari disesatkan setan ketika menjelang wafat, dari mati dalam keadaan lari dari jalan-Mu, dan dari mati karena sengatan.",
    "Dari Abul Yasar radhiyallahu 'anhu, bahwa Rasulullah shallallahu 'alaihi wa sallam berdoa dengan doa ini. (HR. Abu Dawud no. 1552, An-Nasa'i no. 5531)",
    "#doaperlindungan #husnulkhatimah #doakeselamatan #doanabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 234, "Berlindung dari", "Akhir yang Buruk", "a‘uudzu bika minal hadmi wat taraddii", INK, ACC, 120, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
