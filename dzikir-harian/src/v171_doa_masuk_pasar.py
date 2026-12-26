"""171 · Doa masuk pasar "Laa ilaaha illallaahu wahdahu laa syariika lah…" (HR. At-Tirmidzi 3428, Ibnu Majah 2235). Gaya: pasar tradisional isometrik — los-los beratap warna-warni, orang berlalu-lalang; setiap bacaan memercikkan cahaya emas dan penghitung kebaikan naik hingga sejuta."""
from common import *
from rich import *
from common import _fft_filter

NAME = "171_doa_masuk_pasar"
INK = (255, 248, 232); ACC = (255, 200, 90); BG = (28, 30, 44)
PH = [("لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "Laa ilaaha illallaahu wahdahu laa syariika lah", "Tiada ilah yang berhak disembah selain Allah semata, tiada sekutu bagi-Nya", 80),
      ("لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ", "lahul mulku wa lahul hamdu", "milik-Nya kerajaan dan milik-Nya segala pujian", 108),
      ("يُحْيِي وَيُمِيتُ وَهُوَ حَيٌّ لَا يَمُوتُ", "yuhyii wa yumiitu wa huwa hayyul laa yamuut", "Dia menghidupkan dan mematikan, dan Dia Mahahidup tidak akan mati", 88),
      ("بِيَدِهِ الْخَيْرُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "biyadihil khair, wa huwa ‘alaa kulli syai-in qadiir", "di tangan-Nya segala kebaikan, dan Dia Mahakuasa atas segala sesuatu", 84)]
STORY = [("Pasar: tempat paling ramai,", "sekaligus tempat paling mudah lalai…"),
         ("Tawar-menawar, hitung untung dan rugi,", "nama Allah jarang sekali disebut"),
         ("Siapa yang mengingat-Nya di tengah keramaian,", "ganjarannya luar biasa besar")]
WORDS = [("لَا شَرِيكَ لَهُ", "tiada sekutu bagi-Nya"), ("الْمُلْكُ", "kerajaan, kekuasaan"),
         ("يُحْيِي وَيُمِيتُ", "menghidupkan & mematikan"), ("بِيَدِهِ الْخَيْرُ", "di tangan-Nya kebaikan")]
POINTS = ["Baca saat memasuki pasar, mal, atau pusat perbelanjaan.",
          "Ingat: rezeki di tangan Allah, bukan di tangan pembeli.",
          "Jujur dalam jual beli; jangan biarkan dunia melalaikan dzikir."]
SEQ, T = plan(len(STORY), len(WORDS), [rlen(p[0], base=3.0) for p in PH] * 2, 1.5)
DUR = T["DUR"]
OX, OY, TW, TH = 540, 870, 59, 30
GRID = 9


def iso(i, j, z=0):
    return OX + (i - j) * TW, OY + (i + j) * TH - z


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(171)
    bg = vgrad(W, H, [(0, (30, 32, 48)), (0.45, (40, 40, 58)), (1, (22, 22, 32))])
    d = ImageDraw.Draw(bg)
    # tanah
    pts = [iso(0, 0), iso(GRID, 0), iso(GRID, GRID), iso(0, GRID)]
    d.polygon(pts, fill=(170, 150, 120))
    for k in range(GRID + 1):
        d.line([iso(k, 0), iso(k, GRID)], fill=(150, 130, 104), width=2)
        d.line([iso(0, k), iso(GRID, k)], fill=(150, 130, 104), width=2)
    cols = [(220, 70, 60), (60, 130, 200), (240, 180, 50), (70, 160, 110), (200, 90, 160), (240, 130, 60)]
    stalls = []
    for i in range(GRID):
        for j in range(GRID):
            if i % 3 == 1 or j % 3 == 1: continue  # lorong
            stalls.append((i, j, cols[int(rng.integers(0, len(cols)))], rng.uniform(26, 40)))
    stalls.sort(key=lambda s: s[0] + s[1])
    for i, j, col, hgt in stalls:
        a, b, cc, dd_ = iso(i + 0.1, j + 0.1), iso(i + 0.9, j + 0.1), iso(i + 0.9, j + 0.9), iso(i + 0.1, j + 0.9)
        up = lambda p, z: (p[0], p[1] - z)
        # meja/dinding
        d.polygon([b, cc, up(cc, hgt), up(b, hgt)], fill=(120, 84, 56))
        d.polygon([cc, dd_, up(dd_, hgt), up(cc, hgt)], fill=(150, 106, 70))
        # atap
        top = [up(a, hgt + 18), up(b, hgt + 6), up(cc, hgt + 6), up(dd_, hgt + 18)]
        d.polygon(top, fill=col)
        for k in range(1, 4):
            f = k / 4
            p0 = (top[0][0] + (top[1][0] - top[0][0]) * f, top[0][1] + (top[1][1] - top[0][1]) * f)
            p1 = (top[3][0] + (top[2][0] - top[3][0]) * f, top[3][1] + (top[2][1] - top[3][1]) * f)
            if k % 2: d.line([p0, p1], fill=(255, 245, 230), width=7)
        # dagangan
        for q in range(3):
            px, py = iso(i + 0.3 + q * 0.2, j + 0.95)
            d.ellipse((px - 6, py - hgt * 0.5 - 6, px + 6, py - hgt * 0.5 + 6), fill=cols[(q + i + j) % len(cols)])
    _c["bg"] = bg
    # pejalan
    ppl = []
    for k in range(70):
        lane = int(rng.integers(0, 2)); idx = [1, 4, 7][int(rng.integers(0, 3))]
        ppl.append((lane, idx + rng.uniform(0.3, 0.7), rng.uniform(0, GRID), rng.uniform(0.15, 0.4) * (1 if rng.random() < 0.5 else -1),
                    cols[int(rng.integers(0, len(cols)))]))
    _c["ppl"] = ppl
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0
    return sum(clamp((t - s) / (e - s)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    P = progress(t)
    pos = []
    for (lane, off, s0, v, col) in A["ppl"]:
        u = (s0 + v * t) % GRID
        i, j = (u, off) if lane == 0 else (off, u)
        x, y = iso(i, j)
        pos.append((y, x, col))
    for y, x, col in sorted(pos):
        d.ellipse((x - 7, y - 3, x + 7, y + 4), fill=(110, 96, 78))
        d.rounded_rectangle((x - 5, y - 22, x + 5, y - 2), 4, fill=col)
        d.ellipse((x - 5, y - 32, x + 5, y - 22), fill=(230, 196, 160))
    # percikan emas tiap bacaan
    if not cov:
        for k, (s, e, _) in enumerate(SEQ):
            if s - 0.2 < t < e + 2.2:
                rng = np.random.default_rng(1710 + k)
                for q in range(14):
                    y0, x0, _ = pos[int(rng.integers(0, len(pos)))]
                    ph = clamp((t - s - q * 0.08) / 2.0)
                    if 0 < ph < 1:
                        paste(c, radial_glow(16, (255, 214, 110, int(230 * (1 - ph))), 2.0), x0 + 20 * math.sin(q + ph * 4), y0 - 40 - ph * 260)
    # papan penghitung
    box = (130, 1560, 950, 1760)
    pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pnl).rounded_rectangle(box, 26, fill=(14, 16, 26, 210), outline=ACC + (200,), width=3)
    c.alpha_composite(pnl)
    d = ImageDraw.Draw(c)
    val = int(1_000_000 * ease(P))
    d.text((W / 2, 1600), "Ditulis untukmu", font=font("sans", 26, 600), fill=INK, anchor="mm")
    d.text((W / 2, 1662), f"{val:,}".replace(",", ".") + " kebaikan", font=font("serif", 62, 700), fill=ACC, anchor="mm")
    d.text((W / 2, 1724), f"dihapus {val:,} keburukan · diangkat {val:,} derajat".replace(",", "."), font=font("sans", 24, 500), fill=INK, anchor="mm")
    chapter_bar(c, t, T, INK, ACC)
    card_intro(c, t, 171, "Dzikir Masuk Pasar", "Sejuta kebaikan di tengah keramaian", INK, ACC, y=420)
    scene_story(c, t, T, STORY, INK, ACC)
    scene_words(c, t, T, WORDS, INK, ACC)
    if not cov:
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, T["T1"] + 0.1)
        if SEQ[0][0] - 0.3 < t < T["T1"] + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 2, 700, ACC, gap=46, r=9)
        a = window(t, *T["MSG"], 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Di tempat orang lalai,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("jadilah yang mengingat Allah", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T["FAD"], 0.7, 0.6), (50, 170, W - 50, 1780), (20, 22, 34), 246)
    card_text(c, t, *T["FAD"], "“Barangsiapa masuk pasar lalu mengucapkan: Laa ilaaha illallaahu wahdahu laa syariika lah, lahul mulku wa lahul hamdu, yuhyii wa yumiitu wa huwa hayyul laa yamuut, biyadihil khair, wa huwa ‘alaa kulli syai-in qadiir, maka Allah menuliskan baginya sejuta kebaikan, menghapus darinya sejuta keburukan, dan mengangkat untuknya sejuta derajat.”",
              "HR. AT-TIRMIDZI 3428 · IBNU MAJAH 2235 · HASAN", INK, ACC, y=960, size=40, label="DALIL")
    scene_points(c, t, T, POINTS, INK, ACC, (20, 22, 34))
    card_outro(c, t, *T["OUT"], INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    crowd = noise_bed(DUR, 300, 2500, seed=1711, lfo=0.4, depth=0.6) * 0.012
    rng = np.random.default_rng(1712); chat = np.zeros(m)
    for k in range(int(DUR * 2)):
        a = int(rng.uniform(0, DUR - 0.5) * SR); n = int(rng.uniform(0.15, 0.4) * SR); uu = np.arange(n) / SR
        f0 = rng.uniform(140, 260)
        chat[a:a + n] += np.sin(2 * np.pi * f0 * uu * (1 + 0.1 * np.sin(2 * np.pi * 5 * uu))) * np.sin(np.pi * uu / uu[-1]) * 0.0025
    chat = _fft_filter(chat, 200, 1500)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    duck = 1 - 0.5 * np.clip((u - T["SEQ0"]) / 3, 0, 1)
    x = crowd * duck[:, None] + np.stack([chat * duck + pad, chat * 0.8 * duck + pad], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1713 + i), st + 0.2, 0.08, (-1) ** i * 0.3)
    rich_sfx(s, T, WORDS, POINTS, 1730)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = make_caption(171, "Dzikir Ketika Masuk Pasar", "🛍️", PH,
    "Tiada ilah yang berhak disembah selain Allah semata, tiada sekutu bagi-Nya. Milik-Nya kerajaan dan milik-Nya segala pujian. Dia menghidupkan dan mematikan, dan Dia Mahahidup tidak akan mati. Di tangan-Nya segala kebaikan, dan Dia Mahakuasa atas segala sesuatu.",
    "Barangsiapa masuk pasar lalu membaca dzikir ini, Allah menuliskan baginya sejuta kebaikan, menghapus sejuta keburukan, dan mengangkat sejuta derajat. (HR. At-Tirmidzi no. 3428, Ibnu Majah no. 2235; dinilai hasan oleh sebagian ulama)",
    WORDS, POINTS, "#doamasukpasar #dzikirpasar #rezekihalal #jualbeli")


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 171", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Dzikir Masuk", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Pasar", "serif", 132, ACC, weight=600), W / 2, 460)
    paste(im, text_img("sejuta kebaikan di tengah keramaian", "hand", 52, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
