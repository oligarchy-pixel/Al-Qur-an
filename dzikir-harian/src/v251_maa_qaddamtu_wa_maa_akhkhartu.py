"""251 · Doa sebelum salam: “Allaahummaghfir lii maa qaddamtu wa maa akhkhartu, wa maa asrartu wa maa a‘lantu, wa maa asraftu, wa maa anta a‘lamu bihi minnii, antal muqaddimu wa antal mu-akhkhiru, laa ilaaha illaa ant” (HR. Muslim no. 771).
Gaya: pantai senja dilihat dari atas — jejak-jejak kaki di pasir basah satu per satu dihapus lembut oleh ombak yang datang, hingga pasir kembali bersih berkilau."""
from rich3 import *

NAME = "251_maa_qaddamtu_wa_maa_akhkhartu"
INK = (52, 44, 50); ACC = (214, 108, 70); BG = (248, 236, 222)
PH = [("اللَّهُمَّ اغْفِرْ لِي مَا قَدَّمْتُ وَمَا أَخَّرْتُ", "Allaahummaghfir lii maa qaddamtu wa maa akhkhartu", "Ya Allah, ampunilah aku atas apa yang telah aku dahulukan dan yang aku akhirkan", 84),
      ("وَمَا أَسْرَرْتُ وَمَا أَعْلَنْتُ وَمَا أَسْرَفْتُ", "wa maa asrartu wa maa a‘lantu wa maa asraftu", "yang aku rahasiakan, yang aku tampakkan, dan yang aku lampaui batas", 80),
      ("وَمَا أَنْتَ أَعْلَمُ بِهِ مِنِّي", "wa maa anta a‘lamu bihi minnii", "serta apa yang Engkau lebih mengetahuinya daripada aku", 96),
      ("أَنْتَ الْمُقَدِّمُ وَأَنْتَ الْمُؤَخِّرُ لَا إِلَٰهَ إِلَّا أَنْتَ", "antal muqaddimu wa antal mu-akhkhiru laa ilaaha illaa ant", "Engkaulah Yang Mendahulukan dan Yang Mengakhirkan, tiada ilah selain Engkau", 70)]
REPS = 3
E = dict(no=251, title="Hapus Semua Jejak Dosaku", sub="Doa terakhir sebelum salam",
         story=[("Di akhir shalat, setelah tasyahud,", "ada saat-saat yang sangat berharga untuk berdoa…"),
                ("Rasulullah shallallahu ‘alaihi wa sallam menutup shalatnya", "dengan memohon ampunan yang menyeluruh."),
                ("Yang lalu dan yang akan datang, yang tersembunyi dan yang tampak —", "bahkan yang tak kita sadari sekalipun.")],
         words=[("قَدَّمْتُ", "yang telah kulakukan"), ("أَخَّرْتُ", "yang kuakhirkan"), ("أَسْرَرْتُ", "yang kusembunyikan"),
                ("أَعْلَنْتُ", "yang kutampakkan"), ("أَسْرَفْتُ", "yang melampaui batas"), ("الْمُقَدِّمُ", "Yang Mendahulukan")],
         tips=["Sempatkan berdoa sebelum salam", "Ada dosa yang kita lupa, Allah tidak lupa",
               "Mintalah ampun atas yang tampak dan tersembunyi", "Jangan buru-buru salam",
               "Ombak ampunan lebih besar dari jejak dosa", "Akhiri shalat dengan tauhid", "Hadirkan rasa butuh kepada-Nya"],
         msg=("Seperti ombak yang menghapus jejak di pasir,", "ampunan-Nya mampu membersihkan segalanya"),
         dalil="Dari ‘Ali bin Abi Thalib radhiyallahu ‘anhu: … Kemudian yang terakhir beliau ucapkan di antara tasyahud dan salam adalah: “Allaahummaghfir lii maa qaddamtu wa maa akhkhartu, wa maa asrartu wa maa a‘lantu, wa maa asraftu, wa maa anta a‘lamu bihi minnii, antal muqaddimu wa antal mu-akhkhiru, laa ilaaha illaa ant.”",
         src="HR. MUSLIM NO. 771", says="", dsize=38,
         virt=[("Kemudian hendaklah ia memilih doa yang paling ia sukai, lalu berdoa dengannya.", "HR. AL-BUKHARI NO. 835 (TENTANG DOA SETELAH TASYAHUD)"),
               ("Katakanlah: Wahai hamba-hamba-Ku yang melampaui batas terhadap diri mereka, janganlah kalian berputus asa dari rahmat Allah.", "QS. AZ-ZUMAR: 53")],
         when=[("SEBELUM SALAM", "Setelah tasyahud akhir dan shalawat"),
               ("SAAT TERINGAT DOSA", "Memohon ampunan yang menyeluruh"),
               ("DI SEPERTIGA MALAM", "Waktu mustajab untuk istighfar")],
         points=["Doa ini mencakup seluruh dosa: waktu, keadaan, dan tingkatnya.",
                 "“Yang Engkau lebih mengetahuinya” — pengakuan atas keterbatasan diri.",
                 "Ditutup dengan tauhid: hanya Allah yang mengatur maju-mundurnya urusan."],
         reflect="Jejak apa yang kutinggalkan hari ini — dan sudahkah kumohonkan ampun atasnya?",
         panel=(250, 240, 228, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.2) for p in PH] * REPS, 0.9, 2, 3, 3)
DUR = T["DUR"]
NF = 18
FP = []
for k in range(NF):
    u = k / (NF - 1)
    x = 300 + 480 * u + 50 * math.sin(u * 7)
    y = 1700 - 760 * u
    FP.append((x + (18 if k % 2 else -18), y, (k % 2)))
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 70, 3, 2511)
    sand = np.array((232, 206, 168))[None, None] * (0.94 + 0.1 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(sand, 0, 255).astype(np.uint8)).convert("RGBA")
    foot = Image.new("L", (60, 110), 0); d = ImageDraw.Draw(foot)
    d.ellipse((10, 30, 50, 108), fill=255); d.ellipse((12, 8, 26, 24), fill=255); d.ellipse((28, 2, 42, 18), fill=255); d.ellipse((42, 10, 52, 22), fill=255)
    foot = foot.filter(ImageFilter.GaussianBlur(2))
    im = Image.new("RGBA", foot.size, (150, 116, 80, 0)); im.putalpha(foot.point(lambda v: v * 150 // 255))
    _c["foot"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.45 if cov else prog(t, SEQ)
    tt = 20 if cov else t
    # jejak kaki; hilang sesuai progres (dari yang terlama/terbawah)
    for k, (x, y, s) in enumerate(FP):
        gone = clamp(P * NF * 1.05 - k)
        if gone >= 1: continue
        im = A["foot"] if s else A["foot"].transpose(Image.FLIP_LEFT_RIGHT)
        im = im.rotate(-28, expand=True, resample=Image.BICUBIC)
        paste(c, im, x, y, 1 - ease(gone))
    # ombak dari kanan: garis buih bergelombang, maju-mundur
    lay = layer(); d = ImageDraw.Draw(lay)
    swell = 0.5 + 0.5 * math.sin(tt * 0.5)
    for b in range(3):
        base = W - 260 + b * 90 - swell * 110
        pts = [(base + 40 * math.sin(y / 90 + tt * 0.7 + b), y) for y in range(740, H + 20, 20)]
        poly = pts + [(W + 10, H + 20), (W + 10, 740)]
        cols = [(96, 168, 184, 150), (70, 140, 170, 200), (50, 110, 150, 240)]
        d.polygon(poly, fill=cols[b])
        d.line(pts, fill=(250, 250, 244, 230), width=8 - b * 2)
    c.alpha_composite(lay)
    # kilau pasir basah di area yang sudah bersih
    paste(c, radial_glow(260, (255, 236, 200, 90), 1.6), 540, 1700 - 760 * min(1, P), 0.6 * P)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.35), (98, 0.28), (130.8, 0.2), (196, 0.05)), 0.010, (300, 1600, 0.006), 2510)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop" if i % 2 else "bead", 2511 + i), st + 0.3, 0.05, ((-1) ** i) * 0.3)
    rich_sfx2(s, T, E, 2539)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌊", PH,
    "Ya Allah, ampunilah aku atas apa yang telah aku dahulukan dan yang aku akhirkan, yang aku rahasiakan dan yang aku tampakkan, yang aku lampaui batas, serta apa yang Engkau lebih mengetahuinya daripada aku. Engkaulah Yang Mendahulukan dan Yang Mengakhirkan, tiada ilah selain Engkau.",
    "Dari 'Ali bin Abi Thalib radhiyallahu 'anhu: Kemudian yang terakhir beliau ucapkan di antara tasyahud dan salam adalah: \"Allaahummaghfir lii maa qaddamtu wa maa akhkhartu, wa maa asrartu wa maa a'lantu, wa maa asraftu, wa maa anta a'lamu bihi minnii, antal muqaddimu wa antal mu-akhkhiru, laa ilaaha illaa ant.\" (HR. Muslim no. 771)",
    "#doasebelumsalam #istighfar #ampunan #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 251, "Hapus Semua", "Jejak Dosaku", "allaahummaghfir lii maa qaddamtu", INK, ACC, 140, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
