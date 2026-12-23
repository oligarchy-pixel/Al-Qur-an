"""75 · Doa Nabi Zakariya memohon keturunan (QS. Al-Anbiya: 89–90). Gaya: pointilisme — pohon tunggal lalu tunas-tunas tumbuh di sekitarnya."""
from common import *

NAME = "75_doa_nabi_zakariya"
INK = (60, 44, 70); ACC = (200, 90, 110); BG = (250, 244, 236)
PH = [("رَبِّ لَا تَذَرْنِي فَرْدًا", "Rabbi laa tadzarnii fardan", "Ya Rabbku, janganlah Engkau biarkan aku hidup seorang diri", 110),
      ("وَأَنْتَ خَيْرُ الْوَارِثِينَ", "wa anta khairul waaritsiin", "dan Engkaulah Pewaris yang paling baik", 106)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.8) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GY = 1560
SAPS = [(230, 0.42), (850, 0.45), (100, 0.32), (980, 0.34), (360, 0.27), (720, 0.28)]


def stipple(layer, seed, n, r=(3.5, 6.5)):
    """ubah layer RGBA jadi kumpulan titik berwarna."""
    a = np.asarray(layer)
    ys, xs = np.nonzero(a[..., 3] > 40)
    if len(xs) == 0: return Image.new("RGBA", layer.size, (0, 0, 0, 0))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(xs), n)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    for i in idx:
        x, y = xs[i], ys[i]; col = a[y, x, :3].astype(int)
        j = rng.integers(-22, 22, 3)
        rr = rng.uniform(*r)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=tuple(np.clip(col + j, 0, 255)) + (235,))
    return out


def tree_layer(w, h, scale, leaf=(90, 160, 90), blossom=False):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, by = w // 2, h - 10
    s = scale
    d.rectangle((cx - 16 * s, by - 300 * s, cx + 16 * s, by), fill=(120, 80, 54, 255))
    for a, L in ((-0.8, 140), (-0.3, 170), (0.4, 160), (0.9, 120)):
        d.line([(cx, by - 220 * s), (cx + math.sin(a) * L * s, by - 300 * s - math.cos(a) * L * s)], fill=(120, 80, 54, 255), width=int(12 * s))
    for dx, dy, r in ((-110, -420, 120), (100, -430, 130), (0, -520, 140), (-170, -320, 90), (170, -330, 95), (0, -360, 120)):
        d.ellipse((cx + dx * s - r * s, by + dy * s - r * s, cx + dx * s + r * s, by + dy * s + r * s), fill=leaf + (255,))
    if blossom:
        rng = np.random.default_rng(int(scale * 100))
        for _ in range(60):
            x, y = cx + rng.uniform(-260, 260) * s, by + rng.uniform(-620, -280) * s
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(240, 150, 170, 255))
    return im


_c = {}
def assets():
    if _c: return _c
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    g = np.linspace(0, 1, GY)[:, None, None]
    sky = np.array((250, 214, 180)) * g + np.array((170, 190, 230)) * (1 - g)
    base.paste(Image.fromarray(np.broadcast_to(sky, (GY, W, 3)).astype(np.uint8)).convert("RGBA"), (0, 0))
    d.ellipse((700, 640, 900, 840), fill=(255, 232, 170, 255))
    pts = [(x, GY - 60 + 40 * math.sin(x * 0.004)) for x in range(0, W + 10, 10)]
    d.polygon(pts + [(W, H), (0, H)], fill=(170, 196, 120, 255))
    d.polygon([(x, y + 160) for x, y in pts] + [(W, H), (0, H)], fill=(140, 176, 100, 255))
    _c["base"] = Image.new("RGBA", (W, H), BG + (255,))
    _c["base"].alpha_composite(stipple(base, 751, 26000, (4, 7)))
    big = tree_layer(800, 800, 1.0)
    _c["tree"] = stipple(big, 752, 7000)
    _c["tree_b"] = stipple(tree_layer(800, 800, 1.0, blossom=True), 753, 7500)
    _c["saps"] = [stipple(tree_layer(800, 800, sc, leaf=(110, 176, 100)), 760 + i, int(5200 * sc)) for i, (x, sc) in enumerate(SAPS)]
    gr = np.zeros((H, W, 4), np.uint8); gr[..., :3] = BG
    gr[..., 3] = (np.clip(1 - (np.arange(H) - 520) / 260, 0, 1) * 200).astype(np.uint8)[:, None]
    _c["top"] = Image.fromarray(gr)
    return _c


def grow(i, t):
    if FLAGS["cover"]: return 1.0
    s, e, n = SEQ[i]
    return ease(lin(t, s + 0.2, e + 1.0))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["base"].copy()
    # pohon besar
    kb = 1.0 if cov else ease(lin(t, SEQ[-1][1] + 0.6, SEQ[-1][1] + 2.4))
    tr = A["tree"] if kb <= 0 else Image.blend(A["tree"], A["tree_b"], kb)
    c.alpha_composite(tr, (540 - 400, GY + 60 - 800))
    # tunas tumbuh tiap bacaan (di belakang pohon besar untuk yang jauh)
    order = sorted(range(len(SAPS)), key=lambda i: SAPS[i][1])
    for i in order:
        k = grow(i, t)
        if k <= 0: continue
        x, sc = SAPS[i]
        im = A["saps"][i]
        kk = 0.25 + 0.75 * k
        im2 = im.resize((int(800 * kk), int(800 * kk)), Image.BICUBIC)
        a = np.asarray(im2).copy(); a[..., 3] = (a[..., 3] * min(1, k * 2)).astype(np.uint8)
        yb = GY + 30 + (1 - sc) * 160
        c.alpha_composite(Image.fromarray(a), (int(x - im2.width / 2), int(yb - im2.height)))
    c.alpha_composite(A["top"])
    card_intro(c, t, 75, "Doa Nabi Zakariya", "Memohon keturunan yang shalih", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Usia senja, belum dikaruniai anak…", "serif", 58, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("beliau tak pernah putus berdoa", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Maka Kami kabulkan doanya,", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan Kami anugerahkan Yahya", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 246, 240), 250)
    card_text(c, t, *T_FAD, "“Dan (ingatlah) Zakariya, ketika ia menyeru Rabbnya: Ya Rabbku, janganlah Engkau biarkan aku hidup seorang diri, dan Engkaulah Pewaris yang paling baik. Maka Kami kabulkan doanya, dan Kami anugerahkan kepadanya Yahya…”",
              "QS. AL-ANBIYA: 89–90", INK, ACC, y=880, size=46, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=751, lfo=0.06, depth=0.3) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((164.8, 0.5), (207.7, 0.3), (246.9, 0.3), (329.6, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    # kicau burung samar
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("sparkle", 750 + i), st + 0.3, 0.08, pan=-0.5 + 0.2 * i)
    place(s, sfx("sparkle", 759), SEQ[-1][1] + 0.7, 0.22)
    place(s, sfx("sparkle", 758), T_MSG[0], 0.16)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Zakariya Memohon Keturunan 🌳
Seri Dzikir Harian #75

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dan (ingatlah) Zakariya, ketika ia menyeru Rabbnya: Ya Rabbku, janganlah Engkau biarkan aku hidup seorang diri, dan Engkaulah Pewaris yang paling baik. Maka Kami kabulkan doanya, dan Kami anugerahkan kepadanya Yahya, dan Kami jadikan istrinya dapat mengandung. Sungguh mereka selalu bersegera dalam kebaikan dan berdoa kepada Kami dengan penuh harap dan cemas..." (QS. Al-Anbiya: 89–90)

Doa bagi yang merindukan buah hati — jangan putus berharap kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabizakariya #doaketurunan #doaanak #rabbilatadzarnifardan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 75", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Zakariya", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("rabbi laa tadzarnii fardan", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
