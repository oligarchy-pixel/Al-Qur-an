"""289 · Doa setelah jenazah dikuburkan: “Allaahummaghfir lahu, allaahumma tsabbit-hu” — mohonkan ampunan dan keteguhan, karena ia sedang ditanya (HR. Abu Dawud no. 3221).
Gaya: cetak saring dua warna (risograf) — pohon di atas tanah, akar-akarnya tumbuh dalam dan kokoh ke bawah; warna teal dan koral sedikit bergeser, titik-titik halftone di lapisan tanah."""
from rich3 import *

NAME = "289_tsabbit_hu"
INK = (30, 60, 70); ACC = (226, 96, 80); BG = (244, 236, 222)
PH = [("اللَّهُمَّ اغْفِرْ لَهُ", "Allaahummaghfir lahu", "Ya Allah, ampunilah dia", 120),
      ("اللَّهُمَّ ثَبِّتْهُ", "allaahumma tsabbit-hu", "Ya Allah, teguhkanlah dia", 120)]
REPS = 8
E = dict(no=289, title="Teguhkanlah Dia, Ya Allah", sub="Doa setelah jenazah dikuburkan",
         story=[("Setelah tanah selesai diratakan,", "Nabi shallallahu ‘alaihi wa sallam berdiri di sisi kubur."),
                ("Beliau bersabda kepada para sahabat:", "“Mohonkanlah ampunan untuk saudara kalian.”"),
                ("“Dan mintakanlah keteguhan untuknya,", "karena sekarang ia sedang ditanya.”")],
         words=[("اغْفِرْ", "ampunilah"), ("لَهُ", "untuknya (laki-laki)"), ("ثَبِّتْ", "teguhkanlah"),
                ("لَهَا", "untuknya (perempuan)"), ("يُسْأَلُ", "sedang ditanya")],
         tips=["Jangan langsung pulang setelah pemakaman", "Berdiri sejenak dan doakan keteguhannya",
               "Untuk jenazah perempuan: “ighfir lahaa, tsabbit-haa”", "Doakan orang tua yang telah wafat setiap hari",
               "Siapkan jawaban kubur dengan amal sejak sekarang", "Doa anak shalih tetap mengalir untuk orang tuanya"],
         msg=("Akar tumbuh dalam di bawah tanah", "semoga Allah meneguhkannya saat ditanya"),
         dalil="Apabila Nabi shallallahu ‘alaihi wa sallam selesai menguburkan mayit, beliau berdiri di atasnya dan bersabda: “Mohonkanlah ampunan untuk saudara kalian dan mintakanlah keteguhan untuknya, karena sesungguhnya sekarang ia sedang ditanya.”",
         src="HR. ABU DAWUD NO. 3221", says="", dsize=44,
         virt=[("Allah meneguhkan orang-orang yang beriman dengan ucapan yang teguh dalam kehidupan dunia dan di akhirat.", "QS. IBRAHIM: 27"),
               ("Apabila manusia meninggal, terputuslah amalnya kecuali tiga: sedekah jariyah, ilmu yang bermanfaat, atau anak shalih yang mendoakannya.", "HR. MUSLIM NO. 1631")],
         when=[("SETELAH PEMAKAMAN", "Berdiri di sisi kubur dan berdoa bersama"),
               ("SAAT ZIARAH KUBUR", "Mendoakan ampunan dan keteguhan"),
               ("SETIAP MENGINGAT YANG WAFAT", "Orang tua, kerabat, dan sahabat")],
         points=["Saat-saat pertama di kubur adalah saat pertanyaan malaikat.",
                 "Doa orang hidup bermanfaat bagi yang telah wafat.",
                 "Keteguhan di kubur adalah buah dari keteguhan iman di dunia."],
         reflect="Siapa yang sudah wafat dan belum kudoakan hari ini?",
         panel=(246, 238, 226, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
GY = 1310
TEAL = (40, 110, 120); CORAL = (232, 100, 84)
_c = {}


def build_roots():
    rng = np.random.default_rng(2891)
    segs = []

    def grow(x, y, ang, L, depth, t0):
        if depth == 0: return
        x2 = x + math.cos(ang) * L; y2 = y + math.sin(ang) * L
        segs.append((x, y, x2, y2, depth, t0))
        n = 2 if depth > 2 else 1 + (rng.uniform() < 0.5)
        for _ in range(n):
            na = ang + rng.uniform(-0.6, 0.6)
            na = min(max(na, 0.25), math.pi - 0.25)
            grow(x2, y2, na, L * rng.uniform(0.7, 0.88), depth - 1, t0 + 1)
    for a in (math.pi / 2, math.pi / 2 - 0.6, math.pi / 2 + 0.6, 0.4, math.pi - 0.4):
        grow(W / 2, GY + 10, a, 88, 7, 0)
    return segs


def assets():
    if _c: return _c
    _c["roots"] = build_roots()
    # halftone tanah
    ht = layer(); d = ImageDraw.Draw(ht)
    for y in range(GY + 20, 1760, 16):
        for x in range((y // 16 % 2) * 8, W, 16):
            r = 1.5 + 3.5 * (y - GY) / 600
            d.ellipse((x - r, y - r, x + r, y + r), fill=TEAL + (60,))
    _c["ht"] = ht
    # tajuk pohon (gumpalan)
    rng = np.random.default_rng(2892)
    _c["blobs"] = [(W / 2 + rng.normal(0, 130), min(GY - 250, GY - 290 + rng.normal(0, 60)), rng.uniform(70, 115)) for _ in range(14)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.95 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle((0, GY, W, H), fill=(236, 222, 200))
    c.alpha_composite(A["ht"])
    off = 4 + 2 * math.sin(tt * 0.5)
    # lapisan koral (tajuk & batang), sedikit bergeser
    lc = layer(); dc = ImageDraw.Draw(lc)
    sw = math.sin(tt * 0.4) * 6
    for (x, y, r) in A["blobs"]:
        dc.ellipse((x - r + sw, y - r, x + r + sw, y + r), fill=CORAL + (215,))
    dc.polygon([(W / 2 - 30, GY + 10), (W / 2 + 30, GY + 10), (W / 2 + 14 + sw * 0.5, GY - 200), (W / 2 - 14 + sw * 0.5, GY - 200)], fill=CORAL + (235,))
    c.alpha_composite(lc, (int(off), 0))
    # lapisan teal (akar & garis tanah)
    lt = layer(); dt = ImageDraw.Draw(lt)
    dt.line([(0, GY), (W, GY)], fill=TEAL + (255,), width=6)
    grow = clamp(P / 0.85) * 8.0
    for (x, y, x2, y2, depth, t0) in A["roots"]:
        q = clamp(grow - t0)
        if q <= 0: continue
        dt.line([(x, y), (x + (x2 - x) * q, y + (y2 - y) * q)], fill=TEAL + (240,), width=max(2, depth * 3))
    for (x, y, r) in A["blobs"][:6]:
        dt.ellipse((x - r * 0.35 + sw, y - r * 0.35, x + r * 0.35 + sw, y + r * 0.35), outline=TEAL + (120,), width=3)
    c.alpha_composite(lt)
    # tanda keteguhan: titik koral di ujung akar terdalam
    if P > 0.85:
        paste(c, radial_glow(200, CORAL + (60,), 1.4), W / 2, GY + 400, clamp((P - 0.85) * 6) * (0.7 + 0.3 * math.sin(tt * 1.2)))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2890, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("drop", "bead"))


CAPTION = make_caption2(E, "🌳", PH,
    "Ya Allah, ampunilah dia. Ya Allah, teguhkanlah dia.",
    "Apabila Nabi shallallahu 'alaihi wa sallam selesai menguburkan mayit, beliau berdiri di atasnya dan bersabda: \"Mohonkanlah ampunan untuk saudara kalian dan mintakanlah keteguhan untuknya, karena sesungguhnya sekarang ia sedang ditanya.\" (HR. Abu Dawud no. 3221)",
    "#doauntukmayit #jenazah #keteguhan #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 289, "Teguhkanlah Dia,", "Ya Allah", "allaahumma tsabbit-hu", INK, ACC, 124, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
