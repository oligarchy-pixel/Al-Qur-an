"""46 · Doa agar dilunasi utang (HR. Tirmidzi 3563). Gaya: rantai baja — enam rantai putus satu per satu, gembok terbuka, fajar di balik gunung."""
from common import *

NAME = "46_doa_dilunasi_hutang"
LIGHT = (238, 234, 226); GOLD = (242, 198, 112); STEEL = (150, 156, 168)
PH = [("اللَّهُمَّ اكْفِنِي بِحَلَالِكَ عَنْ حَرَامِكَ", "Allaahummakfinii bihalaalika ‘an haraamik",
       "Ya Allah, cukupkanlah aku dengan rezeki halal-Mu sehingga terhindar dari yang haram", 80),
      ("وَأَغْنِنِي بِفَضْلِكَ عَمَّنْ سِوَاكَ", "wa aghninii bifadhlika ‘amman siwaak",
       "dan cukupkanlah aku dengan karunia-Mu sehingga tidak bergantung kepada selain-Mu", 84)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["dain1", "dain2"] * 3, 9.4, 1.4)
T_UN = SEQ[-1][1] + 0.5
T_MSG = (T_UN + 0.6, T_UN + 5.2)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LK = (540, 1190)
ENDS = [(-60, 790), (1140, 790), (-60, 1190), (1140, 1190), (-60, 1590), (1140, 1590)]


def t_break(i):
    return SEQ[i][1] - 0.15


def dawn(t):
    if FLAGS["cover"]: return 0.6
    return ease(lin(t, T_UN, T_UN + 2.8))


def broken(i, t):
    if FLAGS["cover"]: return i < 4
    return t >= t_break(i)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(46)
    def bg(k):
        v = np.linspace(0, 1, H)[:, None, None]
        top = np.array(mix((10, 12, 20), (40, 50, 90), k), np.float32)
        mid = np.array(mix((22, 26, 40), (250, 176, 110), k), np.float32)
        col = np.where(v < 0.55, top + (mid - top) * (v / 0.55), mid + (np.array(mix((14, 16, 24), (90, 60, 70), k)) - mid) * ((v - 0.55) / 0.45))
        im = Image.fromarray(np.repeat(col, W, axis=1).clip(0, 255).astype(np.uint8)).convert("RGBA")
        d = ImageDraw.Draw(im)
        for L, (base, amp, colA, colB) in enumerate([(1120, 260, (34, 38, 56), (120, 84, 96)), (1300, 200, (24, 26, 40), (80, 56, 70)), (1480, 150, (16, 18, 28), (50, 36, 48))]):
            r2 = np.random.default_rng(460 + L)
            xs = np.linspace(-20, W + 20, 14)
            ys = base - amp * np.abs(np.sin(xs / W * math.pi * (1.3 + L * 0.4) + L)) + r2.uniform(-40, 40, len(xs))
            if L == 0: ys[6:8] = base - amp - 120
            pts = list(zip(xs, ys)) + [(W + 20, H), (-20, H)]
            d.polygon(pts, fill=mix(colA, colB, k) + (255,))
        return im
    _c["dark"] = bg(0.0); _c["dawn"] = bg(1.0)
    _c["spark"] = [[(rng.uniform(-1, 1) * 520, rng.uniform(-1.1, 0.2) * 620, rng.uniform(0.5, 1.2)) for _ in range(34)] for _ in range(6)]
    return _c


def link(d, x, y, ang, kind, a, col):
    ca, sa = math.cos(ang), math.sin(ang)
    dark = tuple(int(v * 0.42) for v in col) + (int(255 * a),)
    hi = tuple(min(255, int(v * 1.25)) for v in col) + (int(255 * a),)
    if kind == 0:
        pts = []
        for s in np.linspace(0, 2 * math.pi, 22):
            ex, ey = 30 * math.cos(s), 17 * math.sin(s)
            pts.append((x + ca * ex - sa * ey, y + sa * ex + ca * ey))
        d.line(pts, fill=dark, width=11, joint="curve")
        d.line(pts, fill=col + (int(255 * a),), width=6, joint="curve")
        d.line(pts[2:8], fill=hi, width=2)
    else:
        p0 = (x - ca * 30, y - sa * 30); p1 = (x + ca * 30, y + sa * 30)
        d.line([p0, p1], fill=dark, width=13)
        d.line([p0, p1], fill=col + (int(255 * a),), width=7)
        d.line([(p0[0] - sa * 2, p0[1] + ca * 2 - 2), (p1[0] - sa * 2, p1[1] + ca * 2 - 2)], fill=hi, width=2)


def lock(c, t, a):
    if a <= 0: return
    cov = FLAGS["cover"]
    lift = 0 if cov else ease(lin(t, T_UN, T_UN + 0.6)) * 46
    fall = 0 if cov else ease(lin(t, T_UN + 0.8, T_UN + 2.2))
    x, y = LK[0], LK[1] + fall * 520
    a *= 1 - fall
    if a <= 0: return
    S = 2; w, h = 300, 360
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w / 2
    sh_top = 30 - lift
    d.arc(((cx - 66) * S, (sh_top) * S, (cx + 66) * S, (sh_top + 170) * S), 180, 360, fill=(90, 92, 104, 255), width=26 * S)
    d.line([((cx - 53) * S, (sh_top + 85) * S), ((cx - 53) * S, 170 * S)], fill=(90, 92, 104, 255), width=26 * S)
    d.line([((cx + 53) * S, (sh_top + 85) * S), ((cx + 53) * S, (170 + (0 if lift < 1 else -lift * 0.0)) * S)], fill=(90, 92, 104, 255), width=26 * S)
    d.arc(((cx - 62) * S, (sh_top + 6) * S, (cx + 62) * S, (sh_top + 166) * S), 200, 320, fill=(190, 194, 206, 255), width=5 * S)
    body = (cx - 110, 150, cx + 110, 340)
    d.rounded_rectangle(tuple(v * S for v in body), 30 * S, fill=(150, 116, 60, 255), outline=(80, 58, 30, 255), width=6 * S)
    d.rounded_rectangle(((cx - 96) * S, 160 * S, (cx + 96) * S, 210 * S), 22 * S, fill=(196, 160, 92, 255))
    d.ellipse(((cx - 20) * S, 220 * S, (cx + 20) * S, 260 * S), fill=(40, 28, 16, 255))
    d.polygon([((cx - 9) * S, 250 * S), ((cx + 9) * S, 250 * S), ((cx + 14) * S, 300 * S), ((cx - 14) * S, 300 * S)], fill=(40, 28, 16, 255))
    im = im.resize((w, h), Image.LANCZOS)
    if fall > 0: im = im.rotate(-fall * 25, Image.BICUBIC, expand=False)
    paste(c, im, x, y - 60, a)


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    k = dawn(t)
    c = Image.blend(A["dark"], A["dawn"], k) if 0 < k < 1 else (A["dawn"] if k >= 1 else A["dark"]).copy()
    if k > 0:
        paste(c, radial_glow(int(420 + 260 * k), (255, 210, 140, int(200 * k)), 1.4), W / 2, 900, 1)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay, "RGBA")
    for i, (ex, ey) in enumerate(ENDS):
        L = math.hypot(LK[0] - ex, LK[1] - ey); ang = math.atan2(LK[1] - ey, LK[0] - ex)
        n = int(L / 42)
        dt = -1 if cov else t - t_break(i)
        if broken(i, t) and (cov or dt > 1.6): continue
        strain = 0.0 if cov else ease(lin(t, SEQ[i][0], t_break(i)))
        for j in range(n):
            f = (j + 0.5) / n
            x = ex + (LK[0] - ex) * f; y = ey + (LK[1] - ey) * f
            sag = math.sin(f * math.pi) * 30 * (1 - strain * 0.8)
            y += sag
            aa = 1.0
            if strain > 0 and dt < 0:
                x += math.sin(t * 60 + j) * 3 * strain; y += math.cos(t * 53 + j * 2) * 3 * strain
            if dt >= 0:
                g = 1500 * dt * dt
                x += (-1 if ex < 0 else 1) * 120 * dt * (1 - f)
                y += g * (0.6 + 0.4 * f)
                aa = clamp(1 - dt / 1.5)
            if aa <= 0: continue
            col = mix(STEEL, (200, 170, 120), k * 0.5)
            if strain > 0.6 and dt < 0 and f > 0.85: col = mix(col, (255, 150, 80), (strain - 0.6) * 2)
            link(d, x, y, ang, j % 2, aa, col)
    c.alpha_composite(lay)
    # percikan api saat putus
    sp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp, "RGBA")
    if not cov:
        for i, (ex, ey) in enumerate(ENDS):
            dt = t - t_break(i)
            if not 0 <= dt < 1.1: continue
            bx = ex + (LK[0] - ex) * 0.9; by = ey + (LK[1] - ey) * 0.9
            for vx, vy, life in A["spark"][i]:
                if dt > life: continue
                px = bx + vx * dt; py = by + vy * dt + 900 * dt * dt
                qx = px - vx * 0.025; qy = py - (vy + 1800 * dt) * 0.025
                al = int(255 * (1 - dt / life))
                sd.line([(qx, qy), (px, py)], fill=(255, 200, 110, al), width=3)
            if dt < 0.25:
                paste(sp, radial_glow(160, (255, 190, 110, int(220 * (1 - dt / 0.25))), 1.2), bx, by, 1)
    c.alpha_composite(sp)
    lock(c, t, 1.0)
    if not cov and T_UN + 0.8 < t < T_UN + 2.6:
        b = math.sin(math.pi * lin(t, T_UN + 0.8, T_UN + 2.6))
        paste(c, radial_glow(520, (255, 226, 160, int(200 * b)), 1.2), LK[0], LK[1] - 60, 1)
    tdn = np.zeros((700, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(700) / 700, 0, 1) * 140).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 46, "Doa Dilunasi Utang", "Diajarkan Rasulullah kepada ‘Ali", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Walau utang sebesar gunung,", "serif", 58, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("Allah mampu melunasinya…", "hand", 64, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 620, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cukuplah Allah", "serif", 76, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("bagi hamba-Nya", "serif", 76, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 180, W - 60, 1600), (14, 14, 22), 240)
    card_text(c, t, *T_FAD, "Seorang budak mukatab datang kepada ‘Ali radhiyallahu ‘anhu meminta bantuan. ‘Ali berkata: “Maukah aku ajarkan kepadamu kalimat yang diajarkan Rasulullah shallallahu ‘alaihi wa sallam kepadaku? Seandainya engkau memiliki utang sebesar gunung, niscaya Allah akan melunasinya untukmu. Ucapkanlah: Allaahummakfinii bihalaalika ‘an haraamik, wa aghninii bifadhlika ‘amman siwaak.”",
              "HR. TIRMIDZI NO. 3563 · HASAN", LIGHT, GOLD, y=880, size=40, label="DALIL", says="")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def clank(seed):
    r = np.random.default_rng(seed); n = int(0.9 * SR); u = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * r.uniform(0.95, 1.05) * u) * a * np.exp(-u * dk) for f, a, dk in ((620, 0.5, 6), (1310, 0.4, 8), (2170, 0.35, 10), (3420, 0.25, 14)))
    x += r.standard_normal(n) * np.exp(-u * 40) * 0.6
    return np.stack([x, x], 1).astype(np.float32) * 0.5


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 50, 400, seed=461, lfo=0.05, depth=0.4) * 0.05
    k = np.clip((u - T_UN) / 2.8, 0, 1)
    drone = (np.sin(2 * np.pi * 49 * u) * 0.5 + np.sin(2 * np.pi * 73.4 * u) * 0.3) * 0.035 * (1 - k)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.35), (293.7, 0.3), (392, 0.12))) * 0.026 * k
    x += np.stack([drone + pad, drone + pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(6):
        place(s, clank(460 + i), t_break(i), 0.22, pan=-0.5 if i % 2 == 0 else 0.5)
        place(s, sfx("thump", 460 + i), t_break(i) + 0.9, 0.08)
    place(s, clank(470), T_UN, 0.16)
    place(s, sfx("thump", 471), T_UN + 2.1, 0.14)
    place(s, sfx("sparkle", 472), T_UN + 1.0, 0.28)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Agar Allah Melunasi Utang ⛓️
Seri Dzikir Harian #46

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Seorang budak mukatab datang kepada 'Ali bin Abi Thalib radhiyallahu 'anhu meminta bantuan. 'Ali berkata: "Maukah aku ajarkan kepadamu kalimat-kalimat yang diajarkan Rasulullah shallallahu 'alaihi wa sallam kepadaku? Seandainya engkau memiliki utang sebesar gunung, niscaya Allah akan melunasinya untukmu. Ucapkanlah: Allaahummakfinii bihalaalika 'an haraamik, wa aghninii bifadhlika 'amman siwaak." (HR. Tirmidzi no. 3563, hasan)

Iringi doa dengan ikhtiar dan niat kuat untuk melunasi 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaluansutang #doahutang #doarezeki #rezekihalal #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""
CAPTION = CAPTION.replace("#doaluansutang", "#doalunasutang")


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 46", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Dilunasi", "serif", 128, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Utang", "serif", 128, LIGHT, weight=600), W / 2, 480)
    paste(im, text_img("walau sebesar gunung", "sans", 44, GOLD, weight=600), W / 2, 605)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
