"""58 · Doa ketika melihat orang tertimpa musibah (HR. Tirmidzi 3432). Gaya: sketsa pensil — gambar benda-benda nikmat tersketsa lalu diwarnai."""
from common import *

NAME = "58_doa_melihat_orang_tertimpa_musibah"
INK = (54, 54, 60); ACC = (60, 120, 150); PAPER = (246, 244, 238)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي مِمَّا ابْتَلَاكَ بِهِ", "Alhamdulillaahil ladzii ‘aafaanii mimmabtalaaka bih",
       "Segala puji bagi Allah yang telah menyelamatkanku dari apa yang Dia ujikan kepadamu", 70),
      ("وَفَضَّلَنِي عَلَىٰ كَثِيرٍ مِمَّنْ خَلَقَ تَفْضِيلًا", "wa fadhdhalanii ‘alaa katsiirim mimman khalaqa tafdhiilaa",
       "dan melebihkanku di atas banyak makhluk-Nya dengan sebenar-benarnya kelebihan", 70)]
ITEMS = [("eye", "penglihatan", (370, 900)), ("heart", "kesehatan", (720, 920)), ("house", "tempat tinggal", (330, 1220)),
         ("bread", "rezeki", (750, 1240)), ("clock", "waktu luang", (360, 1540)), ("mosque", "iman", (740, 1540))]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["afani1", "afani2"] * 3, 9.8, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
COLS = [(120, 170, 210), (226, 110, 110), (230, 190, 120), (214, 160, 90), (240, 180, 150), (120, 190, 150)]


def sketch(i, t):
    if FLAGS["cover"]: return 1.0
    s, e, nm = SEQ[i]
    return ease(lin(t, s + 0.1, e + 0.5))


def colour(i, t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[-1][1] + 0.3 + i * 0.25, SEQ[-1][1] + 1.6 + i * 0.25))


def shapes(kind, s=1.0):
    """garis-garis (polyline) sketsa dan poligon isian untuk tiap benda, koordinat lokal (-100..100)."""
    L = []; F = []
    def circ(cx, cy, r, n=40, a0=0, a1=2 * math.pi):
        return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0, a1, n)]
    if kind == "eye":
        top = [(x, -45 * math.cos(x / 100 * math.pi / 2)) for x in np.linspace(-100, 100, 30)]
        bot = [(x, 45 * math.cos(x / 100 * math.pi / 2)) for x in np.linspace(100, -100, 30)]
        L += [top, bot, circ(0, 0, 32), circ(0, 0, 14)]
        F += [top + bot]
        for k in range(5): L.append([(-60 + k * 30, -52 - 8 * math.cos((k - 2) / 2)), (-66 + k * 33, -72)])
    elif kind == "heart":
        pts = [(16 * math.sin(a) ** 3 * 5.5, -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * 5.5) for a in np.linspace(0, 2 * math.pi, 60)]
        L += [pts, [(-90, 10), (-50, 10), (-35, -20), (-15, 40), (5, -10), (20, 10), (90, 10)]]
        F += [pts]
    elif kind == "house":
        body = [(-70, -10), (70, -10), (70, 80), (-70, 80), (-70, -10)]
        roof = [(-90, -5), (0, -85), (90, -5), (-90, -5)]
        L += [body, roof, [(-18, 80), (-18, 30), (18, 30), (18, 80)], [(30, 10), (58, 10), (58, 36), (30, 36), (30, 10)]]
        F += [body, roof]
    elif kind == "bread":
        loaf = circ(0, 10, 85, 30, math.pi, 2 * math.pi) + [(85, 10), (85, 50), (-85, 50), (-85, 10)]
        L += [loaf] + [[(-50 + k * 30, -20), (-30 + k * 30, -50)] for k in range(4)]
        F += [loaf]
    elif kind == "clock":
        ring = circ(0, 0, 80, 50)
        L += [ring, circ(0, 0, 70, 50), [(0, 0), (0, -52)], [(0, 0), (38, 18)]] + [[(70 * math.cos(a), 70 * math.sin(a)), (58 * math.cos(a), 58 * math.sin(a))] for a in np.linspace(0, 2 * math.pi, 13)[:-1]]
        F += [ring]
    elif kind == "mosque":
        dome = circ(0, -10, 50, 30, math.pi, 2 * math.pi)
        base = [(-70, -10), (70, -10), (70, 70), (-70, 70), (-70, -10)]
        L += [dome, base, [(-90, 70), (-90, -60), (-78, -80), (-66, -60), (-66, 70)], [(90, 70), (90, -60), (78, -80), (66, -60), (66, 70)],
              [(0, -60), (0, -78)], circ(4, -86, 7, 20, -2.4, 2.4), [(-14, 70), (-14, 30), (0, 16), (14, 30), (14, 70)]]
        F += [dome + [(50, -10), (-50, -10)], base]
    return L, F


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 4, 2, 581)
    pap = np.array(PAPER, np.float32)[None, None] * (0.96 + 0.05 * n[..., None])
    im = Image.fromarray(pap.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(760, 1880, 52): d.line([(60, y), (W - 60, y)], fill=(170, 190, 210, 60), width=1)
    d.line([(110, 720), (110, 1880)], fill=(220, 140, 140, 90), width=2)
    _c["bg"] = im
    _c["sh"] = {k: shapes(k) for k, _, _ in ITEMS}
    _c["grain"] = Image.fromarray((np.random.default_rng(58).random((H, W)) * 255).astype(np.uint8))
    return _c


def jitter(pts, seed, amp=1.6):
    r = np.random.default_rng(seed)
    return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    for i, (kind, lab, (cx, cy)) in enumerate(ITEMS):
        k = sketch(i, t); ck = colour(i, t)
        if k <= 0: continue
        L, F = A["sh"][kind]
        # warna (isian cat air)
        if ck > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            for poly in F:
                ld.polygon([(cx + x * 1.15 + 6, cy + y * 1.15 + 4) for x, y in poly], fill=COLS[i] + (int(150 * ck),))
            lay = lay.filter(ImageFilter.GaussianBlur(3))
            c.alpha_composite(lay)
        d = ImageDraw.Draw(c, "RGBA")
        # goresan pensil bertahap (dua lapis, sedikit bergeser)
        tot = sum(len(p) for p in L); upto = tot * k; cnt = 0
        for j, poly in enumerate(L):
            pts = [(cx + x * 1.15, cy + y * 1.15) for x, y in poly]
            nshow = int(clamp(upto - cnt, 0, len(pts))); cnt += len(pts)
            if nshow < 2: continue
            for pas in range(2):
                pp = jitter(pts[:nshow], i * 100 + j * 7 + pas, 1.4 + pas)
                d.line(pp, fill=INK + (200 if pas == 0 else 90,), width=3 if pas == 0 else 2, joint="curve")
        # arsiran
        if k > 0.6:
            for h in range(6):
                hx = cx - 110 + h * 14; hy = cy + 100
                d.line([(hx, hy), (hx + 30, hy - 30)], fill=INK + (int(60 * (k - 0.6) / 0.4),), width=2)
        if k > 0.8:
            paste(c, text_img(lab, "hand", 42, INK), cx, cy + 132, (k - 0.8) / 0.2)
    # pensil yang bergerak
    if not cov:
        for i in range(6):
            s, e, nm = SEQ[i]
            if s + 0.1 < t < e + 0.5:
                kind, lab, (cx, cy) = ITEMS[i]
                k = sketch(i, t); L, F = A["sh"][kind]
                tot = sum(len(p) for p in L); upto = tot * k; cnt = 0; px, py = cx, cy
                for poly in L:
                    if upto <= cnt + len(poly):
                        q = int(clamp(upto - cnt, 0, len(poly) - 1)); px, py = cx + poly[q][0] * 1.15, cy + poly[q][1] * 1.15; break
                    cnt += len(poly)
                pen = Image.new("RGBA", (300, 60), (0, 0, 0, 0)); pd = ImageDraw.Draw(pen)
                pd.polygon([(0, 30), (30, 20), (30, 40)], fill=(230, 200, 160, 255)); pd.polygon([(0, 30), (10, 27), (10, 33)], fill=(50, 50, 50, 255))
                pd.rectangle((30, 20, 250, 40), fill=(240, 196, 60, 255)); pd.rectangle((250, 20, 280, 40), fill=(230, 150, 160, 255))
                pen = pen.rotate(-40, Image.BICUBIC, expand=True)
                c.alpha_composite(pen, (int(px - 10), int(py - pen.height + 10)))
    card_intro(c, t, 58, "Saat Melihat Orang Tertimpa Musibah", "Syukur yang diajarkan Rasulullah", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat melihat orang diuji,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("ingatlah nikmat yang Allah jaga untukmu…", "hand", 54, ACC), W / 2, 375, a)
        paste(c, text_img("(dibaca dalam hati, tanpa didengar orang yang diuji)", "sans", 28, INK, weight=500), W / 2, 450, a * 0.85)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 680, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bersyukur tanpa merendahkan,", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan doakan kebaikan untuknya", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 248, 242), 248)
    card_text(c, t, *T_FAD, "“Barang siapa melihat orang yang tertimpa musibah lalu mengucapkan: Alhamdulillaahil ladzii ‘aafaanii mimmabtalaaka bih, wa fadhdhalanii ‘alaa katsiirim mimman khalaqa tafdhiilaa, niscaya ia tidak akan ditimpa musibah tersebut.”",
              "HR. TIRMIDZI NO. 3432 · HASAN", INK, ACC, y=880, size=44)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 2400, seed=581, lfo=0.04, depth=0.2) * 0.01
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3), (246.9, 0.2), (329.6, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    # gesekan pensil saat menggambar
    scr = noise_bed(DUR, 2500, 7000, seed=582, lfo=6, depth=0.9) * 0.035
    env = np.zeros(m, np.float32)
    for s, e, nm in SEQ:
        a, b = int((s + 0.1) * SR), int((e + 0.5) * SR); env[a:b] = 1
    env = np.convolve(env, np.ones(2000) / 2000, mode="same").astype(np.float32)
    x += scr * env[:, None]
    s = np.zeros_like(x)
    for i in range(6):
        place(s, sfx("sparkle", 580 + i), SEQ[-1][1] + 0.4 + i * 0.25, 0.08, pan=-0.4 if ITEMS[i][2][0] < 540 else 0.4)
    place(s, sfx("paper", 589), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Melihat Orang Tertimpa Musibah ✏️
Seri Dzikir Harian #58

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa melihat orang yang tertimpa musibah lalu mengucapkan: Alhamdulillaahil ladzii 'aafaanii mimmabtalaaka bih, wa fadhdhalanii 'alaa katsiirim mimman khalaqa tafdhiilaa, niscaya ia tidak akan ditimpa musibah tersebut." (HR. Tirmidzi no. 3432, hasan)

⚠️ Adab: dibaca pelan / dalam hati agar tidak menyakiti perasaan orang yang sedang diuji. Lalu doakan kebaikan dan bantu jika mampu 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamelihatmusibah #bersyukur #nikmatsehat #sunnah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 58", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Melihat Orang", "serif", 104, INK, weight=600), W / 2, 330)
    paste(im, text_img("Tertimpa Musibah", "serif", 104, INK, weight=600), W / 2, 445)
    paste(im, text_img("syukuri nikmat yang Allah jaga", "hand", 56, ACC), W / 2, 570)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
