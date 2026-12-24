"""128 · "Allaahumma laa 'aisya illaa 'aisyul aakhirah, faghfir lil anshaari wal muhaajirah" (HR. Muslim 1805; Bukhari 2834). Gaya: lukisan pasir di meja cahaya — gambar kota dunia tersapu pasir, lalu taman akhirat muncul goresan demi goresan."""
from common import *
from common import _fft_filter

NAME = "128_laa_aisya_illa_aisyul_akhirah"
INK = (255, 244, 220); ACC = (255, 200, 120)
PH = [("اللَّهُمَّ لَا عَيْشَ إِلَّا عَيْشُ الْآخِرَهْ", "Allaahumma laa ‘aisya illaa ‘aisyul aakhirah", "Ya Allah, tiada kehidupan (sejati) selain kehidupan akhirat", 92),
      ("فَاغْفِرْ لِلْأَنْصَارِ وَالْمُهَاجِرَهْ", "faghfir lil anshaari wal muhaajirah", "maka ampunilah kaum Anshar dan Muhajirin", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
Y0 = 820


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(128)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W // 3, H // 3, 10, 4, 128)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    grain = rng.random((H, W)).astype(np.float32)
    _c["sand"] = np.array((78, 54, 32), np.float32) * (0.75 + 0.35 * n[..., None]) * (0.85 + 0.3 * grain[..., None])
    _c["light"] = np.array((255, 232, 186), np.float32) * (1 - 0.25 * (np.sqrt((xx - 540) ** 2 + (yy - 1300) ** 2) / 1100))[..., None]
    _c["order"] = np.clip(n * 0.5 + (yy - Y0) / (H - Y0) * 0.0 + grain * 0.08, 0, 1)
    # dunia: kota
    du = Image.new("L", (W, H), 0); d = ImageDraw.Draw(du)
    x = 60
    while x < 1000:
        w = rng.integers(70, 140); h = rng.integers(160, 420)
        d.rectangle((x, 1700 - h, x + w, 1700), outline=255, width=12)
        for wy in range(1700 - h + 30, 1680, 50):
            for wx in range(x + 18, x + w - 20, 34): d.rectangle((wx, wy, wx + 14, wy + 20), fill=255)
        x += w + 14
    d.line([(40, 1710), (1040, 1710)], fill=255, width=12)
    for k in range(3):   # koin & timbangan harta
        d.ellipse((150 + k * 320, 1000 + (k % 2) * 60, 230 + k * 320, 1080 + (k % 2) * 60), outline=255, width=10)
    _c["du"] = np.asarray(du.filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    # akhirat: taman, sungai, gerbang, bulan bintang
    ak = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ak)
    for k in range(3):   # gerbang lengkung
        cx = 330 + k * 210; top = 1200 - (60 if k == 1 else 0)
        d.arc((cx - 80, top, cx + 80, top + 160), 180, 360, fill=255, width=14)
        d.line([(cx - 80, top + 80), (cx - 80, 1480)], fill=255, width=14); d.line([(cx + 80, top + 80), (cx + 80, 1480)], fill=255, width=14)
    d.line([(200, 1480), (880, 1480)], fill=255, width=14)
    for k in range(4):   # sungai berliku
        y = 1560 + k * 60
        d.line([(xq, y + 18 * math.sin(xq / 70 + k)) for xq in range(60, 1030, 20)], fill=255, width=10)
    for cx, sg in ((105, 1), (975, -1)):   # pohon kurma
        tx, ty = cx + 25 * sg, 1150
        d.line([(cx, 1500), (cx + 10 * sg, 1330), (tx, ty)], fill=255, width=16, joint="curve")
        for a in range(8):
            ang = math.pi * (0.95 + a * 0.15)
            pts = [(tx + math.cos(ang) * 130 * u, ty + math.sin(ang) * 130 * u + 60 * u * u) for u in np.linspace(0, 1, 12)]
            d.line(pts, fill=255, width=10)
    d.ellipse((470, 900, 610, 1040), fill=255); d.ellipse((510, 890, 640, 1020), fill=0)
    for (sx, sy) in ((200, 960), (850, 940), (720, 1020), (330, 1050), (950, 1060)):
        d.polygon([(sx + 20 * math.cos(a * math.pi / 5 - math.pi / 2) * (1 if a % 2 == 0 else 0.45), sy + 20 * math.sin(a * math.pi / 5 - math.pi / 2) * (1 if a % 2 == 0 else 0.45)) for a in range(10)], fill=255)
    _c["ak"] = np.asarray(ak.filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    _c["top"] = (yy >= Y0 - 40).astype(np.float32) * np.clip((yy - (Y0 - 40)) / 40, 0, 1)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    s0 = SEQ[0][0]
    dp = 0.0 if cov else ease(clamp((t - 3.5) / 5.5))               # kota digambar
    wipe = 1.0 if cov else ease(clamp((t - s0) / 3.0))             # kota tersapu
    ap = 1.0 if cov else clamp((t - s0 - 1.0) / (SEQ[-1][1] - s0 - 0.5))   # taman muncul
    o = A["order"]
    rd = A["du"] * np.clip((dp * 1.3 - o) * 6, 0, 1) * (1 - np.clip((wipe * 1.3 - (1 - o)) * 5, 0, 1))
    ra = A["ak"] * np.clip((ap * 1.3 - o) * 5, 0, 1)
    glow_all = 0.12 if cov else 0.06 + 0.1 * clamp((t - SEQ[-1][1]) / 3)
    r = np.clip(np.maximum(rd, ra) + glow_all * (1 - A["top"]) , 0, 1)
    r = np.maximum(r, 1 - A["top"])   # area atas: meja cahaya bersih untuk teks
    img = A["sand"] * (1 - r[..., None]) + A["light"] * r[..., None]
    img[: Y0 - 40] = img[: Y0 - 40] * 0.0 + np.array((44, 30, 20), np.float32)
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    card_intro(c, t, 128, "Tiada Kehidupan Sejati\nSelain Akhirat", "Senandung Nabi saat menggali parit", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Dunia seperti gambar di atas pasir,", "serif", 58, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("sekali sapu, hilang…", "hand", 64, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 660, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Akhirat lebih baik", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan lebih kekal", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (40, 28, 18), 246)
    card_text(c, t, *T_FAD, "Ketika kaum Muhajirin dan Anshar menggali parit (Khandaq) di pagi yang dingin, Rasulullah melihat keletihan dan lapar mereka, lalu beliau bersenandung: “Allaahumma laa ‘aisya illaa ‘aisyul aakhirah, faghfir lil anshaari wal muhaajirah.”",
              "HR. MUSLIM NO. 1805 · LIHAT BUKHARI NO. 2834", INK, ACC, y=920, size=44, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 500, seed=1281, lfo=0.05, depth=0.4) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (164.8, 0.3), (220, 0.25), (277.2, 0.12))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1282)
    def sweep(st, L, g):
        n = int(L * SR); uu = np.arange(n) / SR
        y = _fft_filter(rng.standard_normal(n), 1800, 9000) * np.sin(np.pi * uu / uu[-1]) ** 1.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 2.5 * uu))
        place(s, np.stack([y, y * 0.85], 1).astype(np.float32), st, g)
    sweep(3.6, 5.0, 0.012)
    sweep(SEQ[0][0], 3.0, 0.02)
    for i, (st, en, nm) in enumerate(SEQ):
        sweep(st + 0.4, en - st, 0.008)
    place(s, sfx("sparkle", 1283), SEQ[-1][1] + 1.0, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Tiada Kehidupan Sejati Selain Kehidupan Akhirat ⏳🌴
Seri Dzikir Harian #128

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Anas bin Malik radhiyallahu 'anhu menceritakan, ketika kaum Muhajirin dan Anshar menggali parit (Khandaq) di pagi yang sangat dingin, Rasulullah shallallahu 'alaihi wa sallam melihat keletihan dan rasa lapar mereka, lalu beliau bersenandung dengan kalimat ini. (HR. Muslim no. 1805; lihat juga Bukhari no. 2834)

Saat lelah dengan urusan dunia, ingatlah: kehidupan yang sejati adalah kehidupan akhirat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#akhirat #zuhud #perangkhandaq #sirahnabawiyah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (40, 28, 18), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 128", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tiada Kehidupan", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Selain Akhirat", "serif", 108, ACC, weight=600), W / 2, 455)
    paste(im, text_img("laa ‘aisya illaa ‘aisyul aakhirah", "hand", 58, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
