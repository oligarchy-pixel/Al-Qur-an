"""19 · A‘uudzu bikalimaatillaahit taammaat 3× petang (HR. Muslim 2709). Gaya: low-poly, kubah kristal pelindung tersusun segitiga demi segitiga."""
from common import *

NAME = "19_audzu_bikalimatillah"
CYAN = (120, 230, 240); CREAM = (240, 246, 255); GOLD = (250, 210, 120)
AR = "أَعُوذُ بِكَلِمَاتِ اللهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ"
LA = "A‘uudzu bikalimaatillaahit taammaati min syarri maa khalaq"
ME = "Aku berlindung dengan kalimat-kalimat Allah yang sempurna dari keburukan makhluk yang Dia ciptakan"
T0, DT, N = 4.6, 5.6, 3
TE = T0 + N * DT
T_SH = (TE + 0.2, TE + 6.0)
T_FAD = (T_SH[1] + 0.2, T_SH[1] + 10.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R = W / 2, 1420, 330
GROUND = 1420


def lowpoly_field(w, h, cell, c_top, c_bot, seed, jitter=0.35, shade=0.12):
    rng = np.random.default_rng(seed)
    nx, ny = int(w / cell) + 2, int(h / cell) + 2
    P = np.zeros((ny, nx, 2))
    for j in range(ny):
        for i in range(nx):
            jx = 0 if i in (0, nx - 1) else rng.uniform(-jitter, jitter) * cell
            jy = 0 if j in (0, ny - 1) else rng.uniform(-jitter, jitter) * cell
            P[j, i] = (i * cell + jx, j * cell + jy)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for j in range(ny - 1):
        for i in range(nx - 1):
            a, b, c, e = P[j, i], P[j, i + 1], P[j + 1, i], P[j + 1, i + 1]
            for tri in ((a, b, c), (b, e, c)):
                cy_ = sum(p[1] for p in tri) / 3 / h
                col = mix(c_top, c_bot, clamp(cy_))
                k = 1 + rng.uniform(-shade, shade)
                d.polygon([tuple(p) for p in tri], fill=tuple(int(clamp(v * k, 0, 255)) for v in col) + (255,))
    return im


# kubah geodesik
ELS = [0, 20, 40, 60, 78, 90]
NAZ = [14, 14, 12, 10, 6, 1]
def dome_pt(el, az):
    el, az = math.radians(el), math.radians(az)
    x = CX + R * math.cos(el) * math.cos(az)
    y = CY - R * math.sin(el) * 0.98 + R * math.cos(el) * math.sin(az) * 0.22
    front = math.sin(az) >= -0.05
    return (x, y), front

TRIS = []   # (lapisan, titik3, depan)
for L in range(len(ELS) - 1):
    n0, n1 = NAZ[L], NAZ[L + 1]
    ring0 = [dome_pt(ELS[L], k * 360 / n0 + L * 9) for k in range(n0)]
    ring1 = [dome_pt(ELS[L + 1], k * 360 / n1 + (L + 1) * 9) for k in range(n1)]
    for k in range(n0):
        a, b = ring0[k], ring0[(k + 1) % n0]
        c1 = ring1[int(round(k * n1 / n0)) % n1]
        c2 = ring1[int(round((k + 1) * n1 / n0)) % n1]
        TRIS.append((L, (a[0], b[0], c2[0]), a[1] and b[1]))
        if c1 != c2:
            TRIS.append((L, (a[0], c2[0], c1[0]), a[1]))
LAYER_OF = [0, 1, 2, 2, 2]     # lapisan kubah per bacaan
TRIS.sort(key=lambda r: (r[0], -sum(p[0] for p in r[1])))
ORDER = {}
for b in range(3):
    idx = [i for i, tr in enumerate(TRIS) if (LAYER_OF[tr[0]] if tr[0] < 5 else 2) == b]
    for j, i in enumerate(idx): ORDER[i] = (b, j / max(1, len(idx)))

rng = np.random.default_rng(19)
SHARDS = [(T_SH[0] + 0.3 + i * 0.8, rng.uniform(CX - 260, CX + 260), rng.uniform(-0.3, 0.3)) for i in range(6)]


def tri_alpha(i, t):
    if FLAGS["cover"]: return 1.0
    b, f = ORDER[i]
    s = T0 + b * DT + 0.2 + f * 3.0
    return ease_out(lin(t, s, s + 0.4))


_c = {}
def assets():
    if _c: return _c
    sky = lowpoly_field(W, GROUND, 130, (10, 18, 46), (40, 58, 110), 1)
    gr = lowpoly_field(W, H - GROUND, 110, (34, 58, 70), (12, 22, 30), 2, shade=0.18)
    bg = Image.new("RGBA", (W, H)); bg.alpha_composite(sky); bg.alpha_composite(gr, (0, GROUND))
    d = ImageDraw.Draw(bg)
    r = np.random.default_rng(5)
    for _ in range(90):
        x, y, s = r.random() * W, r.random() * 1100, r.random() * 2 + 0.6
        d.polygon([(x, y - s * 2), (x + s, y), (x, y + s * 2), (x - s, y)], fill=(230, 236, 255, 255))
    # bulan low-poly
    mx, my = 830, 640
    pts = [(mx + 70 * math.cos(a), my + 70 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
    mm = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mm)
    dm.polygon(pts, fill=255)
    dm.polygon([(mx + 25 + 62 * math.cos(a), my - 18 + 62 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], fill=0)
    bg.paste(Image.new("RGBA", (W, H), (240, 232, 200, 255)), (0, 0), mm)
    # gunung low-poly
    for k, (x0, h_, col) in enumerate([(-80, 380, (40, 56, 96)), (420, 300, (32, 46, 84)), (760, 420, (46, 62, 104))]):
        d.polygon([(x0, GROUND), (x0 + 240, GROUND - h_), (x0 + 520, GROUND)], fill=col)
        d.polygon([(x0 + 240, GROUND - h_), (x0 + 520, GROUND), (x0 + 300, GROUND)], fill=tuple(int(v * 0.8) for v in col))
    # rumah & pohon low-poly di dalam kubah
    hx, hy = CX - 40, GROUND
    d.polygon([(hx - 110, hy), (hx - 110, hy - 110), (hx + 60, hy - 110), (hx + 60, hy)], fill=(208, 190, 160))
    d.polygon([(hx + 60, hy), (hx + 60, hy - 110), (hx + 120, hy - 140), (hx + 120, hy - 26)], fill=(170, 150, 126))
    d.polygon([(hx - 130, hy - 105), (hx - 25, hy - 200), (hx + 80, hy - 105)], fill=(176, 72, 60))
    d.polygon([(hx - 25, hy - 200), (hx + 80, hy - 105), (hx + 140, hy - 136), (hx + 40, hy - 222)], fill=(140, 54, 46))
    d.rectangle((hx - 40, hy - 70, hx - 4, hy), fill=(90, 60, 40))
    d.rectangle((hx - 90, hy - 85, hx - 58, hy - 55), fill=(255, 214, 130))
    tx, ty = CX + 190, GROUND
    d.rectangle((tx - 8, ty - 60, tx + 8, ty), fill=(90, 64, 44))
    d.polygon([(tx - 60, ty - 50), (tx, ty - 190), (tx + 60, ty - 50)], fill=(46, 120, 90))
    d.polygon([(tx, ty - 190), (tx + 60, ty - 50), (tx + 10, ty - 50)], fill=(34, 96, 72))
    _c["bg"] = bg
    _c["spark"] = radial_glow(10, (200, 250, 255, 255), 1.4)
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tot = 0.0
    for i, (L, pts, front) in enumerate(TRIS):
        a = tri_alpha(i, t)
        if a <= 0: continue
        tot += a
        sc = [(p[0] * S, p[1] * S) for p in pts]
        cxm, cym = sum(p[0] for p in sc) / 3, sum(p[1] for p in sc) / 3
        k = 0.7 + 0.3 * a
        sc = [(cxm + (x - cxm) * k, cym + (y - cym) * k) for x, y in sc]
        shade_ = 0.6 + 0.4 * ((i * 37) % 11) / 10
        d.polygon(sc, fill=(int(90 * shade_), int(200 * shade_), int(230 * shade_), int((46 if front else 22) * a)),
                  outline=CYAN + (int((210 if front else 70) * a),), width=2 * S if front else S)
    lay = lay.resize((W, H), Image.LANCZOS)
    full = tot / len(TRIS)
    if full > 0.05:
        paste(c, radial_glow(R + 140, (120, 230, 255, 60), 1.6), CX, CY - R * 0.4, full * (0.85 + 0.15 * math.sin(t * 2.2)))
    c.alpha_composite(lay)
    # serpihan gelap jatuh dan terpental
    if not FLAGS["cover"]:
        for k, (s, x0, vx) in enumerate(SHARDS):
            if t < s: continue
            u = t - s
            y = 120 + 900 * u * u
            x = x0 + vx * 300 * u
            # titik tumbukan dengan kubah
            dy = (CY - y) / 0.98
            hit_t = None
            ys = CY - math.sqrt(max(0, R * R - (x - CX) ** 2)) * 0.98
            uh = math.sqrt(max(0, (ys - 120) / 900))
            if u < uh:
                sh = Image.new("RGBA", (70, 70), (0, 0, 0, 0))
                ImageDraw.Draw(sh).polygon([(35, 0), (60, 28), (42, 70), (10, 38)], fill=(40, 22, 48, 255), outline=(170, 110, 190, 255))
                paste(c, sh.rotate(u * 400), x, y)
            elif u < uh + 0.9:
                v = u - uh
                xh = x0 + vx * 300 * uh
                for j in range(10):
                    ang = j / 10 * math.pi + math.pi
                    paste(c, A["spark"], xh + math.cos(ang) * 120 * v, ys + math.sin(ang) * 90 * v + 80 * v * v, 1 - v / 0.9)
                paste(c, radial_glow(60, (160, 240, 255, 200), 1.5), xh, ys, (1 - v / 0.9) * 0.8)

    card_intro(c, t, 19, "Perlindungan di Waktu Petang", "Dzikir yang menjaga dari keburukan makhluk", CREAM, CYAN, y=360)
    if not FLAGS["cover"]:
        for b in range(N):
            s = T0 + b * DT
            a = window(t, s - 0.3, s + DT - 0.05 if b < N - 1 else TE + 0.2, 0.4, 0.4)
            if a > 0:
                paste(c, text_img(f"{b + 1} / 3", "sans", 30, CYAN, weight=700, track=4), W / 2, 110, a)
                phrase_block(c, AR, LA, ME, 230, a, CREAM, GOLD, ar_size=70, shadow=5)
        a = window(t, *T_SH, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tidak ada sesuatu pun", "serif", 64, CREAM, weight=600, shadow=5), W / 2, 280, a)
            paste(c, text_img("yang dapat membahayakannya", "serif", 64, CYAN, weight=600, shadow=5), W / 2, 370, a)
            paste(c, text_img("dengan izin Allah", "sans", 32, CREAM, weight=500), W / 2, 450, a * 0.85)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((60, 130, W - 60, 900), 36, fill=(8, 14, 34, int(220 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Seandainya di waktu petang engkau mengucapkan: A‘uudzu bikalimaatillaahit taammaati min syarri maa khalaq, niscaya sengatan itu tidak akan membahayakanmu.”",
              "HR. MUSLIM NO. 2709", CREAM, CYAN, y=560, size=46, says="Kepada sahabat yang tersengat kalajengking, Rasulullah\nshallallahu ‘alaihi wa sallam bersabda:")
    card_outro(c, t, *T_OUT, CREAM, CYAN, dy=-460)
    watermark(c)
    return c


def audio():
    from v02_istighfar_100 import crickets
    x = noise_bed(DUR, 100, 800, seed=191, lfo=0.05, depth=0.3) * 0.04 + crickets(DUR) * 0.04
    s = np.zeros_like(x)
    for i in range(len(TRIS)):
        b, f = ORDER[i]
        if i % 2 == 0:
            place(s, sfx("tick", i), T0 + b * DT + 0.2 + f * 3.0, 0.08, pan=(f - 0.5) * 0.8)
    for b in range(N):
        place(s, sfx("sparkle", b), T0 + b * DT + 3.2, 0.3)
    for st, x0, vx in SHARDS:
        ys = CY - math.sqrt(max(0, R * R - (x0 - CX) ** 2)) * 0.98
        uh = math.sqrt(max(0, (ys - 120) / 900))
        place(s, sfx("thump", int(st * 10)), st + uh, 0.25)
        place(s, sfx("sparkle", int(st * 10)), st + uh, 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.6, 0.24), np.zeros_like(x), [(T0 + b * DT + 0.15, "audzu") for b in range(N)])))


CAPTION = f"""
Perlindungan di Waktu Petang — A‘uudzu Bikalimaatillaah 🛡️
Seri Dzikir Harian #19

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Seorang sahabat datang kepada Rasulullah shallallahu 'alaihi wa sallam dan berkata: "Wahai Rasulullah, semalam aku disengat kalajengking." Beliau shallallahu 'alaihi wa sallam bersabda: "Seandainya di waktu petang engkau mengucapkan: A‘uudzu bikalimaatillaahit taammaati min syarri maa khalaq, niscaya sengatan itu tidak akan membahayakanmu." (HR. Muslim no. 2709)

Dalam hadits Khaulah binti Hakim radhiyallahu ‘anha, siapa yang singgah di suatu tempat lalu membacanya, tidak ada sesuatu pun yang membahayakannya hingga ia pergi dari tempat itu (HR. Muslim no. 2708). Dalam riwayat Ahmad dan Tirmidzi disebutkan dibaca tiga kali di waktu petang.

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirpetang #doaperlindungan #audzubikalimatillah #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((700, W, 4), np.uint8); a[..., :3] = (8, 14, 36)
    a[..., 3] = np.linspace(245, 0, 700)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 19", "sans", 32, CYAN, weight=700, track=7), W / 2, 130)
    paste(im, text_img("Perlindungan", "serif", 118, CREAM, weight=600, shadow=6), W / 2, 250)
    paste(im, text_img("di Waktu Petang", "serif", 84, CYAN, weight=600, shadow=6), W / 2, 360)
    paste(im, text_img("أَعُوذُ بِكَلِمَاتِ اللهِ التَّامَّاتِ", "amiri_b", 74, CREAM, shadow=6), W / 2, 490)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE, cover, DUR)
