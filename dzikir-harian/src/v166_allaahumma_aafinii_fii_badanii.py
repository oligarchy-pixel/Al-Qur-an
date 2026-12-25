"""166 · Doa pagi & petang memohon kesehatan "Allaahumma 'aafinii fii badanii, allaahumma 'aafinii fii sam'ii, allaahumma 'aafinii fii basharii, laa ilaaha illaa anta" (HR. Abu Dawud no. 5090). Gaya: pola reaksi-difusi (Turing) — sel-sel hidup tumbuh organik dari titik-titik benih menjadi jaringan koral yang sehat dan seimbang."""
from common import *
import os

NAME = "166_doa_afiyat_aafinii_fii_badanii"
INK = (230, 250, 246); ACC = (255, 190, 120); BG = (8, 40, 48)
PH = [("اللَّهُمَّ عَافِنِي فِي بَدَنِي", "Allaahumma ‘aafinii fii badanii", "Ya Allah, sehatkanlah badanku", 112),
      ("اللَّهُمَّ عَافِنِي فِي سَمْعِي", "Allaahumma ‘aafinii fii sam‘ii", "Ya Allah, sehatkanlah pendengaranku", 112),
      ("اللَّهُمَّ عَافِنِي فِي بَصَرِي", "Allaahumma ‘aafinii fii basharii", "Ya Allah, sehatkanlah penglihatanku", 112),
      ("لَا إِلَٰهَ إِلَّا أَنْتَ", "laa ilaaha illaa anta", "Tiada ilah yang berhak disembah selain Engkau", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.4)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GW, GH = 180, 180
RX0, RY0, RS = 90, 800, 900
NSNAP = 240; ITERS = 9600
CACHE = "/tmp/claude-0/s/617338305754/scratchpad/rd166.npy"


def simulate():
    if os.path.exists(CACHE): return np.load(CACHE)
    rng = np.random.default_rng(166)
    U = np.ones((GH, GW), np.float32); V = np.zeros((GH, GW), np.float32)
    Du, Dv, F, K = 0.16, 0.08, 0.0545, 0.062
    seeds = [(GH // 2, GW // 2)] + [(int(rng.uniform(20, GH - 20)), int(rng.uniform(20, GW - 20))) for _ in range(len(SEQ) - 1)]
    seed_at = [int(i / len(SEQ) * ITERS * 0.8) for i in range(len(SEQ))]
    snaps = []
    def lap(Z): return np.roll(Z, 1, 0) + np.roll(Z, -1, 0) + np.roll(Z, 1, 1) + np.roll(Z, -1, 1) - 4 * Z
    for it in range(ITERS):
        for j, sa in enumerate(seed_at):
            if it == sa:
                y, x = seeds[j]
                U[y - 4:y + 4, x - 4:x + 4] = 0.5; V[y - 4:y + 4, x - 4:x + 4] = 0.25 + rng.uniform(0, 0.05, (8, 8))
        uvv = U * V * V
        U += Du * lap(U) - uvv + F * (1 - U)
        V += Dv * lap(V) + uvv - (F + K) * V
        if it % (ITERS // NSNAP) == 0: snaps.append((np.clip(V, 0, 0.5) * 510).astype(np.uint8))
    snaps = np.array(snaps[:NSNAP])
    np.save(CACHE, snaps)
    return snaps


_c = {}
def assets():
    if _c: return _c
    _c["snaps"] = simulate()
    bg = vgrad(W, H, [(0, (10, 48, 56)), (1, (4, 24, 30))])
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((RX0 - 16, RY0 - 16, RX0 + RS + 16, RY0 + RS + 16), 40, outline=(60, 120, 120), width=3)
    _c["bg"] = bg
    m = Image.new("L", (RS, RS), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, RS - 1, RS - 1), 30, fill=255)
    _c["mask"] = m
    lut = np.zeros((256, 3), np.float32)
    stops = [(0, (8, 46, 54)), (60, (16, 90, 96)), (120, (60, 170, 150)), (170, (250, 170, 110)), (220, (255, 230, 170)), (255, (255, 250, 230))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        for v in range(a, b + 1):
            f = (v - a) / max(1, b - a); lut[v] = np.array(ca) * (1 - f) + np.array(cb) * f
    _c["lut"] = lut.astype(np.uint8)
    return _c


def snap_idx(t):
    if FLAGS["cover"]: return NSNAP - 1
    s0 = SEQ[0][0]; e = SEQ[-1][1] + 2
    return clamp((t - s0) / (e - s0)) * (NSNAP - 1)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    fi = snap_idx(t); i0 = int(fi); i1 = min(i0 + 1, NSNAP - 1); f = fi - i0
    V = A["snaps"][i0].astype(np.float32) * (1 - f) + A["snaps"][i1].astype(np.float32) * f
    im = Image.fromarray(V.astype(np.uint8)).resize((RS, RS), Image.BICUBIC)
    v = np.asarray(im)
    if not cov:
        fa = clamp((t - SEQ[0][0] + 0.6) / 1.2); v = (v.astype(np.float32) * fa).astype(np.uint8)
    rgb = A["lut"][v]
    # sedikit cahaya
    L = Image.fromarray(rgb).convert("RGBA")
    glow = L.filter(ImageFilter.GaussianBlur(14))
    L = Image.blend(L, ImageChops.screen(L, glow), 0.5)
    L.putalpha(A["mask"])
    c.alpha_composite(L, (RX0, RY0))
    card_intro(c, t, 166, "Sehatkan Badanku", "Doa ‘afiyat pagi & petang · HR. Abu Dawud 5090", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Triliunan sel bekerja tanpa kita sadari,", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("semuanya dalam penjagaan Allah…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Sehat adalah nikmat", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("yang sering terlupa", "serif", 74, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (6, 34, 40), 246)
    card_text(c, t, *T_FAD, "‘Abdurrahman bin Abi Bakrah berkata kepada ayahnya: “Wahai ayahku, aku mendengarmu berdoa setiap pagi: Allaahumma ‘aafinii fii badanii… Engkau mengulanginya tiga kali di waktu pagi dan tiga kali di waktu petang.” Ia menjawab: “Sungguh aku mendengar Rasulullah shallallahu ‘alaihi wa sallam berdoa dengannya, maka aku suka mengikuti sunnah beliau.”",
              "HR. ABU DAWUD NO. 5090 (HASAN)", INK, ACC, y=920, size=42, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


from PIL import ImageChops


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 500, seed=1661, lfo=0.08, depth=0.5) * 0.008
    bub = np.zeros(m); rng = np.random.default_rng(1662)
    for k in range(int(DUR * 3)):
        st = rng.uniform(0, DUR - 0.2); a = int(st * SR); n = int(0.06 * SR); uu = np.arange(n) / SR
        f0 = rng.uniform(400, 1200)
        bub[a:a + n] += np.sin(2 * np.pi * f0 * (1 + 3 * uu) * uu) * np.exp(-uu * 60) * 0.004
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (164.8, 0.3), (207.7, 0.2), (220, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([bub + pad, np.roll(bub, 800) + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 1663 + i), st, 0.08, (-1) ** i * 0.3)
    place(s, sfx("sparkle", 1680), SEQ[-1][1], 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Kesehatan Badan, Pendengaran, dan Penglihatan 🧬
Seri Dzikir Harian #166

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}

{PH[0][1]}. {PH[1][1]}. {PH[2][1]}. {PH[3][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}. {PH[2][2]}. {PH[3][2]}."

📖 Dalil
Abu Bakrah radhiyallahu 'anhu membaca doa ini tiga kali setiap pagi dan tiga kali setiap petang, karena ia mendengar Rasulullah shallallahu 'alaihi wa sallam berdoa dengannya. (HR. Abu Dawud no. 5090)

Dibaca 3× pagi dan 3× petang. Kesehatan adalah nikmat yang sering terlupa sampai ia diambil 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasehat #afiyah #dzikirpagi #dzikirpetang #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 166", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Ya Allah,", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Sehatkan Badanku", "serif", 104, ACC, weight=600), W / 2, 460)
    paste(im, text_img("allaahumma ‘aafinii fii badanii", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
