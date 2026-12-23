"""62 · Dzikir pagi Ashbahnaa wa ashbahal mulku lillah (HR. Muslim 2723). Gaya: origami — matahari, gunung, dan burung kertas terlipat."""
from common import *

NAME = "62_dzikir_pagi_ashbahna"
INK = (40, 46, 70); ACC = (214, 98, 60); SKY0 = (252, 236, 214); SKY1 = (246, 196, 170)
PH = [("أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ", "Ashbahnaa wa ashbahal mulku lillaah, wal hamdu lillaah",
       "Kami memasuki pagi dan kerajaan pun milik Allah, segala puji bagi Allah", 70),
      ("لَا إِلَٰهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "laa ilaaha illallaahu wahdahu laa syariika lah",
       "tiada tuhan selain Allah semata, tiada sekutu bagi-Nya", 72),
      ("لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "lahul mulku wa lahul hamdu, wa huwa ‘alaa kulli syai-in qadiir",
       "milik-Nya kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu", 66)]
T_CUE = (4.6, 9.2)
SEQ, t1 = seq(["ashbah1", "ashbah2", "ashbah3"] * 2, 9.8, 1.5)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def fold(k):
    """0..1: bentuk terlipat masuk (skala horizontal dari 0 seperti membuka lipatan)."""
    return ease_out(clamp(k))


def shade(col, f):
    return tuple(int(clamp(v * f, 0, 255)) for v in col)


def poly_fold(d, pts, col, k, axis_x, light=1.0):
    """gambar poligon yang 'membuka' dari garis lipat vertikal axis_x."""
    if k <= 0: return
    q = [(axis_x + (x - axis_x) * k, y) for x, y in pts]
    d.polygon(q, fill=shade(col, light * (0.82 + 0.18 * k)) + (255,))


def bird(d, cx, cy, s, flap, col):
    w = math.sin(flap) * 0.6
    body = [(cx - 60 * s, cy), (cx + 70 * s, cy - 6 * s), (cx + 20 * s, cy + 16 * s)]
    d.polygon(body, fill=shade(col, 0.9) + (255,))
    d.polygon([(cx - 10 * s, cy), (cx + 30 * s, cy - 2 * s), (cx - 20 * s, cy - (70 + 40 * w) * s)], fill=col + (255,))
    d.polygon([(cx - 10 * s, cy), (cx + 30 * s, cy - 2 * s), (cx + 10 * s, cy - (50 - 60 * w) * s)], fill=shade(col, 0.75) + (255,))
    d.polygon([(cx + 70 * s, cy - 6 * s), (cx + 92 * s, cy - 26 * s), (cx + 60 * s, cy - 2 * s)], fill=shade(col, 0.85) + (255,))


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    sky = np.array(SKY0)[None, None] * (1 - g) + np.array(SKY1)[None, None] * g
    n = value_noise(W // 4, H // 4, 6, 2, 621)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    sky = sky * (0.97 + 0.05 * n[..., None])
    _c["bg"] = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    k = [1.0] * 6 if cov else [ease(lin(t, s - 0.2, s + 1.4)) for s, e, n in SEQ]
    # matahari origami (lipatan 8 segitiga), naik bertahap
    rise = 1.0 if cov else ease(lin(t, 1.0, SEQ[-1][1] + 1.0))
    sx, sy = 540, 1420 - 380 * rise; R = 170
    for i in range(12):
        a0 = i * math.pi / 6; a1 = a0 + math.pi / 6
        col = (244, 150, 70) if i % 2 == 0 else (236, 122, 58)
        d.polygon([(sx, sy), (sx + R * math.cos(a0), sy + R * math.sin(a0)), (sx + R * math.cos(a1), sy + R * math.sin(a1))], fill=col + (255,))
    for i in range(12):
        a = i * math.pi / 6 + math.pi / 12; L = R + 40 + 20 * math.sin(t * 1.4 + i)
        p1 = (sx + (R + 12) * math.cos(a - 0.08), sy + (R + 12) * math.sin(a - 0.08)); p2 = (sx + (R + 12) * math.cos(a + 0.08), sy + (R + 12) * math.sin(a + 0.08))
        d.polygon([p1, p2, (sx + L * math.cos(a), sy + L * math.sin(a))], fill=(248, 182, 92, 255))
    # dasar lembah (kertas lipat) agar tidak ada celah langit di bawah gunung
    vk = 1.0 if cov else ease(lin(t, 0.4, 2.0))
    if vk > 0:
        d.polygon([(0, 1500), (270, 1440), (540, 1490), (810, 1430), (W, 1490), (W, H), (0, H)], fill=shade((150, 180, 170), 0.9 + 0.1 * vk) + (int(255 * vk),))
        d.polygon([(0, 1600), (360, 1540), (720, 1590), (W, 1530), (W, H), (0, H)], fill=(120, 156, 130, int(255 * vk)))
    # pegunungan kertas berlapis (tiap kalimat membuka satu lapis)
    layers = [((120, 160, 170), [(-40, 1500), (200, 1150), (420, 1500)], 200),
              ((96, 140, 156), [(300, 1520), (620, 1080), (900, 1520)], 620),
              ((140, 176, 168), [(640, 1540), (900, 1210), (1140, 1540)], 900),
              ((78, 118, 136), [(-60, 1640), (260, 1300), (560, 1640)], 260),
              ((110, 150, 120), [(420, 1660), (760, 1330), (1120, 1660)], 760),
              ((86, 124, 98), [(-40, 1800), (380, 1460), (820, 1800)], 380)]
    for i, (col, pts, ax) in enumerate(layers):
        kk = fold(k[i])
        if kk <= 0: continue
        apex = pts[1]
        left = [pts[0], apex, (apex[0], pts[0][1])]; right = [(apex[0], pts[2][1]), apex, pts[2]]
        poly_fold(d, left, col, kk, ax, 1.08); poly_fold(d, right, col, kk, ax, 0.86)
    d.rectangle((0, 1780, W, H), fill=(70, 104, 84, 255))
    for x in range(0, W, 90):
        d.polygon([(x, 1780), (x + 45, 1760), (x + 90, 1780)], fill=(82, 118, 94, 255))
    # burung kertas terbang
    for j in range(5):
        base = SEQ[min(j, 5)][0] if not cov else -10
        age = t - base
        if age < 0 and not cov: continue
        bx = (-150 + age * 120 + j * 230) % (W + 300) - 150 if not cov else 160 + j * 190
        by = 980 + j * 70 + 30 * math.sin(age * 0.8 + j) if not cov else 900 + (j % 3) * 90
        bird(d, bx, by, 0.7 + 0.08 * (j % 3), t * 3.2 + j if not cov else 0.8 + j, [(250, 250, 246), (232, 92, 70), (60, 110, 170), (250, 250, 246), (244, 180, 70)][j])
    card_intro(c, t, 62, "Dzikir Pagi: Ashbahnaa", "Mengawali pagi dengan tauhid", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Pagi telah tiba…", "serif", 62, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("dan seluruh kerajaan adalah milik Allah", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= SEQ[i][0] for i in range(6))
            counter_dots(c, (n - 1) % 3 + 1, 3, 680, ACC)
            paste(c, text_img(f"BACAAN {1 if n <= 3 else 2} DARI 2", "sans", 24, INK, weight=700, track=6), W / 2, 725, 0.7)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Awali harimu", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan mengingat Pemiliknya", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (253, 246, 236), 248)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam apabila memasuki waktu pagi mengucapkan: “Ashbahnaa wa ashbahal mulku lillaah, wal hamdu lillaah, laa ilaaha illallaahu wahdahu laa syariika lah, lahul mulku wa lahul hamdu wa huwa ‘alaa kulli syai-in qadiir…”",
              "HR. MUSLIM NO. 2723", INK, ACC, y=880, size=44, label="DALIL", says="Abdullah bin Mas‘ud radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 400, 4000, seed=621, lfo=0.06, depth=0.3) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.3), (261.6, 0.3), (349.2, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("paper", 620 + i), st - 0.1, 0.2, pan=-0.3 + 0.12 * i)
    for k in range(7):
        place(s, sfx("sparkle", 630 + k), 2 + k * 6.3, 0.05, pan=0.6 if k % 2 else -0.6)
    place(s, sfx("sparkle", 639), T_MSG[0], 0.2)
    place(s, sfx("paper", 640), T_FAD[0] - 0.2, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Pagi: Ashbahnaa wa Ashbahal Mulku Lillah 🌅
Seri Dzikir Harian #62

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Abdullah bin Mas'ud radhiyallahu 'anhu meriwayatkan bahwa Nabi shallallahu 'alaihi wa sallam apabila memasuki waktu pagi membaca dzikir ini, dan pada waktu petang beliau membaca: "Amsainaa wa amsal mulku lillaah…" (HR. Muslim no. 2723)

Bagian awal dzikir pagi dari hadits ini. Petang hari: ganti "ashbahnaa wa ashbaha" menjadi "amsainaa wa amsaa" 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirpagi #ashbahna #almatsurat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 62", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Dzikir Pagi", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Ashbahnaa…", "serif", 104, INK, weight=600), W / 2, 465)
    paste(im, text_img("kerajaan pagi ini milik Allah", "hand", 56, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
