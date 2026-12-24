"""130 · "Hasbiyallaahu laa ilaaha illaa huwa, 'alaihi tawakkaltu wa huwa rabbul 'arsyil 'azhiim" (QS. At-Taubah: 129). Gaya: penampang batang kayu — cincin tahun tumbuh satu per satu, kokoh melewati musim demi musim."""
from common import *
from common import _fft_filter

NAME = "130_hasbiyallahu_laa_ilaaha_illaa_huwa"
INK = (60, 40, 26); ACC = (150, 84, 40); BG = (238, 228, 210)
PH = [("حَسْبِيَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ", "Hasbiyallaahu laa ilaaha illaa huwa", "Cukuplah Allah bagiku, tiada ilah (yang berhak disembah) selain Dia", 100),
      ("عَلَيْهِ تَوَكَّلْتُ وَهُوَ رَبُّ الْعَرْشِ الْعَظِيمِ", "‘alaihi tawakkaltu wa huwa rabbul ‘arsyil ‘azhiim", "hanya kepada-Nya aku bertawakal, dan Dia adalah Rabb pemilik ‘Arsy yang agung", 70)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1310; R0, RMAX = 70, 430


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(130)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - CX, yy - CY
    r = np.sqrt(dx * dx + dy * dy * 1.05); th = np.arctan2(dy, dx)
    wob = sum(np.sin(th * k + rng.uniform(0, 6)) * a for k, a in ((2, 9), (3, 6), (5, 3), (9, 1.5)))
    n = value_noise(W // 3, H // 3, 6, 3, 130)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    re = r + wob * (r / RMAX) + n * 8
    _c["re"] = re
    fine = (np.sin(re / 4.5) * 0.5 + 0.5)
    _c["fine"] = fine
    _c["rad"] = (np.abs(np.sin(th * 41 + n * 3)) > 0.995) * (r > 40)
    paper = np.array(BG, np.float32) * (0.95 + 0.07 * n[..., None])
    _c["paper"] = paper
    # bayangan di bawah batang
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - RMAX - 40, CY - RMAX + 30, CX + RMAX + 60, CY + RMAX + 70), fill=120)
    _c["shadow"] = np.asarray(sh.filter(ImageFilter.GaussianBlur(40))).astype(np.float32) / 255
    return _c


def ring_radii(t):
    """Jari-jari cincin yang sudah terbentuk & jari-jari luar saat ini."""
    cov = FLAGS["cover"]
    base = [R0 + k * 22 for k in range(4)]
    out = R0 + 3 * 22 + 10
    rings = list(base)
    step = (RMAX - 40 - out) / len(SEQ)
    for i, (s, e, _) in enumerate(SEQ):
        p = 1.0 if cov else ease(clamp((t - s) / 2.4))
        if p <= 0: break
        out += step * p
        if p >= 0.98: rings.append(out - 4)
    return rings, out + 30


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    rings, Rout = ring_radii(t)
    re = A["re"]
    img = A["paper"] * (1 - A["shadow"][..., None] * 0.2 * clamp(Rout / RMAX))
    wood = np.array((222, 184, 130), np.float32) * (0.9 + 0.12 * A["fine"][..., None])
    wood[re < R0] = wood[re < R0] * 0.92
    inside = re < Rout - 26
    ringline = np.zeros_like(re)
    for k, rr in enumerate(rings):
        ringline = np.maximum(ringline, np.exp(-((re - rr) / 3.2) ** 2))
    col = wood * (1 - ringline[..., None] * 0.55)
    col[A["rad"]] *= 0.9
    # cincin terbaru menyala
    if not cov and len(rings) > 4:
        newest = rings[-1]; age = t - SEQ[len(rings) - 5][0] - 2.4
        if 0 <= age < 2.5:
            g = np.exp(-((re - newest) / 8) ** 2) * (1 - age / 2.5)
            col = col + np.array((255, 200, 120), np.float32) * g[..., None] * 0.5
    bark = (re >= Rout - 26) & (re < Rout)
    barkcol = np.array((96, 64, 40), np.float32) * (0.75 + 0.4 * A["fine"][..., None])
    img = np.where(inside[..., None], col, img)
    img = np.where(bark[..., None], barkcol, img)
    # sambungan kambium terang
    cam = np.exp(-((re - (Rout - 28)) / 2.5) ** 2)
    img = img * (1 - cam[..., None] * 0.4) + np.array((240, 214, 170), np.float32) * cam[..., None] * 0.4
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    if not cov:
        n_new = max(0, len(rings) - 4)
        paste(c, text_img(f"{n_new} CINCIN · {n_new} KALI BERTAWAKAL", "sans", 26, ACC, weight=700, track=5), W / 2, 830, 0.9 * window(t, SEQ[0][0], T_FAD[0], 0.5, 0.5))
    card_intro(c, t, 130, "Cukuplah Allah Bagiku", "QS. At-Taubah: 129", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Pohon tak terlihat tumbuh,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi cincinnya bertambah tiap musim…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tawakal yang diulang-ulang", "serif", 68, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("membuat hati makin kokoh", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 240, 228), 248)
    card_text(c, t, *T_FAD, "“Jika mereka berpaling (dari keimanan), maka katakanlah (Muhammad): ‘Cukuplah Allah bagiku, tidak ada ilah selain Dia. Hanya kepada-Nya aku bertawakal, dan Dia adalah Rabb pemilik ‘Arsy yang agung.’”",
              "QS. AT-TAUBAH: 129", INK, ACC, y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1200, seed=1301, lfo=0.08, depth=0.5) * 0.01   # angin hutan
    rng = np.random.default_rng(1302)
    birds = np.zeros(m)
    for k in range(35):
        st = rng.uniform(2, DUR - 4); a = int(st * SR); n = int(0.14 * SR)
        if a + n >= m: continue
        uu = np.arange(n) / SR; f = 2400 + 600 * np.sin(2 * np.pi * 12 * uu)
        birds[a:a + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) * 0.004
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.12))) * 0.013 * np.clip(u / 5, 0, 1)
    x += np.stack([birds + pad, birds * 0.7 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1303 + i), st + 2.3, 0.22)
        n = int(0.6 * SR); uu = np.arange(n) / SR
        cr = _fft_filter(rng.standard_normal(n), 300, 2500) * np.exp(-uu * 6) * (np.sin(2 * np.pi * 9 * uu) > 0) * 0.5
        place(s, np.stack([cr, cr], 1).astype(np.float32), st + 0.4, 0.04)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Hasbiyallaah: Cukuplah Allah Bagiku 🌳
Seri Dzikir Harian #130

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}; {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Jika mereka berpaling (dari keimanan), maka katakanlah (Muhammad): 'Cukuplah Allah bagiku, tidak ada ilah selain Dia. Hanya kepada-Nya aku bertawakal, dan Dia adalah Rabb pemilik 'Arsy yang agung.'" (QS. At-Taubah: 129)

Ketika manusia berpaling dan urusan terasa berat, ulangi kalimat tawakal ini. Dalam video diulang tiga putaran 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#hasbiyallah #tawakal #attaubah129 #ayatquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 130", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Cukuplah Allah", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Bagiku", "serif", 112, ACC, weight=600), W / 2, 460)
    paste(im, text_img("حَسْبِيَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ", "amiri", 76, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
