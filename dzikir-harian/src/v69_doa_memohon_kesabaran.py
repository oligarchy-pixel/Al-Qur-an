"""69 · Doa memohon kesabaran & keteguhan (QS. Al-Baqarah: 250). Gaya: jam pasir di gurun senja — pasir tercurah, jejak kaki kokoh."""
from common import *

NAME = "69_doa_memohon_kesabaran"
INK = (252, 240, 222); ACC = (252, 196, 110); SAND = (226, 170, 100)
PH = [("رَبَّنَا أَفْرِغْ عَلَيْنَا صَبْرًا وَثَبِّتْ أَقْدَامَنَا", "Rabbanaa afrigh ‘alainaa shabran wa tsabbit aqdaamanaa",
       "Ya Rabb kami, curahkanlah kesabaran atas kami dan kokohkanlah langkah kami", 74),
      ("وَانْصُرْنَا عَلَى الْقَوْمِ الْكَافِرِينَ", "wanshurnaa ‘alal qaumil kaafiriin", "dan tolonglah kami menghadapi orang-orang kafir", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["shabr1", "shabr2"] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HX, HY = 540, 1220  # pusat jam pasir


def flow(t):
    if FLAGS["cover"]: return 0.62
    return clamp((t - SEQ[0][0] + 0.3) / (SEQ[-1][1] + 1.0 - SEQ[0][0]))


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    top = np.array((52, 40, 86)); mid = np.array((214, 110, 88)); bot = np.array((250, 186, 120))
    sky = np.where(g < 0.55, top * (1 - g / 0.55) + mid * (g / 0.55), mid * (1 - (g - 0.55) / 0.45) + bot * ((g - 0.55) / 0.45))
    im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(691)
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(0, 700); r = rng.uniform(1, 2.6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 248, 230, int(rng.uniform(60, 200))))
    paste(im, radial_glow(260, (255, 210, 140, 120), 1.4), 820, 1340, 1)
    d.ellipse((760, 1280, 880, 1400), fill=(255, 220, 150, 255))
    # bukit pasir berlapis
    for i, (yb, amp, col) in enumerate(((1380, 50, (178, 100, 76)), (1460, 60, (200, 124, 82)), (1560, 70, (222, 150, 92)), (1680, 50, (236, 176, 108)))):
        pts = [(x, yb + amp * math.sin(x * 0.006 + i * 1.7) + 0.3 * amp * math.sin(x * 0.017 + i)) for x in range(0, W + 20, 20)]
        d.polygon(pts + [(W, H), (0, H)], fill=col + (255,))
        for k in range(30):
            x = rng.uniform(0, W); y = yb + amp * math.sin(x * 0.006 + i * 1.7) + rng.uniform(20, 80)
            d.arc((x - 60, y - 6, x + 60, y + 6), 200, 340, fill=tuple(int(v * 0.9) for v in col) + (160,), width=2)
    _c["bg"] = im
    return _c


def hourglass(c, f, t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w, h, neck = 190, 300, 14
    top_y, bot_y = HY - h, HY + h
    def bulb(sgn):
        pts = []
        for u in np.linspace(0, 1, 30):
            y = HY + sgn * h * u
            x = neck + (w - neck) * (math.sin(u * math.pi / 2) ** 1.6)
            pts.append((x, y))
        return pts
    up, dn = bulb(-1), bulb(1)
    outline = [(HX + x, y) for x, y in up][::-1] + [(HX + x, y) for x, y in dn] + [(HX - x, y) for x, y in dn][::-1] + [(HX - x, y) for x, y in up]
    d.polygon(outline, fill=(255, 255, 255, 40))
    # pasir atas (berkurang)
    lvl_top = HY - h * 0.9 * (1 - f) + 0  # permukaan pasir atas
    if f < 1:
        sand = []
        for x, y in up:
            if y >= lvl_top: sand.append((HX + x, y))
        sand2 = [(HX - x, y) for x, y in up if y >= lvl_top][::-1]
        if len(sand) > 2:
            dip = 26 * min(1, f * 6)
            d.polygon(sand + [(HX, lvl_top + dip)] + sand2, fill=SAND + (255,))
    # pasir bawah (bertambah, membentuk gundukan)
    fill_h = h * 0.85 * f
    if f > 0:
        base = []
        surf = bot_y - fill_h
        for x, y in dn:
            if y >= surf: base.append((HX + x, y))
        base2 = [(HX - x, y) for x, y in dn if y >= surf][::-1]
        mound = (HX, surf - 60 * min(1, f * 3))
        if len(base) > 2:
            d.polygon(base + base2 + [mound], fill=tuple(int(v * 0.95) for v in SAND) + (255,))
    # aliran pasir
    if 0 < f < 1 and not FLAGS["cover"]:
        d.line([(HX, HY - 4), (HX, bot_y - fill_h - 40)], fill=SAND + (255,), width=5)
        rng = np.random.default_rng(int(t * 30))
        for _ in range(12):
            yy = rng.uniform(HY, bot_y - fill_h - 40); d.ellipse((HX - 4 + rng.uniform(-3, 3), yy - 2, HX + 4, yy + 2), fill=SAND + (220,))
    elif FLAGS["cover"]:
        d.line([(HX, HY - 4), (HX, bot_y - fill_h - 40)], fill=SAND + (255,), width=5)
    # kaca: kilau & garis tepi
    d.line(outline + [outline[0]], fill=(255, 250, 240, 200), width=5)
    d.line([(HX - w + 40, top_y + 40), (HX - neck - 30, HY - 60)], fill=(255, 255, 255, 120), width=8)
    d.line([(HX - w + 40, bot_y - 40), (HX - neck - 30, HY + 60)], fill=(255, 255, 255, 90), width=6)
    # bingkai kayu
    for y in (top_y - 30, bot_y):
        d.rounded_rectangle((HX - w - 50, y, HX + w + 50, y + 30), 10, fill=(110, 64, 40, 255))
        d.rectangle((HX - w - 50, y + 22, HX + w + 50, y + 30), fill=(84, 46, 30, 255))
    for x in (HX - w - 30, HX + w + 22):
        d.rectangle((x, top_y, x + 10, bot_y), fill=(120, 72, 46, 255))
    c.alpha_composite(lay)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    f = flow(t)
    # bayangan jam pasir
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((HX - 300, HY + 300, HX + 340, HY + 380), fill=(90, 40, 30, 120))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    hourglass(c, f, t)
    # jejak kaki kokoh di pasir (muncul tiap "tsabbit aqdaamanaa")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    steps = 6 if cov else sum(clamp((t - s - 1.0) / 0.4) for s, e, n in SEQ)
    for j in range(6):
        a = clamp(steps - j)
        if a <= 0: continue
        x = 180 + j * 140; y = 1800 - (j % 2) * 40
        d.ellipse((x - 22, y - 40, x + 22, y + 30), fill=(170, 110, 66, int(200 * a)))
        for k in range(5): d.ellipse((x - 22 + k * 10, y - 58 - (k % 2) * 4, x - 14 + k * 10, y - 48), fill=(170, 110, 66, int(200 * a)))
    c.alpha_composite(ov)
    card_intro(c, t, 69, "Doa Memohon Kesabaran", "Saat ujian terasa berat", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat ujian terasa panjang,", "serif", 60, INK, weight=500, shadow=1), W / 2, 280, a)
        paste(c, text_img("mohonlah kesabaran yang tercurah…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sabar itu dicurahkan oleh Allah,", "serif", 58, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("maka mintalah kepada-Nya", "serif", 66, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (40, 26, 52), 240)
    card_text(c, t, *T_FAD, "“Ya Rabb kami, curahkanlah kesabaran atas kami, kokohkanlah langkah kami, dan tolonglah kami menghadapi orang-orang kafir.” — doa pasukan Thalut yang beriman saat menghadapi Jalut, lalu Allah memenangkan mereka.",
              "QS. AL-BAQARAH: 250–251", INK, ACC, y=880, size=46, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 1200, seed=691, lfo=0.08, depth=0.5) * 0.02  # angin gurun
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (130.8, 0.3), (164.8, 0.3), (196, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    # desis pasir mengalir
    sand = noise_bed(DUR, 3000, 9000, seed=692, lfo=0.2, depth=0.2) * 0.012
    on = ((u > SEQ[0][0] - 0.3) & (u < SEQ[-1][1] + 1.0)).astype(np.float32)
    on = np.convolve(on, np.ones(4000) / 4000, mode="same").astype(np.float32)
    x += sand * on[:, None]
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("thump", 690 + i), st + 1.0, 0.14, pan=-0.5 + 0.2 * i)
    place(s, sfx("sparkle", 699), T_MSG[0], 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Kesabaran & Keteguhan ⏳
Seri Dzikir Harian #69

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Doa orang-orang beriman bersama Thalut ketika menghadapi pasukan Jalut, lalu Allah memenangkan mereka (QS. Al-Baqarah: 250–251).

"Afrigh" artinya curahkanlah — mohon kesabaran yang melimpah seperti air yang dituangkan. Baca saat ujian terasa berat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasabar #rabbanaafrighalainasabran #kesabaran #ujianhidup #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 69", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 120, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Kesabaran", "serif", 120, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("rabbanaa afrigh ‘alainaa shabran", "hand", 54, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
