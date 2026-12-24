"""129 · Dzikir setelah witir "Subhaanal malikil qudduus" 3× (HR. Abu Dawud 1430, An-Nasa'i 1699). Gaya: cetak foil emas di kertas hitam — pola bintang geometris dicap lapis demi lapis, kilau emas menyapu permukaan."""
from common import *
from common import _fft_filter

NAME = "129_subhanal_malikil_quddus_setelah_witir"
INK = (244, 232, 204); ACC = (226, 186, 100); BG = (16, 15, 18)
PH = [("سُبْحَانَ الْمَلِكِ الْقُدُّوسِ", "Subhaanal malikil qudduus", "Mahasuci Raja Yang Mahasuci", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=4.0)] * 6, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1300


def star_pts(cx, cy, r1, r2, n, rot=0):
    return [(cx + (r1 if k % 2 == 0 else r2) * math.cos(rot + k * math.pi / n), cy + (r1 if k % 2 == 0 else r2) * math.sin(rot + k * math.pi / n)) for k in range(2 * n)]


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(129)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W // 2, H // 2, 4, 3, 129)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255
    fib = rng.random((H, W)).astype(np.float32)
    _c["paper"] = np.array(BG, np.float32) * (0.85 + 0.3 * n[..., None]) + fib[..., None] * 5
    layers = []
    # 1. bingkai ganda + sudut
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((120, 850, 960, 1760), 30, outline=255, width=6)
    d.rounded_rectangle((145, 875, 935, 1735), 22, outline=255, width=2)
    for (x, y) in ((145, 875), (935, 875), (145, 1735), (935, 1735)):
        d.polygon(star_pts(x, y, 34, 14, 8, math.pi / 8), fill=255)
    for k in range(18):
        x = 200 + k * 40; d.ellipse((x - 4, 900 - 4, x + 4, 900 + 4), fill=255); d.ellipse((x - 4, 1710 - 4, x + 4, 1710 + 4), fill=255)
    layers.append(m)
    # 2. roset bintang delapan
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for r, w in ((300, 5), (250, 2)): d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=255, width=w)
    for rot in (0, math.pi / 4):
        pts = [(CX + 230 * math.cos(rot + k * math.pi / 2 + math.pi / 4), CY + 230 * math.sin(rot + k * math.pi / 2 + math.pi / 4)) for k in range(4)]
        d.polygon(pts, outline=255); d.line(pts + [pts[0]], fill=255, width=6)
    d.polygon(star_pts(CX, CY, 150, 70, 8), outline=255); d.line(star_pts(CX, CY, 150, 70, 8) + [star_pts(CX, CY, 150, 70, 8)[0]], fill=255, width=5)
    for k in range(16):
        a = k * math.pi / 8; d.ellipse((CX + 275 * math.cos(a) - 7, CY + 275 * math.sin(a) - 7, CX + 275 * math.cos(a) + 7, CY + 275 * math.sin(a) + 7), fill=255)
    layers.append(m)
    # 3. pusat: kaligrafi kecil + bintang-bintang
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((CX - 128, CY - 128, CX + 128, CY + 128), fill=255)
    ti = text_img("الْقُدُّوس", "amiri_b", 84, (255, 255, 255, 255))
    a = np.asarray(ti)[..., 3]
    m.paste(0, (CX - ti.width // 2, CY - ti.height // 2 - 8), Image.fromarray(a))
    for k in range(8):
        a2 = k * math.pi / 4 + math.pi / 8
        d.polygon(star_pts(CX + 390 * math.cos(a2), CY + 390 * math.sin(a2) * 1.0, 22, 9, 4), fill=255)
    layers.append(m)
    _c["L"] = []
    for m in layers:
        f = np.asarray(m).astype(np.float32) / 255
        b = np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
        gy, gx = np.gradient(b)
        shade = np.clip(0.75 + (-gx - gy) * 6, 0.4, 1.4)
        _c["L"].append((f, shade))
    _c["diag"] = (xx + yy * 0.6)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    img = A["paper"].copy()
    gold = np.array((214, 170, 86), np.float32)
    nseen = 6 if cov else sum(t >= s for s, e, _ in SEQ)
    for k, (f, shade) in enumerate(A["L"]):
        s = 0 if cov else SEQ[k][0]
        p = 1.0 if cov else clamp((t - s - 0.25) / 0.35)
        if p <= 0: continue
        # kilau: pita terang bergerak diagonal (lebih kuat pada bacaan ke-3 & putaran kedua)
        sweep = -400 + ((t - s) % 6.5) * 520 if not cov else 900
        amp = 0.9 + (0.5 if k == 2 else 0)
        hl = np.exp(-((A["diag"] - sweep) / 110) ** 2) * amp
        col = gold[None, None, :] * shade[..., None] + 255 * hl[..., None] * 0.55
        a = f[..., None] * p
        img = img * (1 - a) + np.clip(col, 0, 255) * a
    # tekanan cap: kilatan & debu foil saat dicap
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    if not cov:
        for k in range(3):
            s = SEQ[k][0]
            q = (t - s) / 0.6
            if 0 <= q <= 1:
                paste(c, radial_glow(520, (255, 230, 170, int(90 * (1 - q))), 1.5), CX, CY)
        # putaran kedua: kilau ekstra
        for k in range(3, 6):
            q = (t - SEQ[k][0]) / 2.2
            if 0 <= q <= 1:
                paste(c, radial_glow(380, (255, 220, 150, int(70 * math.sin(math.pi * q))), 1.6), CX, CY)
    card_intro(c, t, 129, "Dzikir Setelah Witir", "Subhaanal malikil qudduus", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Selesai witir, sebelum beranjak,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("sucikan Raja Yang Mahasuci…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 6, 340, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, (nseen - 1) % 3, 3, 620, ACC, gap=46, r=9)
            lbl = "BACAAN KETIGA · DIKERASKAN & DIPANJANGKAN" if (nseen - 1) % 3 == 2 else f"BACAAN KE-{(nseen - 1) % 3 + 1}"
            paste(c, text_img(lbl, "sans", 24, ACC, weight=700, track=4), W / 2, 670)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Penutup shalat malam", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan pengagungan", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (14, 13, 16), 246)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa membaca dalam witir (surat) Al-A‘la, Al-Kafirun, dan Al-Ikhlas. Jika salam, beliau mengucapkan “Subhaanal malikil qudduus” tiga kali, dan memanjangkan suaranya pada yang ketiga.",
              "HR. ABU DAWUD NO. 1430 · AN-NASA’I NO. 1699 (SHAHIH)", INK, ACC, y=920, size=46, label="DALIL", says="Ubay bin Ka‘ab radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 300, seed=1291, lfo=0.04, depth=0.4) * 0.008
    crick = np.zeros(m); rng = np.random.default_rng(1292)
    for k in range(int(DUR * 1.5)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); n = int(0.25 * SR)
        uu = np.arange(n) / SR
        crick[a:a + n] += np.sin(2 * np.pi * 4300 * uu) * (np.sin(2 * np.pi * 40 * uu) > 0.3) * np.sin(np.pi * uu / uu[-1]) * 0.0025
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (146.8, 0.3), (196, 0.25), (246.9, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([crick + pad, crick * 0.6 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        if i < 3:
            place(s, sfx("thump", 1293 + i), st + 0.25, 0.35)
        place(s, sfx("sparkle", 1300 + i), st + 0.5, 0.06 + (0.06 if i % 3 == 2 else 0))
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Setelah Witir: Subhaanal Malikil Qudduus 🌙✨
Seri Dzikir Harian #129

{PH[0][0]} (3×)

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Ubay bin Ka'ab radhiyallahu 'anhu berkata, Rasulullah shallallahu 'alaihi wa sallam biasa membaca dalam witir: Sabbihisma rabbikal a'la, Qul yaa ayyuhal kaafiruun, dan Qul huwallaahu ahad. Jika salam, beliau mengucapkan "Subhaanal malikil qudduus" tiga kali, dan memanjangkan suaranya pada yang ketiga. (HR. Abu Dawud no. 1430, An-Nasa'i no. 1699, dishahihkan Al-Albani)

Dibaca 3× setelah salam witir, yang ketiga dengan suara dikeraskan dan dipanjangkan. Dalam video diulang dua putaran 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirwitir #shalatwitir #qiyamullail #subhanalmalikilquddus #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 129", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Dzikir Setelah Witir", "serif", 110, INK, weight=600), W / 2, 340)
    paste(im, text_img("سُبْحَانَ الْمَلِكِ الْقُدُّوسِ", "amiri", 96, ACC), W / 2, 480)
    paste(im, text_img("subhaanal malikil qudduus · 3×", "hand", 56, INK), W / 2, 610)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
