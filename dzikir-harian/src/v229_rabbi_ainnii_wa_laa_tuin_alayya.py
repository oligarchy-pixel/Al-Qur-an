"""229 · Doa Rasulullah: “Rabbi a‘innii wa laa tu‘in ‘alayya, wanshurnii wa laa tanshur ‘alayya, wamkur lii wa laa tamkur ‘alayya, wahdinii wa yassiril hudaa lii…” (HR. Abu Dawud no. 1510, At-Tirmidzi no. 3551; shahih).
Gaya: perahu layar di laut biru cerah bergaya vektor — angin berbalik dari menghadang menjadi mendorong; panah-panah angin berubah arah satu per satu."""
from common import *
from rich2 import *

NAME = "229_rabbi_ainnii_wa_laa_tuin_alayya"
INK = (24, 44, 70); ACC = (220, 100, 70); BG = (226, 240, 246)
PH = [("رَبِّ أَعِنِّي وَلَا تُعِنْ عَلَيَّ", "Rabbi a‘innii wa laa tu‘in ‘alayya", "Ya Rabbku, tolonglah aku dan jangan Engkau menolong (orang lain) untuk mengalahkanku", 92),
      ("وَانْصُرْنِي وَلَا تَنْصُرْ عَلَيَّ", "wanshurnii wa laa tanshur ‘alayya", "menangkanlah aku dan jangan Engkau menangkan (orang lain) atasku", 92),
      ("وَامْكُرْ لِي وَلَا تَمْكُرْ عَلَيَّ", "wamkur lii wa laa tamkur ‘alayya", "aturlah rencana untuk (kebaikan)ku dan jangan Engkau atur rencana yang merugikanku", 92),
      ("وَاهْدِنِي وَيَسِّرِ الْهُدَىٰ لِي", "wahdinii wa yassiril hudaa lii", "berilah aku petunjuk dan mudahkanlah petunjuk itu bagiku", 92)]
REPS = 2
E = dict(no=229, title="Saat Angin Berbalik Arah", sub="Doa Rasulullah agar Allah berada di pihak kita",
         story=[("Perahu tidak bisa memilih arah angin,", "tetapi Pemilik angin bisa membalikkannya…"),
                ("Rasulullah mengajarkan doa yang berpasangan:", "tolonglah aku, dan jangan tolong yang melawanku"),
                ("Pertolongan, kemenangan, rencana, dan petunjuk,", "semuanya diminta agar berpihak kepada kita")],
         words=[("أَعِنِّي", "tolonglah aku"), ("انْصُرْنِي", "menangkanlah aku"), ("امْكُرْ لِي", "aturlah rencana untukku"),
                ("اهْدِنِي", "berilah aku petunjuk"), ("يَسِّرِ", "mudahkanlah"), ("الْهُدَىٰ", "petunjuk")],
         tips=["Tanpa pertolongan-Nya aku tak sampai", "Kemenangan hanya dari Allah",
               "Rencana Allah adalah sebaik-baik rencana", "Petunjuk yang dimudahkan, bukan dipersulit",
               "Mohon agar tak ada yang dimenangkan atasku", "Angin pun tunduk kepada perintah-Nya",
               "Aku butuh petunjuk, dan butuh kemudahan menjalaninya", "Berlayar dengan tawakal"],
         msg=("Jika Allah di pihakmu,", "angin yang menghadang pun menjadi pendorong"),
         dalil="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma, bahwa Nabi shallallahu ‘alaihi wa sallam berdoa: “Rabbi a‘innii wa laa tu‘in ‘alayya, wanshurnii wa laa tanshur ‘alayya, wamkur lii wa laa tamkur ‘alayya, wahdinii wa yassiril hudaa lii, wanshurnii ‘alaa man baghaa ‘alayya…” (doa ini berlanjut dengan permohonan agar dijadikan hamba yang banyak bersyukur, berdzikir, takut, taat, dan kembali kepada-Nya).",
         src="HR. ABU DAWUD NO. 1510 · AT-TIRMIDZI NO. 3551", says="", dsize=34,
         virt=[("Jika Allah menolongmu, tidak ada yang dapat mengalahkanmu.", "QS. ALI ‘IMRAN: 160"),
               ("Allah adalah sebaik-baik pembuat rencana.", "QS. ALI ‘IMRAN: 54")],
         when=[("SAAT BERSAING", "Ujian, pekerjaan, atau persaingan yang sehat"),
               ("SAAT DIZALIMI", "Lanjutan doanya: “menangkanlah aku atas yang menzalimiku”"),
               ("SAAT MENCARI JALAN", "Memohon petunjuk dan kemudahan menjalaninya")],
         points=["Minta pertolongan sekaligus perlindungan dari kekalahan.",
                 "Rencana manusia kalah oleh rencana Allah.",
                 "Petunjuk saja tidak cukup, mintalah kemudahan mengamalkannya."],
         reflect="Dalam urusan apa aku paling butuh Allah membalikkan “angin” untukku saat ini?",
         panel=(236, 246, 250, 248), dot_y=740, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (210, 232, 244)), (0.62, (236, 246, 250)), (0.63, (60, 140, 190)), (1, (20, 80, 130))])
    d = ImageDraw.Draw(bg)
    for x, y, s in ((200, 900, 1.0), (760, 980, 0.8)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 60), (110, 0, 46)):
            d.ellipse((x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s), fill=(250, 252, 255))
    _c["bg"] = bg
    return _c


def arrow(d, x, y, ang, col, L=90):
    ex, ey = x + L * math.cos(ang), y + L * math.sin(ang)
    d.line([(x, y), (ex, ey)], fill=col, width=8)
    d.polygon([(ex + 22 * math.cos(ang), ey + 22 * math.sin(ang)), (ex + 16 * math.cos(ang + 2.2), ey + 16 * math.sin(ang + 2.2)), (ex + 16 * math.cos(ang - 2.2), ey + 16 * math.sin(ang - 2.2))], fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # ombak
    for k in range(6):
        y = 1230 + k * 110
        pts = [(x, y + 14 * math.sin(x / 80 + t * 1.2 + k)) for x in range(0, W + 1, 20)]
        d.line(pts, fill=(140, 200, 230) if k < 3 else (90, 160, 210), width=4)
    # panah angin: 8 panah berbalik satu per satu
    for j in range(8):
        q = 1.0 if cov else clamp(P * 8.4 - j)
        ang = math.pi * (1 - ease(q))           # dari kiri (menghadang) ke kanan (mendorong)
        x = 120 + (j % 4) * 250; y = 1530 + (j // 4) * 120 + 10 * math.sin(t + j)
        arrow(d, x - 45 * math.cos(ang), y, ang, mix((240, 110, 90), (200, 250, 220), q))
    # perahu
    adv = 1.0 if cov else P
    bx = 280 + 420 * ease(adv); by = 1300 + 10 * math.sin(t * 1.5)
    tilt = 4 * math.sin(t * 1.2)
    B = Image.new("RGBA", (420, 460), (0, 0, 0, 0)); bd = ImageDraw.Draw(B)
    bd.polygon([(20, 360), (400, 360), (330, 440), (80, 440)], fill=(200, 90, 70))
    bd.line([(210, 40), (210, 360)], fill=(90, 60, 50), width=10)
    bulge = 30 + 60 * (P if not cov else 1)
    bd.polygon([(216, 50), (216, 330), (216 + 150 + bulge * 0.3, 330)], fill=(250, 250, 246))
    bd.polygon([(204, 80), (204, 330), (80 - bulge * 0.2, 330)], fill=(240, 238, 230))
    bd.polygon([(210, 40), (270, 56), (210, 72)], fill=ACC)
    Br = B.rotate(tilt, resample=Image.BICUBIC, expand=True)
    c.alpha_composite(Br, (int(bx - Br.width / 2), int(by - Br.height + 60)))
    d = ImageDraw.Draw(c)
    for k in range(4):
        wx = bx - 200 - k * 60; d.line([(wx, by + 50 + k * 6), (wx - 60, by + 52 + k * 6)], fill=(250, 252, 255), width=4)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (300, 2500, 0.008), 2291)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh", 2292 + i), st + 0.3, 0.05, (-1) ** i * 0.4)
    rich_sfx2(s, T, E, 2320)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "⛵", PH,
    "Ya Rabbku, tolonglah aku dan jangan Engkau menolong (orang lain) untuk mengalahkanku. Menangkanlah aku dan jangan Engkau menangkan (orang lain) atasku. Aturlah rencana untuk kebaikanku dan jangan Engkau atur rencana yang merugikanku. Berilah aku petunjuk dan mudahkanlah petunjuk itu bagiku.",
    "Dari Ibnu 'Abbas radhiyallahu 'anhuma, bahwa Nabi shallallahu 'alaihi wa sallam berdoa: \"Rabbi a'innii wa laa tu'in 'alayya, wanshurnii wa laa tanshur 'alayya, wamkur lii wa laa tamkur 'alayya, wahdinii wa yassiril hudaa lii, wanshurnii 'alaa man baghaa 'alayya...\" (HR. Abu Dawud no. 1510, At-Tirmidzi no. 3551)",
    "#doapertolongan #doanabi #tawakal #doakemudahan #dzikirharian")


def cover(im):
    std_cover(im, BG, 229, "Saat Angin", "Berbalik Arah", "rabbi a‘innii wa laa tu‘in ‘alayya", INK, ACC, 130, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
