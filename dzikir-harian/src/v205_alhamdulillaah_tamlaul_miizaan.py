"""205 · “Alhamdulillaah tamla-ul miizaan, wa subhaanallaahi walhamdulillaah tamla-aani maa bainas samaawaati wal ardh” (HR. Muslim no. 223).
Gaya: bejana kaca timbangan yang terisi cairan cahaya setiap “Alhamdulillaah”, lalu butir-butir cahaya memenuhi ruang antara langit dan bumi setiap “Subhaanallaahi walhamdulillaah”."""
from common import *
from rich2 import *

NAME = "205_alhamdulillaah_tamlaul_miizaan"
INK = (232, 240, 236); ACC = (130, 220, 190); BG = (12, 36, 40)
PH = [("الْحَمْدُ لِلَّهِ", "Alhamdulillaah", "Segala puji bagi Allah", 120),
      ("سُبْحَانَ اللهِ وَالْحَمْدُ لِلَّهِ", "Subhaanallaahi walhamdulillaah", "Mahasuci Allah dan segala puji bagi Allah", 104)]
REPS = 6
E = dict(no=205, title="Pujian yang Memenuhi Timbangan", sub="Dua kalimat ringan dengan bobot yang luar biasa",
         story=[("Rasulullah pernah menyebutkan sederet amal", "beserta perumpamaan yang menakjubkan…"),
                ("Bersuci adalah separuh iman,", "dan satu kalimat pujian memenuhi timbangan"),
                ("Dua kalimat lainnya bahkan memenuhi", "ruang antara langit dan bumi")],
         words=[("الْحَمْدُ", "segala puji"), ("تَمْلَأُ", "memenuhi"), ("الْمِيزَانَ", "timbangan"),
                ("سُبْحَانَ", "Mahasuci"), ("السَّمَاوَاتِ", "langit-langit"), ("الْأَرْضِ", "bumi")],
         tips=["Satu kalimat pujian ini memenuhi timbangan amal", "Ucapkan perlahan, rasakan bobotnya",
               "Pujian untuk nikmat yang kusadari dan yang tidak kusadari", "Langit dan bumi penuh oleh kalimat ini",
               "Ringan di lisan, berat di timbangan", "Allah Mahasuci dari segala kekurangan", "Penuhi hari ini dengan pujian"],
         msg=("Kalimat seringan napas,", "bobotnya memenuhi langit dan bumi"),
         dalil="“Bersuci adalah separuh iman. Alhamdulillaah memenuhi timbangan. Subhaanallaah walhamdulillaah keduanya memenuhi apa yang ada di antara langit dan bumi. Shalat adalah cahaya, sedekah adalah bukti, sabar adalah sinar, dan Al-Qur’an adalah hujjah bagimu atau atasmu.”",
         src="HR. MUSLIM NO. 223", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", dsize=42,
         virt=[("“Alhamdulillaah” memenuhi timbangan amal.", "HR. MUSLIM NO. 223"),
               ("“Subhaanallaah walhamdulillaah” memenuhi ruang antara langit dan bumi.", "HR. MUSLIM NO. 223")],
         when=[("SETELAH BERSUCI", "Sebagaimana hadits ini diawali dengan wudhu"),
               ("SETELAH SHALAT", "Bersama tasbih, tahmid, dan takbir"),
               ("KAPAN SAJA", "Saat berjalan, menunggu, atau bekerja")],
         points=["Jangan meremehkan dzikir yang ringan.",
                 "Wudhu, shalat, sedekah, sabar: paket amal yang saling menguatkan.",
                 "Biasakan memuji Allah atas setiap keadaan."],
         reflect="Berapa kali hari ini lisanku memuji Allah, dibanding mengeluh?",
         panel=(10, 30, 34, 244), dot_y=660, tip_y=1760, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
JX, JY, JW, JH = 540, 1290, 380, 460

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 30, 40)), (0.6, (14, 44, 48)), (1, (8, 24, 28))])
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 1640, W, H), fill=(10, 26, 30))
    _c["bg"] = bg
    m = Image.new("L", (JW, JH), 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle((0, 60, JW - 1, JH - 1), 90, fill=255); md.rectangle((JW * 0.25, 0, JW * 0.75, 100), fill=255)
    _c["jm"] = m
    gl = Image.new("RGBA", (JW + 20, JH + 20), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.rounded_rectangle((10, 70, JW + 9, JH + 9), 90, outline=(200, 240, 230, 200), width=6)
    gd.rectangle((10 + JW * 0.25, 10, 10 + JW * 0.75, 76), outline=(200, 240, 230, 200), width=6)
    gd.rounded_rectangle((10 + JW * 0.2, 0, 10 + JW * 0.8, 22), 8, fill=(200, 240, 230, 220))
    gd.line([(50, 160), (50, JH - 60)], fill=(255, 255, 255, 90), width=10)
    gd.line([(80, 180), (80, 260)], fill=(255, 255, 255, 60), width=6)
    _c["glass"] = gl
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # hitung isi bejana (tiap "Alhamdulillaah") dan isi langit (tiap frasa ke-2)
    n1 = n2 = 0.0
    for i, (s, e, _) in enumerate(SEQ):
        u = clamp((t - s) / max(0.5, e - s))
        if i % 2 == 0: n1 += u
        else: n2 += u
    if cov: n1, n2 = REPS * 0.75, REPS * 0.75
    lvl = n1 / REPS; sky = n2 / REPS
    # butir cahaya antara langit dan bumi
    rng = np.random.default_rng(205); d = ImageDraw.Draw(c)
    NPT = 220
    for i in range(int(NPT * sky)):
        x = rng.uniform(30, W - 30); y0 = rng.uniform(820, 1620); ph = rng.uniform(0, 6.28)
        y = y0 + 12 * math.sin(t * 0.6 + ph); r = rng.uniform(1.5, 4)
        al = int(200 * (0.6 + 0.4 * math.sin(t * 1.5 + ph)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(190, 255, 225, al))
    # cairan cahaya dalam bejana
    liquid = Image.new("RGBA", (JW, JH), (0, 0, 0, 0)); ld = ImageDraw.Draw(liquid)
    top = JH - (JH - 70) * lvl
    pts = [(x, top + 8 * math.sin(x / 40 + t * 2)) for x in range(0, JW + 1, 10)]
    ld.polygon(pts + [(JW, JH), (0, JH)], fill=(120, 230, 190, 210))
    ld.polygon([(x, y + 14) for x, y in pts] + [(JW, JH), (0, JH)], fill=(80, 200, 160, 220))
    clip = Image.new("RGBA", (JW, JH), (0, 0, 0, 0)); clip.paste(liquid, (0, 0), A["jm"])
    paste(c, radial_glow(300, (140, 255, 210, 90), 2), JX, JY + JH / 2 - (JH - 70) * lvl / 2, 0.3 + 0.7 * lvl)
    c.alpha_composite(clip, (JX - JW // 2, JY - JH // 2))
    c.alpha_composite(A["glass"], (JX - JW // 2 - 10, JY - JH // 2 - 10))
    if not cov and T["SEQ0"] < t < T["T1"] + 1:
        paste(c, text_img("TIMBANGAN", "sans", 24, ACC, weight=700, track=6), JX, JY + JH / 2 + 50, 0.8)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (165, 0.3), (220, 0.2), (277.2, 0.06)), 0.010, (300, 2500, 0.004), 2051)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 2 == 0 else "sparkle", 2052 + i), st + 0.2, 0.06 if i % 2 == 0 else 0.04, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2080)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "⚖️", PH,
    "Segala puji bagi Allah. Mahasuci Allah dan segala puji bagi Allah.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Bersuci adalah separuh iman. Alhamdulillaah memenuhi timbangan. Subhaanallaah walhamdulillaah keduanya memenuhi apa yang ada di antara langit dan bumi. Shalat adalah cahaya, sedekah adalah bukti, sabar adalah sinar, dan Al-Qur'an adalah hujjah bagimu atau atasmu.\" (HR. Muslim no. 223)",
    "#alhamdulillah #subhanallah #timbanganamal #dzikirringan #mizan")


def cover(im):
    std_cover(im, BG, 205, "Memenuhi Timbangan,", "Memenuhi Langit & Bumi", "alhamdulillaah tamla-ul miizaan", INK, ACC, 100, 92)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
