"""02 · Istighfar 100× sehari (HR. Muslim 2702). Gaya: langit malam berawan & hujan yang perlahan cerah."""
from common import *
from common import _fft_filter

NAME = "02_istighfar_100"
SILVER = (214, 222, 240); PALE = (170, 190, 230); WARM = (250, 226, 170)
AR = "أَسْتَغْفِرُ اللهَ"
AR_FULL = "أَسْتَغْفِرُ اللهَ وَأَتُوبُ إِلَيْهِ"
LA = "Astaghfirullaah"
LA_FULL = "Astaghfirullaaha wa atuubu ilaih"
ME = "Aku memohon ampun kepada Allah"
ME_FULL = "Aku memohon ampun kepada Allah dan bertaubat kepada-Nya"
T0, DT, N = 3.4, 1.4, 100
TE = T0 + N * DT
T_CLR = (TE + 0.2, TE + 4.2)
T_FAD = (T_CLR[1] + 0.1, T_CLR[1] + 6.8)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
MOON = (780, 420)

_c = {}
def assets():
    if _c: return _c
    _c["sky"] = vgrad(W, H, [(0, (6, 8, 22)), (0.45, (16, 20, 52)), (0.75, (40, 36, 78)), (1, (14, 12, 30))])
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    rng = np.random.default_rng(2)
    for _ in range(420):
        x, y = rng.random() * W, rng.random() ** 1.4 * 1500
        r = rng.random() ** 3 * 2.6 + 0.5
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(120 + 135 * rng.random())))
    for _ in range(14):   # bintang besar berkilau
        x, y = rng.random() * W, rng.random() * 1300
        st.alpha_composite(radial_glow(16, (200, 215, 255, 200), 3), (int(x - 16), int(y - 16)))
    _c["stars"] = st
    # bulan sabit
    R = 70; m = Image.new("L", (4 * R, 4 * R), 0); md = ImageDraw.Draw(m)
    md.ellipse((R, R, 3 * R, 3 * R), fill=255); md.ellipse((R + 42, R - 18, 3 * R + 42, 3 * R - 18), fill=0)
    moon = Image.new("RGBA", m.size, WARM + (0,)); moon.putalpha(m.filter(ImageFilter.GaussianBlur(1)))
    _c["moon"] = moon
    _c["moonglow"] = radial_glow(360, (190, 190, 255, 120), 2.2)
    # awan: dua lapis noise
    for k, (seed, sc, col) in enumerate([(5, 420, (52, 56, 80)), (9, 260, (78, 82, 108))]):
        nz = value_noise(W + 900, 1400, sc, 5, seed)
        a = np.clip((nz - 0.36) * 3.2, 0, 1) ** 1.2
        yv = np.clip((np.linspace(0, 1, 1400) - 0.4) / 0.6, 0, 1); a *= (1 - yv * yv * (3 - 2 * yv))[:, None]
        arr = np.zeros(a.shape + (4,), np.uint8)
        shade = (0.75 + 0.5 * (nz - 0.5))[..., None]
        arr[..., :3] = np.clip(np.array(col)[None, None, :] * shade, 0, 255)
        arr[..., 3] = (a * 255).astype(np.uint8)
        _c[f"cloud{k}"] = arr
    # siluet bukit + masjid
    sil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sil)
    xs = np.arange(0, W + 10, 10)
    far = [(x, 1560 + 40 * math.sin(x / 170) + 25 * math.sin(x / 61)) for x in xs]
    d.polygon(far + [(W, H), (0, H)], fill=(20, 18, 42, 255))
    near = [(x, 1660 + 30 * math.sin(x / 230 + 1) + 12 * math.sin(x / 47)) for x in xs]
    d.polygon(near + [(W, H), (0, H)], fill=(10, 9, 22, 255))
    mx, my = 150, 1650
    d.rectangle((mx - 110, my - 70, mx + 110, my + 10), fill=(10, 9, 22, 255))
    d.ellipse((mx - 75, my - 170, mx + 75, my - 30), fill=(10, 9, 22, 255))
    d.polygon([(mx, my - 215), (mx - 6, my - 165), (mx + 6, my - 165)], fill=(10, 9, 22, 255))
    d.rectangle((mx + 150, my - 260, mx + 172, my + 10), fill=(10, 9, 22, 255))
    d.polygon([(mx + 145, my - 260), (mx + 161, my - 300), (mx + 177, my - 260)], fill=(10, 9, 22, 255))
    for wx in (-60, 0, 60):
        d.rounded_rectangle((mx + wx - 10, my - 50, mx + wx + 10, my - 10), 8, fill=(255, 205, 120, 200))
    _c["sil"] = sil
    return _c


def progress(t):
    if t < T0: return 0.0, 0
    k = (t - T0) / DT
    n = min(N, int(k) + 1)
    p = min(1.0, k / N)
    back = ease(lin(t, T_OUT[1] - 0.1, DUR))   # kembali berawan untuk loop
    return p * (1 - back), n


def frame(t):
    A = assets()
    c = A["sky"].copy()
    p, n = progress(t)
    clear = ease(p)
    paste(c, A["moonglow"], *MOON, 0.25 + 0.75 * clear)
    paste(c, A["stars"], W / 2, H / 2, 0.25 + 0.75 * clear)
    paste(c, A["moon"], *MOON, 0.4 + 0.6 * clear)
    for k, sp in ((0, 9), (1, 16)):
        arr = A[f"cloud{k}"]
        off = int((t * sp) % 900)
        sub = arr[:, off:off + W].copy()
        cov = (1 - clear) ** 1.3 * (1.0 if k == 0 else 0.95)
        if cov > 0.01:
            sub[..., 3] = (sub[..., 3] * cov).astype(np.uint8)
            c.alpha_composite(Image.fromarray(sub), (0, 0))
    # hujan
    rain = (1 - clear) ** 1.5
    if rain > 0.02:
        d = ImageDraw.Draw(c)
        rng = np.random.default_rng(int(t * FPS))
        m = int(260 * rain)
        for _ in range(m):
            x, y = rng.random() * (W + 200) - 100, rng.random() * H
            d.line([(x, y), (x - 8, y + 46)], fill=(170, 185, 220, int(70 * rain + 20)), width=2)
    c.alpha_composite(A["sil"])

    card_intro(c, t, 2, "Istighfar 100× Sehari", "Seperti kebiasaan Rasulullah shallallahu ‘alaihi wa sallam setiap hari", SILVER, PALE, y=800)

    ha = window(t, T0 - 0.4, TE + 0.4, 0.4, 0.5)
    if ha > 0:
        hb = 0 if FLAGS["cover"] else 1
        paste(c, text_img(AR, "amiri", 112, (255, 255, 255), shadow=8), W / 2, 640, ha * hb)
        paste(c, text_img(LA, "serif", 48, WARM, weight=600, shadow=4), W / 2, 790, ha * hb)
        paste(c, text_img(ME, "sans", 28, SILVER, max_w=1020, weight=400, shadow=4), W / 2, 860, ha * hb * 0.85)
        k = (t - T0) / DT if t >= T0 else 0
        pop = 1 + 0.1 * (1 - ease_out(lin(k % 1, 0, 0.6))) if t >= T0 else 1
        paste(c, text_img(str(n), "sans", 170, (255, 255, 255), weight=300, shadow=10), W / 2, 1040, ha, pop)
        # grid 10x10
        d = ImageDraw.Draw(c)
        gx, gy, s = W / 2 - 4.5 * 34, 1190, 34
        for i in range(N):
            x, y = gx + (i % 10) * s, gy + (i // 10) * s
            on = i < n
            r = 7 if on else 4
            if on and i == n - 1 and t < TE:
                paste(c, radial_glow(22, WARM + (220,), 2), x, y, ha)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(WARM if on else (130, 140, 180)) + (int((230 if on else 110) * ha),))
    a = window(t, *T_CLR, 0.8, 0.6)
    if a > 0:
        paste(c, text_img("100", "sans", 170, (255, 255, 255), weight=300, shadow=10), W / 2, 760, a)
        paste(c, text_img("Semoga Allah mengampuni\ndan menerima taubat kita", "serif", 60, (255, 255, 255), weight=600, gap=1.1, shadow=8), W / 2, 960, a)
    card_text(c, t, *T_FAD, "“Wahai manusia, bertaubatlah kepada Allah, karena sesungguhnya aku bertaubat kepada-Nya dalam sehari seratus kali.”",
              "HR. MUSLIM NO. 2702", (255, 255, 255), WARM, y=800, size=56)
    card_outro(c, t, *T_OUT, (255, 255, 255), WARM)
    watermark(c)
    return c


def crickets(d, seed=4):
    n = int(d * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(seed); out = np.zeros(n, np.float32)
    for f0, rate, ph in ((4300, 2.1, 0), (4700, 1.7, 0.4)):
        chirp = (np.sin(2 * np.pi * 30 * t) > 0.2) * (np.sin(2 * np.pi * rate * t + ph * 6) > 0.6)
        out += np.sin(2 * np.pi * f0 * t) * _fft_filter(chirp.astype(np.float32), None, 300)
    return np.stack([out, np.roll(out, 900)], 1) / (np.abs(out).max() + 1e-9)


def audio():
    n = int(DUR * SR); tt = np.arange(n) / SR
    pr = np.clip((tt - T0) / (N * DT), 0, 1)
    pr = pr * (1 - np.clip((tt - (T_OUT[1] - 0.1)) / (DUR - T_OUT[1] + 0.1), 0, 1))
    rain = noise_bed(DUR, 1500, 9000, seed=2, lfo=0.1, depth=0.2) * 0.22 + noise_bed(DUR, 80, 500, seed=3, lfo=0.06) * 0.25
    x = rain * ((1 - pr) ** 1.5)[:, None]
    x += crickets(DUR) * 0.035 * (pr ** 2)[:, None]
    s = np.zeros_like(x); dr = sfx("drop")
    for i in range(N):
        place(s, dr, T0 + i * DT, 0.32 + 0.18 * (i / N), pan=0.3 * math.sin(i))
    place(s, sfx("sparkle"), T_CLR[0], 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.2)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.8, 0.25), np.zeros_like(x), [(T0 + i * DT + 0.06, 'astaghfirullah') for i in range(N)])))


CAPTION = f"""
Istighfar 100× Sehari 🌙
Seri Dzikir Harian #02

Bacaan di video (100×):
{AR}
{LA}
Artinya: "{ME}."

Lafaz lengkap yang juga bisa diamalkan:
{AR_FULL}
{LA_FULL}
Artinya: "{ME_FULL}."

✨ Dalilnya
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Wahai manusia, bertaubatlah kepada Allah, karena sesungguhnya aku bertaubat kepada-Nya dalam sehari seratus kali." (HR. Muslim no. 2702)

Beliau shallallahu 'alaihi wa sallam yang sudah dijamin ampunan saja beristighfar 100× sehari — apalagi kita 🤍
Bisa dicicil: pagi, siang, atau sebelum tidur. Hitung bareng video ini, biarkan awan di hati perlahan tersibak.

💾 Simpan · 📤 Bagikan ke yang kamu sayangi
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#istighfar #astaghfirullah #taubat #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #hijrah #pengingatdiri
"""


def cover(im):
    cover_overlay(im, (6, 8, 22), [
        ("DZIKIR HARIAN · 02", "sans", 32, PALE, 600, 200),
        ("Istighfar", "serif", 150, (255, 255, 255), 700, 360),
        ("100× Sehari", "sans", 78, WARM, 600, 505),
        ("Kebiasaan harian Rasulullah\nshallallahu ‘alaihi wa sallam", "sans", 32, SILVER, 500, 620)])
    paste(im, text_img(AR, "amiri", 100, (255, 255, 255), shadow=8), W / 2, 820)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, T0 + 38 * DT, cover, DUR)
