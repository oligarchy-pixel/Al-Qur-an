"""135 · Doa Nabi Ibrahim memohon anak shalih "Rabbi hab lii minash shaalihiin" (QS. Ash-Shaffat: 100). Gaya: bonsai minimalis — batang & dahan tumbuh perlahan dari pot keramik, rimbun daun dan kuncup bunga bermunculan."""
from common import *

NAME = "135_doa_rabbi_hab_lii_minash_shaalihiin"
INK = (50, 46, 40); ACC = (170, 70, 60); BG = (240, 234, 222)
PH = [("رَبِّ هَبْ لِي مِنَ الصَّالِحِينَ", "Rabbi hab lii minash shaalihiin", "Ya Rabbku, anugerahkanlah kepadaku (anak) yang termasuk orang-orang shalih", 112)]
REPS = 6
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=4.0)] * REPS, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
ROOT = (540, 1560)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(135)
    segs, tips = [], []
    def grow(x, y, ang, L, wd, depth, t0):
        x1, y1 = x + math.cos(ang) * L, y + math.sin(ang) * L
        segs.append((x, y, x1, y1, wd, t0, depth))
        if depth >= 3:
            tips.append((x1, y1, t0 + 0.1, rng.uniform(0.9, 1.25))); return
        for k in (-1, 1):
            grow(x1, y1, ang + k * rng.uniform(0.3, 0.55) - 0.12, L * rng.uniform(0.62, 0.72), wd * 0.62, depth + 1, t0 + 0.11)
    pts = [ROOT]; x, y = ROOT
    for k in range(7):
        x += 30 * math.sin(k * 0.9 + 0.3) + 4; y -= 52
        pts.append((x, y))
    for k in range(len(pts) - 1):
        segs.append((pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], 70 - k * 6, k * 0.025, -1))
    mains = [(2, -math.pi + 0.28, 200, 30, 0.12), (3, -0.3, 165, 28, 0.2), (5, -math.pi + 0.45, 180, 22, 0.28), (6, -0.55, 135, 20, 0.34), (7, -math.pi / 2 - 0.1, 150, 20, 0.4)]
    for (i, ang, L, wd, t0) in mains:
        grow(pts[i][0], pts[i][1], ang, L, wd, 1, t0)
    _c["segs"] = segs; _c["tips"] = tips
    bg = vgrad(W, H, [(0, (246, 240, 230)), (1, (226, 216, 198))])
    d = ImageDraw.Draw(bg)
    d.ellipse((540 - 330, 1180 - 330, 540 + 330, 1180 + 330), fill=(236, 208, 190))
    # meja kayu
    d.rectangle((0, 1700, W, H), fill=(170, 130, 96)); d.rectangle((0, 1700, W, 1712), fill=(140, 100, 70))
    # pot keramik
    d.polygon([(330, 1560), (750, 1560), (720, 1680), (360, 1680)], fill=(52, 84, 120))
    d.rectangle((310, 1540, 770, 1570), fill=(64, 100, 140))
    d.rectangle((380, 1680, 420, 1700), fill=(40, 60, 90)); d.rectangle((660, 1680, 700, 1700), fill=(40, 60, 90))
    d.ellipse((330, 1528, 750, 1556), fill=(110, 86, 60))
    for k in range(30):
        x = rng.uniform(360, 720); d.ellipse((x - 10, 1532, x + 10, 1546), fill=(90, 120, 80))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    s0, e0 = SEQ[0][0], SEQ[-1][1]
    P = 1.0 if cov else clamp((t - s0 + 1.5) / (e0 - s0 + 1.5))
    P = 0.03 + 0.95 * P if not cov else 1.0
    c = A["bg"].copy()
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for (x0, y0, x1, y1, wd, st, dep) in A["segs"]:
        k = clamp((P - st) / 0.12)
        if k <= 0: continue
        xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        w = max(3, int(wd * (0.6 + 0.4 * P)))
        d.line([(x0, y0), (xe, ye)], fill=(92, 66, 48, 255), width=w)
        d.ellipse((xe - w / 2, ye - w / 2, xe + w / 2, ye + w / 2), fill=(92, 66, 48, 255))
        d.line([(x0 + w * 0.2, y0), (xe + w * 0.2, ye)], fill=(130, 98, 72, 255), width=max(1, w // 4))
    c.alpha_composite(L)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, (x, y, st, sz) in enumerate(A["tips"]):
        k = ease(clamp((P - st) / 0.14))
        if k <= 0: continue
        for j in range(5):
            ox = math.cos(j * 1.3 + i) * 36 * sz; oy = math.sin(j * 1.3 + i) * 16 * sz - 6
            rr = (40 + 8 * (j % 2)) * sz * k
            col = mix((70, 120, 60), (120, 170, 80), (j % 3) / 2)
            d.ellipse((x + ox - rr, y + oy - rr * 0.62, x + ox + rr, y + oy + rr * 0.62), fill=col + (255,))
    c.alpha_composite(L)
    # kuncup bunga: muncul tiap bacaan
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    tips = A["tips"]
    for r in range(REPS):
        s = 0 if cov else SEQ[r][0] + 2.0
        k = 1.0 if cov else ease(clamp((t - s) / 1.0))
        if k <= 0: continue
        for j in range(3):
            x, y, st, sz = tips[(r * 5 + j * 7) % len(tips)]
            if P < st: continue
            x += 20 * math.cos(r + j); y -= 22
            for p in range(5):
                a = p * 2 * math.pi / 5 + r
                px, py = x + 11 * k * math.cos(a), y + 11 * k * math.sin(a)
                d.ellipse((px - 8 * k, py - 8 * k, px + 8 * k, py + 8 * k), fill=(240, 170, 180, 255))
            d.ellipse((x - 5 * k, y - 5 * k, x + 5 * k, y + 5 * k), fill=(250, 220, 120, 255))
    c.alpha_composite(L)
    card_intro(c, t, 135, "Doa Memohon\nAnak yang Shalih", "Doa Nabi Ibrahim · QS. Ash-Shaffat: 100", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Anak bukan sekadar keturunan,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi amanah yang dirawat dengan doa…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 340, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, REPS, 660, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Maka Kami beri kabar gembira", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan anak yang amat sabar", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 244, 236), 250)
    card_text(c, t, *T_FAD, "“(Ibrahim berdoa): ‘Ya Rabbku, anugerahkanlah kepadaku (seorang anak) yang termasuk orang-orang yang shalih.’ Maka Kami beri dia kabar gembira dengan (kelahiran) seorang anak yang sangat sabar (Isma‘il).”",
              "QS. ASH-SHAFFAT: 100–101", INK, ACC, y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1500, seed=1351, lfo=0.06, depth=0.4) * 0.006
    rng = np.random.default_rng(1352)
    mus = np.zeros(m); pent = [293.7, 329.6, 392, 440, 523.3, 587.3]
    for k in range(int(DUR / 1.5)):
        st = k * 1.5 + rng.uniform(0, 0.3); a = int(st * SR); n = int(2.2 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR; f = pent[rng.integers(0, 6)]
        pl = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.2) + 0.3 * np.sin(4 * np.pi * f * uu) * np.exp(-uu * 4)
        mus[a:b] += pl * 0.006
    mus *= np.clip((T_FAD[1] - u) / 3, 0, 1)
    birds = np.zeros(m)
    for k in range(25):
        st = rng.uniform(3, DUR - 4); a = int(st * SR); n = int(0.12 * SR)
        if a + n >= m: continue
        uu = np.arange(n) / SR; f = 3000 + 800 * np.sin(2 * np.pi * 15 * uu)
        birds[a:a + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) * 0.0035
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.4), (220, 0.3), (293.7, 0.15))) * 0.010 * np.clip(u / 5, 0, 1)
    x += np.stack([mus + birds + pad, mus * 0.85 + birds * 0.6 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("pop", 1353 + i), st + 2.0, 0.08)
        place(s, sfx("sparkle", 1360 + i), st + 2.1, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Anak yang Shalih 🌳🌸
Seri Dzikir Harian #135

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang Nabi Ibrahim 'alaihissalam: "Ya Rabbku, anugerahkanlah kepadaku (seorang anak) yang termasuk orang-orang yang shalih." Maka Kami beri dia kabar gembira dengan (kelahiran) seorang anak yang sangat sabar (Isma'il). (QS. Ash-Shaffat: 100–101)

Doa untuk calon orang tua, orang tua, dan siapa pun yang merindukan keturunan shalih. Dalam video diulang 6 kali 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaanakshalih #doanabiibrahim #doaketurunan #parenting #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (246, 240, 230), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 135", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Anak yang Shalih", "serif", 104, ACC, weight=600), W / 2, 460)
    paste(im, text_img("رَبِّ هَبْ لِي مِنَ الصَّالِحِينَ", "amiri", 80, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
