"""267 · Ucapan Nabi Ya‘qub ‘alaihissalam: “Fallaahu khairun haafizhaa, wa huwa arhamur raahimiin” (QS. Yusuf: 64) — dzikir menitipkan orang-orang tercinta kepada Allah.
Gaya: origami kertas — dahan kertas lipat di tengah hujan rintik, sarang anyaman kertas berisi telur-telur kecil; seekor burung origami besar membentangkan sayap melindungi sarang, tetes hujan memantul di sayapnya."""
from rich3 import *

NAME = "267_fallaahu_khairun_haafizhaa"
INK = (44, 52, 66); ACC = (214, 98, 70); BG = (226, 232, 236)
PH = [("فَاللَّهُ خَيْرٌ حَافِظًا", "Fallaahu khairun haafizhaa", "Maka Allah adalah sebaik-baik Penjaga", 116),
      ("وَهُوَ أَرْحَمُ الرَّاحِمِينَ", "wa huwa arhamur raahimiin", "dan Dia Maha Penyayang di antara para penyayang", 110)]
REPS = 7
E = dict(no=267, title="Sebaik-baik Penjaga", sub="Ucapan Nabi Ya‘qub saat melepas putranya",
         story=[("Putra-putra Ya‘qub meminta izin membawa Bunyamin ke Mesir.", "Hati sang ayah teringat Yusuf yang dulu hilang…"),
                ("Ia berkata: “Bagaimana aku mempercayakannya kepada kalian,", "sebagaimana dahulu aku mempercayakan saudaranya?”"),
                ("Lalu Ya‘qub menyerahkan semuanya kepada Allah:", "“Maka Allah adalah sebaik-baik Penjaga.”")],
         words=[("خَيْرٌ", "sebaik-baik"), ("حَافِظًا", "Penjaga, Pemelihara"), ("أَرْحَمُ", "Yang paling penyayang"),
                ("الرَّاحِمِينَ", "di antara para penyayang"), ("فَاللَّهُ", "maka Allah")],
         tips=["Titipkan anak-anakmu kepada Allah", "Ucapkan saat melepas keluarga bepergian",
               "Penjagaan manusia terbatas, penjagaan Allah tidak", "Cemas boleh, tapi serahkan pada-Nya",
               "Rahmat Allah melebihi kasih sayang orang tua", "Ikhtiar tetap, tawakal menyertai"],
         msg=("Sayap orang tua tak selalu sampai;", "tetapi penjagaan Allah tak pernah lengah"),
         dalil="Allah Ta’ala berfirman: “Berkata Ya‘qub: Bagaimana aku akan mempercayakannya (Bunyamin) kepadamu, kecuali seperti aku telah mempercayakan saudaranya (Yusuf) kepada kamu dahulu? Maka Allah adalah sebaik-baik Penjaga dan Dia adalah Maha Penyayang di antara para penyayang.”",
         src="QS. YUSUF: 64", says="", dsize=40,
         virt=[("Allah lebih penyayang terhadap hamba-hamba-Nya daripada seorang ibu terhadap anaknya.", "HR. AL-BUKHARI NO. 5999 · MUSLIM NO. 2754"),
               ("Jagalah Allah, niscaya Allah akan menjagamu.", "HR. AT-TIRMIDZI NO. 2516")],
         when=[("SAAT MELEPAS ANAK", "Sekolah, merantau, atau bepergian"),
               ("SAAT CEMAS PADA KELUARGA", "Menitipkan mereka kepada Allah"),
               ("SAAT BERPISAH", "Menyerahkan penjagaan kepada-Nya")],
         points=["Ya‘qub tetap berikhtiar: ia meminta janji dari anak-anaknya.",
                 "Namun hatinya bersandar sepenuhnya kepada penjagaan Allah.",
                 "Allah menjaga Bunyamin, bahkan mempertemukan kembali dengan Yusuf."],
         reflect="Siapa yang paling kucemaskan saat ini — sudahkah kutitipkan ia kepada Allah?",
         panel=(232, 236, 240, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
NX, NY = W / 2, 1420
rng = np.random.default_rng(2671)
RAIN = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(0.7, 1.3)) for _ in range(70)]
_c = {}


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, BG + (255,)), (1, (196, 206, 214, 255))])
    d = ImageDraw.Draw(bg)
    # dahan kertas lipat (segmen bersudut, dua sisi terang-gelap)
    pts = [(0, 1500), (260, 1470), (420, 1490), (NX, 1470), (760, 1440), (W, 1400)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d.polygon([(x0, y0), (x1, y1), (x1, y1 + 26), (x0, y0 + 26)], fill=(150, 110, 80))
        d.polygon([(x0, y0 + 26), (x1, y1 + 26), (x1, y1 + 40), (x0, y0 + 40)], fill=(110, 80, 56))
    for (x, y, s) in ((180, 1480, -1), (880, 1420, 1)):
        d.polygon([(x, y), (x + s * 90, y - 80), (x + s * 140, y - 40)], fill=(120, 170, 110))
        d.polygon([(x, y), (x + s * 140, y - 40), (x + s * 60, y - 10)], fill=(90, 140, 90))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    # hujan (garis tipis lambat, bergerak halus)
    for x, ph, sp in RAIN:
        y = 760 + ((ph + tt * 0.12 * sp) % 1) * (H - 760)
        d.line([(x, y), (x - 6, y + 30)], fill=(140, 160, 180), width=2)
    # sarang & burung digambar pada lapisan lalu diperbesar 1.5x di sekitar sarang
    base = c; c = layer(); d = ImageDraw.Draw(c)
    d.polygon([(NX - 150, NY - 30), (NX + 150, NY - 30), (NX + 120, NY + 40), (NX - 120, NY + 40)], fill=(196, 160, 110))
    for k in range(6):
        y = NY - 28 + k * 11
        d.line([(NX - 148 + k * 5, y), (NX + 148 - k * 5, y)], fill=(160, 120, 80), width=3)
    for k, ex in enumerate((-60, 0, 60)):
        d.ellipse((NX + ex - 30, NY - 76, NX + ex + 30, NY - 20), fill=(246, 242, 232), outline=(190, 184, 170), width=2)
    # burung origami: sayap membentang sesuai progres (melindungi)
    q = ease(clamp(P * 1.6))
    by = NY - 150 - 20 * (1 - q) + 4 * math.sin(tt * 0.8)
    span = 120 + 260 * q
    lift = 140 * (1 - q) + 20
    body = [(NX - 90, by + 40), (NX + 90, by + 40), (NX + 30, by - 20), (NX - 40, by - 20)]
    # sayap kiri & kanan (faset terang/gelap)
    for s in (-1, 1):
        tip = (NX + s * span, by - lift + 60 * q)
        d.polygon([(NX + s * 10, by - 10), tip, (NX + s * span * 0.55, by + 60 * q + 10)], fill=(232, 110, 80) if s < 0 else (210, 90, 66))
        d.polygon([(NX + s * 10, by - 10), (NX + s * span * 0.55, by + 60 * q + 10), (NX + s * 40, by + 40)], fill=(190, 76, 58))
    d.polygon(body, fill=(240, 130, 96))
    # kepala & paruh
    d.polygon([(NX + 30, by - 20), (NX + 80, by - 90), (NX + 60, by - 10)], fill=(232, 110, 80))
    d.polygon([(NX + 80, by - 90), (NX + 112, by - 84), (NX + 76, by - 76)], fill=(240, 190, 90))
    d.polygon([(NX - 40, by - 20), (NX - 120, by - 60), (NX - 90, by + 40)], fill=(200, 86, 62))
    # tetes memantul di sayap
    if q > 0.5:
        for k in range(5):
            ph = (tt * 0.9 + k * 0.2) % 1
            sx = NX + (k - 2) * span * 0.35
            sy = by - lift + 60 * q + 20 - ph * 50
            r = 6 * (1 - ph)
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(170, 200, 230))
    SC = 1.5
    big = c.crop((int(NX - W / 2 / SC), int(NY - 700 / SC), int(NX + W / 2 / SC), int(NY + 300 / SC))).resize((W, 1000), Image.BICUBIC)
    c = base; c.alpha_composite(big, (0, int(NY - 700)))
    if P > 0.9: paste(c, radial_glow(200, (255, 230, 180, 90), 1.6), NX, NY - 60, (P - 0.9) / 0.1)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2670, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.2), (185, 0.05)), ("drop", "paper"), noise=(1500, 6000, 0.004))


CAPTION = make_caption2(E, "🕊️", PH,
    "Maka Allah adalah sebaik-baik Penjaga, dan Dia Maha Penyayang di antara para penyayang.",
    "Allah Ta'ala berfirman: \"Berkata Ya'qub: Bagaimana aku akan mempercayakannya (Bunyamin) kepadamu, kecuali seperti aku telah mempercayakan saudaranya (Yusuf) kepada kamu dahulu? Maka Allah adalah sebaik-baik Penjaga dan Dia adalah Maha Penyayang di antara para penyayang.\" (QS. Yusuf: 64)",
    "#nabiyaqub #tawakal #keluarga #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 267, "Sebaik-baik", "Penjaga", "fallaahu khairun haafizhaa", INK, ACC, 150, 160)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
