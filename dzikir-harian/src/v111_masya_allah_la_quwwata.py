"""111 · "Maa syaa Allaah, laa quwwata illaa billaah" (QS. Al-Kahfi: 39). Gaya: ukiran botani (engraving) — tinta sepia di kertas krem, kebun anggur, kurma, dan ladang diukir garis demi garis."""
from common import *

NAME = "111_masya_allah_la_quwwata_illa_billah"
PAPER = (244, 234, 212); SEPIA = (88, 58, 36); INK = (60, 40, 26); ACC = (140, 70, 40); GREEN = (70, 100, 60)
PH = [("مَا شَاءَ اللهُ", "Maa syaa Allaah", "Inilah yang dikehendaki Allah", 120),
      ("لَا قُوَّةَ إِلَّا بِاللهِ", "laa quwwata illaa billaah", "tiada kekuatan kecuali dengan (pertolongan) Allah", 110)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GND = 1600


def plant_strokes(kind, x0, rng):
    """Daftar (polyline, lebar, warna, fase) — fase 0 = batang (frasa 1), 1 = buah/daun (frasa 2)."""
    S = []
    if kind == 0:   # anggur merambat di para-para
        for px in (x0 - 140, x0 + 140):
            S.append(([(px, GND), (px, 1000)], 7, SEPIA, 0))
        S.append(([(x0 - 170, 1000), (x0 + 170, 1000)], 7, SEPIA, 0))
        vine = [(x0 - 60 + 30 * math.sin(u * 7), GND - (GND - 1000) * u) for u in np.linspace(0, 1, 30)]
        S.append((vine, 6, SEPIA, 0))
        pts = [(x0 - 150 + 300 * u, 1000 + 34 * math.sin(u * 11)) for u in np.linspace(0, 1, 36)]
        S.append((pts, 4, SEPIA, 0))
        for q in range(8):
            cx = x0 - 135 + q * 38; cy = 1010 + 18 * math.sin(q)
            for h in range(8):   # daun berarsir
                S.append(([(cx - 26 + h * 7, cy - 26 + h * 2), (cx - 20 + h * 7, cy + 20)], 2, GREEN, 1))
            if q % 2 == 0:   # tandan anggur
                for r_ in range(5):
                    for k in range(5 - r_):
                        gx = cx - (4 - r_) * 9 + k * 18; gy = cy + 34 + r_ * 17
                        S.append(([(gx + 8 * math.cos(a), gy + 8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)], 2, ACC, 1))
    elif kind == 1:  # pohon kurma
        trunk = [(x0 + 26 * math.sin(u * 2), GND - 680 * u) for u in np.linspace(0, 1, 26)]
        S.append((trunk, 14, SEPIA, 0))
        for k in range(14):   # cincin batang
            x, y = trunk[k * 2 % 26]
            S.append(([(x - 12, y), (x + 12, y - 6)], 2, SEPIA, 0))
        tx, ty = trunk[-1]
        for k in range(9):
            a = math.pi + k * math.pi / 8
            ex, ey = tx + 250 * math.cos(a), ty + 110 * math.sin(a) + 120 * abs(math.cos(a))
            frond = [(tx + (ex - tx) * u, ty + (ey - ty) * u - 70 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 16)]
            S.append((frond, 4, GREEN, 0))
            for j in range(3, 15, 2):
                fx, fy = frond[j]
                S.append(([(fx, fy), (fx + 10, fy + 26)], 2, GREEN, 1))
        for k in range(14):   # tandan kurma
            a = rng.uniform(0, 2 * math.pi); r = rng.uniform(10, 40)
            cx, cy = tx + r * math.cos(a), ty + 40 + abs(r * math.sin(a))
            S.append(([(cx + 8 * math.cos(b), cy + 11 * math.sin(b)) for b in np.linspace(0, 2 * math.pi, 9)], 2, ACC, 1))
    else:           # ladang gandum
        for q in range(12):
            bx = x0 - 110 + q * 20
            h = 300 + 50 * math.sin(q * 1.3)
            stem = [(bx + 18 * u * u, GND - h * u) for u in np.linspace(0, 1, 12)]
            S.append((stem, 3, SEPIA, 0))
            hx, hy = stem[-1]
            for j in range(6):
                S.append(([(hx + 18, hy - j * 12 + 4), (hx + 2 + 18 * 0.5, hy - j * 12 - 8)], 3, ACC, 1))
                S.append(([(hx + 18, hy - j * 12 + 4), (hx + 30, hy - j * 12 - 10)], 3, ACC, 1))
    return S


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1111)
    _c["pl"] = [plant_strokes(0, 250, rng), plant_strokes(1, 600, rng), plant_strokes(2, 870, rng)]
    pg = np.asarray(vgrad(W, H, [(0, PAPER), (1, (232, 218, 190))]).convert("RGB")).astype(np.int16)
    pg += rng.normal(0, 3, (H, W, 1)).astype(np.int16)
    bg = Image.fromarray(pg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((40, 770, W - 40, 1780), outline=SEPIA, width=3)
    d.rectangle((52, 782, W - 52, 1768), outline=SEPIA, width=1)
    for x in range(60, W - 60, 9):   # arsir tanah
        d.line([(x, GND + 4), (x - 14, GND + 40)], fill=SEPIA + (120,), width=1)
    d.line([(60, GND), (W - 60, GND)], fill=SEPIA, width=3)
    # sungai (QS 18:33 "Kami alirkan sungai di celah-celahnya") — garis bergelombang
    for k in range(5):
        y = GND + 40 + k * 14
        d.line([(x, y + 4 * math.sin(x / 30 + k)) for x in range(70, W - 70, 6)], fill=(90, 110, 130), width=2)
    sx, sy = 870, 900
    d.ellipse((sx - 54, sy - 54, sx + 54, sy + 54), outline=SEPIA, width=3)
    for k in range(36):
        a = k * math.pi / 18; r0, r1 = (64, 104) if k % 2 == 0 else (64, 84)
        d.line([(sx + r0 * math.cos(a), sy + r0 * math.sin(a)), (sx + r1 * math.cos(a), sy + r1 * math.sin(a))], fill=SEPIA, width=2)
    for y in range(sy - 46, sy + 46, 7):
        hw = math.sqrt(max(0, 46 ** 2 - (y - sy) ** 2))
        d.line([(sx - hw, y), (sx + hw, y)], fill=SEPIA + (110,), width=1)
    for k in range(3):   # burung
        bx, by = 420 + k * 70, 880 + (k % 2) * 30
        d.arc((bx - 22, by - 10, bx, by + 10), 200, 340, fill=SEPIA, width=3)
        d.arc((bx, by - 10, bx + 22, by + 10), 200, 340, fill=SEPIA, width=3)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c, "RGBA")
    for pi, strokes in enumerate(A["pl"]):
        k0 = 1.0 if cov else ease(lin(t, SEQ[2 * pi][0], SEQ[2 * pi][1] + 0.4))
        k1 = 1.0 if cov else ease(lin(t, SEQ[2 * pi + 1][0], SEQ[2 * pi + 1][1] + 0.4))
        ph = [[s for s in strokes if s[3] == 0], [s for s in strokes if s[3] == 1]]
        for f, kk in ((0, k0), (1, k1)):
            L = ph[f]; n = len(L)
            for j, (pts, w, col, _) in enumerate(L):
                p = clamp(kk * n - j)
                if p <= 0: break
                m = max(2, int(len(pts) * p))
                d.line(pts[:m], fill=col, width=w, joint="curve")
    # label kartu botani
    for pi, (x, lab) in enumerate(((250, "anggur"), (600, "kurma"), (880, "ladang"))):
        k1 = 1.0 if cov else ease(lin(t, SEQ[2 * pi + 1][1], SEQ[2 * pi + 1][1] + 1.2))
        paste(c, text_img(lab, "serif", 34, SEPIA, weight=600), x, 1748, k1)
    card_intro(c, t, 111, "Maa Syaa Allaah", "Ucapan saat kagum pada nikmat", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat melihat kebun yang indah,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("ingatlah siapa yang menumbuhkannya…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Semua nikmat terjadi", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("karena kehendak Allah", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 244, 228), 248)
    card_text(c, t, *T_FAD, "“Dan mengapa ketika engkau memasuki kebunmu tidak mengucapkan: Maa syaa Allaah, laa quwwata illaa billaah (sungguh atas kehendak Allah, tidak ada kekuatan kecuali dengan pertolongan Allah)?”",
              "QS. AL-KAHFI: 39", INK, ACC, y=900, size=50, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 2400, seed=1111, lfo=0.08, depth=0.4) * 0.007   # angin kebun
    brook = noise_bed(DUR, 1200, 5000, seed=1112, lfo=0.6, depth=0.5) * 0.004
    x += brook
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (293.7, 0.3), (392, 0.18))) * 0.015 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        tt = st; k = 0
        while tt < e:   # goresan pena ukir
            place(s, sfx("pen", 1113 + (i * 9 + k) % 21), tt, 0.04, pan=((i // 2) - 1) * 0.5); tt += 0.5; k += 1
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (392, 440, 493.9)[i // 2] * (1 if i % 2 == 0 else 1.25)
        tone = (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 2 * uu)) * np.exp(-uu * 2.4) * 0.022
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.15, 1.0, pan=((i // 2) - 1) * 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Maa Syaa Allaah, Laa Quwwata Illaa Billaah 🌿
Seri Dzikir Harian #111

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan mengapa ketika engkau memasuki kebunmu tidak mengucapkan: Maa syaa Allaah, laa quwwata illaa billaah?" (QS. Al-Kahfi: 39)

Ayat ini berasal dari kisah dua pemilik kebun anggur yang dikelilingi pohon kurma dan ladang (QS. Al-Kahfi: 32–44). Saat kagum pada nikmat milik sendiri atau orang lain, kembalikan semuanya kepada kehendak Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#masyaallah #laquwwataillabillah #suratalkahfi #syukurnikmat #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 111", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Maa Syaa", "serif", 132, INK, weight=600), W / 2, 340)
    paste(im, text_img("Allaah", "serif", 132, ACC, weight=600), W / 2, 470)
    paste(im, text_img("laa quwwata illaa billaah", "hand", 62, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
