"""07 · Shalawat 10× (HR. Muslim 408). Gaya: lentera terbang di senja danau, tiap shalawat dibalas 10 cahaya."""
from common import *

NAME = "07_shalawat_10"
WARM = (255, 196, 110); CREAM = (255, 244, 225); TEALD = (12, 40, 52)
AR = "اللَّهُمَّ صَلِّ عَلَىٰ مُحَمَّدٍ وَعَلَىٰ آلِ مُحَمَّدٍ"
LA = "Allaahumma shalli 'alaa Muhammad wa 'alaa aali Muhammad"
ME = "Ya Allah, limpahkanlah shalawat kepada Muhammad dan keluarga Muhammad"
T0, DT, N = 3.6, 3.8, 10
TE = T0 + N * DT
T_MSG = (TE + 0.4, TE + 4.6)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 6.8)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
HZ = 1380
FLY = 15.0

rng = np.random.default_rng(41)
LANT = [(W / 2 + rng.normal(0, 200), rng.random() * 6, 0.9 + rng.random() * 0.3) for _ in range(N)]
SPARK = [[(rng.random() * 2 * math.pi, 120 + rng.random() * 160, rng.random()) for _ in range(10)] for _ in range(N)]
AMB = [(rng.random() * W, rng.random() * 40, 0.25 + rng.random() * 0.3, rng.random() * 30) for _ in range(26)]   # lentera jauh


def lantern(scale=1.0):
    w, h = int(90 * scale), int(120 * scale)
    im = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0))
    im.alpha_composite(radial_glow(int(w * 1.4), (255, 170, 80, 150), 1.8), (int(w * 1.5 - w * 1.4), int(h * 1.5 - w * 1.4)))
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    for y in range(h):
        u = y / h
        k = 1 - abs(u - 0.6) * 1.2
        col = mix((255, 120, 50), (255, 235, 170), clamp(k))
        half = w / 2 * (0.78 + 0.22 * u)
        d.line([(w / 2 - half, y), (w / 2 + half, y)], fill=col + (255,))
    d.rectangle((w * 0.1, h - 6 * scale, w * 0.9, h), fill=(120, 50, 20, 255))
    im.alpha_composite(body, (w, h))
    return im

_c = {}
def assets():
    if _c: return _c
    _c["L"] = lantern(1.0); _c["Ls"] = lantern(0.45)
    sky = vgrad(W, HZ, [(0, (8, 26, 44)), (0.55, (24, 58, 80)), (0.85, (120, 90, 100)), (1, (220, 140, 100))])
    d = ImageDraw.Draw(sky)
    r = np.random.default_rng(3)
    for _ in range(180):
        x, y, s = r.random() * W, r.random() ** 2 * 800, r.random() * 1.6 + 0.4
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(80 + 150 * r.random())))
    # siluet kota berkubah (generik)
    col = (14, 22, 34, 255)
    xs = np.arange(0, W + 10, 10)
    d.polygon([(x, HZ - 30 - 14 * math.sin(x / 90)) for x in xs] + [(W, HZ), (0, HZ)], fill=col)
    for cx, rr, mh in ((260, 90, 0), (540, 140, 0), (820, 90, 0), (395, 0, 330), (685, 0, 330), (120, 50, 0), (960, 50, 0)):
        if rr:
            d.rectangle((cx - rr, HZ - 40 - rr * 0.5, cx + rr, HZ), fill=col)
            d.ellipse((cx - rr * 0.8, HZ - 40 - rr * 1.9, cx + rr * 0.8, HZ - 40 - rr * 0.3), fill=col)
            d.line([(cx, HZ - 40 - rr * 1.9), (cx, HZ - 40 - rr * 2.25)], fill=col, width=5)
        else:
            d.rectangle((cx - 14, HZ - mh, cx + 14, HZ), fill=col)
            d.polygon([(cx - 20, HZ - mh), (cx, HZ - mh - 60), (cx + 20, HZ - mh)], fill=col)
            d.rectangle((cx - 22, HZ - mh * 0.7, cx + 22, HZ - mh * 0.7 + 12), fill=col)
    for cx in (480, 540, 600):
        d.rounded_rectangle((cx - 9, HZ - 90, cx + 9, HZ - 50), 8, fill=(255, 200, 120, 255))
    _c["sky"] = sky
    return _c


def lpos(i, t):
    t0 = T0 + i * DT
    u = (t - t0) / FLY
    if u < 0: return None
    x0, ph, s = LANT[i]
    y = HZ - 120 - (HZ + 200) * ease_in(u * 0.9) ** 0.8 - 40 * ease_out(lin(t, t0, t0 + 1))
    x = x0 + 40 * math.sin(t * 0.8 + ph) * u + (i % 2 * 2 - 1) * 80 * u
    return x, y, s * (1 - 0.55 * clamp(u)), u


def frame(t):
    A = assets()
    c = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    up = A["sky"].copy()
    back = 1 - ease(lin(t, T_OUT[1] - 0.2, DUR))
    for x0, y0, s, ph in AMB:   # lentera jauh melayang pelan
        y = (y0 + HZ - 200 - (t * 14 + ph * 20) % (HZ - 200))
        paste(up, A["Ls"], (x0 + 10 * math.sin(t * 0.5 + ph)) % W, y, 0.55 * back, s)
    for i in range(N):
        p = lpos(i, t)
        if not p: continue
        x, y, s, u = p
        paste(up, A["L"], x, y, back * (1 - lin(u, 0.85, 1.0)), s)
        # 10 cahaya balasan
        age = t - (T0 + i * DT)
        if 0.3 < age < 4.5:
            for ang, dist, ph in SPARK[i]:
                f = ease_out(lin(age, 0.3, 1.6))
                sx = x + math.cos(ang) * dist * f; sy = y + math.sin(ang) * dist * f * 0.8 - age * 30
                paste(up, radial_glow(16, (255, 235, 180, 255), 2.5), sx, sy, back * (1 - lin(age, 2.5, 4.5)) * (0.7 + 0.3 * math.sin(t * 9 + ph * 6)))
    c.alpha_composite(up, (0, 0))
    # pantulan danau
    refl = np.asarray(up.crop((0, HZ - (H - HZ), W, HZ)).transpose(Image.FLIP_TOP_BOTTOM).convert("RGB"), np.float32)
    rows = refl.shape[0]
    out = np.empty_like(refl)
    for y in range(rows):
        sh = int(6 * math.sin(y * 0.18 + t * 3) * (0.3 + y / rows))
        out[y] = np.roll(refl[y], sh, axis=0)
    out = out * np.linspace(0.55, 0.25, rows)[:, None, None] + np.array([6, 20, 30]) * 0.5
    c.alpha_composite(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA"), (0, HZ))
    d = ImageDraw.Draw(c, "RGBA")
    d.line([(0, HZ), (W, HZ)], fill=(255, 200, 150, 60), width=2)

    card_intro(c, t, 7, "Shalawat 10×", "Satu shalawat, dibalas sepuluh oleh Allah", CREAM, WARM, y=560)
    ha = window(t, T0 - 0.4, TE + 0.5, 0.4, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        k = (t - T0) / DT if t >= T0 else -1
        n = min(N, int(k) + 1) if t >= T0 else 0
        paste(c, text_img(AR, "ruqaa", 92, CREAM, max_w=980, gap=1.35, shadow=6), W / 2, 290, ha)
        paste(c, text_img(LA, "serif", 36, WARM, max_w=1040, weight=700, shadow=4), W / 2, 445, ha)
        paste(c, text_img(ME, "sans", 27, CREAM, max_w=900, weight=400, shadow=4), W / 2, 520, ha * 0.85)
        pop = 1 + 0.12 * (1 - ease_out(lin(k % 1, 0, 0.4))) if t >= T0 else 1
        paste(c, text_img(str(n), "sans", 120, CREAM, weight=600, shadow=8), W / 2 - 200, 690, ha, pop)
        paste(c, text_img("shalawat", "sans", 26, WARM, weight=600, track=3), W / 2 - 200, 775, ha)
        paste(c, text_img("→", "sans", 60, CREAM, weight=300), W / 2, 690, ha * 0.8)
        paste(c, text_img(str(n * 10), "sans", 120, WARM, weight=600, shadow=8), W / 2 + 200, 690, ha, pop)
        paste(c, text_img("balasan dari Allah", "sans", 26, CREAM, weight=600, track=2), W / 2 + 200, 775, ha)
    a = window(t, *T_MSG, 0.7, 0.6)
    if a > 0:
        paste(c, text_img("10 shalawat  →  100", "sans", 84, CREAM, weight=700, shadow=8), W / 2, 520, a)
        paste(c, text_img("shalawat dari Allah untukmu", "serif", 56, WARM, weight=600, shadow=6), W / 2, 625, a)
    card_text(c, t, *T_FAD, "“Barang siapa bershalawat kepadaku satu kali, maka Allah bershalawat kepadanya sepuluh kali.”",
              "HR. MUSLIM NO. 408", CREAM, WARM, y=560, size=60)
    card_outro(c, t, *T_OUT, CREAM, WARM, dy=-300)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 300, 2500, seed=33, lfo=0.12, depth=0.5) * 0.05 + noise_bed(DUR, 60, 300, seed=34) * 0.05
    s = np.zeros_like(x)
    for i in range(N):
        place(s, sfx("whoosh", i), T0 + i * DT, 0.18)
        place(s, sfx("sparkle", i), T0 + i * DT + 0.35, 0.25)
    place(s, sfx("sparkle", 99), T_MSG[0], 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.15)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 2.0, 0.3), np.zeros_like(x), [(T0 + i * DT + 0.15, 'shalawat') for i in range(N)])))


CAPTION = f"""
Shalawat 10× — Dibalas 100 Shalawat dari Allah 🏮
Seri Dzikir Harian #07

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa bershalawat kepadaku satu kali, maka Allah bershalawat kepadanya sepuluh kali." (HR. Muslim no. 408)

1 shalawat → 10 balasan dari Allah. 10 shalawat → 100 🤍
Perbanyak shalawat terutama di hari Jumat. Allaahumma shalli 'alaa Muhammad.

💾 Simpan · 📤 Bagikan, ajak keluarga bershalawat
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#shalawat #sholawat #shalawatnabi #allahummashalliala #dzikir #dzikirharian #amalanharian #jumat #sunnah #muslim #islam #reelsislami #cintarasul
"""


def cover(im):
    a = np.zeros((800, W, 4), np.uint8); a[..., :3] = (8, 26, 44)
    a[..., 3] = np.linspace(245, 0, 800)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 07", "sans", 32, WARM, weight=700, track=7), W / 2, 170)
    paste(im, text_img("Shalawat 10×", "sans", 120, CREAM, weight=700, shadow=6), W / 2, 330)
    paste(im, text_img("dibalas 100 shalawat dari Allah", "serif", 58, WARM, weight=600, shadow=6), W / 2, 450)
    paste(im, text_img("اللَّهُمَّ صَلِّ عَلَىٰ مُحَمَّدٍ", "ruqaa", 110, CREAM, shadow=8), W / 2, 640)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE - 0.5, cover, DUR)
