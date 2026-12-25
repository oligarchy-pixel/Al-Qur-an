"""162 · Doa berlindung dari lapar dan khianat "Allaahumma innii a'uudzu bika minal juu'i fa innahu bi'sadh dhajii', wa a'uudzu bika minal khiyaanati fa innahaa bi'satil bithaanah" (HR. Abu Dawud 1547, An-Nasa'i 5468). Gaya: kolase potongan kertas ala seni guntingan — daun, rumput laut, dan bintang berwarna cerah ditempel satu per satu menjadi komposisi meriah."""
from common import *

NAME = "162_doa_berlindung_dari_lapar_dan_khianat"
INK = (30, 30, 60); ACC = (220, 70, 50); BG = (250, 246, 236)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْجُوعِ فَإِنَّهُ بِئْسَ الضَّجِيعُ", "Allaahumma innii a‘uudzu bika minal juu‘i fa innahu bi’sadh dhajii‘", "Ya Allah, aku berlindung kepada-Mu dari rasa lapar, karena ia seburuk-buruk teman tidur", 56),
      ("وَأَعُوذُ بِكَ مِنَ الْخِيَانَةِ فَإِنَّهَا بِئْسَتِ الْبِطَانَةُ", "wa a‘uudzu bika minal khiyaanati fa innahaa bi’satil bithaanah", "dan aku berlindung kepada-Mu dari khianat, karena ia seburuk-buruk teman dekat", 62)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
COLS = [(30, 70, 170), (220, 70, 50), (250, 190, 40), (40, 150, 100), (240, 120, 150), (20, 40, 90), (250, 130, 40)]


def blob(rng, R, k=7):
    a = np.linspace(0, 2 * math.pi, 240, endpoint=False)
    r = np.ones_like(a)
    for j in range(2, k):
        r += rng.uniform(-0.18, 0.18) / j * 3 * np.cos(j * a + rng.uniform(0, 6))
    return [(math.cos(x) * R * y, math.sin(x) * R * y) for x, y in zip(a, r)]


def frond(rng, L):
    # rumput laut: batang lembut dengan cuping-cuping membulat
    ph = rng.uniform(0, 6); fq = rng.uniform(5, 7)
    left, right = [], []
    for v in np.linspace(0, 1, 90):
        y = -L * v; cx = 26 * math.sin(v * 2.6 + ph)
        w = ((1 - v) * 50 + 12) * (1 + 0.5 * math.sin(v * math.pi * fq + ph))
        w2 = ((1 - v) * 50 + 12) * (1 + 0.5 * math.sin(v * math.pi * fq + ph + math.pi))
        left.append((cx - w, y)); right.append((cx + w2, y))
    return left + right[::-1]


def starish(R, n=5):
    pts = []
    for k in range(2 * n):
        a = -math.pi / 2 + k * math.pi / n
        pts.append((math.cos(a) * (R if k % 2 == 0 else R * 0.45), math.sin(a) * (R if k % 2 == 0 else R * 0.45)))
    return pts


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(162)
    pieces = []
    spots = [(270, 1000), (780, 980), (540, 1240), (230, 1460), (820, 1450), (540, 1620), (400, 880), (700, 1640), (150, 1220), (920, 1200),
             (560, 1000), (330, 1630), (760, 1250), (420, 1430), (640, 1470), (900, 900), (180, 840), (870, 1600)]
    for k, (x, y) in enumerate(spots):
        kind = ["frond", "blob", "star", "frond", "blob", "leaf"][k % 6]
        col = COLS[(k * 3) % len(COLS)]
        im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if kind == "frond": poly = [(210 + px, 380 + py) for px, py in frond(rng, rng.uniform(260, 340))]
        elif kind == "blob": poly = [(210 + px, 210 + py) for px, py in blob(rng, rng.uniform(70, 120))]
        elif kind == "star": poly = [(210 + px, 210 + py) for px, py in starish(rng.uniform(70, 110))]
        else:
            L = rng.uniform(150, 190)
            poly = [(210 + math.sin(math.pi * v) * 60 * s, 210 - L + 2 * L * v) for s in (1, -1) for v in (np.linspace(0, 1, 30) if s == 1 else np.linspace(1, 0, 30))]
        d.polygon(poly, fill=col + (255,))
        if kind == "blob" and rng.random() < 0.7:
            d.polygon([(210 + px * 0.45, 210 + py * 0.45) for px, py in blob(rng, 90)], fill=COLS[(k * 3 + 2) % len(COLS)] + (255,))
        # tepi guntingan sedikit kasar
        a = np.asarray(im).copy()
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.25)))
        pieces.append((x, y, rng.uniform(-25, 25), im, sh.filter(ImageFilter.GaussianBlur(6))))
    _c["pieces"] = pieces
    n = value_noise(W // 2, H // 2, 60, 3, 1621)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    bg = (np.array(BG, np.float32) * (0.95 + 0.06 * n[..., None]))
    _c["bg"] = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(_c["bg"])
    d.rectangle((40, 780, W - 40, 1790), fill=(244, 236, 220))
    return _c


def drop(k, t):
    if FLAGS["cover"]: return 1.0
    n = len(SEQ); per = 18 / n
    i = min(int(k / per), n - 1)
    s, e, _ = SEQ[i]
    st = s + (k - i * per) / per * (e - s) * 0.9
    return clamp((t - st) / 0.6)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    for k, (x, y, rot, im, sh) in enumerate(A["pieces"]):
        p = drop(k, t)
        if p <= 0: continue
        e = ease(p)
        sc = 1.25 - 0.25 * e
        r = rot + (1 - e) * 20
        w = int(420 * sc)
        imr = im.resize((w, w)).rotate(r, resample=Image.BICUBIC)
        shr = sh.resize((w, w)).rotate(r, resample=Image.BICUBIC)
        off = 6 + 30 * (1 - e)
        paste(c, shr, x + off, y + off, e)
        paste(c, imr, x, y - 30 * (1 - e), min(1, p * 2))
    card_intro(c, t, 162, "Dua Teman yang Buruk", "Lapar & khianat · HR. Abu Dawud 1547", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ada dua teman yang harus dijauhi:", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lapar di malam hari, dan khianat di hati…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cukup rezeki & amanah,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("hidup pun penuh warna", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 236), 248)
    card_text(c, t, *T_FAD, "Dari Abu Hurairah radhiyallahu ‘anhu, Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa: “Ya Allah, aku berlindung kepada-Mu dari rasa lapar, karena ia adalah seburuk-buruk teman tidur. Dan aku berlindung kepada-Mu dari khianat, karena ia adalah seburuk-buruk teman dekat.”",
              "HR. ABU DAWUD NO. 1547, AN-NASA’I NO. 5468", INK, ACC, y=920, size=44, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 1500, seed=1622, lfo=0.1, depth=0.4) * 0.004
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.4), (185, 0.3), (220, 0.25), (293.7, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    n = len(SEQ); per = 18 / n
    for k in range(18):
        i = min(int(k / per), n - 1); st, en, _ = SEQ[i]
        tt = st + (k - i * per) / per * (en - st) * 0.9
        place(s, sfx("paper", 1630 + k), tt, 0.1, np.random.default_rng(k).uniform(-0.5, 0.5))
        place(s, sfx("thump", 1660 + k), tt + 0.55, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Lapar dan Khianat 🍃
Seri Dzikir Harian #162

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Abu Hurairah radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam biasa membaca doa ini. (HR. Abu Dawud no. 1547, An-Nasa'i no. 5468)

Lapar merusak tidur dan ibadah malam, khianat merusak hati dan persahabatan. Mohon kepada Allah agar dijauhkan dari keduanya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #amanah #doanabi #rezeki #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 162", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Dua Teman", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("yang Buruk", "serif", 120, ACC, weight=600), W / 2, 460)
    paste(im, text_img("a‘uudzu bika minal juu‘i wal khiyaanah", "hand", 50, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
