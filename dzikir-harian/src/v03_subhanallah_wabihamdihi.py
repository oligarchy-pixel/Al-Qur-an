"""03 · Subhanallahi wa bihamdihi 100× (HR. Bukhari 6405, Muslim 2691). Gaya: laut flat-vector, buih yang pecah."""
from common import *

NAME = "03_subhanallahi_wabihamdihi"
NAVY = (18, 48, 78); CORAL = (232, 110, 90); FOAM = (255, 255, 255)
AR = "سُبْحَانَ اللهِ وَبِحَمْدِهِ"
LA = "Subhaanallaahi wa bihamdih"
ME = "Mahasuci Allah dan dengan memuji-Nya"
T0, DT, N = 3.4, 1.58, 100
TE = T0 + N * DT
T_MSG = (TE + 0.2, TE + 3.8)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 6.6)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.5)
DUR = T_OUT[1] + 1.2
HZ = 1060
LAYERS = [(HZ + 30, (120, 200, 205), 14, 0.9, 260), (HZ + 150, (70, 170, 185), 20, 1.2, 300),
          (HZ + 300, (40, 140, 165), 26, 1.5, 340), (HZ + 470, (25, 110, 145), 32, 1.9, 380),
          (HZ + 650, (15, 80, 120), 40, 2.3, 420)]

rng = np.random.default_rng(12)
BUB = []   # (layer, x0, dy, r, count_idx)
for li in range(len(LAYERS)):
    for _ in range(60 + li * 30):
        BUB.append([li, rng.random() * (W + 200) - 100, rng.random() * 26 - 4, (2.5 + rng.random() * 6) * (0.7 + li * 0.18), 0])
order = rng.permutation(len(BUB))
for k, bi in enumerate(order):
    BUB[bi][4] = int(k * N / len(BUB))

_c = {}
def sky():
    if "sky" not in _c:
        im = vgrad(W, HZ + 60, [(0, (255, 214, 186)), (0.55, (250, 190, 170)), (0.85, (180, 220, 225)), (1, (160, 215, 220))])
        sun = radial_glow(420, (255, 240, 210, 200), 1.6)
        im.alpha_composite(sun, (W // 2 - 420, HZ - 420))
        d = ImageDraw.Draw(im)
        d.ellipse((W / 2 - 120, HZ - 150, W / 2 + 120, HZ + 90), fill=(255, 236, 200, 255))
        for cx, cy, s in ((180, 760, 1.0), (880, 650, 0.8), (640, 860, 0.6)):   # awan flat
            for dx, dy, r in ((0, 0, 50), (50, -20, 60), (110, 0, 45), (55, 15, 50)):
                d.ellipse((cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s), fill=(255, 245, 238, 255))
        _c["sky"] = im
    return _c["sky"]


def crest(li, x, t):
    y0, col, amp, sp, wl = LAYERS[li]
    return y0 + amp * math.sin(x / wl * 2 * math.pi + t * sp + li) + amp * 0.4 * math.sin(x / (wl * 0.43) * 2 * math.pi - t * sp * 1.3)


def cur_count(t):
    if t < T0: return 0.0
    return min(float(N), (t - T0) / DT)


def frame(t):
    c = Image.new("RGBA", (W, H), (15, 80, 120, 255))
    c.alpha_composite(sky())
    d = ImageDraw.Draw(c, "RGBA")
    k = cur_count(t)
    back = ease(lin(t, T_OUT[1] - 0.1, DUR))
    xs = np.arange(-20, W + 40, 18)
    for li, (y0, col, amp, sp, wl) in enumerate(LAYERS):
        pts = [(x, crest(li, x, t)) for x in xs]
        d.polygon(pts + [(W + 40, H), (-20, H)], fill=col + (255,))
        # garis kilau
        d.line(pts, fill=mix(col, (255, 255, 255), 0.35) + (160,), width=3)
        for b in BUB:
            if b[0] != li: continue
            ci = b[4]
            x = (b[1] + t * 18 * (li + 1)) % (W + 200) - 100
            y = crest(li, x, t) + b[2]
            r = b[3]
            if k >= ci + 1 and back < 0.5:
                pa = lin(k, ci + 1, ci + 1.6)
                if pa >= 1: continue
                r *= 1 + 1.2 * pa; a = (1 - pa)
                d.ellipse((x - r, y - r, x + r, y + r), outline=FOAM + (int(220 * a),), width=2)
            else:
                d.ellipse((x - r, y - r, x + r, y + r), fill=FOAM + (235,))
    # kilau matahari di air saat laut sudah tenang
    calm = ease(lin(k, 60, 100)) * (1 - back)
    if calm > 0:
        rr = np.random.default_rng(int(t * 8))
        for _ in range(40):
            x = W / 2 + rr.normal() * 140; y = HZ + 40 + rr.random() * 600
            w_ = 10 + rr.random() * 30
            d.line([(x - w_, y), (x + w_, y)], fill=(255, 240, 200, int(200 * calm * rr.random())), width=3)

    card_intro(c, t, 3, "Subhanallahi wa Bihamdihi", "100× sehari", NAVY, CORAL, y=560)

    ha = window(t, T0 - 0.4, TE + 0.4, 0.4, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        hb = 1
        paste(c, text_img(AR, "amiri_b", 120, NAVY), W / 2, 290, ha * hb)
        paste(c, text_img(LA, "serif", 50, CORAL, weight=700), W / 2, 440, ha * hb)
        paste(c, text_img(ME, "sans", 30, NAVY, weight=500), W / 2, 500, ha * hb * 0.85)
        n = min(N, int(k) + 1) if t >= T0 else 0
        cx, cy, R = W / 2, 720, 120
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=NAVY + (int(50 * ha),), width=8)
        if n:
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * min(1, k / N), fill=CORAL + (int(255 * ha),), width=8)
        pop = 1 + 0.1 * (1 - ease_out(lin(k % 1, 0, 0.6))) if t >= T0 else 1
        paste(c, text_img(str(n), "sans", 110, NAVY, weight=600), cx, cy - 6, ha, pop)
        paste(c, text_img("dari 100", "sans", 24, NAVY, weight=500, track=2), cx, cy + 66, ha * 0.7)
    a = window(t, *T_MSG, 0.7, 0.6)
    if a > 0:
        paste(c, text_img("…diampuni kesalahannya\nwalaupun sebanyak\nbuih di lautan", "serif", 76, NAVY, weight=700, gap=1.05), W / 2, 560, a, 0.97 + 0.03 * ease_out(lin(t, T_MSG[0], T_MSG[0] + 1)))
    card_text(c, t, *T_FAD, "“Barang siapa mengucapkan subhanallahi wa bihamdihi seratus kali dalam sehari, dihapuskan kesalahan-kesalahannya walaupun seperti buih di lautan.”",
              "HR. BUKHARI 6405 · MUSLIM 2691", NAVY, CORAL, y=600, size=52)
    card_outro(c, t, *T_OUT, NAVY, CORAL)
    watermark(c, col=(255, 255, 255))
    return c


def audio():
    x = ocean(DUR, period=6.5) * 0.35 + noise_bed(DUR, 2000, 8000, seed=8, lfo=0.15) * 0.04
    s = np.zeros_like(x); p = sfx("pop")
    for i in range(N):
        place(s, p, T0 + i * DT, 0.3, pan=0.4 * math.sin(i * 1.7))
    place(s, sfx("sparkle"), T_MSG[0], 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.2)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.2, 0.18), np.zeros_like(x), [(T0 + i * DT + 0.05, 'subhanallahiwabihamdihi_fast') for i in range(N)])))


CAPTION = f"""
Subhanallahi wa Bihamdihi 100× Sehari 🌊
Seri Dzikir Harian #03

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa mengucapkan subhanallahi wa bihamdihi seratus kali dalam sehari, dihapuskan kesalahan-kesalahannya walaupun seperti buih di lautan." (HR. Bukhari no. 6405 & Muslim no. 2691)

Bayangkan dosa sebanyak buih di laut… lalu satu per satu pecah dan hilang 🤍
Kalimatnya ringan di lisan — hanya sekitar 2 menit untuk 100 kali.

💾 Simpan · 📤 Bagikan, jadi amal jariyah
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#subhanallah #subhanallahiwabihamdihi #dzikir #dzikirharian #amalanharian #tasbih #sunnah #muslim #islam #reelsislami #pengingatdiri #kajianislam
"""


def cover(im):
    a = np.zeros((760, W, 4), np.uint8); a[..., :3] = (255, 226, 205)
    a[..., 3] = np.linspace(235, 0, 760)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 03", "sans", 32, CORAL, weight=700, track=7), W / 2, 190)
    paste(im, text_img(AR, "amiri_b", 130, NAVY), W / 2, 360)
    paste(im, text_img("100× Sehari", "sans", 80, NAVY, weight=700), W / 2, 540)
    paste(im, text_img("Dosa sebanyak buih di lautan pun diampuni", "serif", 46, NAVY, max_w=860, weight=600), W / 2, 650)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, T0 + 22 * DT, cover, DUR)
