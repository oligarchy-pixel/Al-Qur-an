"""354 · Rasa malu Rasulullah — “Al-hayaa'u laa ya'tii illaa bikhair” (HR. Bukhari no. 6117; Muslim no. 37); beliau lebih pemalu daripada gadis dalam pingitannya (HR. Bukhari no. 3562); “Biarkan dia, karena malu itu bagian dari iman” (HR. Bukhari no. 24).
Gaya: cetak kayu ukiyo-e — kolam malam dengan pola ombak seigaiha, garis kontur tegas dan warna rata di atas kertas washi; kuncup teratai menunduk, bulan purnama naik perlahan, kelopak membuka anggun lalu menutup kembali, seekor capung hinggap. Tanpa sosok manusia."""
from rich3 import *

NAME = "354_al_hayaa_u"
INK = (40, 40, 56); ACC = (196, 70, 80); BG = (240, 232, 214)
PH = [("الْحَيَاءُ لَا يَأْتِي إِلَّا بِخَيْرٍ", "Al-hayaa'u laa ya'tii illaa bikhair", "Rasa malu tidak mendatangkan kecuali kebaikan", 104)]
REPS = 12
E = dict(no=354, title="Rasa Malu", sub="Perhiasan iman yang menjaga",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam lebih pemalu", "daripada gadis yang berada dalam pingitannya."),
                ("Jika beliau tidak menyukai sesuatu,", "para sahabat dapat mengetahuinya dari raut wajah beliau."),
                ("Ketika seseorang menegur saudaranya karena pemalu, beliau bersabda:", "“Biarkan dia, karena malu itu bagian dari iman.”")],
         words=[("الْحَيَاءُ", "rasa malu"), ("يَأْتِي", "mendatangkan"), ("بِخَيْرٍ", "kebaikan"),
                ("شُعْبَةٌ", "cabang"), ("الْإِيمَانِ", "iman")],
         tips=["Malu kepada Allah saat sendirian", "Jaga aurat dan pandangan",
               "Malu berkata dan berbuat buruk", "Jangan malu bertanya dan belajar",
               "Sopan dalam berpakaian dan bergaul", "Malu jika lalai dari kewajiban"],
         msg=("Malu yang menjaga", "seperti kelopak menjaga bunga"),
         dalil="Allah Ta'ala berfirman: “Kemudian datanglah kepada Musa salah seorang dari kedua perempuan itu, berjalan dengan malu-malu.”",
         src="QS. AL-QASHASH: 25", says="", dsize=46,
         virt=[("Iman itu enam puluh lebih cabang, dan rasa malu adalah salah satu cabang iman.", "HR. BUKHARI NO. 9"),
               ("Di antara ucapan kenabian terdahulu yang sampai kepada manusia: Jika engkau tidak malu, berbuatlah sesukamu.", "HR. BUKHARI NO. 3483")],
         when=[("SAAT SENDIRI", "Allah Maha Melihat"),
               ("DI KERAMAIAN", "Jaga sikap dan ucapan"),
               ("DI DUNIA MAYA", "Jaga unggahan dan komentar")],
         points=["Malu adalah cabang iman.",
                 "Malu hanya mendatangkan kebaikan.",
                 "Malu bukan berarti segan belajar kebenaran."],
         reflect="Apakah aku tetap malu kepada Allah ketika tidak ada yang melihat?",
         panel=(246, 240, 226, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
LX, LY = W / 2, 1420


def assets():
    if _c: return _c
    n = value_noise(W, H, 80, 3, 3541); fib = value_noise(W, H, 4, 1, 3542)
    paper = np.array([236, 226, 204], np.float32)[None, None] * (0.95 + 0.04 * n + 0.03 * fib)[..., None]
    c = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # langit indigo bergradasi (bokashi)
    sky = vgrad(W, 600, [(0, (30, 40, 80, 255)), (1, (70, 90, 130, 235))])
    c.alpha_composite(sky, (0, 820))
    # air dengan pola seigaiha
    d.rectangle((0, 1380, W, H), fill=(40, 70, 110))
    R = 48
    for row, y in enumerate(range(1400, H + R, R // 2)):
        off = (row % 2) * R
        for x in range(-R, W + R, 2 * R):
            for k, col in enumerate(((60, 96, 140), (40, 70, 110), (90, 130, 170))):
                r = R - k * 12
                d.pieslice((x + off - r, y - r, x + off + r, y + r), 180, 360, fill=col, outline=(220, 230, 240) if k == 0 else None, width=2)
    _c["bg"] = c
    return _c


def petal(d, cx, cy, ang, length, width, col):
    pts = []
    for u in np.linspace(0, 1, 16):
        w = width * math.sin(u * math.pi) * (1 - 0.3 * u)
        pts.append((u, w))
    poly = [(cx + math.cos(ang) * u * length - math.sin(ang) * w, cy - math.sin(ang) * u * length - math.cos(ang) * w) for u, w in pts]
    poly += [(cx + math.cos(ang) * u * length + math.sin(ang) * w, cy - math.sin(ang) * u * length + math.cos(ang) * w) for u, w in pts[::-1]]
    d.polygon(poly, fill=col, outline=INK)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.5 if cov else (tt / 40.0) % 1
    # bulan naik
    my = 1260 - 260 * ease(clamp(cyc / 0.4)) + 80 * ease(clamp((cyc - 0.85) / 0.15))
    d.ellipse((780 - 90, my - 90, 780 + 90, my + 90), fill=(246, 232, 190), outline=INK, width=3)
    # awan bergaya
    for cx0, cy0 in ((220, 1020), (430, 1100)):
        dx = 20 * math.sin(tt * 0.1 + cx0)
        for k in range(3):
            d.ellipse((cx0 + dx + k * 60 - 50, cy0 - 30, cx0 + dx + k * 60 + 50, cy0 + 30), fill=(200, 200, 214), outline=INK, width=2)
    # daun teratai
    for x, y, r in ((260, 1520, 120), (840, 1560, 140), (560, 1640, 100)):
        d.pieslice((x - r, y - r * 0.35, x + r, y + r * 0.35), 20, 340, fill=(70, 130, 90), outline=INK, width=3)
    # batang & kuncup teratai
    open_ = ease(clamp((cyc - 0.25) / 0.25)) * (1 - ease(clamp((cyc - 0.78) / 0.15)))
    nod = (1 - open_) * 0.35
    sx, sy = LX, LY + 140
    tx, ty = LX + 120 * math.sin(nod), LY - 40 * math.cos(nod)
    d.line([(sx, sy + 120), (sx + 10, sy), (tx, ty)], fill=(60, 110, 70), width=10)
    base_ang = math.pi / 2 - nod
    for k, (da, L, wd, col) in enumerate(((-1.1, 190, 62, (236, 170, 180)), (1.1, 190, 62, (236, 170, 180)),
                                          (-0.6, 215, 68, (244, 190, 198)), (0.6, 215, 68, (244, 190, 198)), (0, 235, 72, (250, 210, 216)))):
        a = base_ang + da * (0.25 + 0.75 * open_)
        petal(d, tx, ty, a, L, wd, col)
    if open_ > 0.5:
        d.ellipse((tx - 30, ty - 70, tx + 30, ty - 14), fill=(250, 210, 90), outline=INK, width=2)
    # capung
    if 0.45 < cyc < 0.85:
        u = clamp((cyc - 0.45) / 0.15)
        bx = 1100 - (1100 - (tx + 160)) * ease(u)
        by = 1000 + ((ty - 200) - 1000) * ease(u) + 6 * math.sin(tt * 3)
        wing = 6 * math.sin(tt * 30) if u < 1 else 1
        d.line([(bx - 100, by), (bx + 30, by)], fill=(40, 90, 120), width=10)
        d.ellipse((bx + 20, by - 14, bx + 50, by + 14), fill=(40, 90, 120))
        for s in (-1, 1):
            ya, yb = by + s * 6, by + s * (44 + 2 * wing)
            d.ellipse((bx - 60, min(ya, yb), bx + 20, max(ya, yb)), outline=INK, fill=(220, 236, 246), width=2)
    # cap merah (hanko)
    d.rectangle((W - 150, 940, W - 90, 1040), fill=(190, 50, 50))
    d.text((W - 120, 990), "حياء", font=font("kufi", 34), fill=(250, 230, 220), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3540, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("drop", "sparkle"))


CAPTION = make_caption2(E, "🪷", PH,
    "Rasa malu tidak mendatangkan kecuali kebaikan.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Rasa malu tidak mendatangkan kecuali kebaikan.\" (HR. Bukhari no. 6117)",
    "#malu #alhayaa #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 354, "Rasa Malu", "Bagian dari Iman", "al-hayaa'u laa ya'tii illaa bikhair", INK, ACC, 124, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
