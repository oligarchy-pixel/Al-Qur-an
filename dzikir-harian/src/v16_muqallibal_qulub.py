"""16 · Yaa Muqallibal Quluub (HR. Tirmidzi 2140). Gaya: seni benang dan paku (string art) membentuk hati yang makin kokoh."""
from common import *

NAME = "16_yaa_muqallibal_quluub"
CREAM = (250, 240, 222); RED = (206, 58, 66); GOLD = (232, 188, 96); WOOD = (70, 44, 30)
AR = "يَا مُقَلِّبَ الْقُلُوبِ، ثَبِّتْ قَلْبِي عَلَىٰ دِينِكَ"
LA = "Yaa muqallibal quluub, tsabbit qalbii ‘alaa diinik"
ME = "Wahai Dzat yang membolak-balikkan hati, teguhkanlah hatiku di atas agama-Mu"
T0, DT, N = 4.6, 4.4, 33
TE = T0 + N * DT
T_FAD = (TE + 0.3, TE + 9.6)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
DRAW = 1.8
BX, BY, BS = W / 2, 1060, 25          # pusat & skala hati

NN = 72
ts = np.linspace(0, 2 * np.pi, NN, endpoint=False)
NAILS = [(BX + BS * 16 * math.sin(a) ** 3, BY - BS * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in ts]
rng = np.random.default_rng(16)
BATCH = []
for b in range(N):
    step = [29, 31, 23, 37, 19, 41, 27, 33, 17, 43, 25][b % 11] + b // 11
    starts = rng.choice(NN, 12, replace=False)
    col = RED if b < 22 else GOLD
    BATCH.append([(int(j), int((j + step) % NN), col) for j in starts])
# lilitan tepi akhir (teguh)
OUTL = [(i, (i + 1) % NN, GOLD) for i in range(NN)]


def done_count(t):
    if FLAGS["cover"]: return N
    if t < T0: return 0
    return min(N, int((t - T0 - DRAW) / DT) + 1) if t >= T0 + DRAW else 0


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (34, 22, 18)), (1, (18, 12, 10))])
    # papan kayu
    bw, bh = 940, 1000
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    n = value_noise(bw, bh, 90, 3, seed=5)
    n2 = value_noise(bw, bh, 12, 2, seed=6)
    grain = 0.5 + 0.5 * np.sin(yy / 2.6 + n * 22 + n2 * 2)
    col = np.array(WOOD, np.float32)[None, None, :] * (0.88 + 0.14 * grain[..., None]) + 22 * n[..., None]
    board = np.concatenate([col, np.full((bh, bw, 1), 255, np.float32)], 2).clip(0, 255).astype(np.uint8)
    board = Image.fromarray(board)
    m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), 30, fill=255)
    board.putalpha(m)
    sh = Image.new("RGBA", (bw + 80, bh + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 50, bw + 40, bh + 50), 30, fill=(0, 0, 0, 160))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)), (int(BX - bw / 2 - 40), int(BY - 30 - bh / 2 - 40)))
    bg.alpha_composite(board, (int(BX - bw / 2), int(BY - 30 - bh / 2)))
    _c["bg"] = bg
    _c["nail"] = sphere(7, (200, 196, 190), gloss=50, ambient=0.35)
    return _c


def line_layer(lines, S=2):
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for a, b, col, f in lines:
        x0, y0 = NAILS[a]; x1, y1 = NAILS[b]
        x1, y1 = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=col + (215,), width=2 * S)
    return im.resize((W, H), Image.LANCZOS)


_cache = {}
def done_layer(k, outline):
    key = (k, outline)
    if key not in _cache:
        _cache.clear()
        ls = [(a, b, c, 1.0) for bt in BATCH[:k] for a, b, c in bt]
        if outline: ls += [(a, b, c, 1.0) for a, b, c in OUTL]
        _cache[key] = line_layer(ls)
    return _cache[key]


def frame(t):
    A = assets()
    c = A["bg"].copy()
    k = done_count(t)
    t_ol = TE - 0.4
    ol = 1.0 if FLAGS["cover"] else ease(lin(t, t_ol, t_ol + 1.6))
    c.alpha_composite(done_layer(k, ol >= 1))
    live = []
    if not FLAGS["cover"]:
        for b in range(N):
            s = T0 + b * DT
            if s <= t < s + DRAW and b >= k:
                f = ease(lin(t, s, s + DRAW))
                for j, (a, bb, col) in enumerate(BATCH[b]):
                    fj = clamp(f * 1.6 - j * 0.05)
                    if fj > 0: live.append((a, bb, col, fj))
        if 0 < ol < 1:
            m = int(NN * ol)
            live += [(a, b, col, 1.0) for a, b, col in OUTL[:m]]
    if live:
        c.alpha_composite(line_layer(live))
    for i, (x, y) in enumerate(NAILS):
        paste(c, A["nail"], x, y)
    # cahaya hati di akhir
    if ol > 0:
        paste(c, radial_glow(360, (255, 200, 140, 70), 2.0), BX, BY - 40, ol * (0.8 + 0.2 * math.sin(t * 2)))

    card_intro(c, t, 16, "Yaa Muqallibal Quluub", "Doa yang paling sering Rasulullah panjatkan", CREAM, GOLD, y=360)
    ha = window(t, T0 - 0.5, TE + 0.4, 0.5, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        paste(c, text_img(AR, "amiri_b", 74, CREAM, max_w=980, gap=1.5, shadow=5), W / 2, 230, ha)
        paste(c, text_img(LA, "serif", 38, GOLD, max_w=980, weight=700, shadow=3), W / 2, 365, ha)
        paste(c, text_img(ME, "sans", 29, CREAM, max_w=900, weight=400, shadow=3), W / 2, 440, ha * 0.9)
        pop = 1 + 0.15 * (1 - ease_out(lin(((t - T0 - DRAW) / DT) % 1, 0, 0.3))) if k else 1
        paste(c, text_img(str(k), "sans", 84, CREAM, weight=600), W / 2, 1700, ha, pop)
        paste(c, text_img("DARI 33", "sans", 24, GOLD, weight=600, track=4), W / 2, 1770, ha * 0.85)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((70, 640, W - 70, 1480), 36, fill=(24, 14, 12, int(215 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Rasulullah shallallahu ‘alaihi wa sallam paling sering berdoa: Yaa muqallibal quluub, tsabbit qalbii ‘alaa diinik.”",
              "HR. TIRMIDZI NO. 2140", CREAM, GOLD, y=1080, size=50, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-430)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 120, 900, seed=161, lfo=0.06, depth=0.3) * 0.045
    s = np.zeros_like(x)
    for b in range(N):
        for j in range(4):
            place(s, sfx("pop", b * 4 + j), T0 + b * DT + 0.3 + j * 0.35, 0.12, pan=(j - 1.5) * 0.2)
    for j in range(8):
        place(s, sfx("tick", 300 + j), TE - 0.4 + j * 0.2, 0.15)
    place(s, sfx("sparkle", 9), TE + 0.8, 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.6, 0.25), np.zeros_like(x), [(T0 + b * DT + 0.1, "muqallib") for b in range(N)])))


CAPTION = f"""
Yaa Muqallibal Quluub — Doa Agar Hati Teguh 🤍
Seri Dzikir Harian #16

{AR}
{LA}
Artinya: "{ME}."

✨ Dalil
Anas bin Malik radhiyallahu ‘anhu berkata: Rasulullah shallallahu 'alaihi wa sallam paling sering berdoa: "Yaa muqallibal quluub, tsabbit qalbii ‘alaa diinik." Aku bertanya: "Wahai Rasulullah, kami beriman kepadamu dan kepada apa yang engkau bawa, apakah engkau masih khawatir kepada kami?" Beliau shallallahu 'alaihi wa sallam menjawab: "Ya, sesungguhnya hati itu berada di antara dua jari dari jari-jari Allah, Dia membolak-balikkannya sesuai kehendak-Nya." (HR. Tirmidzi no. 2140)

Hati mudah berubah, maka mintalah keteguhan setiap hari. Video ini menemani 33 kali bacaan dengan tempo pelan.

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#yaamuqallibalqulub #doaistiqomah #doahati #dzikir #dzikirharian #amalanharian #istiqomah #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((560, W, 4), np.uint8); a[..., :3] = (30, 18, 14)
    a[..., 3] = np.linspace(250, 0, 560)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 16", "sans", 32, GOLD, weight=700, track=7), W / 2, 110)
    paste(im, text_img("Yaa Muqallibal Quluub", "serif", 96, CREAM, weight=600, shadow=6), W / 2, 220)
    paste(im, text_img("doa agar hati teguh di atas agama", "sans", 38, GOLD, weight=500), W / 2, 320)
    b = Image.new("RGBA", (W, 280), (24, 14, 12, 235)); im.alpha_composite(b, (0, H - 280))
    paste(im, text_img(AR, "amiri_b", 62, CREAM, max_w=1000), W / 2, H - 160)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE - 1.0, cover, DUR)
