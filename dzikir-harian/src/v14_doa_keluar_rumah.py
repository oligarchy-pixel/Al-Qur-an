"""14 · Doa keluar rumah (HR. Abu Dawud 5095, Tirmidzi 3426). Gaya: ilustrasi isometrik pagi hari: pintu terbuka, melangkah dengan tawakal."""
from common import *

NAME = "14_doa_keluar_rumah"
INK = (40, 46, 70); CREAM = (255, 250, 240); ACC = (226, 112, 64); TEAL = (40, 128, 130)
PH = [
    ("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah"),
    ("تَوَكَّلْتُ عَلَى اللهِ", "Tawakkaltu ‘alallaah", "Aku bertawakal kepada Allah"),
    ("لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللهِ", "Laa hawla wa laa quwwata illaa billaah", "Tidak ada daya dan kekuatan kecuali dengan pertolongan Allah"),
]
CLIPS = ["rumah1", "rumah2", "hauqalah"]
SEQ, t1 = seq(CLIPS, 4.6, 2.6)
BLS = [("هُدِيتَ", "Engkau diberi petunjuk"), ("كُفِيتَ", "Engkau dicukupi"), ("وُقِيتَ", "Engkau dijaga")]
T_BL = [(t1 + 0.2 + i * 2.6, t1 + 0.2 + i * 2.6 + 2.6) for i in range(3)]
TB = T_BL[-1][1] + 0.6
T_FAD = (TB, TB + 10.5)
SEQ2, t2 = seq(CLIPS, T_FAD[1] + 1.0, 0.7)
T_REP = (T_FAD[1] + 0.2, t2 + 1.0)
T_OUT = (T_REP[1] + 0.1, T_REP[1] + 4.8)
DUR = T_OUT[1] + 1.3

S = 50
A_, B_, HZ_ = S * 0.866, S * 0.5, S
CX, CY = 600, 1170


def iso(x, y, z=0):
    return (CX + (x - y) * A_, CY + (x + y) * B_ - z * HZ_)


def poly(d, pts, col):
    d.polygon([iso(*p) for p in pts], fill=col)


def shade(c, k):
    return tuple(int(v * k) for v in c[:3])


def walk_pos(t):
    """posisi orang di jalan (y), mulai dari ambang pintu"""
    if FLAGS["cover"]: return 1.6, 0.6
    s2, s3 = SEQ[1][0], SEQ[2][0]
    y = -2.3 + 2.5 * ease(lin(t, s2, s2 + 2.4)) + 2.8 * ease(lin(t, s3, s3 + 3.6))
    moving = (s2 <= t <= s2 + 2.4) or (s3 <= t <= s3 + 3.6)
    return y, moving


def door_angle(t):
    if FLAGS["cover"]: return 1.2
    s1 = SEQ[0][0]
    return 1.25 * ease(lin(t, s1 + 0.1, s1 + 1.6))


_c = {}
TREES = [(-5.5, -3.5, 1.1), (4.2, -5.5, 1.3), (5.0, 1.5, 1.0), (-4.6, 2.5, 1.2), (3.2, 4.8, 0.9), (-2.8, 6.0, 1.0)]


def scene(t):
    S2 = 2
    if "bg2" not in _c: _c["bg2"] = bg().resize((W * S2, H * S2), Image.BICUBIC).convert("RGB")
    im = _c["bg2"].copy()
    global CX, CY, A_, B_, HZ_
    CX, CY, A_, B_, HZ_ = 600 * S2, 1170 * S2, S * 0.866 * S2, S * 0.5 * S2, S * S2
    d = ImageDraw.Draw(im, "RGBA")
    G = 8
    # pulau tanah
    poly(d, [(-G, -G, 0), (G, -G, 0), (G, G, 0), (-G, G, 0)], (150, 196, 120))
    poly(d, [(-G, G, 0), (G, G, 0), (G, G, -1.2), (-G, G, -1.2)], (120, 92, 64))
    poly(d, [(G, -G, 0), (G, G, 0), (G, G, -1.2), (G, -G, -1.2)], (98, 74, 52))
    poly(d, [(-G, G, 0), (G, G, 0), (G, G, -0.25), (-G, G, -0.25)], (124, 170, 98))
    poly(d, [(G, -G, 0), (G, G, 0), (G, G, -0.25), (G, -G, -0.25)], (108, 152, 86))
    # jalan setapak
    for k in range(-2, 8):
        poly(d, [(-0.75, k, 0.01), (0.75, k, 0.01), (0.75, k + 0.92, 0.01), (-0.75, k + 0.92, 0.01)], (228, 214, 186))
    # cahaya pintu di jalan
    ang = door_angle(t)
    if ang > 0.05:
        a = int(110 * clamp(ang / 1.2))
        poly(d, [(-0.6, -2, 0.02), (0.6, -2, 0.02), (1.2, 1.2, 0.02), (-1.2, 1.2, 0.02)], (255, 226, 150, a))
    items = []
    for x, y, s in TREES: items.append((x + y, "tree", (x, y, s)))
    py, moving = walk_pos(t)
    if ang > 0.7 or FLAGS["cover"]:
        items.append((0 + py + 0.1, "man", (0, py, moving)))
    items.append((-4 + 0.0, "house", None))
    items.sort(key=lambda r: r[0])
    for _, kind, p in items:
        if kind == "house": draw_house(d, ang)
        elif kind == "tree": draw_tree(d, *p)
        else: draw_man(d, t, *p)
    # kubah perlindungan
    s3 = SEQ[2][0]
    sh = 0 if FLAGS["cover"] else ease(lin(t, s3 + 0.8, s3 + 2.2)) * (1 - ease(lin(t, T_FAD[0], T_FAD[0] + 1)))
    if FLAGS["cover"]: sh = 1
    if sh > 0:
        cx, cy = iso(0, py, 1.1)
        r = 1.9 * A_ * (0.8 + 0.2 * ease_out(sh))
        pul = 0.85 + 0.15 * math.sin(t * 3)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 240, 190, int(46 * sh * pul)), outline=(255, 236, 170, int(170 * sh)), width=3 * S2)
    CX, CY, A_, B_, HZ_ = 600, 1170, S * 0.866, S * 0.5, S
    return im.resize((W, H), Image.LANCZOS).convert("RGBA")


def draw_house(d, ang):
    wall_r, wall_l = (244, 232, 214), (222, 206, 184)
    x0, x1, y0, y1, h = -2.4, 2.4, -6.4, -2.0, 3.0
    poly(d, [(x1, y0, 0), (x1, y1, 0), (x1, y1, h), (x1, y0, h)], wall_l)          # sisi kanan
    poly(d, [(x0, y1, 0), (x1, y1, 0), (x1, y1, h), (x0, y1, h)], wall_r)          # sisi depan
    # atap pelana
    rz, ry = h + 1.9, (y0 + y1) / 2
    poly(d, [(x1, y0, h), (x1, y1, h), (x1, ry, rz)], (236, 220, 198))
    poly(d, [(x0 - 0.3, y1 + 0.3, h - 0.15), (x1 + 0.3, y1 + 0.3, h - 0.15), (x1 + 0.3, ry, rz), (x0 - 0.3, ry, rz)], (200, 90, 62))
    poly(d, [(x0 - 0.3, y1 + 0.3, h - 0.15), (x1 + 0.3, y1 + 0.3, h - 0.15), (x1 + 0.3, y1 + 0.3, h - 0.35), (x0 - 0.3, y1 + 0.3, h - 0.35)], (150, 62, 44))
    # jendela
    for wx in (-1.7, 1.0):
        poly(d, [(wx, y1, 1.2), (wx + 0.8, y1, 1.2), (wx + 0.8, y1, 2.2), (wx, y1, 2.2)], (120, 170, 196))
        poly(d, [(wx + 0.38, y1, 1.2), (wx + 0.42, y1, 1.2), (wx + 0.42, y1, 2.2), (wx + 0.38, y1, 2.2)], (240, 240, 240))
    poly(d, [(x1, -5.6, 1.2), (x1, -4.6, 1.2), (x1, -4.6, 2.2), (x1, -5.6, 2.2)], (110, 160, 186))
    # pintu
    dx0, dx1, dz = -0.55, 0.55, 2.0
    poly(d, [(dx0, y1, 0), (dx1, y1, 0), (dx1, y1, dz), (dx0, y1, dz)], (255, 214, 140) if ang > 0.05 else (120, 72, 44))
    ex, ey = dx0 + (dx1 - dx0) * math.cos(ang), y1 + (dx1 - dx0) * math.sin(ang)
    poly(d, [(dx0, y1 + 0.02, 0), (ex, ey + 0.02, 0), (ex, ey + 0.02, dz), (dx0, y1 + 0.02, dz)], (130, 78, 46))
    kx, ky = dx0 + 0.85 * (ex - dx0), y1 + 0.85 * (ey - y1)
    cx, cy = iso(kx, ky + 0.03, 1.0)
    d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(240, 200, 90))
    poly(d, [(dx0 - 0.4, y1, 0), (dx1 + 0.4, y1, 0), (dx1 + 0.4, y1 + 0.5, 0.0), (dx0 - 0.4, y1 + 0.5, 0.0)], (190, 176, 156))
    # lampu dinding
    cx, cy = iso(1.0, y1 + 0.05, 2.5)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(255, 220, 140))


def draw_tree(d, x, y, s):
    poly(d, [(x - 0.12, y, 0), (x + 0.12, y, 0), (x + 0.12, y, 1.2 * s), (x - 0.12, y, 1.2 * s)], (120, 84, 56))
    cx, cy = iso(x, y, 1.9 * s)
    r = 0.95 * s * A_
    d.ellipse((cx - r, cy - r * 1.05, cx + r, cy + r * 0.95), fill=(70, 140, 90))
    d.ellipse((cx - r * 0.85, cy - r * 1.0, cx + r * 0.55, cy + r * 0.4), fill=(96, 168, 106))


def draw_man(d, t, x, y, moving):
    bob = 0.06 * abs(math.sin(t * 7)) if moving else 0
    sw = 0.18 * math.sin(t * 7) if moving else 0
    # bayangan
    cx, cy = iso(x, y, 0)
    d.ellipse((cx - 26, cy - 10, cx + 26, cy + 10), fill=(0, 0, 0, 40))
    for k, s in ((-1, sw), (1, -sw)):   # kaki
        a, b = iso(x + 0.12 * k, y + s, 0.0), iso(x + 0.12 * k, y, 0.75 + bob)
        d.line([a, b], fill=INK, width=12)
    p0, p1 = iso(x, y, 0.75 + bob), iso(x, y, 1.75 + bob)
    w = 26 * HZ_ / S / 1.0
    d.rounded_rectangle((p1[0] - w, p1[1], p0[0] + w, p0[1] + 8), int(w * 0.8), fill=(46, 120, 120))     # baju
    hx, hy = iso(x, y, 2.12 + bob)
    r = 20 * HZ_ / S
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=(232, 190, 150))
    d.chord((hx - r, hy - r - 2, hx + r, hy + r * 0.4), 180, 360, fill=(250, 250, 250))                 # peci putih


def bg():
    if "bg" in _c: return _c["bg"]
    b = vgrad(W, H, [(0, (255, 214, 176)), (0.35, (252, 232, 206)), (0.7, (206, 232, 236)), (1, (178, 214, 222))])
    b.alpha_composite(radial_glow(260, (255, 244, 210, 200), 1.5), (W - 420, 380))
    d = ImageDraw.Draw(b, "RGBA")
    for cx, cy, s in ((150, 700, 1.0), (930, 640, 0.8), (400, 820, 0.55)):
        for dx, r in ((-40, 34), (0, 50), (46, 38)):
            d.ellipse((cx + dx * s - r * s, cy - r * s, cx + dx * s + r * s, cy + r * s), fill=(255, 255, 255, 200))
    _c["bg"] = b
    return b


def frame(t):
    c = scene(t)
    card_intro(c, t, 14, "Doa Keluar Rumah", "Melangkah dengan nama Allah", INK, ACC, y=380)
    if not FLAGS["cover"]:
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t1 + 0.1
            phrase_block(c, *PH[i], 250, window(t, s - 0.3, nxt, 0.4, 0.4), INK, ACC, ar_size=90 if i < 2 else 74)
        for i, (a0, a1) in enumerate(T_BL):
            a = window(t, a0, a1, 0.4, 0.4)
            if a > 0:
                ar, me = BLS[i]
                paste(c, text_img(ar, "amiri_b", 110, ACC, shadow=0), W / 2, 230, a, 0.9 + 0.1 * ease_out(lin(t, a0, a0 + 0.6)))
                paste(c, text_img(me, "serif", 60, INK, weight=600), W / 2, 360, a)
                paste(c, text_img(f"{i + 1} / 3", "sans", 28, ACC, weight=600, track=4), W / 2, 440, a * 0.8)
        a = window(t, *T_REP, 0.6, 0.6)
        if a > 0:
            pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(pnl).rounded_rectangle((60, 80, W - 60, 640), 36, fill=(255, 250, 240, int(225 * a)))
            c.alpha_composite(pnl)
            paste(c, text_img("ULANGI BERSAMA", "sans", 28, ACC, weight=700, track=6), W / 2, 140, a)
            full = "بِسْمِ اللهِ، تَوَكَّلْتُ عَلَى اللهِ، لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللهِ"
            paste(c, text_img(full, "amiri_b", 66, INK, max_w=920, gap=1.5), W / 2, 300, a)
            paste(c, text_img("Bismillaah, tawakkaltu ‘alallaah, laa hawla wa laa quwwata illaa billaah", "serif", 36, ACC, max_w=900, weight=700), W / 2, 470, a)
            for i, (s, e, _) in enumerate(SEQ2):
                if s <= t < e + 0.4:
                    paste(c, text_img("●  " * (i + 1) + "○  " * (2 - i), "sans", 22, ACC), W / 2, 580, a)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((60, 70, W - 60, 760), 36, fill=(255, 250, 240, int(230 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Apabila seseorang keluar dari rumahnya lalu mengucapkan doa ini, dikatakan kepadanya: Engkau telah diberi petunjuk, dicukupi, dan dijaga. Dan setan pun menjauh darinya.”",
              "HR. ABU DAWUD NO. 5095 · TIRMIDZI NO. 3426", INK, ACC, y=440, size=44)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-500)
    watermark(c, col=INK)
    return c


def audio():
    from v04_kebun_kurma import birds
    x = noise_bed(DUR, 300, 3000, seed=141, lfo=0.1, depth=0.4) * 0.03 + birds(DUR) * 0.06
    s = np.zeros_like(x)
    place(s, sfx("thump", 1), SEQ[0][0] + 0.15, 0.25)
    place(s, sfx("whoosh", 2), SEQ[0][0] + 0.2, 0.12)
    for k in range(10):
        place(s, sfx("tick", k), SEQ[1][0] + k * 0.45, 0.12)
        place(s, sfx("tick", k + 20), SEQ[2][0] + k * 0.45, 0.12)
    place(s, sfx("sparkle", 3), SEQ[2][0] + 0.9, 0.35)
    for a0, a1 in T_BL: place(s, sfx("sparkle", int(a0)), a0, 0.3)
    ev = [(st, n) for st, e, n in SEQ] + [(st, n) for st, e, n in SEQ2]
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.2, 0.2), np.zeros_like(x), ev)))


CAPTION = f"""
Doa Keluar Rumah — Diberi Petunjuk, Dicukupi, Dijaga 🏡
Seri Dzikir Harian #14

بِسْمِ اللهِ، تَوَكَّلْتُ عَلَى اللهِ، لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللهِ
Bismillaah, tawakkaltu ‘alallaah, laa hawla wa laa quwwata illaa billaah.
Artinya: "Dengan nama Allah, aku bertawakal kepada Allah, tidak ada daya dan kekuatan kecuali dengan pertolongan Allah."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila seseorang keluar dari rumahnya lalu mengucapkan: Bismillah, tawakkaltu 'alallah, laa hawla wa laa quwwata illaa billah, maka dikatakan kepadanya: Engkau telah diberi petunjuk, dicukupi, dan dijaga. Dan setan pun menjauh darinya." (HR. Abu Dawud no. 5095, Tirmidzi no. 3426)

Ucapkan setiap kali melangkah keluar rumah: ke sekolah, kantor, pasar, atau masjid 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doakeluarrumah #doaharian #bismillah #tawakal #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((700, W, 4), np.uint8); a[..., :3] = (255, 236, 214)
    a[..., 3] = np.linspace(250, 0, 700)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 14", "sans", 32, ACC, weight=700, track=7), W / 2, 130)
    paste(im, text_img("Doa Keluar Rumah", "serif", 112, INK, weight=600), W / 2, 250)
    paste(im, text_img("diberi petunjuk · dicukupi · dijaga", "sans", 38, ACC, weight=600), W / 2, 360)
    paste(im, text_img("بِسْمِ اللهِ تَوَكَّلْتُ عَلَى اللهِ", "amiri_b", 80, INK), W / 2, 500)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, SEQ[2][0] + 4, cover, DUR)
