"""125 · "Allaahumma innii as-aluka hubbaka wa hubba man yuhibbuka wal 'amalal ladzii yuballighunii hubbak" (HR. Tirmidzi 3490). Gaya: gelembung sabun berkilau pelangi (thin-film) melayang di cahaya senja pastel."""
from common import *
import colorsys

NAME = "125_doa_memohon_cinta_allah"
INK = (70, 50, 80); ACC = (190, 90, 130)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ حُبَّكَ", "Allaahumma innii as-aluka hubbak", "Ya Allah, aku memohon cinta-Mu", 104),
      ("وَحُبَّ مَنْ يُحِبُّكَ", "wa hubba man yuhibbuk", "dan cinta orang yang mencintai-Mu", 112),
      ("وَالْعَمَلَ الَّذِي يُبَلِّغُنِي حُبَّكَ", "wal ‘amalal ladzii yuballighunii hubbak", "serta amal yang mengantarkanku kepada cinta-Mu", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SLOTS = [(300, 1080, 190), (780, 1220, 180), (520, 1520, 200)]
LABELS = ["CINTA-MU", "CINTA PARA\nPECINTA-MU", "AMAL YANG\nMENGANTAR"]


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


_c = {}
def bubble(r, ph):
    key = (r, ph)
    if key in _c: return _c[key]
    s = 2 * r + 4
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    x = (xx - s / 2) / r; y = (yy - s / 2) / r
    dd = np.sqrt(x * x + y * y); ang = np.arctan2(y, x)
    hue = (dd * 1.3 + 0.14 * np.sin(ang) + 0.07 * np.cos(2 * ang) + ph / 12 + 0.05 * np.sin(ang * 3)) % 1
    rgb = np.zeros((s, s, 3), np.float32)
    h6 = hue * 6; i = np.floor(h6).astype(int) % 6; f = h6 - np.floor(h6)
    v, sat = 1.0, 0.45
    p_, q_, t_ = v * (1 - sat), v * (1 - sat * f), v * (1 - sat * (1 - f))
    for k, (r_, g_, b_) in enumerate(((v, t_, p_), (q_, v, p_), (p_, v, t_), (p_, q_, v), (t_, p_, v), (v, p_, q_))):
        m = i == k
        rgb[..., 0] = np.where(m, r_ if np.isscalar(r_) else r_, rgb[..., 0]); rgb[..., 1] = np.where(m, g_, rgb[..., 1]); rgb[..., 2] = np.where(m, b_, rgb[..., 2])
    a = (0.06 + 0.75 * np.clip(dd, 0, 1) ** 7) * np.clip((1 - dd) * r + 0.5, 0, 1)
    hl = np.exp(-(((x + 0.42) / 0.22) ** 2 + ((y + 0.45) / 0.13) ** 2)) * 0.9
    hl2 = np.exp(-(((x - 0.45) / 0.1) ** 2 + ((y - 0.5) / 0.08) ** 2)) * 0.5
    rgb = rgb * 255 * (1 - hl[..., None]) + 255 * hl[..., None]
    a = np.clip(a + (hl + hl2) * (dd < 1), 0, 1)
    arr = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA"); _c[key] = im
    return im


def bg():
    if "bg" not in _c:
        _c["bg"] = vgrad(W, H, [(0, (250, 226, 214)), (0.45, (236, 214, 236)), (1, (196, 200, 240))])
        rng = np.random.default_rng(125)
        _c["small"] = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(16, 46), rng.uniform(0.5, 1.2), rng.integers(0, 12)) for _ in range(26)]
    return _c["bg"]


def frame(t):
    cov = FLAGS["cover"]
    c = bg().copy()
    g = radial_glow(520, (255, 240, 220, 120), 1.5); paste(c, g, 540, 1300)
    # gelembung kecil naik
    for (x0, y0, r, sp, ph) in _c["small"]:
        y = H + 60 - ((y0 * (H + 200) + t * 40 * sp) % (H + 200))
        x = x0 + 30 * math.sin(t * 0.6 * sp + x0)
        if y < 760: continue
        paste(c, bubble(int(r), int(ph + t * 2) % 12), x, y, clamp((y - 760) / 120))
    # gelembung besar per frasa (tongkat gelembung di bawah)
    wand = (880, 1740)
    for k in range(3):
        s = 0 if cov else SEQ[k][0]
        p = 1.0 if cov else ease(clamp((t - s) / 3.0))
        if p <= 0: continue
        sx, sy, sr = SLOTS[k]
        x = wand[0] + (sx - wand[0]) * p + 14 * math.sin(t * 0.8 + k * 2)
        y = wand[1] - 80 + (sy - wand[1] + 80) * p + 10 * math.cos(t * 0.7 + k)
        r = int(max(30, sr * (0.35 + 0.65 * ease(clamp(p * 1.6)))))
        # putaran kedua: gelembung berdenyut bercahaya
        s2 = SEQ[k + 3][0] if not cov else 0
        pulse = 0 if cov else window(t, s2 - 0.2, s2 + 2.5, 0.4, 1.2)
        if pulse > 0 or cov:
            paste(c, radial_glow(r + 60, (255, 230, 240, int(150 * (pulse if not cov else 0.6))), 1.4), x, y)
        paste(c, bubble(r, int(k * 4 + t * 1.5) % 12), x, y)
        if p > 0.6:
            lab = text_img(LABELS[k], "sans", 26, INK, weight=700, track=4, gap=1.1)
            paste(c, lab, x, y, clamp((p - 0.6) / 0.3))
    # tongkat gelembung
    L, d = lay()
    d.ellipse((wand[0] - 70, wand[1] - 140, wand[0] + 70, wand[1] - 20), outline=(150, 110, 160, 255), width=9)
    d.line([(wand[0], wand[1] - 20), (wand[0], wand[1] + 160)], fill=(150, 110, 160, 255), width=12)
    c.alpha_composite(L)
    card_intro(c, t, 125, "Doa Memohon\nCinta Allah", "Tiga cinta yang paling berharga", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Cinta yang paling indah", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("adalah cinta kepada-Nya…", "hand", 64, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 640, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cinta yang tidak pecah", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("seperti gelembung dunia", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 244, 246), 248)
    card_text(c, t, *T_FAD, "Di antara doa Nabi Dawud ‘alaihissalam: “Allaahumma innii as-aluka hubbaka, wa hubba man yuhibbuka, wal ‘amalal ladzii yuballighunii hubbak.”",
              "HR. AT-TIRMIDZI NO. 3490 (HASAN)", INK, ACC, y=900, size=50, label="DALIL")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 1200, seed=1251, lfo=0.06, depth=0.3) * 0.005
    notes = [523.3, 659.3, 784, 880, 1046.5]
    mus = np.zeros(m); rng = np.random.default_rng(1252)
    for k in range(int(DUR / 1.2)):
        st = k * 1.2 + rng.uniform(0, 0.2); a = int(st * SR); n = int(1.8 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR; f = notes[rng.integers(0, 5)]
        mus[a:b] += (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(4 * np.pi * f * uu)) * np.exp(-uu * 2.5) * 0.008
    mus *= np.clip((T_FAD[1] - u) / 3, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.4), (220, 0.3), (261.6, 0.2), (349.2, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([mus + pad, mus * 0.85 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        n = int(1.2 * SR); uu = np.arange(n) / SR
        bl = np.sin(2 * np.pi * np.cumsum(220 + 180 * uu) / SR) * np.sin(np.pi * uu / uu[-1]) * 0.25
        place(s, np.stack([bl, bl], 1).astype(np.float32), st, 0.1)
        place(s, sfx("sparkle", 1253 + i), st + 2.0, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Cinta Allah 🫧💗
Seri Dzikir Harian #125

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda bahwa di antara doa Nabi Dawud 'alaihissalam adalah: "Allaahumma innii as-aluka hubbaka, wa hubba man yuhibbuka, wal 'amalal ladzii yuballighunii hubbak." (HR. At-Tirmidzi no. 3490, dihasankan Al-Albani)

Cinta dunia mudah pecah seperti gelembung. Mohonlah cinta yang abadi: cinta Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#cintaallah #doanabidawud #doacinta #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 125", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Cinta Allah", "serif", 116, ACC, weight=600), W / 2, 465)
    paste(im, text_img("as-aluka hubbak", "hand", 64, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
