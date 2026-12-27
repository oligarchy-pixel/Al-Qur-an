"""231 · Doa Nabi Sulaiman ‘alaihissalam: “Rabbighfir lii wa hab lii mulkan laa yambaghii li-ahadin min ba‘dii, innaka antal wahhaab” (QS. Shad: 35).
Gaya: peta perkamen kuno bertinta coklat — arus angin bergaris emas mengalir di atas lautan dan daratan (angin yang ditundukkan, QS. Shad: 36), burung-burung terbang dalam formasi."""
from common import *
from rich2 import *

NAME = "231_doa_sulaiman_innaka_antal_wahhaab"
INK = (66, 44, 28); ACC = (176, 110, 40); BG = (238, 222, 186)
PH = [("رَبِّ اغْفِرْ لِي", "Rabbighfir lii", "Ya Rabbku, ampunilah aku", 120),
      ("وَهَبْ لِي مُلْكًا لَا يَنْبَغِي لِأَحَدٍ مِنْ بَعْدِي", "wa hab lii mulkan laa yambaghii li-ahadin min ba‘dii", "dan anugerahkanlah kepadaku kerajaan yang tidak dimiliki oleh seorang pun sesudahku", 70),
      ("إِنَّكَ أَنْتَ الْوَهَّابُ", "innaka antal wahhaab", "sungguh, Engkaulah Yang Maha Pemberi", 108)]
REPS = 4
E = dict(no=231, title="Istighfar Sebelum Meminta yang Besar", sub="Doa Nabi Sulaiman kepada Al-Wahhaab",
         story=[("Sulaiman adalah nabi sekaligus raja.", "Namun sebelum meminta kerajaan, ia memohon ampun…"),
                ("Ia meminta sesuatu yang sangat besar,", "karena ia tahu siapa yang ia mintai: Al-Wahhaab"),
                ("Allah mengabulkan: angin tunduk berhembus atas perintahnya,", "jin dan burung bekerja untuknya, semua sebagai karunia")],
         words=[("اغْفِرْ", "ampunilah"), ("هَبْ", "anugerahkanlah"), ("مُلْكًا", "kerajaan"),
                ("يَنْبَغِي", "pantas dimiliki"), ("بَعْدِي", "sesudahku"), ("الْوَهَّابُ", "Maha Pemberi")],
         tips=["Bersihkan dulu dengan istighfar", "Jangan malu meminta yang besar kepada Al-Wahhaab",
               "Semua kekuasaan adalah titipan", "Pemberian Allah tak pernah habis",
               "Kekuatan dipakai untuk taat, bukan sombong", "Syukuri nikmat sebagai ujian"],
         msg=("Mintalah yang besar kepada Al-Wahhaab,", "awali dengan istighfar"),
         dalil="Allah Ta’ala berfirman: “Ia (Sulaiman) berkata: ‘Ya Rabbku, ampunilah aku dan anugerahkanlah kepadaku kerajaan yang tidak dimiliki oleh seorang pun sesudahku. Sesungguhnya Engkaulah Yang Maha Pemberi.’ Kemudian Kami tundukkan kepadanya angin yang berhembus dengan baik menurut ke mana saja yang dikehendakinya.”",
         src="QS. SHAD: 35–36", says="", dsize=40,
         virt=[("Allah mengabulkannya dengan menundukkan angin, jin, dan burung.", "QS. SHAD: 36–38"),
               ("Sulaiman berkata: “Ini termasuk karunia Rabbku, untuk mengujiku apakah aku bersyukur.”", "QS. AN-NAML: 40")],
         when=[("SAAT MEMINTA HAL BESAR", "Cita-cita, amanah, atau tanggung jawab"),
               ("SEBELUM BERDOA", "Mendahulukan istighfar"),
               ("SAAT DIBERI KEKUASAAN", "Mengingat bahwa semuanya pemberian Allah")],
         points=["Istighfar membuka pintu karunia.",
                 "Allah Al-Wahhaab memberi tanpa batas dan tanpa pamrih.",
                 "Kekuasaan yang diberkahi digunakan untuk bersyukur."],
         reflect="Permintaan besar apa yang selama ini ragu kusampaikan kepada Allah?",
         panel=(244, 232, 204, 248), dot_y=640, tip_y=1770, ph_y=350)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.1) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 140, 2, 2311)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.95 + 0.06 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # daratan
    rng = np.random.default_rng(231)
    for cx, cy, rr in ((230, 980, 240), (860, 1180, 260), (360, 1600, 300)):
        pts = []
        for k in range(40):
            a = 2 * math.pi * k / 40; r = rr * (0.75 + 0.25 * math.sin(a * 3 + cx) + 0.08 * rng.uniform(-1, 1))
            pts.append((cx + r * math.cos(a), cy + r * 0.7 * math.sin(a)))
        d.polygon(pts, fill=(226, 204, 160), outline=INK)
        for k in range(1, 4):
            d.line([(p[0] * 0.0 + cx + (p[0] - cx) * (1 + k * 0.08), cy + (p[1] - cy) * (1 + k * 0.08)) for p in pts] + [(cx + (pts[0][0] - cx) * (1 + k * 0.08), cy + (pts[0][1] - cy) * (1 + k * 0.08))], fill=(196, 172, 130), width=1)
        for _ in range(5):
            x, y = cx + rng.uniform(-rr * 0.5, rr * 0.5), cy + rng.uniform(-rr * 0.25, rr * 0.25)
            d.polygon([(x - 18, y + 10), (x, y - 18), (x + 18, y + 10)], outline=INK, fill=(214, 186, 140))
    # mawar arah
    cx, cy = 880, 1680
    for k in range(8):
        a = math.radians(k * 45); r = 90 if k % 2 == 0 else 50
        d.polygon([(cx, cy), (cx + r * math.cos(a - 0.2) * 0.3, cy + r * math.sin(a - 0.2) * 0.3), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * math.cos(a + 0.2) * 0.3, cy + r * math.sin(a + 0.2) * 0.3)], fill=ACC if k % 2 == 0 else (200, 170, 120), outline=INK)
    d.rectangle((30, 790, W - 30, 1880), outline=INK, width=5); d.rectangle((44, 804, W - 44, 1866), outline=INK, width=2)
    _c["bg"] = bg
    _c["streams"] = [[(x, 900 + j * 120 + 70 * math.sin(x / 160 + j * 1.3)) for x in range(60, W - 59, 12)] for j in range(8)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    ns = len(A["streams"])
    for j, pts in enumerate(A["streams"]):
        q = clamp(P * ns * 1.1 - j)
        if q <= 0: continue
        m = int(len(pts) * q)
        if m < 2: continue
        seg = pts[:m]
        # garis putus-putus bergerak
        off = int(t * 6) % 6
        for k in range(off, m - 3, 6):
            d.line(seg[k:k + 4], fill=(200, 140, 50), width=5)
        hx, hy = seg[-1]
        d.polygon([(hx + 18, hy), (hx - 6, hy - 10), (hx - 6, hy + 10)], fill=(200, 140, 50))
    # burung formasi
    nb = int(9 * P)
    for k in range(nb):
        row = k // 3; col = k % 3
        x = 200 + ((t * 40) % (W - 300)) + col * 40 - row * 20; y = 1100 + row * 34 + (col - 1) ** 2 * 10
        w = 10 * math.sin(t * 9 + k)
        d.line([(x - 14, y - w), (x, y), (x + 14, y - w)], fill=INK, width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.4), (123.5, 0.3), (164.8, 0.2), (246.9, 0.05)), 0.011, (300, 2500, 0.007), 2312)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh" if i % 3 == 1 else "pen", 2313 + i), st + 0.2, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2340)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🗺️", PH,
    "Ya Rabbku, ampunilah aku dan anugerahkanlah kepadaku kerajaan yang tidak dimiliki oleh seorang pun sesudahku. Sungguh, Engkaulah Yang Maha Pemberi.",
    "Allah Ta'ala berfirman: \"Ia (Sulaiman) berkata: 'Ya Rabbku, ampunilah aku dan anugerahkanlah kepadaku kerajaan yang tidak dimiliki oleh seorang pun sesudahku. Sesungguhnya Engkaulah Yang Maha Pemberi.' Kemudian Kami tundukkan kepadanya angin yang berhembus dengan baik menurut ke mana saja yang dikehendakinya.\" (QS. Shad: 35-36)",
    "#doanabisulaiman #alwahhab #istighfar #doaquran #kisahnabi")


def cover(im):
    std_cover(im, BG, 231, "Istighfar Sebelum", "Meminta yang Besar", "rabbighfir lii wa hab lii mulkan", INK, ACC, 110, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
