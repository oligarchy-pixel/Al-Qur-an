"""160 · Dzikir pulang dari safar "Aayibuuna taa-ibuuna 'aabiduuna lirabbinaa haamiduun" (HR. Muslim no. 1342). Gaya: rel kereta mainan kayu dilihat dari atas — kereta kayu warna-warni menempuh rel berkelok melewati padang & jembatan, pulang hingga tiba di stasiun rumah dekat masjid."""
from common import *

NAME = "160_dzikir_pulang_safar_aayibuuna"
INK = (60, 40, 24); ACC = (190, 70, 40); BG = (226, 214, 180)
PH = [("آيِبُونَ تَائِبُونَ", "Aayibuuna taa-ibuun", "Kami kembali, kami bertaubat", 120),
      ("عَابِدُونَ لِرَبِّنَا حَامِدُونَ", "‘aabiduuna lirabbinaa haamiduun", "kami beribadah dan kepada Rabb kami kami memuji", 108)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CTRL = [(150, 790), (420, 800), (880, 830), (930, 1000), (640, 1080), (220, 1110), (150, 1290), (420, 1380), (860, 1400), (920, 1560), (700, 1660), (420, 1680)]


def catmull(pts, n=40):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, (P[i - 1], P[i], P[i + 1], P[i + 2]))
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(np.array(pts[-1], float))
    return np.array(out)


_c = {}
def assets():
    if _c: return _c
    path = catmull(CTRL)
    seg = np.hypot(*np.diff(path, axis=0).T); cum = np.concatenate([[0], np.cumsum(seg)])
    _c["path"], _c["cum"] = path, cum
    rng = np.random.default_rng(160)
    bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    arr = np.zeros((H, W, 3), np.float32)
    n = value_noise(W // 4, H // 4, 10, 3, 1601)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    arr[:] = np.array((150, 190, 110)) * (0.85 + 0.3 * n[..., None])
    top = np.linspace(0, 1, H)[:, None, None]
    sky = np.array((236, 226, 196))
    m = np.clip((760 - np.arange(H)) / 60, 0, 1)[:, None, None]
    arr = arr * (1 - m) + sky * m
    bg = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # sungai + jembatan
    river = [(0, 1200), (300, 1220), (600, 1190), (W, 1230)]
    d.line(river, fill=(90, 150, 200), width=60, joint="curve")
    # pohon mainan (kerucut dan bola dilihat dari atas)
    for k in range(26):
        x, y = rng.uniform(40, W - 40), rng.uniform(800, 1760)
        if np.min(np.hypot(path[:, 0] - x, path[:, 1] - y)) < 80: continue
        r = rng.uniform(22, 36)
        d.ellipse((x - r + 6, y - r + 8, x + r + 6, y + r + 8), fill=(80, 110, 60))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(60 + int(rng.integers(0, 40)), 130 + int(rng.integers(0, 40)), 60), outline=(40, 90, 40), width=3)
        d.ellipse((x - r * 0.4 - 4, y - r * 0.4 - 4, x - r * 0.4 + 6, y - r * 0.4 + 6), fill=(150, 200, 120))
    # rel kayu
    pts = [tuple(p) for p in path]
    d.line(pts, fill=(120, 80, 40), width=74, joint="curve")
    d.line(pts, fill=(214, 168, 110), width=66, joint="curve")
    for off in (-16, 16):
        nrm = np.gradient(path, axis=0); nrm = np.stack([-nrm[:, 1], nrm[:, 0]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-6
        g = path + nrm * off
        d.line([tuple(p) for p in g], fill=(160, 112, 62), width=7, joint="curve")
    # sambungan potongan rel
    for k in range(0, len(cum)):
        pass
    step = 150
    for L in np.arange(step, cum[-1], step):
        i = np.searchsorted(cum, L); p = path[i]; tv = path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]; tv /= np.linalg.norm(tv) + 1e-6
        nv = np.array([-tv[1], tv[0]])
        d.line([tuple(p + nv * 33), tuple(p - nv * 33)], fill=(150, 100, 52), width=3)
    # jembatan di persilangan sungai
    for i in range(len(path)):
        if abs(path[i][1] - (1200 + 15 * math.sin(path[i][0] / 200))) < 6:
            p = path[i]
            d.rectangle((p[0] - 46, p[1] - 44, p[0] + 46, p[1] + 44), outline=(110, 70, 36), width=6)
            break
    # stasiun asal & rumah + masjid
    d.rounded_rectangle((60, 740, 220, 770), 6, fill=(170, 120, 80))
    d.text((140, 724), "KOTA RANTAU", font=font("sans", 22, 700), fill=INK, anchor="mm")
    hx, hy = 470, 1690
    d.rounded_rectangle((hx - 150, hy + 30, hx + 60, hy + 70), 8, fill=(180, 60, 50))
    d.text((hx - 45, hy + 50), "RUMAH", font=font("sans", 24, 800), fill=(255, 240, 220), anchor="mm")
    mx, my = 140, 1600
    d.ellipse((mx - 50, my - 50, mx + 50, my + 50), fill=(240, 220, 150), outline=(150, 120, 60), width=4)
    d.ellipse((mx - 26, my - 26, mx + 26, my + 26), fill=(80, 160, 140))
    d.ellipse((mx + 60, my - 70, mx + 80, my - 50), fill=(240, 220, 150), outline=(150, 120, 60), width=3)
    _c["bg"] = bg
    # gerbong
    cars = []
    for col in ((200, 60, 50), (50, 110, 190), (240, 180, 50), (70, 150, 90)):
        im = Image.new("RGBA", (120, 74), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
        g.rounded_rectangle((6, 10, 114, 64), 12, fill=(0, 0, 0, 70))
        g.rounded_rectangle((2, 4, 110, 58), 12, fill=col + (255,), outline=tuple(int(v * 0.6) for v in col) + (255,), width=4)
        g.rounded_rectangle((20, 16, 92, 46), 8, fill=tuple(min(255, int(v * 1.25)) for v in col) + (255,))
        cars.append(im)
    loco = cars[0].copy(); g = ImageDraw.Draw(loco)
    g.ellipse((70, 18, 96, 44), fill=(40, 40, 40, 255)); g.ellipse((76, 24, 90, 38), fill=(90, 90, 90, 255))
    cars[0] = loco
    _c["cars"] = cars
    return _c


def prog(t):
    if FLAGS["cover"]: return 0.62
    e = SEQ[-1][1]
    return ease(clamp((t - SEQ[0][0] + 0.2) / (e - SEQ[0][0] + 0.8)))


def at(L):
    A = _c; cum, path = A["cum"], A["path"]
    L = clamp(L, 0, cum[-1]); i = min(np.searchsorted(cum, L), len(path) - 1)
    j = max(i - 1, 0)
    f = (L - cum[j]) / (cum[i] - cum[j] + 1e-6)
    p = path[j] + (path[i] - path[j]) * f
    tv = path[min(i + 2, len(path) - 1)] - path[max(j - 2, 0)]
    return p, math.degrees(math.atan2(-tv[1], tv[0]))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    total = A["cum"][-1]
    head = 400 + (total - 400) * prog(t)
    for k, car in enumerate(A["cars"]):
        L = head - k * 124
        if L < 0: continue
        p, ang = at(L)
        im = car.rotate(ang, expand=True, resample=Image.BICUBIC)
        paste(c, im, p[0], p[1])
    # asap kecil lokomotif
    if not cov and prog(t) < 1:
        p, ang = at(head)
        for k in range(5):
            ph = (t * 1.2 + k / 5) % 1
            paste(c, radial_glow(int(18 + 20 * ph), (255, 255, 255, int(120 * (1 - ph))), 1.6), p[0] - 50 * ph * math.cos(math.radians(ang)) + 10 * k, p[1] + 50 * ph * math.sin(math.radians(ang)) - 30 * ph)
    if not cov:
        arr = window(t, SEQ[-1][1] + 0.6, T_FAD[0], 0.5, 0.5)
        if arr > 0:
            paste(c, text_img("Alhamdulillah, sampai di rumah", "hand", 52, ACC), W / 2, 1790, arr)
    card_intro(c, t, 160, "Kami Pulang,\nKami Bertaubat", "Dzikir pulang safar · HR. Muslim 1342", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Perjalanan panjang hampir usai,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("rumah sudah terlihat di kejauhan…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Pulang membawa taubat", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan pujian kepada Allah", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 238, 220), 248)
    card_text(c, t, *T_FAD, "Dari Ibnu ‘Umar radhiyallahu ‘anhuma, apabila Rasulullah shallallahu ‘alaihi wa sallam kembali dari bepergian, beliau membaca doa safar dan menambahkan: “Aayibuuna taa-ibuuna ‘aabiduuna lirabbinaa haamiduun” (Kami kembali, bertaubat, beribadah, dan kepada Rabb kami kami memuji).",
              "HR. MUSLIM NO. 1342", INK, ACC, y=920, size=44, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=1602, lfo=0.1, depth=0.5) * 0.004
    pv = np.array([prog(tt) for tt in np.arange(0, DUR, 0.05)])
    mv = np.interp(u, np.arange(len(pv)) * 0.05, np.gradient(pv) > 1e-5).astype(float)
    clack = np.zeros(m)
    for k in np.arange(0, DUR, 0.42):
        a = int(k * SR); n = int(0.05 * SR)
        if a + n < m: clack[a:a + n] += np.random.default_rng(int(k * 100)).normal(0, 1, n) * np.exp(-np.arange(n) / SR * 80) * 0.01
        a2 = int((k + 0.12) * SR)
        if a2 + n < m: clack[a2:a2 + n] += np.random.default_rng(int(k * 100) + 1).normal(0, 1, n) * np.exp(-np.arange(n) / SR * 80) * 0.008
    clack = np.convolve(clack, np.ones(6) / 6, mode="same") * mv
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([clack + pad, clack * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 1603 + i), st, 0.1)
    for k in range(2):
        a = int((SEQ[-1][1] + 0.4 + k * 0.5) * SR); n = int(0.4 * SR); uu = np.arange(n) / SR
        if a + n < m: s[a:a + n] += (np.sin(2 * np.pi * 660 * uu) + 0.5 * np.sin(2 * np.pi * 990 * uu))[:, None] * np.exp(-uu * 5)[:, None] * 0.02
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Ketika Pulang dari Perjalanan 🚂
Seri Dzikir Harian #160

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Ibnu 'Umar radhiyallahu 'anhuma, apabila Rasulullah shallallahu 'alaihi wa sallam kembali dari safar, beliau membaca doa safar dan menambahkan bacaan ini. (HR. Muslim no. 1342)

Setiap perjalanan pulang adalah kesempatan untuk kembali kepada Allah: dengan taubat, ibadah, dan pujian 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doapulangsafar #aayibuuna #doasafar #mudik #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 160", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Kami Pulang,", "serif", 122, INK, weight=600), W / 2, 340)
    paste(im, text_img("Kami Bertaubat", "serif", 112, ACC, weight=600), W / 2, 460)
    paste(im, text_img("aayibuuna taa-ibuuna ‘aabiduuna", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
