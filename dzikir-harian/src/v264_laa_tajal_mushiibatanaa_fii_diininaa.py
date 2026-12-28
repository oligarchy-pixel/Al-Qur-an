"""264 · Doa Rasulullah shallallahu ‘alaihi wa sallam sebelum bangkit dari majelis (potongan): “Wa laa taj‘al mushiibatanaa fii diininaa, wa laa taj‘alid dunyaa akbara hamminaa, wa laa mablagha ‘ilminaa” (HR. At-Tirmidzi no. 3502 — hasan, dari Ibnu ‘Umar).
Gaya: ilustrasi bawah laut — permukaan laut bergelombang dengan perahu kecil terombang-ambing, di bawahnya air biru bergradasi dengan berkas cahaya; jangkar turun perlahan dan tertanam di dasar pasir hingga perahu tenang."""
from rich3 import *

NAME = "264_laa_tajal_mushiibatanaa_fii_diininaa"
INK = (236, 246, 250); ACC = (250, 210, 120); BG = (14, 40, 70)
PH = [("وَلَا تَجْعَلْ مُصِيبَتَنَا فِي دِينِنَا", "Wa laa taj‘al mushiibatanaa fii diininaa", "Janganlah Engkau jadikan musibah kami menimpa agama kami", 92),
      ("وَلَا تَجْعَلِ الدُّنْيَا أَكْبَرَ هَمِّنَا", "wa laa taj‘alid dunyaa akbara hamminaa", "janganlah Engkau jadikan dunia sebagai tujuan terbesar kami", 92),
      ("وَلَا مَبْلَغَ عِلْمِنَا", "wa laa mablagha ‘ilminaa", "dan jangan pula sebagai puncak ilmu kami", 108)]
REPS = 4
E = dict(no=264, title="Jangan Musibah di Agamaku", sub="Doa penutup majelis Rasulullah",
         story=[("Ibnu ‘Umar berkata: jarang sekali Rasulullah shallallahu ‘alaihi wa sallam", "bangkit dari suatu majelis tanpa berdoa dengan doa ini…"),
                ("Musibah harta, badan, dan keluarga bisa diganti.", "Namun musibah dalam agama adalah kerugian yang sebenarnya."),
                ("Dunia boleh di tangan,", "asalkan tidak menjadi ambisi terbesar dan batas ilmu kita.")],
         words=[("مُصِيبَتَنَا", "musibah kami"), ("دِينِنَا", "agama kami"), ("أَكْبَرَ", "yang terbesar"),
                ("هَمِّنَا", "perhatian, ambisi kami"), ("مَبْلَغَ", "puncak, batas akhir"), ("عِلْمِنَا", "ilmu kami")],
         tips=["Musibah dunia ringan jika agama selamat", "Jangan biarkan dunia menguasai hati",
               "Ilmu tertinggi adalah mengenal Allah", "Tutup setiap majelis dengan doa",
               "Jadikan akhirat sebagai tujuan utama", "Jangkar iman menenangkan badai hidup"],
         msg=("Badai boleh mengguncang perahu,", "asal jangkar iman tetap tertanam"),
         dalil="Dari Ibnu ‘Umar radhiyallahu ‘anhuma: Jarang sekali Rasulullah shallallahu ‘alaihi wa sallam bangkit dari suatu majelis hingga beliau berdoa dengan doa-doa ini untuk para sahabatnya: “Allaahummaqsim lanaa min khasy-yatika … wa laa taj‘al mushiibatanaa fii diininaa, wa laa taj‘alid dunyaa akbara hamminaa, wa laa mablagha ‘ilminaa …”",
         src="HR. AT-TIRMIDZI NO. 3502", says="", dsize=40,
         virt=[("Barang siapa menjadikan akhirat sebagai tujuannya, Allah jadikan kekayaan di hatinya dan mengumpulkan urusannya.", "HR. AT-TIRMIDZI NO. 2465"),
               ("Mereka hanya mengetahui yang lahir (saja) dari kehidupan dunia, sedang mereka lalai tentang (kehidupan) akhirat.", "QS. AR-RUM: 7")],
         when=[("SAAT MENUTUP MAJELIS", "Seperti kebiasaan Rasulullah"),
               ("SAAT TERTIMPA MUSIBAH", "Memohon agar agama tetap selamat"),
               ("SAAT DUNIA MENYIBUKKAN", "Meluruskan kembali tujuan hidup")],
         points=["Musibah terberat adalah yang menimpa agama seseorang.",
                 "Dunia bukan tercela, yang tercela adalah menjadikannya ambisi terbesar.",
                 "Ilmu dunia penting, namun jangan sampai menjadi batas akhir pengetahuan."],
         reflect="Apa yang paling sering memenuhi pikiranku akhir-akhir ini — dunia, atau akhirat?",
         panel=(12, 36, 62, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.9) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
SEA = 1000
_c = {}


def assets():
    if _c: return _c
    sky = vgrad(W, SEA, [(0, BG + (255,)), (0.7, (40, 60, 90, 255)), (1, (90, 100, 120, 255))])
    water = vgrad(W, H - SEA, [(0, (40, 120, 160, 255)), (0.5, (20, 70, 120, 255)), (1, (8, 30, 60, 255))])
    bg = Image.new("RGBA", (W, H)); bg.alpha_composite(sky); bg.alpha_composite(water, (0, SEA))
    d = ImageDraw.Draw(bg)
    d.polygon([(0, 1760), (300, 1730), (620, 1770), (W, 1740), (W, H), (0, H)], fill=(196, 176, 130))
    rng = np.random.default_rng(2641)
    for _ in range(10):
        x = rng.uniform(0, W)
        d.polygon([(x, 1760), (x - 20, 1600 + rng.uniform(0, 80)), (x + 4, 1750)], fill=(40, 120, 90))
        d.polygon([(x + 12, 1760), (x + 30, 1640 + rng.uniform(0, 60)), (x + 20, 1755)], fill=(50, 140, 100))
    _c["bg"] = bg
    rays = layer(); dr = ImageDraw.Draw(rays)
    for k in range(5):
        x = 120 + k * 220
        dr.polygon([(x, SEA), (x + 60, SEA), (x + 260, 1760), (x + 120, 1760)], fill=(200, 240, 255, 26))
    _c["rays"] = rays.filter(ImageFilter.GaussianBlur(10))
    return _c


def anchor(d, x, y, s=1.0):
    d.ellipse((x - 18 * s, y - 120 * s, x + 18 * s, y - 84 * s), outline=(170, 170, 180), width=int(8 * s))
    d.rectangle((x - 7 * s, y - 86 * s, x + 7 * s, y + 10 * s), fill=(170, 170, 180))
    d.rectangle((x - 50 * s, y - 70 * s, x + 50 * s, y - 58 * s), fill=(170, 170, 180))
    d.arc((x - 70 * s, y - 70 * s, x + 70 * s, y + 30 * s), 20, 160, fill=(170, 170, 180), width=int(12 * s))
    for sx in (-1, 1):
        px = x + sx * 66 * s; py = y - 10 * s
        d.polygon([(px, py - 14 * s), (px + sx * 22 * s, py - 30 * s), (px + sx * 4 * s, py + 6 * s)], fill=(170, 170, 180))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c.alpha_composite(A["rays"])
    settle = clamp((P - 0.1) / 0.6)
    calm = 1 - 0.8 * clamp((P - 0.55) / 0.3)
    d = ImageDraw.Draw(c)
    # gelombang permukaan
    pts = [(x, SEA + 18 * calm * math.sin(x / 70 + tt * 1.4) + 8 * calm * math.sin(x / 31 + tt * 2.1)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, SEA + 60), (0, SEA + 60)], fill=(40, 120, 160))
    d.line(pts, fill=(220, 240, 250), width=5)
    # perahu
    bx = 420; by = SEA + 18 * calm * math.sin(bx / 70 + tt * 1.4) - 6
    ang = 0.18 * calm * math.sin(tt * 1.4 + 0.6)
    hull = [(-130, 0), (130, 0), (90, 50), (-90, 50)]
    rp = lambda pts: [(bx + px * math.cos(ang) - py * math.sin(ang), by + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
    d.polygon(rp([(-6, 0), (6, 0), (6, -200), (-6, -200)]), fill=(80, 56, 40))
    d.polygon(rp([(10, -190), (120, -30), (10, -30)]), fill=(240, 236, 224))
    d.polygon(rp(hull), fill=(150, 70, 50))
    # rantai & jangkar
    ax = bx + 160; ay = SEA + 150 + (1690 - SEA - 150) * ease(settle)
    sx0, sy0 = rp([(110, 20)])[0]
    for k in range(int(30 * settle) + 2):
        u = k / max(1, int(30 * settle) + 1)
        cx = sx0 + (ax - sx0) * u + 30 * math.sin(u * math.pi) * calm
        cy = sy0 + (ay - 120 - sy0) * u
        d.ellipse((cx - 8, cy - 12, cx + 8, cy + 12), outline=(150, 150, 160), width=4)
    anchor(d, ax, ay)
    if settle >= 1:
        paste(c, radial_glow(150, (255, 230, 170, 110), 1.6), ax, ay - 40, clamp((P - 0.7) / 0.2))
    # ikan kecil
    for k in range(4):
        fx = (tt * (30 + k * 8) + k * 300) % (W + 200) - 100
        fy = 1150 + k * 110 + 20 * math.sin(tt + k)
        d.ellipse((fx - 22, fy - 9, fx + 22, fy + 9), fill=(250, 190, 90))
        d.polygon([(fx - 20, fy), (fx - 36, fy - 10), (fx - 36, fy + 10)], fill=(250, 190, 90))
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((49, 0.4), (73.4, 0.3), (98, 0.2), (146.8, 0.05)), 0.010, (200, 900, 0.006), 2640)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop" if i % 2 else "bead", 2641 + i), st + 0.3, 0.05, ((-1) ** i) * 0.3)
    rich_sfx2(s, T, E, 2669)
    return finish(x, s, SEQ, (2.2, 0.28))


CAPTION = make_caption2(E, "⚓", PH,
    "Janganlah Engkau jadikan musibah kami menimpa agama kami, janganlah Engkau jadikan dunia sebagai tujuan terbesar kami, dan jangan pula sebagai puncak ilmu kami.",
    "Dari Ibnu 'Umar radhiyallahu 'anhuma: Jarang sekali Rasulullah shallallahu 'alaihi wa sallam bangkit dari suatu majelis hingga beliau berdoa dengan doa-doa ini untuk para sahabatnya: \"... Wa laa taj'al mushiibatanaa fii diininaa, wa laa taj'alid dunyaa akbara hamminaa, wa laa mablagha 'ilminaa ...\" (HR. At-Tirmidzi no. 3502)",
    "#doamajelis #musibah #akhirat #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 264, "Jangan Musibah", "di Agamaku", "wa laa taj‘al mushiibatanaa fii diininaa", INK, ACC, 130, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
