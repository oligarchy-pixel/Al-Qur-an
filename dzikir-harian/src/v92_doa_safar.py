"""92 · Doa safar (HR. Muslim no. 1342). Gaya: peta perjalanan vintage — kertas tua, rute putus-putus, kapal & kafilah kecil bergerak."""
from common import *

NAME = "92_doa_safar"
PAPER = (236, 218, 180); INK = (70, 46, 30); ACC = (170, 50, 40); SEA = (150, 186, 190)
PH = [("اللَّهُمَّ إِنَّا نَسْأَلُكَ فِي سَفَرِنَا هَذَا", "Allaahumma innaa nas-aluka fii safarinaa haadzaa", "Ya Allah, kami memohon kepada-Mu dalam perjalanan kami ini", 90),
      ("الْبِرَّ وَالتَّقْوَى", "al-birra wat taqwaa", "kebaikan dan ketakwaan", 124),
      ("وَمِنَ الْعَمَلِ مَا تَرْضَى", "wa minal ‘amali maa tardhaa", "serta amal yang Engkau ridai", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.7) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MAP = (70, 700, W - 70, 1780)
WAY = [(190, 1650), (330, 1530), (300, 1360), (470, 1260), (650, 1330), (780, 1180), (700, 1000), (860, 860)]


def route_len():
    L = [0.0]
    for (x0, y0), (x1, y1) in zip(WAY, WAY[1:]):
        L.append(L[-1] + math.hypot(x1 - x0, y1 - y0))
    return L


RL = route_len()


def at(f):
    s = f * RL[-1]
    for i in range(len(WAY) - 1):
        if s <= RL[i + 1]:
            u = (s - RL[i]) / (RL[i + 1] - RL[i])
            (x0, y0), (x1, y1) = WAY[i], WAY[i + 1]
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, math.atan2(y1 - y0, x1 - x0)
    x, y = WAY[-1]
    return x, y, 0


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 4, 921)
    stain = value_noise(W, H, 200, 2, 922)
    base = np.array(PAPER, np.float32)[None, None] * (0.88 + 0.14 * n[..., None]) * (0.92 + 0.1 * stain[..., None])
    # tepi terbakar
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    edge = np.minimum(np.minimum(xx, W - xx), np.minimum(yy, H - yy))
    base *= np.clip(0.75 + edge / 120, 0.6, 1)[..., None]
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = MAP
    d.rectangle(MAP, outline=INK, width=4); d.rectangle((x0 + 12, y0 + 12, x1 - 12, y1 - 12), outline=INK, width=1)
    # laut di kiri atas + garis pantai
    sea = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sea)
    pts = [(x0 + 12, y0 + 12), (620, y0 + 12)]
    for k in range(20):
        u = k / 19
        pts.append((620 - 420 * u + 40 * math.sin(u * 13), y0 + 12 + u * 520))
    pts.append((x0 + 12, y0 + 532))
    ds.polygon(pts, fill=255)
    im.paste(Image.new("RGBA", (W, H), SEA + (255,)), (0, 0), sea)
    d = ImageDraw.Draw(im)
    for k in range(1, 4):  # garis gelombang pantai
        d.line([(p[0] + 14 * k, p[1] + 6 * k) for p in pts[2:-1]], fill=(120, 150, 160), width=2)
    # gunung kecil bergaya peta
    rng = np.random.default_rng(923)
    for _ in range(18):
        mx, my = rng.uniform(560, 960), rng.uniform(1400, 1720)
        s = rng.uniform(26, 44)
        d.polygon([(mx - s, my), (mx, my - s * 1.2), (mx + s, my)], fill=(200, 176, 136), outline=INK)
        d.line([(mx, my - s * 1.2), (mx + s * 0.3, my)], fill=INK, width=2)
    # pohon palem / oasis
    for mx, my in ((420, 1100), (520, 1480), (880, 1060)):
        d.line([(mx, my), (mx + 4, my - 50)], fill=INK, width=4)
        for a in (-2.6, -2.0, -1.2, -0.5):
            d.line([(mx + 4, my - 50), (mx + 4 + 34 * math.cos(a), my - 50 + 24 * math.sin(a) + 14)], fill=(90, 120, 70), width=6)
    # kota tujuan & asal
    for (cx, cy), lab in ((WAY[0], "RUMAH"), (WAY[-1], "TUJUAN")):
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=PAPER, outline=INK, width=4)
        d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=INK)
    # mawar angin
    cx, cy = 210, 900
    for a, L in ((0, 80), (45, 40), (90, 80), (135, 40), (180, 80), (225, 40), (270, 80), (315, 40)):
        r = math.radians(a - 90)
        d.polygon([(cx + L * math.cos(r), cy + L * math.sin(r)), (cx + 10 * math.cos(r + 1.57), cy + 10 * math.sin(r + 1.57)), (cx, cy), (cx + 10 * math.cos(r - 1.57), cy + 10 * math.sin(r - 1.57))], fill=INK if a % 90 == 0 else (150, 120, 90))
    d.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), outline=INK, width=2)
    _c["bg"] = im
    _c["lab"] = [(WAY[0], "RUMAH"), (WAY[-1], "TUJUAN")]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c, "RGBA")
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for s, e, _ in SEQ) / len(SEQ)
    # rute putus-putus tergambar
    n = int(k * 120)
    for j in range(0, n, 2):
        xa, ya, _ = at(j / 120); xb, yb, _ = at((j + 1) / 120)
        d.line([(xa, ya), (xb, yb)], fill=ACC + (255,), width=7)
    # penanda singgah tiap bacaan
    for i in range(1, len(WAY) - 1):
        if RL[i] / RL[-1] <= k:
            x, y = WAY[i]
            d.line([(x - 10, y - 10), (x + 10, y + 10)], fill=ACC + (255,), width=5); d.line([(x - 10, y + 10), (x + 10, y - 10)], fill=ACC + (255,), width=5)
    # unta kecil (kafilah) di ujung rute
    x, y, ang = at(k)
    bob = 4 * math.sin(t * 6)
    cam = [(x - 26, y - 14 + bob), (x - 10, y - 30 + bob), (x + 4, y - 18 + bob), (x + 14, y - 30 + bob), (x + 26, y - 16 + bob), (x + 34, y - 40 + bob), (x + 42, y - 38 + bob), (x + 30, y - 10 + bob), (x - 26, y - 6 + bob)]
    d.polygon(cam, fill=INK + (255,))
    for lx in (-18, -6, 14, 24):
        d.line([(x + lx, y - 8 + bob), (x + lx + 2 * math.sin(t * 6 + lx), y + 14)], fill=INK + (255,), width=4)
    # kapal layar kecil di laut
    sx, sy = 205 + 25 * math.sin(t * 0.3), 1120 + 8 * math.sin(t * 1.3)
    d.polygon([(sx - 40, sy), (sx + 40, sy), (sx + 28, sy + 18), (sx - 28, sy + 18)], fill=INK + (255,))
    d.polygon([(sx, sy - 70), (sx, sy - 4), (sx + 38, sy - 4)], fill=(250, 240, 220, 255), outline=INK + (255,))
    d.line([(sx, sy - 74), (sx, sy)], fill=INK + (255,), width=3)
    for (cx, cy), lab in A["lab"]:
        paste(c, text_img(lab, "serif", 34, INK, weight=700, track=3), cx + (70 if lab == "RUMAH" else -10), cy + (40 if lab == "RUMAH" else -44))
    paste(c, text_img("N", "serif", 40, INK, weight=700), 210, 790)
    card_intro(c, t, 92, "Doa Safar", "Doa memulai perjalanan", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sebelum melangkah jauh,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("titipkan perjalananmu kepada Allah", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 3 + 1, 3, 660, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bukan sekadar sampai tujuan,", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tapi pulang membawa takwa", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (242, 228, 196), 250)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam, apabila telah berada di atas untanya untuk bepergian, bertakbir tiga kali lalu membaca doa safar, di antaranya: “Allaahumma innaa nas-aluka fii safarinaa haadzal birra wat taqwaa, wa minal ‘amali maa tardhaa...”",
              "HR. MUSLIM NO. 1342", INK, ACC, y=880, size=44, label="DALIL", says="Dari Ibnu ‘Umar radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2500, seed=921, lfo=0.1, depth=0.5) * 0.01
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (185, 0.3), (220, 0.3), (293.7, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    # derap langkah unta pelan + lonceng kafilah
    for k in range(int((SEQ[-1][1] - SEQ[0][0]) / 0.9)):
        place(s, sfx("thump", 9200 + k % 30), SEQ[0][0] + k * 0.9, 0.035, pan=0.2 * math.sin(k))
    for k in range(int(DUR / 2.7)):
        n = int(1.2 * SR); uu = np.arange(n) / SR
        bell = (np.sin(2 * np.pi * 1320 * uu) + 0.5 * np.sin(2 * np.pi * 2140 * uu)) * np.exp(-uu * 4) * 0.012
        place(s, np.stack([bell, bell], 1).astype(np.float32), 1.5 + k * 2.7, 1.0, pan=0.3)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("pen", 925 + i), e - 0.3, 0.08)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Safar — Memulai Perjalanan 🐪
Seri Dzikir Harian #92

{PH[0][0]} {PH[1][0]}، {PH[2][0]}

{PH[0][1]} {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}: {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari Ibnu 'Umar radhiyallahu 'anhuma, Rasulullah shallallahu 'alaihi wa sallam apabila telah berada di atas untanya untuk bepergian, beliau bertakbir tiga kali lalu membaca doa safar, di antaranya doa ini. (HR. Muslim no. 1342)

Bacalah saat memulai perjalanan: mudik, kerja, atau liburan. Semoga selamat sampai tujuan dan pulang membawa kebaikan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasafar #doaperjalanan #doabepergian #mudik #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 92", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Safar", "serif", 140, INK, weight=600), W / 2, 380)
    paste(im, text_img("doa memulai perjalanan", "hand", 62, ACC), W / 2, 560)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
