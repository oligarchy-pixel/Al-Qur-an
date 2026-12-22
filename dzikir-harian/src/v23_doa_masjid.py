"""23 · Doa masuk & keluar masjid (HR. Muslim 713). Gaya: gerbang masjid berukir, pintu kayu terbuka ke dalam & ke luar."""
from common import *
from common import _fft_filter

NAME = "23_doa_masuk_keluar_masjid"
CREAM = (250, 242, 226); GOLD = (232, 184, 96); INK = (40, 26, 18)
PH1 = ("اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ", "Allaahummaftah lii abwaaba rahmatik", "Ya Allah, bukakanlah untukku pintu-pintu rahmat-Mu", 76)
PH2 = ("اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ", "Allaahumma innii as-aluka min fadhlik", "Ya Allah, sesungguhnya aku memohon karunia-Mu", 76)
SEQ1, t1 = seq(["masjid1", "masjid1"], 6.0, 2.4)
T_OPEN1 = (4.6, 8.2)
T_CLOSE1 = (t1 + 0.1, t1 + 1.6)
T_SWAP = (T_CLOSE1[1], T_CLOSE1[1] + 1.2)
T_OPEN2 = (T_SWAP[1], T_SWAP[1] + 3.4)
SEQ2, t2 = seq(["masjid2", "masjid2"], T_OPEN2[0] + 1.2, 2.4)
T_FAD = (t2 + 0.3, t2 + 10.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
OX0, OX1, OY0, OY1 = 300, 780, 720, 1340     # bukaan pintu (persegi)
AT = 480                                      # puncak lengkung
LW = (OX1 - OX0) // 2


def door_angle(t):
    if FLAGS["cover"]: return math.radians(55)
    a = 0.0
    if t < T_CLOSE1[0]:
        a = ease(lin(t, *T_OPEN1))
    elif t < T_OPEN2[0]:
        a = 1 - ease(lin(t, *T_CLOSE1))
    else:
        a = ease(lin(t, *T_OPEN2))
    return a * math.radians(72)


def phase(t):
    return 0.0 if FLAGS["cover"] else ease(lin(t, *T_SWAP))


def coeffs(dst, src):
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def arch_poly(x0, x1, ytop, yspring, n=40):
    """Lengkung runcing: titik dari kiri-bawah lengkung ke kanan."""
    cx = (x0 + x1) / 2; w = x1 - x0
    R = w * 0.85
    pts = []
    for i in range(n + 1):     # sisi kiri: pusat di x0+R
        a = math.pi - i / n * math.acos((R - w / 2) / R)
        pts.append((x0 + R + R * math.cos(a), yspring - R * math.sin(a) * (yspring - ytop) / (R * math.sin(math.acos((R - w / 2) / R)))))
    right = [(2 * cx - x, y) for x, y in reversed(pts)]
    return pts + right[1:]


_c = {}
def assets():
    if _c: return _c
    S = 2
    # ---- interior (di balik pintu, fase masuk)
    inn = vgrad(W, H, [(0, (52, 30, 18)), (0.5, (120, 74, 36)), (0.75, (170, 110, 52)), (1, (90, 46, 24))])
    d = ImageDraw.Draw(inn, "RGBA")
    for k in range(-12, 13):        # karpet berperspektif
        d.line([(W / 2 + k * 30, 1180), (W / 2 + k * 140, 1500)], fill=(150, 40, 36, 120), width=3)
    for yy in (1210, 1260, 1330, 1420):
        d.line([(0, yy), (W, yy)], fill=(200, 160, 90, 70), width=2)
    mp = arch_poly(430, 650, OY0 + 60, OY0 + 160)
    d.polygon(mp + [(650, 1180), (430, 1180)], fill=(90, 50, 26, 255), outline=(240, 200, 120, 200))
    inn.alpha_composite(radial_glow(160, (255, 214, 140, 150), 1.4), (540 - 160, 1000 - 160))
    for lx, ly in ((380, OY0 + 100), (540, OY0 + 60), (700, OY0 + 100)):
        d.line([(lx, OY0), (lx, ly - 18)], fill=(230, 190, 120, 160), width=2)
        inn.alpha_composite(radial_glow(110, (255, 200, 120, 150), 1.6), (lx - 110, ly - 110))
        d.ellipse((lx - 14, ly - 18, lx + 14, ly + 18), fill=(255, 226, 160, 255))
    _c["inner"] = inn
    # ---- luar (fase keluar): siang, halaman, pohon kurma
    out = vgrad(W, H, [(0, (120, 176, 220)), (0.55, (220, 230, 232)), (0.62, (236, 214, 170)), (1, (210, 176, 120))])
    out.alpha_composite(radial_glow(260, (255, 250, 220, 200), 1.4), (720 - 260, 760 - 260))
    d = ImageDraw.Draw(out, "RGBA")
    for px, ph in ((380, 360), (700, 300), (520, 250)):
        d.line([(px, 1190), (px + 14, 1190 - ph)], fill=(80, 70, 50, 255), width=10)
        for k in range(7):
            a = -math.pi / 2 + (k - 3) * 0.5
            ex, ey = px + 14 + 110 * math.cos(a), 1190 - ph + 60 * math.sin(a) + 40
            d.line([(px + 14, 1190 - ph), ((px + 14 + ex) / 2, 1190 - ph - 30 + (ey - 1190 + ph) * 0.2), (ex, ey)], fill=(60, 110, 70, 255), width=8, joint="curve")
    d.rectangle((0, 1190, W, H), fill=(214, 182, 128, 255))
    for k in range(-10, 11):
        d.line([(W / 2 + k * 40, 1190), (W / 2 + k * 160, 1500)], fill=(180, 146, 96, 140), width=2)
    _c["outer"] = out
    # ---- fasad (dua versi: luar = batu pasir terang, dalam = dinding gelap berlampu)
    hole = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(hole)
    ap = arch_poly(OX0, OX1, AT, OY0)
    d.polygon([(x * S, y * S) for x, y in ap] + [(OX1 * S, OY1 * S), (OX0 * S, OY1 * S)], fill=255)
    hole = hole.resize((W, H), Image.LANCZOS)
    n = value_noise(W, H, 30, 3, seed=23)
    def facade(base, hi, band, dark=False):
        arr = np.zeros((H, W, 4), np.float32)
        for ch in range(3): arr[..., ch] = base[ch] * (0.95 + 0.09 * n) * (1.04 - 0.1 * np.linspace(0, 1, H)[:, None])
        arr[..., 3] = 255
        im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
        L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for off, wd in ((150, 6), (120, 3), (90, 10)):
            p = arch_poly(OX0 - off, OX1 + off, AT - off * 1.05, OY0)
            d.line([(x * S, y * S) for x, y in p], fill=band + (255,), width=wd * S, joint="curve")
            d.line([((OX0 - off) * S, OY0 * S), ((OX0 - off) * S, (OY1 + 20) * S)], fill=band + (255,), width=wd * S)
            d.line([((OX1 + off) * S, OY0 * S), ((OX1 + off) * S, (OY1 + 20) * S)], fill=band + (255,), width=wd * S)
        # pita bintang di antara garis
        for k in range(14):
            yy = OY0 + 40 + k * 44
            for xx in (OX0 - 105, OX1 + 105):
                r = 11
                for rot in (0, math.pi / 4):
                    d.polygon([((xx + r * math.cos(rot + q * math.pi / 2)) * S, (yy + r * math.sin(rot + q * math.pi / 2)) * S) for q in range(4)], fill=hi + (230,))
        # anak tangga
        for k in range(3):
            d.rectangle(((OX0 - 200 - k * 40) * S, (OY1 + 20 + k * 34) * S, (OX1 + 200 + k * 40) * S, (OY1 + 54 + k * 34) * S), fill=mix(base, (0, 0, 0), 0.12 + k * 0.05) + (255,), outline=band + (120,), width=S)
        im.alpha_composite(L.resize((W, H), Image.LANCZOS))
        if dark:
            for lx in (150, 930):
                im.alpha_composite(radial_glow(200, (255, 190, 110, 110), 1.6), (lx - 200, 700 - 200))
        a = np.asarray(im).copy(); a[..., 3] = 255 - np.asarray(hole)
        return Image.fromarray(a)
    _c["fac_out"] = facade((214, 186, 146), (150, 90, 50), (120, 78, 44))
    _c["fac_in"] = facade((70, 44, 30), (230, 180, 100), (200, 150, 80), dark=True)
    # kisi mashrabiya di lengkung atas
    M = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(M)
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).polygon([(x * S, y * S) for x, y in ap], fill=255)
    for i in range(-30, 30):
        d.line([((OX0 + i * 30) * S, AT * S), ((OX0 + i * 30 + 260) * S, OY0 * S)], fill=(70, 44, 26, 255), width=5 * S)
        d.line([((OX0 + i * 30) * S, AT * S), ((OX0 + i * 30 - 260) * S, OY0 * S)], fill=(70, 44, 26, 255), width=5 * S)
    M.putalpha(Image.fromarray(np.minimum(np.asarray(M.getchannel("A")), np.asarray(mask))))
    d = ImageDraw.Draw(M)
    d.line([(x * S, y * S) for x, y in ap], fill=(110, 70, 40, 255), width=10 * S, joint="curve")
    d.line([(OX0 * S, OY0 * S), (OX1 * S, OY0 * S)], fill=(110, 70, 40, 255), width=12 * S)
    _c["lattice"] = M.resize((W, H), Image.LANCZOS)
    # daun pintu
    lw, lh = LW, OY1 - OY0
    L = Image.new("RGBA", (lw * S, lh * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((0, 0, lw * S, lh * S), fill=(104, 62, 34, 255))
    gr = value_noise(lw, lh, 18, 3, seed=7)
    for (px0, py0, px1, py1) in ((26, 30, lw - 26, 250), (26, 280, lw - 26, 460), (26, 490, lw - 26, lh - 30)):
        d.rectangle((px0 * S, py0 * S, px1 * S, py1 * S), outline=(70, 40, 20, 255), width=6 * S)
        d.rectangle(((px0 + 10) * S, (py0 + 10) * S, (px1 - 10) * S, (py1 - 10) * S), outline=(150, 100, 56, 255), width=3 * S)
        cx, cy = (px0 + px1) / 2, (py0 + py1) / 2
        r = min(px1 - px0, py1 - py0) * 0.3
        for rot in (0, math.pi / 4):
            d.polygon([((cx + r * math.cos(rot + q * math.pi / 2)) * S, (cy + r * math.sin(rot + q * math.pi / 2)) * S) for q in range(4)], outline=(214, 170, 96, 255), width=3 * S)
    for yy in range(16, lh, 40):          # paku kuningan
        for xx in (10, lw - 10):
            d.ellipse(((xx - 4) * S, (yy - 4) * S, (xx + 4) * S, (yy + 4) * S), fill=(220, 180, 100, 255))
    L = L.resize((lw, lh), Image.LANCZOS)
    a = np.asarray(L, np.float32).copy(); a[..., :3] *= (0.85 + 0.3 * gr)[..., None]
    L = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    _c["leafL"] = L
    R_ = L.transpose(Image.FLIP_LEFT_RIGHT)
    dr = ImageDraw.Draw(R_)
    dr.ellipse((14, lh // 2 - 14, 42, lh // 2 + 14), outline=(226, 184, 100, 255), width=5)   # gagang
    _c["leafR"] = R_
    ImageDraw.Draw(L).ellipse((lw - 42, lh // 2 - 14, lw - 14, lh // 2 + 14), outline=(226, 184, 100, 255), width=5)
    _c["leafL"] = L
    return _c


def draw_leaf(c, leaf, hinge_x, side, th, inward):
    lw, lh = leaf.size
    cs, sn = math.cos(th), math.sin(th)
    ex = hinge_x + side * lw * cs
    shrink = 0.16 * sn if inward else -0.16 * sn
    yc = OY0 + lh / 2
    h2 = lh / 2 * (1 - shrink)
    if side > 0:
        dst = [(hinge_x, OY0), (ex, yc - h2), (ex, yc + h2), (hinge_x, OY1)]
        src = [(0, 0), (lw, 0), (lw, lh), (0, lh)]
    else:
        dst = [(ex, yc - h2), (hinge_x, OY0), (hinge_x, OY1), (ex, yc + h2)]
        src = [(0, 0), (lw, 0), (lw, lh), (0, lh)]
    x0 = int(min(p[0] for p in dst)); x1 = int(math.ceil(max(p[0] for p in dst)))
    y0 = int(min(p[1] for p in dst)) - 1; y1 = int(math.ceil(max(p[1] for p in dst))) + 1
    if x1 - x0 < 2: return
    loc = [(x - x0, y - y0) for x, y in dst]
    im = leaf.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, coeffs(loc, src), Image.BICUBIC)
    if sn > 0.01:
        arr = np.asarray(im, np.float32).copy(); arr[..., :3] *= (1 - 0.45 * sn)
        im = Image.fromarray(arr.astype(np.uint8))
    c.alpha_composite(im, (x0, y0))


def frame(t):
    A = assets()
    ph = phase(t)
    if ph <= 0: c = A["inner"].copy()
    elif ph >= 1: c = A["outer"].copy()
    else: c = Image.blend(A["inner"], A["outer"], ph)
    th = door_angle(t)
    op = math.sin(th)
    # sinar cahaya dari balik pintu
    if op > 0.02:
        col = mix((255, 200, 120), (255, 250, 230), ph)
        paste(c, radial_glow(360, col + (110,), 1.3), W / 2, OY0 + 300, op)
    # pintu: fase masuk membuka ke dalam, fase keluar terlihat dari dalam (juga ke luar = mengecil)
    draw_leaf(c, A["leafL"], OX0, 1, th, True)
    draw_leaf(c, A["leafR"], OX1, -1, th, True)
    if ph <= 0: c.alpha_composite(A["fac_out"])
    elif ph >= 1: c.alpha_composite(A["fac_in"])
    else:
        c.alpha_composite(Image.blend(A["fac_out"], A["fac_in"], ph))
    c.alpha_composite(A["lattice"])
    # cahaya menyebar ke tangga
    if op > 0.02:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon([(OX0, OY1), (OX1, OY1), (OX1 + 260, H - 280), (OX0 - 260, H - 280)], fill=(255, 220, 160, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(30))
        c.alpha_composite(fade(lay, 0.18 * op))
    # gradasi bawah untuk teks
    g = np.zeros((560, W, 4), np.uint8); g[..., :3] = (20, 12, 8)
    g[..., 3] = (np.clip(np.linspace(0, 1.6, 560), 0, 1) ** 1.0 * 240)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(g), (0, H - 560))
    g = np.zeros((420, W, 4), np.uint8); g[..., :3] = (20, 12, 8)
    g[..., 3] = (np.linspace(1, 0, 420) ** 1.4 * 200)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(g), (0, 0))

    card_intro(c, t, 23, "Masuk & Keluar Masjid", "Dua kalimat, dua pintu kebaikan", CREAM, GOLD, y=1600)
    if not FLAGS["cover"]:
        a = window(t, SEQ1[0][0] - 0.8, t1 + 0.4, 0.5, 0.5)
        paste(c, text_img("MASUK MASJID", "sans", 36, GOLD, weight=700, track=8), W / 2, 150, a)
        paste(c, text_img("memohon dibukakan pintu rahmat", "serif", 46, CREAM, weight=600), W / 2, 215, a)
        a = window(t, SEQ2[0][0] - 1.2, t2 + 0.4, 0.5, 0.5)
        paste(c, text_img("KELUAR MASJID", "sans", 36, GOLD, weight=700, track=8), W / 2, 150, a)
        paste(c, text_img("memohon karunia untuk urusan dunia", "serif", 46, CREAM, weight=600), W / 2, 215, a)
        show_seq(c, t, SEQ1, [PH1, PH1], 1550, CREAM, GOLD, t1 + 0.3, shadow=4)
        show_seq(c, t, SEQ2, [PH2, PH2], 1550, CREAM, GOLD, t2 + 0.3, shadow=4)
        for SQ in (SEQ1, SEQ2):
            paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1462, window(t, SQ[1][0] - 0.3, SQ[1][1] + 1.0, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 440, W - 60, 1400), (28, 16, 10), 230)
    card_text(c, t, *T_FAD, "“Apabila salah seorang dari kalian masuk masjid, hendaklah ia mengucapkan: Allaahummaftah lii abwaaba rahmatik. Dan apabila keluar, hendaklah ia mengucapkan: Allaahumma innii as-aluka min fadhlik.”",
              "HR. MUSLIM NO. 713", CREAM, GOLD, y=930, size=44, label="DALIL")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=600)
    watermark(c)
    return c


def creak(seed):
    rng = np.random.default_rng(seed)
    m = int(1.6 * SR); u = np.arange(m) / SR
    f = 180 + 60 * np.sin(2 * np.pi * 1.3 * u) + 30 * rng.standard_normal(m).cumsum() / np.sqrt(m) * 0
    pulse = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.92).astype(np.float32)
    x = _fft_filter(pulse * (0.6 + 0.4 * rng.random(m)), 300, 2500) * np.sin(np.pi * u / u[-1]) ** 0.7
    x /= np.abs(x).max() + 1e-9
    return np.stack([x, x], 1).astype(np.float32)


def audio():
    x = noise_bed(DUR, 120, 900, seed=231, lfo=0.06, depth=0.3) * 0.03
    # burung & halaman di fase keluar
    k = np.clip((np.arange(len(x)) / SR - T_SWAP[0]) / 1.2, 0, 1)
    x += noise_bed(DUR, 2000, 6000, seed=232, lfo=0.4, depth=0.7) * 0.012 * k[:, None]
    s = np.zeros_like(x)
    place(s, creak(1), T_OPEN1[0], 0.12)
    place(s, sfx("thump", 2), T_CLOSE1[1] - 0.1, 0.25)
    place(s, creak(3), T_OPEN2[0], 0.12)
    place(s, sfx("sparkle", 5), T_OPEN1[0] + 1.0, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ1 + SEQ2]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Masuk & Keluar Masjid 🕌
Seri Dzikir Harian #23

Saat masuk masjid:
{PH1[0]}
{PH1[1]}
Artinya: "{PH1[2]}."

Saat keluar masjid:
{PH2[0]}
{PH2[1]}
Artinya: "{PH2[2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila salah seorang dari kalian masuk masjid, hendaklah ia mengucapkan: Allaahummaftah lii abwaaba rahmatik. Dan apabila keluar, hendaklah ia mengucapkan: Allaahumma innii as-aluka min fadhlik." (HR. Muslim no. 713)

Masuk memohon rahmat, keluar memohon karunia. Jangan lupa di setiap langkah ke masjid 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamasukmasjid #doakeluarmasjid #masjid #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 23", "sans", 32, GOLD, weight=700, track=7), W / 2, 120)
    paste(im, text_img("Doa Masuk & Keluar Masjid", "serif", 84, CREAM, weight=600, shadow=6), W / 2, 230)
    paste(im, text_img("اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ", "amiri_b", 74, CREAM, shadow=6), W / 2, 1600)
    paste(im, text_img("dua doa, dua pintu kebaikan", "sans", 40, GOLD, weight=600), W / 2, 1730)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
