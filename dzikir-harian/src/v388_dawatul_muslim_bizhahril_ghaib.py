"""388 · Doa untuk saudara tanpa sepengetahuannya — “Da‘watul mar'il muslimi li akhiihi bizhahril ghaibi mustajaabah, ‘inda ra'sihi malakun muwakkal, kullamaa da‘aa li akhiihi bikhairin qaalal malakul muwakkalu bihi: aamiin, wa laka bimitsl” (HR. Muslim no. 2733).
Gaya: surat pos udara vintage — amplop bergaris merah-biru, perangko, dan cap pos; amplop-amplop doa terbang dari meja menuju berbagai alamat di peta dunia yang pudar, lalu setiap amplop yang terkirim memantulkan amplop emas kembali ke pengirim dengan cap “wa laka bimitsl”. Tanpa sosok manusia."""
from rich3 import *

NAME = "388_dawatul_muslim_bizhahril_ghaib"
INK = (50, 46, 60); ACC = (200, 50, 50); BG = (240, 232, 214)
PH = [("وَلَكَ بِمِثْلٍ", "Wa laka bimitsl", "Dan untukmu (kebaikan) yang serupa", 120)]
REPS = 16
E = dict(no=388, title="Doa untuk Saudara Diam-diam", sub="Setiap doa kembali kepada pengirimnya",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: doa seorang muslim untuk saudaranya", "tanpa sepengetahuannya adalah mustajab."),
                ("Di sisi kepalanya ada malaikat yang ditugaskan.", "Setiap kali ia mendoakan kebaikan untuk saudaranya,"),
                ("malaikat itu berkata: “Aamiin, dan untukmu yang serupa.”", "")],
         words=[("دَعْوَةُ", "doa"), ("بِظَهْرِ الْغَيْبِ", "tanpa sepengetahuannya"), ("مُسْتَجَابَةٌ", "dikabulkan"),
                ("مُوَكَّلٌ", "ditugaskan"), ("بِمِثْلٍ", "yang serupa")],
         tips=["Sebut nama saudaramu dalam doa", "Doakan orang tua dan guru setiap shalat",
               "Doakan yang sedang sakit dan berduka", "Doakan teman yang sedang ujian",
               "Doakan saudara muslim di seluruh dunia", "Rahasiakan doamu untuk mereka"],
         msg=("Doa yang kau kirim diam-diam", "kembali kepadamu berlipat"),
         dalil="Allah Ta'ala berfirman: “Dan orang-orang yang datang sesudah mereka berdoa: Ya Tuhan kami, ampunilah kami dan saudara-saudara kami yang telah beriman lebih dahulu dari kami.”",
         src="QS. AL-HASYR: 10", says="", dsize=40,
         virt=[("Doa yang paling cepat dikabulkan adalah doa seseorang untuk saudaranya tanpa sepengetahuannya.", "HR. ABU DAWUD NO. 1535"),
               ("Ya Tuhanku, ampunilah aku, kedua orang tuaku, dan siapa pun yang masuk ke rumahku dengan beriman, dan semua orang yang beriman.", "QS. NUH: 28")],
         when=[("SAAT SUJUD", "Sebut nama mereka"),
               ("SETELAH SHALAT", "Doakan semua mukmin"),
               ("SEPERTIGA MALAM", "Doa rahasia")],
         points=["Doa untuk saudara tanpa ia tahu adalah mustajab.",
                 "Malaikat mengaminkan dan mendoakan yang serupa.",
                 "Mendoakan orang lain kembali kepada diri sendiri."],
         reflect="Siapa tiga orang yang akan kudoakan diam-diam malam ini?",
         panel=(246, 240, 226, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
HOME = (540, 1600)
DEST = [(230, 1060, "ayah & ibu"), (880, 1040, "guru"), (190, 1330, "sahabat"), (900, 1320, "yang sakit"), (540, 990, "umat")]


def envelope(c, x, y, s, ang, gold=False):
    w, h = int(150 * s), int(96 * s)
    im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    base = (250, 226, 140) if gold else (250, 248, 240)
    d.rectangle((4, 4, w + 4, h + 4), fill=base, outline=(150, 140, 120))
    if not gold:
        k = 0
        for xx in range(4, w + 4, int(18 * s)):
            col = (200, 50, 50) if k % 2 == 0 else (40, 70, 160)
            d.polygon([(xx, 4), (xx + 9 * s, 4), (xx + 4 * s, 4 + 7 * s), (xx - 5 * s, 4 + 7 * s)], fill=col)
            d.polygon([(xx, h + 4), (xx + 9 * s, h + 4), (xx + 14 * s, h - 3 * s), (xx + 5 * s, h - 3 * s)], fill=col)
            k += 1
    d.line([(4, 4), (w / 2 + 4, h * 0.55 + 4), (w + 4, 4)], fill=(150, 140, 120), width=2)
    d.rectangle((w - 30 * s, 14 * s, w - 4 * s, 40 * s), fill=(200, 80, 70) if not gold else (220, 160, 60))
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    c.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 2, 3881)
    c = Image.fromarray(np.clip(np.stack([236 + 10 * n, 226 + 10 * n, 204 + 10 * n], -1), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # peta pudar: benua sederhana
    for (x, y, rx, ry) in ((230, 1150, 170, 110), (520, 1110, 120, 160), (840, 1150, 200, 120), (300, 1420, 110, 80), (860, 1440, 130, 80)):
        d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=(214, 200, 170))
    for y in range(980, 1560, 70):
        d.line([(60, y), (W - 60, y)], fill=(220, 208, 184), width=1)
    for x in range(100, W, 110):
        d.line([(x, 960), (x, 1560)], fill=(220, 208, 184), width=1)
    # meja
    d.rectangle((0, 1580, W, H), fill=(150, 110, 80))
    for (x, y, lab) in DEST:
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=ACC)
        d.text((x, y + 26), lab, font=font("hand", 30), fill=INK, anchor="mm")
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 30.5 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    per = 7.0
    for k, (x, y, lab) in enumerate(DEST):
        ph = ((tt + k * per / len(DEST) * 1.0) % (per * 1.6)) / per
        if ph < 0.55:
            u = ease(ph / 0.55)
            px = HOME[0] + (x - HOME[0]) * u; py = HOME[1] + (y - HOME[1]) * u - 160 * math.sin(math.pi * u)
            # jejak putus-putus
            for j in range(0, int(u * 20)):
                v = j / 20
                qx = HOME[0] + (x - HOME[0]) * v; qy = HOME[1] + (y - HOME[1]) * v - 160 * math.sin(math.pi * v)
                d.ellipse((qx - 2, qy - 2, qx + 2, qy + 2), fill=(150, 140, 130))
            envelope(c, px, py, 0.6, 10 * math.sin(tt + k), False)
            d = ImageDraw.Draw(c)
        elif ph < 0.65:
            a = int(255 * (1 - (ph - 0.55) / 0.1))
            d.ellipse((x - 40, y - 40, x + 40, y + 40), outline=ACC + (a,), width=4)
            d.text((x, y - 56), "aamiin", font=font("hand", 32), fill=ACC + (a,), anchor="mm")
        elif ph < 1.15:
            u = ease((ph - 0.65) / 0.5)
            px = x + (HOME[0] - x) * u; py = y + (HOME[1] - 60 - y) * u - 100 * math.sin(math.pi * u)
            paste(c, radial_glow(50, (255, 220, 120, 140), 1.5), px, py, 1)
            envelope(c, px, py, 0.55, -8 * math.sin(tt + k), True)
            d = ImageDraw.Draw(c)
    # tumpukan amplop emas di meja
    n = int((tt / (per * 1.6)) * 3) % 8 + 1
    for j in range(n):
        envelope(c, 860 + (j % 2) * 10, 1650 - j * 10, 0.6, -4 + j, True)
    d = ImageDraw.Draw(c)
    d.ellipse((HOME[0] - 70, HOME[1] - 10, HOME[0] + 70, HOME[1] + 30), fill=(120, 84, 60))
    d.rounded_rectangle((180, 1620, 520, 1670), 20, fill=(250, 244, 230), outline=ACC, width=2)
    d.text((350, 1645), "wa laka bimitsl", font=font("hand", 34), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3880, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("paper", "sparkle"))


CAPTION = make_caption2(E, "✉️", PH,
    "Doa untuk saudara tanpa sepengetahuannya dikabulkan, dan malaikat berkata: untukmu yang serupa.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Doa seorang muslim untuk saudaranya tanpa sepengetahuannya adalah mustajab. Di sisi kepalanya ada malaikat yang ditugaskan; setiap kali ia mendoakan kebaikan untuk saudaranya, malaikat itu berkata: Aamiin, dan untukmu yang serupa.\" (HR. Muslim no. 2733)",
    "#doa #ukhuwah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 388, "Doa untuk", "Saudara Diam-diam", "wa laka bimitsl", INK, ACC, 124, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
