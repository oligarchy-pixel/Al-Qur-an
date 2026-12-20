"""06 · Hauqalah, perbendaharaan surga (HR. Bukhari 4205, Muslim 2704). Gaya: peti harta yang terisi permata."""
from common import *

NAME = "06_hauqalah_harta_surga"
WINE = (58, 12, 24); GOLD = (232, 186, 92); CREAM = (252, 240, 220)
AR = "لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللهِ"
LA = "Laa hawla wa laa quwwata illaa billaah"
ME = "Tidak ada daya dan kekuatan kecuali dengan pertolongan Allah"
T0, DT, N = 3.4, 2.75, 33
TE = T0 + N * DT
T_MSG = (TE + 0.4, TE + 4.4)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 7.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
CX, RIM = W / 2, 1360
GEMCOL = [(220, 40, 70), (40, 180, 110), (50, 110, 230), (150, 70, 210), (240, 190, 60)]

rng = np.random.default_rng(31)
SLOTS = []   # gundukan permata: baris dari bawah ke atas
rows = [(RIM + 40, 8), (RIM - 10, 8), (RIM - 58, 7), (RIM - 104, 5), (RIM - 146, 3), (RIM - 184, 2)]
for y, n in rows:
    span = 520 * (n / 8) ** 0.9
    for x in np.linspace(CX - span / 2, CX + span / 2, n):
        SLOTS.append((x + rng.normal(0, 8), y + rng.normal(0, 5), int(rng.integers(5)), rng.random() * 360))
SLOTS = SLOTS[:N]


def gem_sprite(col, size=74):
    s = size * 2; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    c = s / 2; r = size * 0.9
    outer = [(c + r * math.cos(a), c + r * 0.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
    inner = [(c + r * 0.5 * math.cos(a + math.pi / 8), c - r * 0.12 + r * 0.38 * math.sin(a + math.pi / 8)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
    for i in range(8):
        j = (i + 1) % 8
        k = 0.55 + 0.45 * math.cos(i * 0.8 + 0.6)
        d.polygon([outer[i], outer[j], inner[j], inner[i]], fill=tuple(min(255, int(v * k + 40 * k)) for v in col) + (255,))
    d.polygon(inner, fill=tuple(min(255, v + 70) for v in col) + (255,))
    d.polygon([inner[5], inner[6], (c, c - r * 0.12)], fill=(255, 255, 255, 140))
    return im

_c = {}
def assets():
    if _c: return _c
    _c["gems"] = [gem_sprite(cl) for cl in GEMCOL]
    bg = vgrad(W, H, [(0, (34, 6, 14)), (0.55, (70, 16, 30)), (1, (24, 4, 10))])
    bg.alpha_composite(radial_glow(700, (255, 170, 80, 60), 1.6), (int(CX - 700), RIM - 700))
    pat = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(pat)
    for i in range(14):   # motif damask samar
        for j in range(22):
            x, y = i * 90 + (45 if j % 2 else 0), j * 90
            d.polygon([(x, y - 12), (x + 7, y), (x, y + 12), (x - 7, y)], fill=(255, 200, 120, 255))
    paste(bg, pat, W / 2, H / 2, 0.05)
    _c["bg"] = bg
    # peti: tutup (belakang) & badan (depan)
    back = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(back, "RGBA")
    d.polygon([(CX - 330, RIM - 20), (CX + 330, RIM - 20), (CX + 300, RIM - 330), (CX - 300, RIM - 330)], fill=(92, 40, 22))
    d.chord((CX - 300, RIM - 400, CX + 300, RIM - 260), 180, 360, fill=(110, 50, 28))
    for x in (CX - 300, CX + 280):
        d.polygon([(x, RIM - 330), (x + 20, RIM - 330), (x + 24, RIM - 20), (x - 4, RIM - 20)], fill=GOLD)
    d.line([(CX - 315, RIM - 20), (CX + 315, RIM - 20)], fill=GOLD, width=10)
    d.rectangle((CX - 300, RIM - 40, CX + 300, RIM + 60), fill=(30, 10, 6))
    _c["back"] = back
    front = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(front, "RGBA")
    d.rounded_rectangle((CX - 340, RIM + 50, CX + 340, RIM + 380), 18, fill=(120, 52, 30))
    for k in range(6):
        d.line([(CX - 330, RIM + 90 + k * 50), (CX + 330, RIM + 90 + k * 50)], fill=(100, 42, 24), width=3)
    d.rounded_rectangle((CX - 350, RIM + 40, CX + 350, RIM + 80), 10, fill=GOLD)
    d.rounded_rectangle((CX - 350, RIM + 350, CX + 350, RIM + 390), 10, fill=GOLD)
    for x in (CX - 260, CX + 220):
        d.rectangle((x, RIM + 40, x + 40, RIM + 390), fill=GOLD)
    d.rounded_rectangle((CX - 44, RIM + 120, CX + 44, RIM + 230), 14, fill=(250, 210, 120))
    d.ellipse((CX - 12, RIM + 150, CX + 12, RIM + 174), fill=(70, 30, 16)); d.rectangle((CX - 5, RIM + 165, CX + 5, RIM + 200), fill=(70, 30, 16))
    _c["front"] = front
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    k = (t - T0) / DT if t >= T0 else -1
    back = ease(lin(t, T_OUT[1] - 0.2, DUR))
    filled = clamp(k / N) * (1 - back)
    # sinar dari peti
    if filled > 0:
        ray = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ray, "RGBA")
        for i in range(9):
            a = -math.pi / 2 + (i - 4) * 0.2 + 0.05 * math.sin(t * 0.7 + i)
            d.polygon([(CX, RIM), (CX + 1300 * math.cos(a - 0.05), RIM + 1300 * math.sin(a - 0.05)), (CX + 1300 * math.cos(a + 0.05), RIM + 1300 * math.sin(a + 0.05))], fill=(255, 210, 130, int(40 * filled)))
        c.alpha_composite(ray.filter(ImageFilter.GaussianBlur(14)))
    c.alpha_composite(A["back"])
    for i, (x, y, g, rot) in enumerate(SLOTS):
        if back > 0.6: break
        f = lin(k, i, i + 0.55)
        if f <= 0: continue
        yy = -120 + (y + 120) * ease_in(f) if f < 1 else y - 14 * abs(math.sin(min(1, (k - i - 0.55) / 0.3) * math.pi)) * (1 - lin(k, i + 0.55, i + 0.85))
        paste(c, A["gems"][g], x, yy, 1, 0.62)
        if 0.55 < k - i < 1.0:
            paste(c, radial_glow(60, (255, 240, 200, 230), 2), x, y, 1 - (k - i - 0.55) / 0.45)
    c.alpha_composite(A["front"])
    # kilau acak di atas tumpukan
    rr = np.random.default_rng(int(t * 5))
    for _ in range(int(6 * filled) + (1 if filled > 0 else 0)):
        x, y = CX + rr.normal(0, 180), RIM - 60 - rr.random() * 140
        paste(c, radial_glow(18, (255, 255, 230, 255), 3), x, y, 0.9)

    card_intro(c, t, 6, "Harta Simpanan Surga", "Laa hawla wa laa quwwata illaa billaah", CREAM, GOLD, y=520)
    ha = window(t, T0 - 0.4, TE + 0.5, 0.4, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        paste(c, text_img(AR, "amiri_b", 104, CREAM, shadow=6), W / 2, 290, ha)
        paste(c, text_img(LA, "serif", 48, GOLD, weight=700), W / 2, 430, ha)
        paste(c, text_img(ME, "sans", 28, CREAM, max_w=900, weight=400), W / 2, 490, ha * 0.8)
        n = min(N, int(k) + 1) if t >= T0 else 0
        pop = 1 + 0.12 * (1 - ease_out(lin(k % 1, 0.5, 1.0))) if t >= T0 else 1
        paste(c, text_img(str(n), "sans", 130, GOLD, weight=600, shadow=6), W / 2, 680, ha, pop)
        paste(c, text_img("PERMATA DARI 33", "sans", 24, CREAM, weight=600, track=6), W / 2, 790, ha * 0.8)
    a = window(t, *T_MSG, 0.7, 0.6)
    if a > 0:
        paste(c, text_img("Kalimat ini adalah salah satu\nperbendaharaan surga", "serif", 66, CREAM, weight=700, gap=1.1, shadow=6), W / 2, 520, a)
    card_text(c, t, *T_FAD, "“Wahai ‘Abdullah bin Qais, maukah aku tunjukkan kepadamu salah satu perbendaharaan surga? Ucapkanlah: Laa hawla wa laa quwwata illaa billaah.”",
              "HR. BUKHARI 4205 · MUSLIM 2704", CREAM, GOLD, y=520, size=50)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-380)
    watermark(c)
    return c


def clink(seed):
    r = np.random.default_rng(seed); n = int(0.5 * SR); tt = np.arange(n) / SR
    f0 = 2400 + r.random() * 900
    x = sum(np.sin(2 * np.pi * f0 * m * tt) * np.exp(-tt / (0.12 / m)) / m for m in (1, 2.76, 5.4))
    x = x / np.abs(x).max()
    return np.stack([x, x], 1).astype(np.float32)


def audio():
    x = noise_bed(DUR, 60, 500, seed=21, lfo=0.05) * 0.06
    s = np.zeros_like(x)
    for i in range(N):
        place(s, sfx("whoosh", i)[: int(0.5 * SR)] * np.linspace(0, 1, int(0.5 * SR))[:, None], T0 + i * DT, 0.06)
        place(s, clink(i), T0 + (i + 0.55) * DT, 0.22, pan=0.4 * math.sin(i))
    place(s, sfx("sparkle"), T_MSG[0], 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.2)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.6, 0.25), np.zeros_like(x), [(T0 + i * DT + 0.1, 'hauqalah') for i in range(N)])))


CAPTION = f"""
Harta Simpanan Surga 💎 Laa Hawla wa Laa Quwwata Illaa Billaah
Seri Dzikir Harian #06

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda kepada Abu Musa Al-Asy'ari: "Wahai 'Abdullah bin Qais, maukah aku tunjukkan kepadamu salah satu perbendaharaan (simpanan) surga?" Ia menjawab, "Tentu, wahai Rasulullah." Beliau bersabda: "Ucapkanlah: Laa hawla wa laa quwwata illaa billaah." (HR. Bukhari no. 4205 & Muslim no. 2704)

Kalimat pengakuan bahwa kita lemah, dan hanya Allah sumber kekuatan 🤍
Ucapkan saat berat, saat lelah, saat bingung — dan kapan pun.

💾 Simpan · 📤 Bagikan harta ini ke orang tersayang
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#lahawlawalaquwwataillabillah #hauqalah #dzikir #dzikirharian #amalanharian #hartasurga #sunnah #muslim #islam #reelsislami #pengingatdiri #tawakal
"""


def cover(im):
    a = np.zeros((820, W, 4), np.uint8); a[..., :3] = (34, 6, 14)
    a[..., 3] = np.linspace(250, 0, 820)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 06", "sans", 32, GOLD, weight=700, track=7), W / 2, 170)
    paste(im, text_img("Harta Simpanan\nSurga", "serif", 130, CREAM, weight=700, gap=0.95), W / 2, 380)
    paste(im, text_img(AR, "amiri_b", 88, GOLD, shadow=6), W / 2, 640)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE + 0.3, cover, DUR)
