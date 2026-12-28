"""247 · Doa Nabi Musa ‘alaihissalam: “Anta waliyyunaa faghfir lanaa warhamnaa wa anta khairul ghaafiriin, waktub lanaa fii haadzihid dunyaa hasanatan wa fil aakhirah, innaa hudnaa ilaik” (QS. Al-A‘raf: 155–156).
Gaya: kain batik motif kawung — kain mori putih yang perlahan tercelup warna sogan & nila petak demi petak; canting menorehkan garis malam emas, seperti hati yang diwarnai ampunan."""
from rich3 import *

NAME = "247_anta_waliyyunaa_faghfir_lanaa"
INK = (60, 36, 20); ACC = (168, 92, 34); BG = (244, 234, 214)
PH = [("أَنْتَ وَلِيُّنَا فَاغْفِرْ لَنَا وَارْحَمْنَا", "Anta waliyyunaa faghfir lanaa warhamnaa", "Engkaulah Pelindung kami, maka ampunilah kami dan rahmatilah kami", 92),
      ("وَأَنْتَ خَيْرُ الْغَافِرِينَ", "wa anta khairul ghaafiriin", "dan Engkaulah sebaik-baik Pemberi ampun", 104),
      ("وَاكْتُبْ لَنَا فِي هَٰذِهِ الدُّنْيَا حَسَنَةً وَفِي الْآخِرَةِ", "waktub lanaa fii haadzihid dunyaa hasanatan wa fil aakhirah", "Tetapkanlah untuk kami kebaikan di dunia ini dan di akhirat", 60),
      ("إِنَّا هُدْنَا إِلَيْكَ", "innaa hudnaa ilaik", "sungguh kami kembali (bertaubat) kepada-Mu", 110)]
REPS = 3
E = dict(no=247, title="Engkaulah Pelindung Kami", sub="Doa Nabi Musa bersama tujuh puluh orang pilihan",
         story=[("Nabi Musa memilih tujuh puluh orang dari kaumnya", "untuk menghadap Allah pada waktu yang ditentukan."),
                ("Ketika gempa dahsyat mengguncang mereka,", "Musa tidak menyalahkan siapa pun — ia berdoa."),
                ("“Engkaulah Pelindung kami… sungguh kami kembali kepada-Mu.”", "Doa seorang pemimpin untuk dirinya dan kaumnya.")],
         words=[("وَلِيُّنَا", "Pelindung & Penolong kami"), ("فَاغْفِرْ لَنَا", "maka ampunilah kami"), ("خَيْرُ الْغَافِرِينَ", "sebaik-baik Pemberi ampun"),
                ("وَاكْتُبْ", "dan tetapkanlah"), ("حَسَنَةً", "kebaikan"), ("هُدْنَا", "kami kembali, bertaubat")],
         tips=["Akui Allah sebagai Wali sebelum meminta", "Mintalah ampun, lalu rahmat", "Doakan juga orang-orang yang kau pimpin",
               "Mintalah kebaikan dunia dan akhirat sekaligus", "Taubat adalah pulang ke rumah yang sebenarnya",
               "Ampunan Allah lebih luas dari kesalahan kita", "Ulangi dengan hati yang tunduk"],
         msg=("Setiap helai kain bisa dicelup ulang;", "setiap hati bisa diwarnai ampunan"),
         dalil="Allah Ta’ala berfirman: “Engkaulah yang memimpin kami, maka ampunilah kami dan berilah kami rahmat, dan Engkaulah Pemberi ampun yang sebaik-baiknya. Dan tetapkanlah untuk kami kebaikan di dunia ini dan di akhirat; sesungguhnya kami kembali (bertaubat) kepada Engkau.”",
         src="QS. AL-A‘RAF: 155–156", says="", dsize=40,
         virt=[("Allah berfirman: “Siksa-Ku akan Aku timpakan kepada siapa yang Aku kehendaki, dan rahmat-Ku meliputi segala sesuatu.”", "QS. AL-A‘RAF: 156"),
               ("Demi Allah, sungguh aku beristighfar kepada Allah dan bertaubat kepada-Nya lebih dari tujuh puluh kali dalam sehari.", "HR. AL-BUKHARI NO. 6307")],
         when=[("SETELAH BERBUAT SALAH", "Kembali kepada Allah tanpa menunda"),
               ("SAAT MEMIMPIN", "Mendoakan diri dan orang yang dipimpin"),
               ("DI WAKTU SAHUR", "Saat terbaik memohon ampunan")],
         points=["Pengakuan “Engkau Pelindung kami” adalah pintu pembuka doa.",
                 "Ampunan menghapus yang lalu, rahmat menjaga yang akan datang.",
                 "“Hudnaa ilaik” — taubat adalah kembali, bukan sekadar menyesal."],
         reflect="Kepada siapa aku bersandar ketika guncangan datang — kepada manusia, atau kepada Wali-ku?",
         panel=(246, 238, 222, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CW, CH = 168, 168
COLS, ROWS = 6, 6
X0, Y0 = (W - COLS * CW) // 2, 790
SOGAN = (132, 74, 36); NILA = (38, 52, 96); MORI = (246, 238, 222)
_c = {}


def tile(col_fill, col_line, k):
    im = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = CW / 2
    for ang in (45, 135, 225, 315):
        a = math.radians(ang)
        cx, cy = r + math.cos(a) * r * 0.5, r + math.sin(a) * r * 0.5
        pts = []
        for j in range(40):
            u = j / 40 * math.tau
            ex, ey = math.cos(u) * r * 0.46, math.sin(u) * r * 0.24
            pts.append((cx + ex * math.cos(a) - ey * math.sin(a), cy + ex * math.sin(a) + ey * math.cos(a)))
        d.polygon(pts, fill=col_fill, outline=col_line)
        d.line([pts[0], pts[20]], fill=col_line, width=2)
    d.ellipse((r - 9, r - 9, r + 9, r + 9), fill=col_line)
    for (px, py) in ((0, 0), (CW, 0), (0, CH), (CW, CH)):
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=col_line)
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 90, 2, 2471)
    arr = np.array(MORI)[None, None] * (0.95 + 0.07 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["raw"] = tile((250, 244, 230), (196, 170, 130), 0)
    _c["sog"] = tile(SOGAN, (240, 214, 160), 1)
    _c["nil"] = tile(NILA, (232, 206, 150), 2)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    g = [0.6] * 4 if cov else gprog(t, SEQ, len(PH), REPS)
    P = sum(g) / len(g)
    nt = COLS * ROWS
    # urutan pencelupan: dari tengah keluar (spiral jarak)
    cx0, cy0 = (COLS - 1) / 2, (ROWS - 1) / 2
    order = sorted(range(nt), key=lambda k: (math.hypot(k % COLS - cx0, k // COLS - cy0), k))
    rank = {k: i for i, k in enumerate(order)}
    for k in range(nt):
        i, j = k % COLS, k // COLS
        x, y = X0 + i * CW, Y0 + j * CH
        q = clamp(P * nt * 1.05 - rank[k])
        if j >= ROWS - 1 and y + CH > 1740: pass
        c.alpha_composite(A["raw"], (x, y))
        if q > 0:
            dyed = A["nil"] if (i + j) % 2 else A["sog"]
            c.alpha_composite(fade(dyed, ease(q)), (x, y))
    # tepi kain bergelombang & sorotan
    d = ImageDraw.Draw(c)
    d.rectangle((X0 - 14, Y0 - 14, X0 + COLS * CW + 14, Y0 + ROWS * CH + 14), outline=(160, 110, 60), width=6)
    # canting: titik emas yang menelusuri petak terakhir yang sedang dicelup
    if not cov and P < 0.999:
        kk = order[min(nt - 1, int(P * nt * 1.05))]
        ang = t * 2.0
        px = X0 + (kk % COLS + 0.5) * CW + math.cos(ang) * 50
        py = Y0 + (kk // COLS + 0.5) * CH + math.sin(ang) * 50
        paste(c, radial_glow(60, (255, 220, 140, 230), 1.6), px, py, 0.9)
        d = ImageDraw.Draw(c)
        d.line([(px, py), (px + 60, py - 110)], fill=(120, 80, 40), width=8)
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(255, 226, 150))
    # selubung lembut di belakang teks atas
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2470, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), ("drop", "bead"))


CAPTION = make_caption2(E, "🪡", PH,
    "Engkaulah Pelindung kami, maka ampunilah kami dan rahmatilah kami, dan Engkaulah sebaik-baik Pemberi ampun. Tetapkanlah untuk kami kebaikan di dunia ini dan di akhirat; sungguh kami kembali (bertaubat) kepada-Mu.",
    "Allah Ta'ala berfirman: \"Engkaulah yang memimpin kami, maka ampunilah kami dan berilah kami rahmat, dan Engkaulah Pemberi ampun yang sebaik-baiknya. Dan tetapkanlah untuk kami kebaikan di dunia ini dan di akhirat; sesungguhnya kami kembali (bertaubat) kepada Engkau.\" (QS. Al-A'raf: 155-156)",
    "#doanabimusa #taubat #ampunan #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 247, "Engkaulah", "Pelindung Kami", "anta waliyyunaa faghfir lanaa warhamnaa", INK, ACC, 140, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
