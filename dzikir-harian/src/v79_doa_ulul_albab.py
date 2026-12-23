"""79 · Doa Ulul Albab (QS. Ali ‘Imran: 190–191). Gaya: orrery mekanis kuningan — planet & roda gigi berputar di langit malam."""
from common import *

NAME = "79_doa_ulul_albab"
INK = (250, 238, 210); ACC = (232, 182, 92); BRASS = (196, 150, 70); BRASS_D = (130, 92, 40)
PH = [("رَبَّنَا مَا خَلَقْتَ هَذَا بَاطِلًا", "Rabbanaa maa khalaqta haadzaa baathilaa", "Ya Rabb kami, tidaklah Engkau ciptakan semua ini sia-sia", 98),
      ("سُبْحَانَكَ فَقِنَا عَذَابَ النَّارِ", "subhaanaka faqinaa ‘adzaaban naar", "Mahasuci Engkau, maka lindungilah kami dari azab neraka", 98)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.7) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1230
PLANETS = [(120, 20, (200, 190, 180), 1.6), (180, 28, (220, 170, 110), 1.1), (245, 32, (90, 140, 210), 0.8),
           (305, 24, (210, 110, 80), 0.6), (370, 42, (220, 190, 140), 0.38), (440, 36, (200, 210, 160), 0.26)]


def gear(size, teeth, col, hole=0.35):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = size / 2; R = size / 2 - 2; r = R * 0.84
    pts = []
    for i in range(teeth * 2):
        a0 = i * math.pi / teeth
        rr = R if i % 2 == 0 else r
        for da in (-0.3, 0.3):
            a = a0 + da * math.pi / teeth
            pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, fill=col + (255,))
    d.ellipse((c - R * 0.7, c - R * 0.7, c + R * 0.7, c + R * 0.7), outline=tuple(int(v * 0.7) for v in col) + (255,), width=4)
    for k in range(5):
        a = k * 2 * math.pi / 5
        d.ellipse((c + R * 0.45 * math.cos(a) - R * 0.12, c + R * 0.45 * math.sin(a) - R * 0.12, c + R * 0.45 * math.cos(a) + R * 0.12, c + R * 0.45 * math.sin(a) + R * 0.12), fill=(0, 0, 0, 0))
    d.ellipse((c - R * hole * 0.4, c - R * hole * 0.4, c + R * hole * 0.4, c + R * hole * 0.4), fill=(30, 26, 40, 255))
    return im


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array((12, 16, 40)) * (1 - g) + np.array((34, 26, 56)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(791)
    for _ in range(260):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.8, 2.4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 248, 230, int(rng.uniform(60, 220))))
    _c["bg"] = im
    _c["g1"] = gear(340, 22, BRASS_D); _c["g2"] = gear(240, 16, (150, 110, 50)); _c["g3"] = gear(200, 14, BRASS_D)
    return _c


def arm_k(i, t):
    if FLAGS["cover"]: return 1.0
    s, e, n = SEQ[i]
    return ease(lin(t, s - 0.2, e + 0.4))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # roda gigi berputar di sudut
    for key, x, y, sp in (("g1", 60, 1830, 14), ("g2", 300, 1720, -20), ("g3", 1020, 1800, 24)):
        g = A[key].rotate(t * sp, Image.BICUBIC)
        c.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # cincin orbit
    for i, (r, pr, col, sp) in enumerate(PLANETS):
        k = arm_k(i, t)
        if k <= 0: continue
        d.ellipse((CX - r, CY - r * 0.42, CX + r, CY + r * 0.42), outline=BRASS + (int(150 * k),), width=3)
    # dudukan
    d.polygon([(CX - 30, CY), (CX + 30, CY), (CX + 90, 1690), (CX - 90, 1690)], fill=BRASS_D + (255,))
    d.rounded_rectangle((CX - 220, 1680, CX + 220, 1720), 14, fill=BRASS + (255,))
    # planet & lengan (urut kedalaman)
    items = []
    for i, (r, pr, col, sp) in enumerate(PLANETS):
        k = arm_k(i, t)
        if k <= 0: continue
        ang = t * sp + i * 1.3
        rr = r * k
        x, y = CX + rr * math.cos(ang), CY + rr * 0.42 * math.sin(ang)
        items.append((y, i, x, y, pr * (0.85 + 0.15 * math.sin(ang)) * min(1, k * 1.5), col, ang))
    def draw_items(sel):
        for y0, i, x, y, pr, col, ang in sorted(sel):
            d.line([(CX, CY), (x, y)], fill=BRASS + (230,), width=4)
            d.line([(x, y), (x, y + 30)], fill=BRASS + (230,), width=3)
            d.ellipse((x - pr, y - pr, x + pr, y + pr), fill=col + (255,))
            d.ellipse((x - pr * 0.6, y - pr * 0.7, x - pr * 0.05, y - pr * 0.2), fill=(255, 255, 255, 70))
            if i == 2:  # bulan bumi
                mx, my = x + 46 * math.cos(t * 2.5), y + 20 * math.sin(t * 2.5)
                d.ellipse((mx - 8, my - 8, mx + 8, my + 8), fill=(230, 230, 220, 255))
            if i == 4:
                d.ellipse((x - pr * 1.7, y - pr * 0.4, x + pr * 1.7, y + pr * 0.4), outline=(240, 220, 170, 220), width=4)
    draw_items([it for it in items if it[0] < CY])
    # matahari
    sk = 1.0 if cov else ease(lin(t, 0.8, 3.0))
    c.alpha_composite(lay); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    paste(c, radial_glow(260, (255, 200, 90, int(170 * sk)), 1.5), CX, CY, 1)
    d.ellipse((CX - 62 * sk, CY - 62 * sk, CX + 62 * sk, CY + 62 * sk), fill=(255, 210, 100, 255))
    for j in range(16):
        a = j * math.pi / 8 + t * 0.3
        d.line([(CX + 70 * math.cos(a) * sk, CY + 70 * math.sin(a) * sk), (CX + 88 * math.cos(a) * sk, CY + 88 * math.sin(a) * sk)], fill=(255, 210, 100, 255), width=6)
    draw_items([it for it in items if it[0] >= CY])
    c.alpha_composite(lay)
    card_intro(c, t, 79, "Doa Ulul Albab", "Saat merenungi ciptaan Allah", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Langit, bumi, malam & siang…", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("semuanya tanda bagi yang berakal", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tak satu pun diciptakan", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tanpa hikmah", "serif", 76, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (16, 18, 42), 246)
    card_text(c, t, *T_FAD, "“(Yaitu) orang-orang yang mengingat Allah sambil berdiri, duduk, atau berbaring, dan memikirkan penciptaan langit dan bumi (seraya berkata): Ya Rabb kami, tidaklah Engkau menciptakan semua ini sia-sia. Mahasuci Engkau, maka lindungilah kami dari azab neraka.”",
              "QS. ALI ‘IMRAN: 191", INK, ACC, y=880, size=44, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 600, seed=791, lfo=0.05, depth=0.3) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.4), (196, 0.25), (293.7, 0.12), (392, 0.05))) * 0.02 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    # detak jam mekanis halus
    for k in range(int(DUR / 0.5)):
        place(s, sfx("tick", 7900 + k % 40), 1 + k * 0.5, 0.02, pan=0.3 if k % 2 else -0.3)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("sparkle", 790 + i), st, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.26), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ulul Albab — Saat Merenungi Ciptaan Allah 🪐
Seri Dzikir Harian #79

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}."

📖 Dalil
"Sesungguhnya dalam penciptaan langit dan bumi, dan pergantian malam dan siang terdapat tanda-tanda bagi orang yang berakal, (yaitu) orang-orang yang mengingat Allah sambil berdiri, duduk, atau berbaring, dan memikirkan penciptaan langit dan bumi (seraya berkata): Ya Rabb kami, tidaklah Engkau menciptakan semua ini sia-sia..." (QS. Ali 'Imran: 190–191)

Rasulullah shallallahu 'alaihi wa sallam membaca ayat-ayat ini ketika bangun malam sambil memandang langit (HR. Bukhari 4569) 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ululalbab #aliimran190 #tadabbur #rabbanamakhalaqta #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 79", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Ulul Albab", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("rabbanaa maa khalaqta haadzaa baathilaa", "hand", 48, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
