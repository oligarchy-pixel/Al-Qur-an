"""85 · Rabbighfir warham wa anta khairur raahimiin (QS. Al-Mu'minun: 118). Gaya: aurora — tirai cahaya berwarna bergelombang di atas danau beku."""
from common import *

NAME = "85_rabbighfir_warham"
INK = (240, 250, 255); ACC = (140, 240, 200)
PH = [("رَبِّ اغْفِرْ وَارْحَمْ", "Rabbighfir warham", "Ya Rabb-ku, berilah ampunan dan rahmat", 128),
      ("وَأَنْتَ خَيْرُ الرَّاحِمِينَ", "wa anta khairur raahimiin", "dan Engkaulah pemberi rahmat yang terbaik", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.0) for p in PH] * 4, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LW, LH = 270, 480  # resolusi aurora (diperbesar 4x)
HORIZON = 1380

_yy, _xx = np.mgrid[0:LH, 0:LW].astype(np.float32)
_yy /= LH; _xx /= LW


def intensity(t):
    if FLAGS["cover"]: return 1.0
    return 0.25 + 0.75 * sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / len(SEQ)


def aurora(t, k):
    out = np.zeros((LH, LW, 3), np.float32)
    bands = [((80, 255, 170), 0.50, 0.0, 1.0), ((120, 200, 255), 0.60, 1.7, 0.8), ((210, 120, 255), 0.43, 3.1, 0.6)]
    for col, yc, ph, amp in bands:
        center = yc + 0.07 * np.sin(_xx * 6 + t * 0.4 + ph) + 0.03 * np.sin(_xx * 17 - t * 0.7 + ph)
        dy = _yy - center
        curtain = np.exp(-np.clip(dy, 0, None) * 9) * (dy > -0.02) * np.exp(-np.clip(-dy, 0, None) * 60)
        rays = 0.6 + 0.4 * np.sin(_xx * 90 + np.sin(_xx * 7 + t * 0.6) * 4 + ph)
        out += curtain[..., None] * rays[..., None] * np.array(col, np.float32)[None, None] * amp * k
    return out


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    sky = np.array((6, 10, 30)) * (1 - g) + np.array((14, 30, 60)) * g
    im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(851)
    for _ in range(300):
        x, y, r = rng.uniform(0, W), rng.uniform(0, HORIZON), rng.uniform(0.7, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.uniform(70, 230))))
    _c["sky"] = im
    # pegunungan bersalju & pohon cemara (siluet)
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    pts = [(0, HORIZON)]
    for x in range(0, W + 40, 40):
        pts.append((x, HORIZON - 120 - 90 * abs(math.sin(x * 0.004 + 1)) - 40 * math.sin(x * 0.02)))
    pts += [(W, HORIZON)]
    d.polygon(pts, fill=(18, 26, 44))
    for x in range(-20, W + 40, 48):
        hh = 80 + 60 * abs(math.sin(x * 0.07))
        d.polygon([(x - 24, HORIZON), (x + 24, HORIZON), (x, HORIZON - hh)], fill=(8, 12, 22))
    _c["fg"] = fg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    k = intensity(t)
    c = A["sky"].copy()
    au = aurora(t, k)
    aim = Image.fromarray(au.clip(0, 255).astype(np.uint8)).resize((W, int(H * HORIZON / H * 1.0)), Image.BICUBIC)
    aim = aim.resize((W, HORIZON), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
    base = np.asarray(c.crop((0, 0, W, HORIZON)).convert("RGB")).astype(np.int16)
    add = np.asarray(aim).astype(np.int16)
    sky = np.clip(base + add, 0, 255).astype(np.uint8)
    c.paste(Image.fromarray(sky).convert("RGBA"), (0, 0))
    c.alpha_composite(A["fg"])
    # danau beku memantulkan aurora
    refl = Image.fromarray(sky).transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, W, H - HORIZON)).filter(ImageFilter.GaussianBlur(10))
    lake = np.asarray(refl).astype(np.float32) * 0.45 + np.array((10, 20, 36))[None, None] * 0.55
    rr = np.arange(H - HORIZON)[:, None, None]
    lake = lake * (0.95 + 0.05 * np.sin(rr * 0.5 + t * 2))
    c.paste(Image.fromarray(lake.clip(0, 255).astype(np.uint8)).convert("RGBA"), (0, HORIZON))
    d = ImageDraw.Draw(c, "RGBA")
    d.line([(0, HORIZON), (W, HORIZON)], fill=(150, 200, 220, 80), width=2)
    for j in range(8):  # retakan es
        x = 80 + j * 130; y = HORIZON + 120 + 40 * (j % 3)
        d.line([(x, y), (x + 60, y + 30), (x + 140, y + 20)], fill=(200, 230, 255, 40), width=2)
    card_intro(c, t, 85, "Rabbighfir Warham", "Doa penutup surat Al-Mu'minun", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Rahmat-Nya lebih luas", "serif", 66, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("dari langit yang membentang…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 4, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4, 6)), 4, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tiada yang lebih penyayang", "serif", 66, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("daripada Allah", "serif", 80, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 16, 34), 240)
    card_text(c, t, *T_FAD, "“Dan katakanlah (Muhammad): Ya Rabb-ku, berilah ampunan dan rahmat, dan Engkaulah pemberi rahmat yang terbaik.”",
              "QS. AL-MU'MINUN: 118", INK, ACC, y=880, size=54, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 1800, seed=851, lfo=0.04, depth=0.6) * 0.012
    # pad berkilau, makin terang seiring aurora
    kk = np.array([intensity(tt) for tt in np.arange(0, DUR, 0.1)])
    env = np.interp(u, np.arange(len(kk)) * 0.1, kk)
    pad = sum(np.sin(2 * np.pi * f * u + 0.3 * np.sin(u * 0.2 * (i + 1))) * a for i, (f, a) in enumerate(((146.8, 0.5), (220, 0.35), (277.2, 0.25), (329.6, 0.2), (440, 0.1), (659.3, 0.05))))
    pad = pad * 0.022 * env * np.clip(u / 5, 0, 1)
    x += np.stack([pad, np.roll(pad, 400)], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 850 + i), st + 0.2, 0.08, pan=-0.5 + i / len(SEQ))
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 3.0, 0.32), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbighfir Warham wa Anta Khairur Raahimiin 🌌
Seri Dzikir Harian #85

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dan katakanlah (Muhammad): Ya Rabb-ku, berilah ampunan dan rahmat, dan Engkaulah pemberi rahmat yang terbaik." (QS. Al-Mu'minun: 118)

Ayat penutup surat Al-Mu'minun, doa singkat yang Allah ajarkan langsung kepada Rasul-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#rabbighfirwarham #almuminun118 #doaampunan #rahmatallah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 85", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Rabbighfir", "serif", 128, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Warham", "serif", 128, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("wa anta khairur raahimiin", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
