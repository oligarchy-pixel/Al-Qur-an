"""275 · Ucapan pemilik kebun yang bertaubat: “‘Asaa rabbunaa an yubdilanaa khairan minhaa, innaa ilaa rabbinaa raaghibuun” (QS. Al-Qalam: 32).
Gaya: petak kebun isometrik — petak-petak tanah yang hangus kelabu berubah satu per satu menjadi kebun hijau baru: bedengan sayur, pohon buah, dan pagar kayu."""
from rich3 import *

NAME = "275_asaa_rabbunaa_an_yubdilanaa"
INK = (44, 52, 40); ACC = (196, 110, 54); BG = (238, 232, 214)
PH = [("عَسَىٰ رَبُّنَا أَنْ يُبْدِلَنَا خَيْرًا مِنْهَا", "‘Asaa rabbunaa an yubdilanaa khairan minhaa", "Mudah-mudahan Rabb kami memberi ganti kepada kami dengan yang lebih baik daripadanya", 82),
      ("إِنَّا إِلَىٰ رَبِّنَا رَاغِبُونَ", "innaa ilaa rabbinaa raaghibuun", "sesungguhnya kami berharap kepada Rabb kami", 104)]
REPS = 6
E = dict(no=275, title="Ganti yang Lebih Baik", sub="Taubat para pemilik kebun",
         story=[("Para pemilik kebun bersumpah memetik buahnya pagi-pagi,", "tanpa menyisakan untuk orang miskin."),
                ("Di malam hari, kebun itu ditimpa bencana", "hingga menjadi hitam seperti malam yang gelap."),
                ("Mereka mengakui kesalahan dan bertaubat,", "lalu menggantungkan harapan kepada Rabb mereka…")],
         words=[("عَسَىٰ", "mudah-mudahan"), ("يُبْدِلَنَا", "memberi ganti kepada kami"), ("خَيْرًا", "yang lebih baik"),
                ("رَاغِبُونَ", "orang-orang yang berharap"), ("رَبِّنَا", "Rabb kami")],
         tips=["Akui kesalahan tanpa menyalahkan orang lain", "Kekikiran bisa menghapus keberkahan",
               "Sisihkan hak orang miskin dari setiap rezeki", "Kehilangan bisa menjadi jalan taubat",
               "Harapkan pengganti terbaik hanya dari Allah", "Ucapkan insyaa Allah dalam setiap rencana"],
         msg=("Petak yang hangus tumbuh kembali", "Allah mengganti bagi hati yang kembali"),
         dalil="Allah Ta’ala berfirman: “Mudah-mudahan Rabb kita memberikan ganti kepada kita dengan (kebun) yang lebih baik daripada itu; sesungguhnya kita mengharapkan ampunan dari Rabb kita.”",
         src="QS. AL-QALAM: 32", says="", dsize=46,
         virt=[("Sungguh menakjubkan urusan seorang mukmin, semua urusannya baik baginya.", "HR. MUSLIM NO. 2999"),
               ("Boleh jadi kamu membenci sesuatu padahal itu baik bagimu.", "QS. AL-BAQARAH: 216")],
         when=[("SAAT KEHILANGAN", "Harta, usaha, atau kesempatan yang hilang"),
               ("SETELAH MENYADARI KESALAHAN", "Bertaubat dan memperbaiki diri"),
               ("SAAT USAHA GAGAL", "Berharap ganti yang lebih baik dari Allah")],
         points=["Kesalahan mereka: kikir dan lupa mengucapkan insyaa Allah.",
                 "Taubat mereka diawali saling mengakui: “Sungguh kami orang-orang yang zalim.”",
                 "Harapan kepada Allah tidak pernah tertutup, bahkan setelah kehilangan besar."],
         reflect="Kehilangan apa yang sedang kuratapi, dan sudahkah aku berharap ganti yang lebih baik?",
         panel=(242, 236, 220, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY = W / 2, 1300
TW, TH = 120, 70
GRID = [(i, j) for j in range(5) for i in range(5)]
_c = {}


def iso(i, j):
    return CX + (i - j) * TW / 2, CY - 160 + (i + j) * TH / 2


def tile(c, i, j, q, kind, tt):
    d = ImageDraw.Draw(c)
    x, y = iso(i, j)
    top = [(x, y - TH / 2), (x + TW / 2, y), (x, y + TH / 2), (x - TW / 2, y)]
    ash = np.array((84, 80, 78)); soil = np.array((132, 92, 60)); grass = np.array((116, 160, 88))
    base = soil if kind != 2 else grass
    col = tuple(int(v) for v in ash * (1 - q) + base * q)
    side = tuple(int(v * 0.72) for v in col)
    d.polygon([(x - TW / 2, y), (x, y + TH / 2), (x, y + TH / 2 + 22), (x - TW / 2, y + 22)], fill=side)
    d.polygon([(x + TW / 2, y), (x, y + TH / 2), (x, y + TH / 2 + 22), (x + TW / 2, y + 22)], fill=tuple(int(v * 0.6) for v in col))
    d.polygon(top, fill=col)
    if q < 0.3:
        for k in range(3):
            d.line([(x - 30 + k * 25, y - 8), (x - 20 + k * 25, y + 6)], fill=(50, 46, 44), width=3)
        return
    g = clamp((q - 0.3) / 0.7)
    if kind == 0:  # bedengan sayur
        for r in range(3):
            ax, ay = x - TW / 2 + 20 + r * 22, y - 12 + r * 11
            for s in range(3):
                px, py = ax + s * 20, ay + s * 10 - 0
                h = 6 + 16 * g
                d.ellipse((px - 7 * g - 2, py - h, px + 7 * g + 2, py), fill=(70, 140, 70))
    elif kind == 1:  # pohon buah
        h = 30 + 50 * g
        d.line([(x, y), (x, y - h)], fill=(96, 64, 40), width=8)
        r = 12 + 32 * g
        d.ellipse((x - r, y - h - r, x + r, y - h + r * 0.8), fill=(70, 130, 64))
        if g > 0.7:
            for k in range(5):
                a = k * 1.3 + 0.3
                fx, fy = x + math.cos(a) * r * 0.6, y - h + math.sin(a) * r * 0.5
                d.ellipse((fx - 6, fy - 6, fx + 6, fy + 6), fill=(222, 96, 64) if k % 2 else (240, 180, 70))
    else:  # rumput & bunga
        for k in range(6):
            px = x - 36 + k * 14; py = y - 4 + (k % 2) * 8
            d.line([(px, py), (px - 3, py - 12 * g)], fill=(70, 120, 60), width=3)
            if g > 0.6 and k % 2 == 0:
                d.ellipse((px - 5, py - 18 * g - 5, px + 5, py - 18 * g + 5), fill=(250, 230, 120))


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    paste(c, radial_glow(520, (255, 230, 170, 140), 1.6), W / 2, 950, 0.2 + 0.8 * P)
    out = c; c = layer()
    order = sorted(GRID, key=lambda ij: -(ij[0] + ij[1]))
    kinds = {}
    for (i, j) in GRID: kinds[(i, j)] = 1 if (i, j) in ((0, 0), (3, 1), (1, 2), (4, 3), (2, 4)) else (0 if (i + j) % 2 else 2)
    for (i, j) in sorted(GRID, key=lambda ij: ij[0] + ij[1]):
        k = order.index((i, j))
        q = clamp(P * 25 * 1.08 - k)
        tile(c, i, j, q, kinds[(i, j)], tt)
    # pagar kayu di tepi depan
    d = ImageDraw.Draw(c)
    for s in range(6):
        x0, y0 = iso(5, s - 0.5); x1, y1 = iso(5, s + 0.5)
        x0 += 0; d.line([(x0 - 10, y0 + 30), (x0 - 10, y0 - 10)], fill=(150, 110, 70), width=6)
    x0, y0 = iso(5, -0.5); x1, y1 = iso(5, 4.5)
    d.line([(x0 - 10, y0 + 6), (x1 - 10, y1 + 6)], fill=(170, 126, 80), width=5)
    big = c.crop((210, 980, 870, 1490)).resize((990, 765), Image.LANCZOS)
    out.alpha_composite(big, (45, 900)); c = out
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2750, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("pop", "tick"))


CAPTION = make_caption2(E, "🌱", PH,
    "Mudah-mudahan Rabb kami memberi ganti kepada kami dengan yang lebih baik daripadanya; sesungguhnya kami berharap kepada Rabb kami.",
    "Allah Ta'ala berfirman: \"Mudah-mudahan Rabb kita memberikan ganti kepada kita dengan (kebun) yang lebih baik daripada itu; sesungguhnya kita mengharapkan ampunan dari Rabb kita.\" (QS. Al-Qalam: 32)",
    "#doaquran #taubat #kehilangan #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 275, "Ganti yang", "Lebih Baik", "‘asaa rabbunaa an yubdilanaa khairan minhaa", INK, ACC, 130, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
