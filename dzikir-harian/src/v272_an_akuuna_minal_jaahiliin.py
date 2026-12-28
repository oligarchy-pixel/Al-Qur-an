"""272 · Ucapan Nabi Musa ‘alaihissalam: “A‘uudzu billaahi an akuuna minal jaahiliin” (QS. Al-Baqarah: 67) — berlindung dari menjadi orang bodoh yang memperolok-olok.
Gaya: mozaik kaca laut (sea glass) — kepingan kaca buram hijau, biru, dan amber berdatangan di atas batu tulis gelap, tersusun menjadi bintang delapan yang tenang."""
from rich3 import *

NAME = "272_an_akuuna_minal_jaahiliin"
INK = (236, 242, 240); ACC = (140, 214, 196); BG = (30, 38, 44)
PH = [("أَعُوذُ بِاللهِ", "A‘uudzu billaahi", "Aku berlindung kepada Allah", 110),
      ("أَنْ أَكُونَ مِنَ الْجَاهِلِينَ", "an akuuna minal jaahiliin", "dari menjadi salah seorang dari orang-orang yang bodoh", 104)]
REPS = 7
E = dict(no=272, title="Jauhkan Aku dari Kebodohan", sub="Jawaban Nabi Musa saat dituduh bercanda",
         story=[("Musa berkata kepada kaumnya:", "“Allah memerintahkan kalian menyembelih seekor sapi.”"),
                ("Mereka menjawab: “Apakah engkau hendak", "menjadikan kami bahan ejekan?”"),
                ("Musa tidak membalas dengan marah.", "Ia berlindung kepada Allah dari sikap orang yang jahil…")],
         words=[("أَعُوذُ", "aku berlindung"), ("بِاللهِ", "kepada Allah"), ("أَكُونَ", "aku menjadi"),
                ("مِنَ", "termasuk"), ("الْجَاهِلِينَ", "orang-orang yang bodoh")],
         tips=["Jangan bercanda dengan perkara agama", "Mengolok-olok adalah tanda kebodohan",
               "Hadapi tuduhan dengan isti‘adzah, bukan amarah", "Ilmu tanpa adab adalah kebodohan",
               "Jaga lisan dari merendahkan orang lain", "Sampaikan kebenaran dengan sungguh-sungguh"],
         msg=("Keping demi keping ditata dengan tenang", "kebijaksanaan lahir dari lisan yang terjaga"),
         dalil="Allah Ta’ala berfirman: “Mereka berkata: Apakah engkau akan menjadikan kami bahan ejekan? Musa menjawab: Aku berlindung kepada Allah agar tidak menjadi salah seorang dari orang-orang yang jahil.”",
         src="QS. AL-BAQARAH: 67", says="", dsize=46,
         virt=[("Seorang mukmin bukanlah pencela, bukan pelaknat, bukan orang yang keji, dan bukan orang yang berkata kotor.", "HR. TIRMIDZI NO. 1977"),
               ("Wahai orang-orang yang beriman, janganlah suatu kaum mengolok-olok kaum yang lain.", "QS. AL-HUJURAT: 11")],
         when=[("SAAT DITUDUH", "Menjawab dengan tenang dan berlindung kepada Allah"),
               ("SAAT TERGODA MENGEJEK", "Menahan lisan dari merendahkan orang"),
               ("SAAT MENYAMPAIKAN NASIHAT", "Bersungguh-sungguh, tidak bermain-main")],
         points=["Bagi Musa, mengolok-olok orang dalam urusan agama adalah perbuatan orang jahil.",
                 "Kebodohan bukan hanya tidak berilmu, tetapi juga tidak beradab.",
                 "Isti‘adzah menjaga kita dari sifat yang kita benci pada orang lain."],
         reflect="Adakah candaanku yang ternyata melukai atau merendahkan orang lain?",
         panel=(26, 34, 40, 242), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY = W / 2, 1270
GLASS = [(120, 200, 170), (90, 160, 190), (210, 170, 90), (170, 220, 210), (70, 130, 120), (230, 220, 190)]
_c = {}


def in_star(x, y):
    a = math.atan2(y - CY, x - CX); r = math.hypot(x - CX, y - CY)
    k = (a % (math.pi / 4)) / (math.pi / 4)
    lim = 300 + 130 * abs(1 - 2 * k)
    return r <= lim, r


def make_pieces():
    rng = np.random.default_rng(2721)
    P = []
    S = 46
    for j in range(-12, 13):
        for i in range(-12, 13):
            x = CX + i * S + (S / 2 if j % 2 else 0); y = CY + j * S * 0.87
            ok, r = in_star(x, y)
            if not ok: continue
            band = int(r // 70)
            col = GLASS[[0, 2, 1, 3, 4, 2, 0][band % 7]]
            sz = 19 + rng.uniform(-2, 2)
            pts = [(math.cos(2 * math.pi * k / 6 + math.pi / 6 + rng.uniform(-0.25, 0.25)) * sz,
                    math.sin(2 * math.pi * k / 6 + math.pi / 6 + rng.uniform(-0.25, 0.25)) * sz) for k in range(6)]
            ang = math.atan2(y - CY, x - CX)
            sx, sy = CX + math.cos(ang) * 1300, CY + math.sin(ang) * 1300
            P.append((x, y, sx, sy, pts, col, rng.uniform(0, 6.28), r / 430 + rng.uniform(0, 0.08)))
    P.sort(key=lambda p: p[7])
    return P


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 4, 2722)
    arr = np.array(BG)[None, None] * (0.8 + 0.4 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["P"] = make_pieces()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.95 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    gl = layer(); d = ImageDraw.Draw(gl)
    sh = layer(); ds = ImageDraw.Draw(sh)
    N = len(A["P"])
    for i, (x, y, sx, sy, pts, col, rot, ring) in enumerate(A["P"]):
        q = ease(clamp((P * 1.2 - ring * 0.9) * 6))
        if q <= 0: continue
        px, py = sx + (x - sx) * q, sy + (y - sy) * q
        r0 = rot * (1 - q)
        cs, sn = math.cos(r0), math.sin(r0)
        poly = [(px + a * cs - b * sn, py + a * sn + b * cs) for a, b in pts]
        ds.polygon([(a + 6, b + 8) for a, b in poly], fill=(0, 0, 0, 90))
        d.polygon(poly, fill=col + (200,))
        hl = [(px + (a * cs - b * sn) * 0.45 - 4, py + (a * sn + b * cs) * 0.45 - 4) for a, b in pts[:4]]
        d.polygon(hl, fill=(255, 255, 255, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    c.alpha_composite(sh); c.alpha_composite(gl)
    # kilau cahaya menyapu
    if P > 0.5:
        sx = (tt * 80) % (W + 600) - 300
        paste(c, radial_glow(180, (255, 255, 240, 70), 2.0), sx, CY, clamp((P - 0.5) * 3))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2720, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("drop", "tick"))


CAPTION = make_caption2(E, "🐚", PH,
    "Aku berlindung kepada Allah dari menjadi salah seorang dari orang-orang yang bodoh.",
    "Allah Ta'ala berfirman: \"Mereka berkata: Apakah engkau akan menjadikan kami bahan ejekan? Musa menjawab: Aku berlindung kepada Allah agar tidak menjadi salah seorang dari orang-orang yang jahil.\" (QS. Al-Baqarah: 67)",
    "#nabimusa #adablisan #istiadzah #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 272, "Jauhkan Aku", "dari Kebodohan", "a‘uudzu billaahi an akuuna minal jaahiliin", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
