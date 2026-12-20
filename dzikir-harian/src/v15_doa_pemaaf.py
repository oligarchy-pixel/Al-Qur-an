"""15 · Allahumma innaka ‘afuwwun (HR. Tirmidzi 3513). Gaya: cat air: tiap doa membasuh satu noda tinta hingga lukisan malam bersih."""
from common import *

NAME = "15_allahumma_innaka_afuwwun"
CREAM = (252, 246, 232); GOLD = (240, 206, 130); INK = (40, 36, 70)
AR = "اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي"
LA = "Allaahumma innaka ‘afuwwun tuhibbul ‘afwa fa‘fu ‘annii"
ME = "Ya Allah, sesungguhnya Engkau Maha Pemaaf, Engkau mencintai pemaafan, maka maafkanlah aku"
T0, DT, N = 4.6, 4.25, 33
TE = T0 + N * DT
T_FAD = (TE + 0.3, TE + 10.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
WASH = 2.6

rng = np.random.default_rng(15)
BLOTS = []
for i in range(N):
    BLOTS.append((rng.uniform(140, W - 140), rng.uniform(640, 1680), int(rng.uniform(150, 280)), int(rng.integers(1e6))))
ORDER = list(rng.permutation(N))   # urutan noda dibasuh


def blot_sprite(sz, seed, col=(36, 30, 58)):
    n = value_noise(sz, sz, sz / 2.2, 3, seed=seed)
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    r = np.hypot(xx - sz / 2, yy - sz / 2) / (sz / 2)
    f = n * 0.9 + (1 - r) * 0.9
    m = (f > 0.85).astype(np.float32)
    mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))
    m = np.asarray(mi, np.float32) / 255
    bl = np.asarray(mi.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    edge = np.clip(m - bl, 0, 1)
    gran = value_noise(sz, sz, 6, 2, seed=seed + 1)
    a = np.clip(m * (0.3 + 0.25 * gran) + edge * 2.2, 0, 0.85)
    arr = np.zeros((sz, sz, 4), np.uint8)
    arr[..., :3] = col; arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr)


_c = {}
def assets():
    if _c: return _c
    # lukisan malam cat air
    base = vgrad(W, H, [(0, (28, 40, 84)), (0.4, (52, 78, 128)), (0.75, (110, 104, 150)), (1, (176, 140, 160))])
    arr = np.asarray(base, np.float32)
    wash = value_noise(W, H, 260, 4, seed=3)
    arr[..., :3] *= (0.82 + 0.36 * wash)[..., None]
    paper = value_noise(W, H, 5, 2, seed=9)
    arr[..., :3] *= (0.93 + 0.1 * paper)[..., None]
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA") if False else None
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = np.random.default_rng(4)
    for _ in range(140):
        x, y, s = r.random() * W, r.random() ** 1.6 * 1300, r.random() * 2.6 + 0.8
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 250, 230, int(90 + 140 * r.random())))
    im.alpha_composite(lay)
    # bulan sabit
    mx, my, mr = 760, 760, 110
    im.alpha_composite(radial_glow(330, (255, 236, 190, 110), 1.8), (mx - 330, my - 330))
    moon = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(moon)
    dm.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=255)
    dm.ellipse((mx - mr + 52, my - mr - 26, mx + mr + 52, my + mr - 26), fill=0)
    moon = moon.filter(ImageFilter.GaussianBlur(1.5))
    im.paste(Image.new("RGBA", (W, H), (250, 236, 196, 255)), (0, 0), moon)
    # bukit berlapis cat air
    for k, (col, base_y, amp, sd) in enumerate([((70, 66, 112), 1500, 70, 1), ((48, 46, 86), 1620, 60, 2), ((30, 28, 58), 1740, 50, 3)]):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        xs = np.arange(0, W + 20, 20)
        ys = base_y - amp * np.sin(xs / 210 + sd * 1.7) - 30 * np.sin(xs / 75 + sd)
        d.polygon([(x, y) for x, y in zip(xs, ys)] + [(W, H), (0, H)], fill=col + (230,))
        lay = lay.filter(ImageFilter.GaussianBlur(1.2))
        im.alpha_composite(lay)
    # siluet masjid kecil di bukit
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    c0 = (24, 22, 46, 255)
    d.rectangle((250, 1590, 420, 1700), fill=c0); d.ellipse((275, 1520, 395, 1630), fill=c0)
    d.rectangle((452, 1480, 470, 1700), fill=c0); d.polygon([(446, 1480), (461, 1430), (476, 1480)], fill=c0)
    for x in (300, 335, 370):
        d.rounded_rectangle((x - 6, 1630, x + 6, 1660), 6, fill=(255, 214, 140, 255))
    im.alpha_composite(lay)
    _c["scene"] = im
    _c["blots"] = [blot_sprite(sz, sd) for _, _, sz, sd in BLOTS]
    _c["ring"] = None
    return _c


def wash_state(i, t):
    """0 = noda utuh, 1 = sudah dibasuh"""
    if FLAGS["cover"]: return 1.0
    k = ORDER.index(i)
    s = T0 + k * DT + 0.3
    return ease(lin(t, s, s + WASH))


def frame(t):
    A = assets()
    c = A["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i, (x, y, sz, sd) in enumerate(BLOTS):
        w = wash_state(i, t)
        if w >= 0.999: continue
        sp = A["blots"][i]
        if w > 0.01:
            sp = sp.filter(ImageFilter.GaussianBlur(1 + 6 * w))
            # cincin air yang menyebar
            rr = sz * (0.3 + 0.6 * ease_out(w))
            dl.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(70 * (1 - w))), width=3)
        paste(c, sp, x, y, (1 - w) ** 1.3, 1 + 0.18 * w)
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))

    card_intro(c, t, 15, "Doa Memohon Maaf", "Doa yang diajarkan untuk malam Lailatul Qadar", CREAM, GOLD, y=360)
    ha = window(t, T0 - 0.5, TE + 0.4, 0.5, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        paste(c, text_img(AR, "amiri_b", 74, CREAM, max_w=980, gap=1.5, shadow=6), W / 2, 250, ha)
        paste(c, text_img(LA, "serif", 38, GOLD, max_w=980, weight=700, shadow=4), W / 2, 395, ha)
        paste(c, text_img(ME, "sans", 29, CREAM, max_w=900, weight=400, shadow=4), W / 2, 475, ha * 0.9)
        n = 0 if t < T0 else min(N, int((t - T0) / DT) + 1)
        k = (t - T0) / DT if t >= T0 else 0
        pop = 1 + 0.12 * (1 - ease_out(lin(k % 1, 0, 0.35))) if t >= T0 else 1
        paste(c, text_img(f"{n}", "sans", 84, CREAM, weight=600, shadow=6), W / 2, 1715, ha, pop)
        paste(c, text_img("DARI 33", "sans", 24, GOLD, weight=600, track=4), W / 2, 1785, ha * 0.85)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((70, 280, W - 70, 790), 36, fill=(20, 22, 48, int(200 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Ucapkanlah: Allahumma innaka ‘afuwwun tuhibbul ‘afwa fa‘fu ‘annii.”",
              "HR. TIRMIDZI NO. 3513 · IBNU MAJAH NO. 3850", CREAM, GOLD, y=560, size=54, label="DALIL",
              says="Ditanya ‘Aisyah tentang doa malam Lailatul Qadar,\nRasulullah shallallahu ‘alaihi wa sallam menjawab:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-390)
    watermark(c)
    return c


def audio():
    from v02_istighfar_100 import crickets
    x = noise_bed(DUR, 150, 1200, seed=151, lfo=0.06, depth=0.3) * 0.035 + crickets(DUR) * 0.035
    s = np.zeros_like(x)
    for k in range(N):
        place(s, sfx("drop", k), T0 + k * DT + 0.3, 0.3, pan=(BLOTS[ORDER[k]][0] / W - 0.5) * 0.6)
        place(s, sfx("sparkle", k), T0 + k * DT + 1.4, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 2.0, 0.28), np.zeros_like(x), [(T0 + k * DT + 0.1, "afuww") for k in range(N)])))


CAPTION = f"""
Allahumma Innaka ‘Afuwwun — Doa Memohon Maaf 🌙
Seri Dzikir Harian #15

{AR}
{LA}
Artinya: "{ME}."

✨ Dalil
‘Aisyah radhiyallahu ‘anha bertanya: "Wahai Rasulullah, bagaimana pendapatmu jika aku mengetahui malam Lailatul Qadar, apa yang harus aku ucapkan?" Rasulullah shallallahu 'alaihi wa sallam menjawab: "Ucapkanlah: Allahumma innaka ‘afuwwun tuhibbul ‘afwa fa‘fu ‘annii." (HR. Tirmidzi no. 3513, Ibnu Majah no. 3850)

Al-‘Afuww: Yang menghapus dosa hingga tak tersisa bekasnya. Perbanyak terutama di sepuluh malam terakhir Ramadhan, dan boleh dibaca kapan saja 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#allahummainnakaafuwwun #lailatulqadar #doamohonampun #ramadhan #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((700, W, 4), np.uint8); a[..., :3] = (22, 30, 64)
    a[..., 3] = np.linspace(240, 0, 700)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 15", "sans", 32, GOLD, weight=700, track=7), W / 2, 140)
    paste(im, text_img("Doa Memohon Maaf", "serif", 106, CREAM, weight=600, shadow=6), W / 2, 260)
    paste(im, text_img("doa malam Lailatul Qadar", "sans", 40, GOLD, weight=500), W / 2, 370)
    paste(im, text_img(AR, "amiri_b", 64, CREAM, max_w=1000, shadow=6), W / 2, 500)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE, cover, DUR)
