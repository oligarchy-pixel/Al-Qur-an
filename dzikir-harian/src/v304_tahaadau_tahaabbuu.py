"""304 · Kebiasaan Nabi: menerima dan membalas hadiah — “Tahaadau tahaabbuu” (HR. Bukhari, Al-Adab Al-Mufrad no. 594); Nabi menerima hadiah dan membalasnya (HR. Bukhari no. 2585).
Gaya: furoshiki — kain bermotif (seigaiha / gelombang, titik, kotak) melipat dan mengikat kotak hadiah secara perlahan, lalu kotak berpindah dari kiri ke kanan dan dibalas dari kanan ke kiri."""
from rich3 import *

NAME = "304_tahaadau_tahaabbuu"
INK = (60, 40, 50); ACC = (190, 70, 90); BG = (246, 236, 228)
PH = [("تَهَادَوْا تَحَابُّوا", "Tahaadau tahaabbuu", "Saling memberi hadiahlah, niscaya kalian saling mencintai", 140)]
REPS = 16
E = dict(no=304, title="Saling Memberi Hadiah", sub="Kebiasaan Rasulullah yang menumbuhkan cinta",
         story=[("Nabi shallallahu ‘alaihi wa sallam biasa menerima hadiah,", "sekecil apa pun itu."),
                ("Dan beliau selalu membalasnya", "dengan hadiah yang serupa atau lebih baik."),
                ("Beliau bersabda dengan dua kata yang indah:", "“Tahaadau tahaabbuu.”")],
         words=[("تَهَادَوْا", "saling memberi hadiahlah"), ("تَحَابُّوا", "kalian akan saling mencintai"),
                ("هَدِيَّةٌ", "hadiah"), ("يُثِيبُ", "membalas"), ("يَقْبَلُ", "menerima")],
         tips=["Beri hadiah tanpa menunggu momen khusus", "Hadiah kecil pun bernilai",
               "Terima hadiah dengan senang hati", "Balas hadiah atau doakan pemberinya",
               "Dahulukan tetangga yang pintunya paling dekat", "Hadiah melunakkan hati yang keras"],
         msg=("Bungkusan kecil berpindah tangan", "membawa cinta yang tumbuh di hati"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Saling memberi hadiahlah kalian, niscaya kalian akan saling mencintai.”",
         src="HR. BUKHARI DALAM AL-ADAB AL-MUFRAD NO. 594", says="", dsize=46,
         virt=[("Rasulullah shallallahu ‘alaihi wa sallam biasa menerima hadiah dan membalasnya.", "HR. BUKHARI NO. 2585"),
               ("Wahai para wanita muslimah, janganlah seorang tetangga meremehkan (hadiah) untuk tetangganya, walau hanya kaki kambing.", "HR. BUKHARI NO. 2566")],
         when=[("SETIAP SAAT", "Tidak harus menunggu hari istimewa"),
               ("SAAT MENERIMA", "Terima dengan gembira dan ucapkan doa"),
               ("SAAT MEMBALAS", "Balas dengan yang serupa atau lebih baik")],
         points=["Hadiah adalah sebab tumbuhnya cinta di antara manusia.",
                 "Nabi menerima hadiah sekecil apa pun dan membalasnya.",
                 "Jangan meremehkan hadiah sederhana untuk tetangga."],
         reflect="Kepada siapa aku bisa memberi hadiah kecil minggu ini?",
         panel=(248, 240, 232, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def pattern(kind, size, c1, c2):
    im = Image.new("RGBA", (size, size), c1 + (255,)); d = ImageDraw.Draw(im)
    if kind == "wave":
        r = 34
        for row in range(-1, size // (r // 2) + 2):
            for col in range(-1, size // (r * 2) + 2):
                cx = col * r * 2 + (r if row % 2 else 0); cy = row * r // 2
                for k in range(4):
                    rr = r - k * 8
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c1 + (255,) if k % 2 else c2 + (255,))
    elif kind == "dot":
        for y in range(0, size, 40):
            for x in range(0, size, 40):
                o = 20 if (y // 40) % 2 else 0
                d.ellipse((x + o - 8, y - 8, x + o + 8, y + 8), fill=c2 + (255,))
    else:
        for y in range(0, size, 50):
            for x in range(0, size, 50):
                if (x // 50 + y // 50) % 2: d.rectangle((x, y, x + 50, y + 50), fill=c2 + (255,))
    return im


def bundle(pat, s, knot):
    """kotak hadiah terbungkus furoshiki, s = ukuran"""
    im = Image.new("RGBA", (int(s * 1.6), int(s * 1.6)), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
    o = s * 0.3
    d.rounded_rectangle((o, o + s * 0.18, o + s, o + s * 1.18), int(s * 0.12), fill=255)
    tex = pat.resize(im.size)
    im.paste(tex, (0, 0), m)
    d2 = ImageDraw.Draw(im)
    # simpul atas: dua telinga kain
    k = knot
    cx = o + s / 2; cy = o + s * 0.18
    for sgn in (-1, 1):
        ear = Image.new("L", im.size, 0); de = ImageDraw.Draw(ear)
        ep = [(cx - sgn * 6, cy + 14), (cx + sgn * s * 0.40 * k, cy - s * 0.30 * k), (cx + sgn * s * 0.48 * k, cy - s * 0.14 * k), (cx + sgn * s * 0.18, cy + 8)]
        de.polygon(ep, fill=255)
        im.paste(tex, (0, 0), ear)
        d2.line(ep + [ep[0]], fill=(0, 0, 0, 70), width=3)
    d2.ellipse((cx - 22, cy - 18, cx + 22, cy + 22), fill=tex.getpixel((int(cx), int(cy))))
    d2.ellipse((cx - 22, cy - 18, cx + 22, cy + 22), outline=(0, 0, 0, 70), width=3)
    # lipatan diagonal
    d2.line([(o + 10, o + s * 0.3), (cx, cy + s * 0.5)], fill=(0, 0, 0, 40), width=4)
    d2.line([(o + s - 10, o + s * 0.3), (cx, cy + s * 0.5)], fill=(0, 0, 0, 40), width=4)
    return im


def assets():
    if _c: return _c
    _c["p"] = [pattern("wave", 600, (40, 70, 130), (230, 236, 246)),
               pattern("dot", 600, (190, 70, 90), (250, 230, 220)),
               pattern("check", 600, (60, 120, 90), (220, 200, 120))]
    _c["b"] = [[bundle(p, 320, k) for k in np.linspace(0.2, 1, 9)] for p in _c["p"]]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.5 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (232, 216, 206, 255))])
    d = ImageDraw.Draw(c)
    # dua alas/tatami di kiri & kanan
    for x in (60, W - 460):
        d.rounded_rectangle((x, 1480, x + 400, 1600), 16, fill=(214, 196, 150))
        for k in range(8): d.line([(x + 10, 1490 + k * 14), (x + 390, 1490 + k * 14)], fill=(196, 176, 130), width=2)
    # siklus: bungkus (kiri) -> kirim ke kanan -> balasan dibungkus (kanan) -> kirim ke kiri
    cyc = (tt / 24.0) % 3 if not cov else 0.4
    phase = (tt / 12.0) % 2 if not cov else 0.6
    idx = int(tt / 24.0) % 3
    pidx = (idx + 1) % 3
    q = phase % 1
    going = int(phase) == 0
    knot = A["b"][idx][min(8, int(ease(clamp(q * 2.2)) * 8))]
    if q < 0.5:
        x = 260 if going else W - 260; y = 1300
    else:
        u = ease(clamp((q - 0.5) * 2))
        x0, x1 = (260, W - 260) if going else (W - 260, 260)
        x = x0 + (x1 - x0) * u; y = 1300 - 260 * math.sin(u * math.pi)
    sh = blur_shape((360, 60), lambda dd: dd.ellipse((20, 10, 340, 50), fill=255), 12, (60, 40, 40), 90)
    c.alpha_composite(sh, (int(x - 180), 1490))
    paste(c, knot, x, y, 1)
    # hati kecil muncul saat tiba
    if q > 0.9 or cov:
        hx = (W - 260) if going else 260
        a = clamp((q - 0.9) * 10) if not cov else 1
        for k in range(3):
            yy = 1050 - k * 60 - 40 * a
            d = ImageDraw.Draw(c)
            hx2 = hx - 60 + k * 60; r = 14
            d.ellipse((hx2 - 2 * r, yy - r, hx2, yy + r), fill=ACC + (int(220 * a),)); d.ellipse((hx2, yy - r, hx2 + 2 * r, yy + r), fill=ACC + (int(220 * a),))
            d.polygon([(hx2 - 2 * r + 1, yy + 4), (hx2 + 2 * r - 1, yy + 4), (hx2, yy + 2.4 * r)], fill=ACC + (int(220 * a),))
    # label
    d = ImageDraw.Draw(c)
    d.text((260, 1640), "memberi", font=font("serif", 34, 700), fill=INK, anchor="mm")
    d.text((W - 260, 1640), "membalas", font=font("serif", 34, 700), fill=INK, anchor="mm")
    for sg, yy in ((1, 1630), (-1, 1660)):
        d.line([(W / 2 - 70, yy), (W / 2 + 70, yy)], fill=ACC, width=4)
        tip = W / 2 + 70 * sg
        d.polygon([(tip, yy), (tip - sg * 16, yy - 10), (tip - sg * 16, yy + 10)], fill=ACC)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3040, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("paper", "pop"))


CAPTION = make_caption2(E, "🎁", PH,
    "Saling memberi hadiahlah, niscaya kalian saling mencintai.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Tahaadau tahaabbuu.\" (HR. Bukhari dalam Al-Adab Al-Mufrad no. 594)",
    "#hadiah #ukhuwah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 304, "Saling Memberi", "Hadiah", "tahaadau tahaabbuu", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
