"""44 · Berlindung dari gelisah & sedih (HR. Bukhari 6369). Gaya: langit pastel — delapan awan mendung luruh berpasangan, matahari muncul."""
from common import *

NAME = "44_doa_berlindung_dari_gelisah_sedih"
INK = (54, 50, 84); WHITE = (255, 255, 255); SUN = (255, 214, 140); ACC = (232, 120, 110)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَزَنِ", "Allaahumma innii a‘uudzu bika minal hammi wal hazan", "Ya Allah, aku berlindung kepada-Mu dari rasa gelisah dan sedih", 74),
      ("وَالْعَجْزِ وَالْكَسَلِ", "wal ‘ajzi wal kasal", "dari lemah dan malas", 88),
      ("وَالْبُخْلِ وَالْجُبْنِ", "wal bukhli wal jubn", "dari kikir dan penakut", 88),
      ("وَضَلَعِ الدَّيْنِ وَغَلَبَةِ الرِّجَالِ", "wa dhala‘id daini wa ghalabatir rijaal", "dari lilitan utang dan dikuasai orang lain", 80)]
LAB = [("GELISAH", "SEDIH"), ("LEMAH", "MALAS"), ("KIKIR", "PENAKUT"), ("LILITAN UTANG", "DIKUASAI ORANG")]
KEYS = ["hamm1", "hamm2", "hamm3", "hamm4"]
T_CUE = (4.6, 8.8)
SEQ, t1 = seq(KEYS * 3, 9.2, 1.3)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
ROWS = [790, 1020, 1250, 1480]
COLX = [290, 790]


def gone(i, t):
    """seberapa jauh pasangan awan ke-i telah luruh (0..1)."""
    if FLAGS["cover"]: return 1.0 if i < 2 else 0.0
    return ease(lin(t, SEQ[i][0] + 0.2, SEQ[i][1] + 1.0))


def cloud_sprite(seed, w=520, h=300, cw=420):
    rng = np.random.default_rng(seed)
    S = 2; m = Image.new("L", (w * S, h * S), 0); d = ImageDraw.Draw(m)
    base_y = h * 0.66; ox = (w - cw) / 2
    d.rounded_rectangle(((ox + 40) * S, (base_y - 40) * S, (ox + cw - 40) * S, (base_y + 40) * S), 40 * S, fill=255)
    for k in range(6):
        cx = ox + 70 + (cw - 140) * k / 5 + rng.uniform(-15, 15)
        r = rng.uniform(55, 92) * (1.15 if 1 <= k <= 4 else 0.85)
        d.ellipse(((cx - r) * S, (base_y - r * 1.2) * S, (cx + r) * S, (base_y + r * 0.6) * S), fill=255)
    m = m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
    yy = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
    top = np.array([150, 146, 178], np.float32); bot = np.array([96, 92, 128], np.float32)
    col = top[None, None] * (1 - yy[..., None]) + bot[None, None] * yy[..., None]
    rgba = np.dstack([col, np.asarray(m, np.float32)]).astype(np.uint8)
    im = Image.fromarray(rgba)
    hl = m.filter(ImageFilter.GaussianBlur(12)); hl = ImageChops_sub(m, hl.transform(hl.size, Image.AFFINE, (1, 0, 0, 0, 1, 10)))
    lay = Image.new("RGBA", (w, h), (220, 216, 240, 0)); lay.putalpha(hl.point(lambda v: int(v * 0.8)))
    im.alpha_composite(lay)
    return im


def ImageChops_sub(a, b):
    from PIL import ImageChops
    return ImageChops.subtract(a, b)


_c = {}
def assets():
    if _c: return _c
    _c["clouds"] = [cloud_sprite(440 + i) for i in range(8)]
    _c["lab"] = [text_img(LAB[i // 2][i % 2], "sans", 30 if len(LAB[i // 2][i % 2]) < 10 else 25, WHITE, weight=800, track=3) for i in range(8)]
    rng = np.random.default_rng(44)
    _c["mist"] = [(rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), rng.uniform(4, 10)) for _ in range(40)]
    _c["far"] = [cloud_sprite(500 + i, 460, 240, 340) for i in range(4)]
    wf = []
    for f in _c["far"]:
        a = np.asarray(f).copy(); a[..., :3] = (255, 252, 250); wf.append(Image.fromarray(a))
    _c["farw"] = wf
    return _c


def sky(k):
    top = np.array(mix((92, 96, 130), (150, 196, 236), k), np.float32)
    bot = np.array(mix((150, 144, 170), (255, 214, 190), k), np.float32)
    v = np.linspace(0, 1, H)[:, None, None]
    col = top * (1 - v) + bot * v
    return Image.fromarray(np.repeat(col, W, axis=1).clip(0, 255).astype(np.uint8)).convert("RGBA")


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    k = sum(gone(i, t) for i in range(4)) / 4
    c = sky(k)
    # matahari muncul dari balik awan
    sy = 1140
    paste(c, radial_glow(int(330 + 200 * k), SUN + (int(60 + 160 * k),), 1.3), W / 2, sy, 1)
    sun = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(sun).ellipse((0, 0, 299, 299), fill=mix((230, 220, 220), (255, 236, 190), k) + (255,))
    sun = sun.resize((150, 150), Image.LANCZOS)
    paste(c, sun, W / 2, sy, 0.35 + 0.65 * k)
    # sinar
    if k > 0.3:
        ray = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ray)
        for j in range(12):
            a = j * math.pi / 6 + t * 0.05
            rd.polygon([(W / 2, sy), (W / 2 + 900 * math.cos(a - 0.05), sy + 900 * math.sin(a - 0.05)), (W / 2 + 900 * math.cos(a + 0.05), sy + 900 * math.sin(a + 0.05))], fill=SUN + (int(14 * (k - 0.3) / 0.7),))
        c.alpha_composite(ray.filter(ImageFilter.GaussianBlur(22)))
    # awan latar jauh
    for j, fc in enumerate(A["far"]):
        x = (j * 330 + t * 12) % (W + 400) - 200
        paste(c, fc, x, 600 + (j % 2) * 120, 0.35 * (1 - k), 0.8)
        paste(c, A["farw"][j], (x + 500) % (W + 400) - 200, 1250 + (j % 2) * 260 + j * 40, 0.55 * k, 1.0)
    # delapan awan berlabel
    for i in range(8):
        pr = i // 2; side = i % 2
        g = gone(pr, t)
        x = COLX[side] + (-1 if side == 0 else 1) * g * 420 + 8 * math.sin(t * 0.6 + i)
        y = ROWS[pr] - g * 120 + 6 * math.sin(t * 0.8 + i * 1.3)
        a = 1 - g
        if a <= 0.01: continue
        hl = 0.0 if cov else window(t, SEQ[pr + 4][0] - 0.1, SEQ[pr + 4][1] + 0.3, 0.2, 0.3)
        cl = A["clouds"][i]
        paste(c, cl, x, y, a, 1.0 + 0.25 * g)
        paste(c, A["lab"][i], x, y + 30, a * (1 - hl * 0.3))
    # kabut halus yang tersisa dari awan yang luruh
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(mist)
    for pr in range(4):
        g = gone(pr, t)
        if 0 < g < 1:
            for mx, my, r in A["mist"]:
                px = W / 2 + mx * 900 * (0.3 + g); py = ROWS[pr] + my * 200 - g * 160
                d.ellipse((px - r * 2, py - r * 2, px + r * 2, py + r * 2), fill=(255, 255, 255, int(70 * math.sin(math.pi * g))))
    c.alpha_composite(mist.filter(ImageFilter.GaussianBlur(6)))
    card_intro(c, t, 44, "Ketika Hati Gelisah", "Doa berlindung dari delapan perkara", WHITE, SUN, y=330)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat hati terasa berat dan mendung,", "serif", 54, WHITE, weight=500), W / 2, 300, a)
        paste(c, text_img("berlindunglah dengan doa ini:", "hand", 60, SUN), W / 2, 390, a)
        show_seq(c, t, SEQ, PH * 3, 320, mix(WHITE, INK, ease(lin(k, 0.4, 0.9))), mix(SUN, ACC, ease(lin(k, 0.4, 0.9))), t1 + 0.1, shadow=1 if k < 0.6 else 0)
        rnd = sum(t >= SEQ[i][0] for i in (0, 4, 8))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 600, mix(WHITE, INK, k))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Setelah mendung,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("ada cahaya dari-Nya", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 200, W - 60, 1560), (40, 40, 70), 238)
    card_text(c, t, *T_FAD, "Aku melayani Nabi shallallahu ‘alaihi wa sallam, dan aku sering mendengar beliau berdoa: “Allaahumma innii a‘uudzu bika minal hammi wal hazan, wal ‘ajzi wal kasal, wal bukhli wal jubn, wa dhala‘id daini wa ghalabatir rijaal.”",
              "HR. BUKHARI NO. 6369", WHITE, SUN, y=860, size=44, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, WHITE, SUN, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 900, seed=441, lfo=0.06, depth=0.5) * 0.04       # angin mendung
    k = np.clip((u - SEQ[0][0]) / (SEQ[3][1] + 1 - SEQ[0][0]), 0, 1)
    x *= np.stack([1 - 0.6 * k, 1 - 0.6 * k], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.35), (261.6, 0.25), (349.2, 0.1))) * 0.025 * k
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(4):
        place(s, sfx("whoosh", 80 + i), SEQ[i][0] + 0.3, 0.18)
        place(s, sfx("sparkle", 80 + i), SEQ[i][1] + 0.6, 0.12)
    place(s, sfx("sparkle", 90), T_MSG[0], 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Hati Gelisah dan Sedih ☁️➡️☀️
Seri Dzikir Harian #44

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "Ya Allah, aku berlindung kepada-Mu dari rasa gelisah dan sedih, dari lemah dan malas, dari kikir dan penakut, serta dari lilitan utang dan dikuasai orang lain."

📖 Dalil
Anas bin Malik radhiyallahu 'anhu berkata: "Aku melayani Nabi shallallahu 'alaihi wa sallam, dan aku sering mendengar beliau berdoa: Allaahumma innii a'uudzu bika minal hammi wal hazan, wal 'ajzi wal kasal, wal bukhli wal jubn, wa dhala'id daini wa ghalabatir rijaal." (HR. Bukhari no. 6369)

Delapan perkara yang sering memberatkan hati — serahkan semuanya kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doagelisah #doasedih #doaharian #ketenanganhati #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 44", "sans", 32, WHITE, weight=700, track=7), W / 2, 230)
    paste(im, text_img("Ketika Hati", "serif", 128, WHITE, weight=600), W / 2, 360)
    paste(im, text_img("Gelisah & Sedih", "serif", 116, WHITE, weight=600), W / 2, 490)
    paste(im, text_img("doa berlindung dari 8 perkara", "sans", 42, INK, weight=600), W / 2, 610)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
