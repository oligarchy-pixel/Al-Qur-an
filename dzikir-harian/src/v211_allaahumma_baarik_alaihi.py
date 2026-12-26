"""211 · Mendoakan keberkahan saat takjub — “Allaahumma baarik ‘alaihi” (HR. Ibnu Majah no. 3509, Ahmad no. 15980; “Al-‘ainu haqq” HR. Muslim no. 2188).
Gaya: ilustrasi botani bergaya gravir di atas kertas krem — bunga mekar besar dengan urat kelopak bertinta sepia; cincin keemasan keberkahan melingkupinya seiring dzikir."""
from common import *
from rich2 import *

NAME = "211_allaahumma_baarik_alaihi"
INK = (60, 44, 34); ACC = (168, 112, 40); BG = (244, 236, 218)
PH = [("اللَّهُمَّ بَارِكْ عَلَيْهِ", "Allaahumma baarik ‘alaihi", "Ya Allah, berkahilah dia", 110),
      ("بَارَكَ اللهُ فِيهِ", "Baarakallaahu fiih", "Semoga Allah memberkahinya", 110)]
REPS = 6
E = dict(no=211, title="Saat Kagum, Doakan Keberkahan", sub="Adab mencegah ‘ain yang diajarkan Rasulullah",
         story=[("‘Amir bin Rabi‘ah melihat Sahl bin Hunaif mandi,", "lalu memuji keindahan kulitnya dengan takjub…"),
                ("Seketika Sahl jatuh tak sadarkan diri.", "Rasulullah pun bertanya dengan tegas:"),
                ("“Mengapa salah seorang dari kalian membunuh saudaranya?", "Mengapa engkau tidak mendoakan keberkahan?”")],
         words=[("بَارِكْ", "berkahilah"), ("عَلَيْهِ", "atasnya / dia"), ("بَارَكَ", "semoga memberkahi"),
                ("فِيهِ", "padanya"), ("الْعَيْنُ", "pandangan (‘ain)"), ("حَقٌّ", "benar adanya")],
         tips=["Kagum boleh, asal diiringi doa", "Ucapkan untuk anak, rumah, atau harta orang lain",
               "Ucapkan pula untuk nikmat diri sendiri", "Lawan rasa iri dengan mendoakan kebaikan",
               "Keberkahan menjaga nikmat agar tetap utuh", "Semua keindahan berasal dari Allah"],
         msg=("Pandangan bisa melukai,", "doa keberkahan menjaganya"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Mengapa salah seorang di antara kalian membunuh saudaranya? Jika engkau melihat sesuatu yang menakjubkan (pada saudaramu), maka doakanlah keberkahan untuknya.”\n\n“Al-‘ainu haqq — pengaruh ‘ain itu benar adanya.”",
         src="HR. IBNU MAJAH NO. 3509 · AHMAD NO. 15980 · MUSLIM NO. 2188", says="", dsize=42,
         virt=[("Menjadi sebab tertolaknya pengaruh ‘ain dengan izin Allah.", "HR. IBNU MAJAH NO. 3509"),
               ("Mengubah rasa kagum dan iri menjadi doa kebaikan untuk saudara.", "ADAB ISLAMI")],
         when=[("SAAT TAKJUB", "Melihat sesuatu yang indah pada orang lain"),
               ("PADA DIRI SENDIRI", "Saat mengagumi nikmat milik sendiri"),
               ("SAAT MEMUJI", "Ketika memuji anak, karya, atau rumah orang lain")],
         how="Intinya mendoakan keberkahan: “Allaahumma baarik ‘alaihi”, “Baarakallaahu fiih”, atau yang semakna",
         points=["‘Ain itu nyata; adab pencegahannya sederhana.",
                 "Pujian hendaknya selalu disertai doa.",
                 "Membiasakan lisan berkata “baarakallaahu fiik” saat kagum."],
         reflect="Saat melihat nikmat orang lain, yang pertama muncul di hatiku: iri atau doa?",
         panel=(246, 240, 226, 248), dot_y=660, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.6) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
FX, FY = 540, 1250

_c = {}
def petal(w, h, col, ink):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, w - 1, h - 1), fill=col, outline=ink + (255,), width=3)
    for k in (-1, 1):
        d.line([(w / 2, h * 0.9), (w / 2 + k * w * 0.22, h * 0.25)], fill=ink + (90,), width=2)
    d.line([(w / 2, h * 0.15), (w / 2, h * 0.95)], fill=ink + (110,), width=2)
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 120, 2, 2111)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.97 + 0.035 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # batang & daun
    d.line([(FX, FY + 60), (FX - 30, FY + 300), (FX + 10, 1800)], fill=INK, width=8)
    for side, y in ((-1, 1460), (1, 1580), (-1, 1680)):
        lf = Image.new("RGBA", (260, 110), (0, 0, 0, 0)); ld = ImageDraw.Draw(lf)
        ld.ellipse((0, 0, 259, 109), fill=(150, 170, 120), outline=INK + (255,), width=3)
        ld.line([(10, 55), (250, 55)], fill=INK + (200,), width=2)
        for k in range(1, 7): ld.line([(k * 36, 55), (k * 36 + 24, 20)], fill=INK + (140,), width=2); ld.line([(k * 36, 55), (k * 36 + 24, 90)], fill=INK + (140,), width=2)
        lf = lf.rotate(25 * side, expand=True, resample=Image.BICUBIC)
        if side < 0: lf = lf.transpose(Image.FLIP_LEFT_RIGHT)
        bg.alpha_composite(lf, (int(FX + side * 130 - lf.width / 2), int(y - lf.height / 2)))
    _c["bg"] = bg
    fl = Image.new("RGBA", (760, 760), (0, 0, 0, 0))
    for layer, (n_, r, pw, ph, col) in enumerate(((10, 220, 170, 280, (226, 150, 150)), (8, 150, 140, 220, (236, 170, 168)), (6, 80, 110, 160, (246, 196, 190)))):
        for i in range(n_):
            a = 360 * i / n_ + layer * 17
            p = petal(pw, ph, col, INK).rotate(-a, expand=True, resample=Image.BICUBIC)
            cx = 380 + r * 0.55 * math.sin(math.radians(a)); cy = 380 - r * 0.55 * math.cos(math.radians(a))
            fl.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    dd = ImageDraw.Draw(fl)
    for k in range(18):
        a = k * 20; dd.ellipse((380 + 30 * math.cos(math.radians(a)) - 7, 380 + 30 * math.sin(math.radians(a)) - 7, 380 + 30 * math.cos(math.radians(a)) + 7, 380 + 30 * math.sin(math.radians(a)) + 7), fill=(210, 160, 60), outline=INK)
    _c["fl"] = fl
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    sway = 0 if cov else 2.0 * math.sin(t * 0.6)
    fl = A["fl"].rotate(sway, resample=Image.BICUBIC)
    paste(c, radial_glow(420, (255, 220, 140, int(40 + 90 * P)), 2), FX, FY, P)
    paste(c, fl, FX, FY, 1, 0.92 + 0.04 * math.sin(t * 0.5))
    # cincin keberkahan
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    R = 400
    d.arc((FX - R, FY - R, FX + R, FY + R), -90, -90 + 360 * P, fill=ACC + (220,), width=5)
    for k in range(int(36 * P)):
        a = math.radians(-90 + k * 10 + t * 6)
        x, y = FX + R * math.cos(a), FY + R * math.sin(a)
        s = 5 + 3 * math.sin(t * 3 + k)
        d.polygon([(x, y - s * 2), (x + s * 0.6, y), (x, y + s * 2), (x - s * 0.6, y)], fill=(230, 180, 80, 230))
    c.alpha_composite(L)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((130.8, 0.4), (164.8, 0.25), (196, 0.25), (261.6, 0.06)), 0.010, (2000, 6000, 0.002), 2112)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle" if i % 2 else "bead", 2113 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2140)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌸", PH,
    "Ya Allah, berkahilah dia. Semoga Allah memberkahinya.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Mengapa salah seorang di antara kalian membunuh saudaranya? Jika engkau melihat sesuatu yang menakjubkan (pada saudaramu), maka doakanlah keberkahan untuknya.\" (HR. Ibnu Majah no. 3509, Ahmad no. 15980). \"Al-'ainu haqq — pengaruh 'ain itu benar adanya.\" (HR. Muslim no. 2188)",
    "#ain #penyakitain #barakallah #doakeberkahan #adabislami")


def cover(im):
    std_cover(im, BG, 211, "Saat Kagum,", "Doakan Keberkahan", "allaahumma baarik ‘alaihi", INK, ACC, 120, 108)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
