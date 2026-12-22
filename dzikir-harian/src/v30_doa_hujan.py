"""30 · Doa ketika hujan & setelah hujan (HR. Bukhari 1032; Bukhari 846, Muslim 71). Gaya: tetes hujan di kaca jendela, bokeh, lalu cerah berpelangi."""
from common import *
from common import _fft_filter

NAME = "30_doa_ketika_hujan"
WHITE = (250, 250, 248); SKY = (170, 220, 240); GOLD = (250, 210, 120)
PH1 = ("اللَّهُمَّ صَيِّبًا نَافِعًا", "Allaahumma shayyiban naafi‘aa", "Ya Allah, (jadikanlah) hujan ini hujan yang bermanfaat", 96)
PH2 = ("مُطِرْنَا بِفَضْلِ اللهِ وَرَحْمَتِهِ", "Muthirnaa bifadhlillaahi wa rahmatih", "Kami diberi hujan karena karunia Allah dan rahmat-Nya", 88)
SEQ1, t1 = seq(["hujan1", "hujan1"], 6.0, 2.4)
T_CLEAR = (t1 + 0.2, t1 + 4.2)
SEQ2, t2 = seq(["hujan2", "hujan2"], T_CLEAR[1] + 0.2, 2.4)
T_F1 = (t2 + 0.3, t2 + 7.0)
T_F2 = (T_F1[1] + 0.1, T_F1[1] + 8.4)
T_OUT = (T_F2[1] + 0.1, T_F2[1] + 4.8)
DUR = T_OUT[1] + 1.3


def clear_k(t):
    return 0.0 if FLAGS["cover"] else ease(lin(t, *T_CLEAR))


def bokeh(seed, cols, n, rmin, rmax, base):
    rng = np.random.default_rng(seed)
    im = base.copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y = rng.uniform(-50, W + 50), rng.uniform(-50, H + 50)
        r = rng.uniform(rmin, rmax); col = cols[rng.integers(len(cols))]
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(rng.uniform(40, 120)),))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    return im.filter(ImageFilter.GaussianBlur(6))


def drop_sprite(r, S=4):
    s = int(r * 2 + 4) * S
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    c = s / 2
    d = np.sqrt((xx - c) ** 2 + ((yy - c) * 1.1) ** 2) / (r * S)
    a = np.clip((1 - d) * r * S / 3, 0, 1)
    arr = np.zeros((s, s, 4), np.float32)
    shade = np.clip(0.25 + 0.75 * ((yy - c) / (r * S) * 0.5 + 0.5), 0, 1)   # bawah lebih terang (refraksi)
    arr[..., :3] = 255 * shade[..., None]
    rim = np.clip((d - 0.75) / 0.25, 0, 1)
    arr[..., :3] *= (1 - 0.65 * rim[..., None])
    arr[..., 3] = a * (0.35 + 0.45 * rim) * 255
    hi = np.exp(-(((xx - c + r * S * 0.35) ** 2 + (yy - c + r * S * 0.4) ** 2) / (r * S * 0.18) ** 2))
    arr[..., :3] = np.maximum(arr[..., :3], 255 * hi[..., None])
    arr[..., 3] = np.maximum(arr[..., 3], 230 * hi * a)
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    return im.resize((s // S, s // S), Image.LANCZOS)


_c = {}
def assets():
    if _c: return _c
    rainy = vgrad(W, H, [(0, (40, 56, 72)), (0.6, (60, 80, 96)), (1, (30, 42, 54))])
    _c["rain_bg"] = bokeh(30, [(255, 200, 120), (120, 170, 220), (220, 230, 240), (255, 150, 90)], 70, 20, 70, rainy)
    sunny = vgrad(W, H, [(0, (120, 180, 220)), (0.5, (190, 220, 200)), (1, (90, 150, 90))])
    _c["sun_bg"] = bokeh(31, [(255, 240, 180), (180, 230, 140), (255, 255, 230), (120, 200, 120)], 40, 18, 55, sunny)
    rng = np.random.default_rng(3)
    sprites = [drop_sprite(r) for r in (4, 6, 8, 11, 15)]
    _c["sprites"] = sprites
    for key, n in (("drops_dense", 520), ("drops_sparse", 120)):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for _ in range(n):
            sp = sprites[min(4, int(rng.exponential(0.9)))]
            lay.alpha_composite(sp, (int(rng.uniform(0, W - sp.width)), int(rng.uniform(0, H - sp.height))))
        _c[key] = lay
    _c["run"] = [(rng.uniform(40, W - 40), rng.uniform(0, 1), rng.uniform(0.06, 0.14), rng.integers(2, 5)) for _ in range(16)]
    # pelangi
    S = 2
    rb = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(rb)
    cols = [(255, 80, 80), (255, 160, 60), (255, 230, 90), (110, 210, 110), (90, 160, 255), (150, 110, 230)]
    for k, col in enumerate(cols):
        r = 760 - k * 26
        d.arc(((W / 2 - r) * S, (1500 - r) * S, (W / 2 + r) * S, (1500 + r) * S), 180, 360, fill=col + (120,), width=26 * S)
    _c["rainbow"] = rb.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
    # rintik di luar (garis miring)
    _c["streaks"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 90), rng.uniform(1.4, 2.2)) for _ in range(140)]
    return _c


def frame(t):
    A = assets()
    k = clear_k(t)
    c = Image.blend(A["rain_bg"], A["sun_bg"], k) if 0 < k < 1 else (A["sun_bg"] if k >= 1 else A["rain_bg"]).copy()
    if k >= 1 or k <= 0: c = c.copy()
    # hujan di luar
    if k < 1:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for x, y, L, sp in A["streaks"]:
            yy = (y + t * 900 * sp) % (H + 200) - 100
            xx = x - (yy - y) * 0.12
            d.line([(xx, yy), (xx - L * 0.12, yy + L)], fill=(220, 230, 240, int(70 * (1 - k))), width=2)
        c.alpha_composite(lay)
    if k > 0:
        c.alpha_composite(fade(A["rainbow"], k * 0.85))
        paste(c, radial_glow(420, (255, 246, 210, 150), 1.5), W - 160, 220, k)
    # tetes di kaca
    if k < 1: c.alpha_composite(fade(A["drops_dense"], 1 - k))
    c.alpha_composite(fade(A["drops_sparse"], 0.8))
    # tetes yang mengalir
    rn = 1 - k
    if rn > 0.02:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i, (x, ph, sp, sz) in enumerate(A["run"]):
            u = (ph + t * sp) % 1.0
            y = -40 + u * (H + 80)
            xx = x + 10 * math.sin(u * 9 + i)
            d.line([(x + 10 * math.sin((u - 0.1 * j / 6) * 9 + i), y - j * 22) for j in range(7)], fill=(255, 255, 255, int(60 * rn)), width=4)
            lay.alpha_composite(fade(A["sprites"][sz], rn), (int(xx - A["sprites"][sz].width / 2), int(y - A["sprites"][sz].height / 2)))
        c.alpha_composite(lay)
    # pita gelap di belakang teks
    band = np.zeros((900, W, 4), np.uint8)
    yy = np.linspace(-1, 1, 900)
    band[..., :3] = (16, 24, 32); band[..., 3] = (np.clip(1 - np.abs(yy) ** 2.2, 0, 1) * 150)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(band), (0, 520))

    card_intro(c, t, 30, "Doa Ketika Hujan", "Saat hujan turun & setelah reda", WHITE, GOLD, y=960)
    if not FLAGS["cover"]:
        a = window(t, SEQ1[0][0] - 0.8, t1 + 0.2, 0.5, 0.5)
        paste(c, text_img("SAAT HUJAN TURUN", "sans", 36, SKY, weight=700, track=8, shadow=4), W / 2, 640, a)
        a = window(t, SEQ2[0][0] - 1.0, t2 + 0.2, 0.5, 0.5)
        paste(c, text_img("SETELAH HUJAN", "sans", 36, GOLD, weight=700, track=8, shadow=4), W / 2, 640, a)
        show_seq(c, t, SEQ1, [PH1, PH1], 880, WHITE, SKY, t1 + 0.2, shadow=5)
        show_seq(c, t, SEQ2, [PH2, PH2], 880, WHITE, GOLD, t2 + 0.2, shadow=5)
        for SQ, col in ((SEQ1, SKY), (SEQ2, GOLD)):
            paste(c, text_img("Ulangi bersama", "hand", 46, col, shadow=3), W / 2, 740, window(t, SQ[1][0] - 0.3, SQ[1][1] + 1.0, 0.4, 0.4))
    for T_, quote, src, says in ((T_F1, "Apabila Rasulullah shallallahu ‘alaihi wa sallam melihat hujan, beliau mengucapkan: “Allaahumma shayyiban naafi‘aa.”", "HR. BUKHARI NO. 1032", "Aisyah radhiyallahu ‘anha berkata:"),
                                 (T_F2, "Allah berfirman (dalam hadits qudsi): “… Adapun orang yang mengatakan: ‘Muthirnaa bifadhlillaahi wa rahmatih’, maka ia beriman kepada-Ku dan kufur terhadap (pengaruh) bintang-bintang.”", "HR. BUKHARI NO. 846 · MUSLIM NO. 71", "Rasulullah shallallahu ‘alaihi wa sallam bersabda:")):
        dark_panel(c, window(t, *T_, 0.7, 0.6), (60, 420, W - 60, 1400), (16, 26, 34), 225)
        card_text(c, t, *T_, quote, src, WHITE, GOLD, y=930, size=44, label="DALIL", says=says)
    card_outro(c, t, *T_OUT, WHITE, GOLD, dy=60)
    watermark(c)
    return c


def audio():
    tt = np.arange(int(DUR * SR)) / SR
    kc = np.clip((tt - T_CLEAR[0]) / (T_CLEAR[1] - T_CLEAR[0]), 0, 1)
    rain = noise_bed(DUR, 400, 9000, seed=301, lfo=0.15, depth=0.25) * 0.07
    rain *= (1 - 0.92 * kc)[:, None]
    x = rain + noise_bed(DUR, 60, 300, seed=302, lfo=0.05, depth=0.3) * 0.02
    s = np.zeros_like(x)
    rng = np.random.default_rng(30)
    for j in range(120):        # tetes mengenai kaca
        t0 = rng.uniform(0, T_CLEAR[1])
        place(s, sfx("drop", j), t0, 0.03 * (1 - kc[int(t0 * SR)]), pan=rng.uniform(-0.8, 0.8))
    m = int(4 * SR); u = np.arange(m) / SR
    th = np.sin(2 * np.pi * 40 * u) * np.exp(-u / 1.2) * _fft_filter(rng.standard_normal(m), 30, 300) * 2   # guruh jauh
    th = th / (np.abs(th).max() + 1e-9)
    place(s, np.stack([th, th], 1).astype(np.float32), 1.2, 0.25)
    t0 = T_CLEAR[1]
    while t0 < DUR - 3:      # burung setelah hujan
        mm = int(0.17 * SR); uu = np.arange(mm) / SR
        f = 2700 + 1300 * np.sin(np.pi * uu / uu[-1]) + rng.uniform(-300, 300)
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) ** 2
        place(s, np.stack([ch, ch], 1).astype(np.float32), t0, 0.06, pan=rng.uniform(-0.7, 0.7)); t0 += rng.uniform(1.5, 3.4)
    place(s, sfx("sparkle", 5), T_CLEAR[1] - 0.8, 0.25)
    ev = [(st, nm) for st, e, nm in SEQ1 + SEQ2]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.8, duck=0.55)))


CAPTION = f"""
Doa Ketika Hujan & Setelah Hujan 🌧️🌈
Seri Dzikir Harian #30

Saat hujan turun:
{PH1[0]}
{PH1[1]}
Artinya: "{PH1[2]}."

Setelah hujan:
{PH2[0]}
{PH2[1]}
Artinya: "{PH2[2]}."

📖 Dalil
Aisyah radhiyallahu 'anha berkata: Apabila Rasulullah shallallahu 'alaihi wa sallam melihat hujan, beliau mengucapkan: "Allaahumma shayyiban naafi'aa." (HR. Bukhari no. 1032)

Dalam hadits qudsi, Allah berfirman: "…Adapun orang yang mengatakan: 'Muthirnaa bifadhlillaahi wa rahmatih', maka ia beriman kepada-Ku dan kufur terhadap (pengaruh) bintang-bintang." (HR. Bukhari no. 846, Muslim no. 71)

Hujan adalah rahmat. Sambut dengan doa, bukan keluhan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doahujan #doaketikahujan #hujan #musimhujan #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 30", "sans", 32, GOLD, weight=700, track=7, shadow=4), W / 2, 180)
    paste(im, text_img("Doa Ketika Hujan", "serif", 110, WHITE, weight=600, shadow=8), W / 2, 310)
    paste(im, text_img("اللَّهُمَّ صَيِّبًا نَافِعًا", "amiri_b", 110, WHITE, shadow=8), W / 2, 880)
    paste(im, text_img("Allaahumma shayyiban naafi‘aa", "serif", 54, SKY, weight=700, shadow=4), W / 2, 1030)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
