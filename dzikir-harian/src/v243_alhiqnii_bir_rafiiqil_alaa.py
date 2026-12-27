"""243 · Doa terakhir Rasulullah shallallahu ‘alaihi wa sallam: “Allaahummaghfir lii warhamnii wa alhiqnii bir rafiiqil a‘laa” (HR. Al-Bukhari no. 5674, Muslim no. 2444).
Gaya: lukisan gouache lembut — jendela kamar sederhana di Madinah saat senja, tirai berayun pelan; cahaya keemasan dari jendela naik perlahan menjadi butiran yang menuju langit."""
from common import *
from rich2 import *

NAME = "243_alhiqnii_bir_rafiiqil_alaa"
INK = (52, 44, 50); ACC = (196, 130, 80); BG = (238, 226, 214)
PH = [("اللَّهُمَّ اغْفِرْ لِي وَارْحَمْنِي", "Allaahummaghfir lii warhamnii", "Ya Allah, ampunilah aku dan rahmatilah aku", 110),
      ("وَأَلْحِقْنِي بِالرَّفِيقِ الْأَعْلَى", "wa alhiqnii bir rafiiqil a‘laa", "dan pertemukanlah aku dengan Ar-Rafiiqul A‘laa (teman yang paling tinggi)", 104)]
REPS = 6
E = dict(no=243, title="Doa Terakhir Sang Kekasih", sub="Kalimat yang diucapkan Rasulullah menjelang wafat",
         story=[("Di kamar ‘Aisyah, Rasulullah bersandar di dadanya.", "Beliau sakit keras di hari-hari terakhirnya…"),
                ("‘Aisyah mendengar beliau berdoa dengan lirih:", "“Allaahummaghfir lii warhamnii wa alhiqnii bir rafiiqil a‘laa”"),
                ("Beliau memilih bertemu dengan Rabbnya,", "bersama para nabi, shiddiqin, syuhada, dan shalihin")],
         words=[("اغْفِرْ", "ampunilah"), ("ارْحَمْنِي", "rahmatilah aku"), ("أَلْحِقْنِي", "pertemukanlah aku"),
                ("الرَّفِيقِ", "teman, kawan"), ("الْأَعْلَى", "yang paling tinggi")],
         tips=["Dunia hanyalah persinggahan", "Rindukan pertemuan dengan Allah",
               "Ampunan dan rahmat adalah bekal pulang", "Teman terbaik ada di sisi Allah",
               "Siapkan diri sejak hari ini", "Semoga kita dikumpulkan bersama Rasulullah"],
         msg=("Beliau memilih bertemu dengan Rabbnya;", "semoga kita menyusul dalam keadaan terbaik"),
         dalil="Dari ‘Aisyah radhiyallahu ‘anha: Aku mendengar Nabi shallallahu ‘alaihi wa sallam, ketika beliau bersandar kepadaku, berdoa: “Allaahummaghfir lii warhamnii wa alhiqnii bir rafiiq (Ya Allah, ampunilah aku, rahmatilah aku, dan pertemukanlah aku dengan Ar-Rafiiq Al-A‘laa).”",
         src="HR. AL-BUKHARI NO. 5674 · MUSLIM NO. 2444", says="", dsize=40,
         virt=[("Mereka itu bersama orang-orang yang diberi nikmat: para nabi, shiddiqin, syuhada, dan shalihin. Mereka itulah teman yang sebaik-baiknya.", "QS. AN-NISA’: 69"),
               ("Siapa yang mencintai pertemuan dengan Allah, Allah pun mencintai pertemuan dengannya.", "HR. AL-BUKHARI NO. 6507")],
         when=[("SAAT SAKIT", "Mengingat akhirat dengan penuh harap"),
               ("SAAT MERINDUKAN RASULULLAH", "Memohon dikumpulkan bersama beliau"),
               ("MENJELANG TIDUR", "Mengingat bahwa tidur adalah saudara kematian")],
         points=["Ucapan terakhir Rasulullah adalah doa dan kerinduan.",
                 "Ampunan dan rahmat dibutuhkan bahkan oleh orang paling mulia.",
                 "Kualitas teman di akhirat ditentukan oleh amal di dunia."],
         reflect="Jika aku dipanggil pulang hari ini, bersama siapa aku berharap dikumpulkan?",
         panel=(244, 236, 228, 248), dot_y=640, tip_y=1770, ph_y=350)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
WX0, WY0, WX1, WY1 = 300, 1000, 780, 1560

_c = {}
def blob(size, col, seed, n=6):
    rng = np.random.default_rng(seed)
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    w, h = size
    for _ in range(n):
        x, y = rng.uniform(0.2, 0.8) * w, rng.uniform(0.2, 0.8) * h
        r = rng.uniform(0.2, 0.35) * min(w, h)
        d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(min(w, h) * 0.05))
    L = Image.new("RGBA", size, col + (255,)); L.putalpha(m); return L


def assets():
    if _c: return _c
    n = value_noise(W, H, 90, 2, 2431)
    base = np.array(BG)[None, None] * (0.95 + 0.07 * n[..., None])
    bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # dinding bata lumpur (gouache): petak-petak lembut
    rng = np.random.default_rng(243)
    for y in range(800, 1880, 70):
        for x in range(-40 + (y // 70 % 2) * 60, W, 120):
            tone = rng.uniform(-10, 10)
            d.rounded_rectangle((x + 4, y + 4, x + 116, y + 66), 14, fill=tuple(int(clamp((v + tone) / 255) * 255) for v in (226, 206, 186)))
    # bingkai jendela
    sky = vgrad(WX1 - WX0, WY1 - WY0, [(0, (120, 110, 160)), (0.5, (230, 150, 120)), (1, (250, 200, 140))])
    bg.alpha_composite(sky, (WX0, WY0))
    d.rectangle((WX0 - 26, WY0 - 26, WX1 + 26, WY1 + 26), outline=(120, 86, 60), width=26)
    d.line([(WX0 + (WX1 - WX0) // 2, WY0), (WX0 + (WX1 - WX0) // 2, WY1)], fill=(120, 86, 60), width=14)
    d.rectangle((WX0 - 60, WY1 + 20, WX1 + 60, WY1 + 60), fill=(140, 100, 70))
    # siluet kurma di luar jendela
    for k, x in enumerate((380, 700)):
        d.line([(x, WY1), (x + 10, WY1 - 220)], fill=(90, 70, 80), width=10)
        for i in range(6):
            a = math.radians(-170 + i * 32)
            d.line([(x + 10, WY1 - 220), (x + 10 + 90 * math.cos(a), WY1 - 220 + 50 * math.sin(a) + 26)], fill=(90, 70, 80), width=9)
    # bulan sabit
    d.ellipse((620, 1060, 680, 1120), fill=(250, 236, 200)); d.ellipse((634, 1052, 694, 1112), fill=(150, 120, 160))
    # kendi di ambang
    d.ellipse((330, WY1 - 40, 390, WY1 + 20), fill=(170, 110, 80)); d.rectangle((350, WY1 - 60, 370, WY1 - 34), fill=(170, 110, 80))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    # tirai berayun (dua sisi, diikat di tengah)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    sw = 12 * math.sin(t * 0.6)
    for side in (0, 1):
        top0 = WX0 - 40 if side == 0 else WX1 - 90
        top1 = WX0 + 90 if side == 0 else WX1 + 40
        tie = (WX0 - 10 if side == 0 else WX1 + 10, WY0 + 300)
        bot0 = (WX0 - 40 if side == 0 else WX1 - 30) + sw
        bot1 = (WX0 + 30 if side == 0 else WX1 + 40) + sw
        poly = [(top0, WY0 - 30), (top1, WY0 - 30), (tie[0] + 18, tie[1]), (bot1, WY1 + 10), (bot0, WY1 + 10), (tie[0] - 18, tie[1])]
        ld.polygon(poly, fill=(236, 226, 212, 235))
        for k in range(1, 5):
            u = k / 5
            ld.line([(top0 + (top1 - top0) * u, WY0 - 30), (tie[0] - 10 + 20 * u, tie[1]), (bot0 + (bot1 - bot0) * u, WY1 + 10)], fill=(210, 196, 180, 235), width=3)
        ld.ellipse((tie[0] - 22, tie[1] - 10, tie[0] + 22, tie[1] + 10), fill=(196, 130, 80, 255))
    ld.rectangle((WX0 - 70, WY0 - 44, WX1 + 70, WY0 - 30), fill=(120, 86, 60, 255))
    c.alpha_composite(L)
    # cahaya naik
    paste(c, radial_glow(260, (255, 220, 160, 150), 1.6), (WX0 + WX1) / 2, WY1 - 120, 0.4 + 0.5 * P)
    d = ImageDraw.Draw(c)
    nb = int(10 + 26 * P)
    for k in range(nb):
        ph = (t * 0.05 + k * 0.071) % 1
        x = (WX0 + WX1) / 2 + 160 * math.sin(k * 2.1 + ph * 3)
        y = WY1 - 100 - ph * 760
        r = 4 + 4 * math.sin(k) ** 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 190, int(230 * (1 - ph) ** 0.7)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.04)), 0.010, (300, 1500, 0.004), 2433)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead" if i % 2 else "sparkle", 2434 + i), st + 0.3, 0.045, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2460)
    return finish(x, s, SEQ, rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🕊️", PH,
    "Ya Allah, ampunilah aku, rahmatilah aku, dan pertemukanlah aku dengan Ar-Rafiiqul A'laa (teman yang paling tinggi).",
    "Dari 'Aisyah radhiyallahu 'anha: Aku mendengar Nabi shallallahu 'alaihi wa sallam, ketika beliau bersandar kepadaku, berdoa: \"Allaahummaghfir lii warhamnii wa alhiqnii bir rafiiq.\" (HR. Al-Bukhari no. 5674, Muslim no. 2444)",
    "#doaterakhirrasulullah #rafiiqulala #sirahnabi #rindurasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 243, "Doa Terakhir", "Sang Kekasih", "wa alhiqnii bir rafiiqil a‘laa", INK, ACC, 140, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
