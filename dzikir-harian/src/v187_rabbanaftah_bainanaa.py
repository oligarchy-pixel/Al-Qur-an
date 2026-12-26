"""187 · Doa Nabi Syu‘aib: “‘Alallaahi tawakkalnaa, rabbanaftah bainanaa wa baina qauminaa bil haqq…” (QS. Al-A‘raf: 89). Gaya: penampang gembok kuningan — roda gigi berputar, pin-pin kunci sejajar satu per satu pada setiap bacaan, hingga belenggu terbuka dan cahaya keluar dari lubang kunci."""
from common import *
from rich import *

NAME = "187_rabbanaftah_bainanaa"
INK = (246, 240, 226); ACC = (232, 186, 96); BG = (26, 30, 34)
PH = [("عَلَى اللَّهِ تَوَكَّلْنَا", "‘Alallaahi tawakkalnaa", "Hanya kepada Allah kami bertawakal", 112),
      ("رَبَّنَا افْتَحْ بَيْنَنَا وَبَيْنَ قَوْمِنَا بِالْحَقِّ", "Rabbanaftah bainanaa wa baina qauminaa bil haqq", "Ya Tuhan kami, berilah keputusan antara kami dan kaum kami dengan hak (adil)", 82),
      ("وَأَنْتَ خَيْرُ الْفَاتِحِينَ", "wa anta khairul faatihiin", "dan Engkaulah pemberi keputusan yang terbaik", 108)]
REPS = 3
E = dict(no=187, title="Bukakanlah dengan Kebenaran", sub="Doa Nabi Syu‘aib saat diancam diusir",
         story=[("Penduduk Madyan biasa mengurangi takaran,", "Nabi Syu‘aib menasihati mereka dengan lembut…"),
                ("Mereka mengancam: “Kami usir engkau dari negeri ini,", "kecuali engkau kembali ke agama kami!”"),
                ("Nabi Syu‘aib menyerahkan perkaranya kepada Allah,", "Hakim yang paling adil")],
         words=[("تَوَكَّلْنَا", "kami bertawakal"), ("افْتَحْ", "bukakanlah / putuskanlah"), ("بَيْنَنَا", "antara kami"),
                ("بِالْحَقِّ", "dengan kebenaran"), ("خَيْرُ الْفَاتِحِينَ", "pemberi keputusan terbaik")],
         points=["Baca saat berselisih dan ingin kebenaran dimenangkan.",
                 "Al-Fattah: Allah yang membuka pintu rezeki, ilmu, dan jalan keluar.",
                 "Jaga kejujuran dalam takaran dan timbangan, seperti pesan Nabi Syu‘aib."],
         msg=("Saat semua pintu terkunci,", "Al-Fattah memegang kuncinya"),
         dalil="Allah Ta‘ala berfirman (tentang Nabi Syu‘aib): “…Pengetahuan Tuhan kami meliputi segala sesuatu. Hanya kepada Allah kami bertawakal. Ya Tuhan kami, berilah keputusan antara kami dan kaum kami dengan hak (adil), dan Engkaulah pemberi keputusan yang terbaik.”",
         src="QS. AL-A‘RAF: 89", says="", panel=(18, 22, 26), dsize=44, dot_y=720, out_dy=-430)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
LX, LY = 540, 1340
NPIN = len(SEQ)

_c = {}
def gear(r, teeth, col):
    s = int(r * 2 + 30); L = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = s / 2
    pts = []
    for k in range(teeth * 2):
        a = k / (teeth * 2) * 2 * math.pi; rr = r + (12 if k % 2 == 0 else 0)
        for da in (-0.5, 0.5):
            aa = a + da * math.pi / (teeth * 2) * 0.9
            pts.append((o + math.cos(aa) * rr, o + math.sin(aa) * rr))
    d.polygon(pts, fill=col); d.ellipse((o - r * 0.35, o - r * 0.35, o + r * 0.35, o + r * 0.35), fill=(30, 34, 38))
    for k in range(5):
        a = k / 5 * 2 * math.pi; d.ellipse((o + math.cos(a) * r * 0.62 - r * 0.14, o + math.sin(a) * r * 0.62 - r * 0.14, o + math.cos(a) * r * 0.62 + r * 0.14, o + math.sin(a) * r * 0.62 + r * 0.14), fill=(30, 34, 38))
    return L


def assets():
    if _c: return _c
    rng = np.random.default_rng(187)
    bg = vgrad(W, H, [(0, (22, 26, 30)), (1, (40, 44, 48))])
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(34, 38, 44), width=1)
    _c["bg"] = bg
    _c["g1"] = gear(130, 16, (150, 116, 60)); _c["g2"] = gear(80, 10, (190, 150, 80)); _c["g3"] = gear(56, 8, (120, 96, 56))
    _c["off"] = [rng.uniform(-60, 60) for _ in range(NPIN)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    rot = 0 if cov else t * 12
    paste(c, A["g1"].rotate(rot, resample=Image.BICUBIC), 230, 1640)
    paste(c, A["g2"].rotate(-rot * 1.6 + 8, resample=Image.BICUBIC), 410, 1700)
    paste(c, A["g3"].rotate(rot * 2.3, resample=Image.BICUBIC), 860, 1660)
    d = ImageDraw.Draw(c)
    # belenggu
    open_k = 1.0 if cov else ease(clamp((t - SEQ[-1][1]) / 1.5))
    sy = -120 * open_k
    d.arc((LX - 200, LY - 520 + sy, LX + 200, LY - 120 + sy), 180, 360, fill=(170, 176, 186), width=46)
    d.line([(LX - 200, LY - 320 + sy), (LX - 200, LY - 150 + sy)], fill=(170, 176, 186), width=46)
    d.line([(LX + 200, LY - 320 + sy), (LX + 200, LY - 150)], fill=(170, 176, 186), width=46)
    # badan gembok (penampang)
    d.rounded_rectangle((LX - 300, LY - 180, LX + 300, LY + 260), 50, fill=(196, 150, 70), outline=(240, 200, 120), width=6)
    d.rounded_rectangle((LX - 260, LY - 140, LX + 260, LY + 40), 20, fill=(60, 48, 30))
    # silinder & pin
    d.rectangle((LX - 240, LY - 20, LX + 240, LY + 30), fill=(120, 96, 60))
    shear = LY - 20
    for i in range(NPIN):
        x = LX - 220 + i * 440 / (NPIN - 1)
        k = 1.0 if cov else clamp((t - SEQ[i][0]) / 1.2)
        o = A["off"][i] * (1 - ease(k))
        top_len = 70; bot_len = 50
        ybot = shear + o
        d.rectangle((x - 12, ybot - bot_len, x + 12, ybot), fill=(220, 90, 70) if k < 1 else (120, 220, 160))
        d.rectangle((x - 12, ybot - bot_len - top_len, x + 12, ybot - bot_len), fill=(80, 140, 220))
        for zz in range(4): d.line([(x - 10, ybot - bot_len - top_len - 10 - zz * 8), (x + 10, ybot - bot_len - top_len - 14 - zz * 8)], fill=(200, 200, 200), width=2)
    d.line([(LX - 250, shear), (LX + 250, shear)], fill=(255, 230, 160), width=2)
    # lubang kunci & cahaya
    kx, ky = LX, LY + 150
    lg = P if not cov else 1.0
    paste(c, radial_glow(int(60 + 200 * lg), (255, 230, 160, int(60 + 180 * lg)), 1.6), kx, ky)
    d = ImageDraw.Draw(c)
    d.ellipse((kx - 28, ky - 40, kx + 28, ky + 16), fill=(20, 16, 10) if lg < 0.99 else (255, 240, 200))
    d.polygon([(kx - 16, ky), (kx + 16, ky), (kx + 26, ky + 70), (kx - 26, ky + 70)], fill=(20, 16, 10) if lg < 0.99 else (255, 240, 200))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.45), (130.8, 0.3), (174.6, 0.2), (207.7, 0.07)), 0.011, (300, 2000, 0.003), 1871)
    s = np.zeros_like(x)
    for k in range(int(DUR * 2)): place(s, sfx("tick", 1872 + k), 4 + k * 0.5, 0.012, 0.3 * math.sin(k))
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1990 + i), st + 1.1, 0.12, -0.6 + i * 0.24); place(s, sfx("thump", 2010 + i), st + 1.15, 0.06)
    place(s, sfx("sparkle", 2030), SEQ[-1][1] + 0.5, 0.14); place(s, sfx("thump", 2031), SEQ[-1][1] + 0.3, 0.14)
    rich_sfx(s, T, E["words"], E["points"], 1950)
    return finish(x, s, SEQ)


CAPTION = make_caption(187, "Bukakanlah dengan Kebenaran: Doa Nabi Syu'aib", "🔓", PH,
    "Hanya kepada Allah kami bertawakal. Ya Tuhan kami, berilah keputusan antara kami dan kaum kami dengan hak (adil), dan Engkaulah pemberi keputusan yang terbaik.",
    "Allah Ta'ala berfirman tentang Nabi Syu'aib 'alaihissalam: \"…Hanya kepada Allah kami bertawakal. Ya Tuhan kami, berilah keputusan antara kami dan kaum kami dengan hak, dan Engkaulah pemberi keputusan yang terbaik.\" (QS. Al-A'raf: 89)",
    E["words"], E["points"], "#nabisyuaib #alfattah #doaquran #keadilan #tawakal")


def cover(im):
    std_cover(im, BG, 187, "Bukakanlah", "dengan Kebenaran", "doa Nabi Syu‘aib ‘alaihissalam", INK, ACC, 120, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
