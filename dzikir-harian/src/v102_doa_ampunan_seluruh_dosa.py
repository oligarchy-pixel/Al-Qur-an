"""102 · "Allaahummaghfir lii dzanbii kullahu…" (HR. Muslim 483). Gaya: kaca jendela berembun yang diusap sedikit demi sedikit hingga pemandangan jernih."""
from common import *
from common import _fft_filter

NAME = "102_doa_ampunan_seluruh_dosa"
BG = (52, 64, 74); INK = (244, 248, 250); ACC = (150, 220, 230)
PH = [("اللَّهُمَّ اغْفِرْ لِي ذَنْبِي كُلَّهُ", "Allaahummaghfir lii dzanbii kullah", "Ya Allah, ampunilah dosaku seluruhnya", 82),
      ("دِقَّهُ وَجِلَّهُ", "diqqahu wa jillah", "yang kecil maupun yang besar", 112),
      ("وَأَوَّلَهُ وَآخِرَهُ", "wa awwalahu wa aakhirah", "yang awal maupun yang akhir", 106),
      ("وَعَلَانِيَتَهُ وَسِرَّهُ", "wa ‘alaaniyatahu wa sirrah", "yang tampak maupun yang tersembunyi", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.4) for p in PH] * 2, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
WX0, WY0, WX1, WY1 = 110, 820, 970, 1690
WW, WH_ = WX1 - WX0, WY1 - WY0

_c = {}
def assets():
    if _c: return _c
    v = vgrad(WW, WH_, [(0, (120, 180, 230)), (0.45, (255, 220, 170)), (0.55, (250, 200, 150)), (1, (90, 150, 90))])
    d = ImageDraw.Draw(v)
    d.ellipse((WW / 2 - 90, WH_ * 0.5 - 90, WW / 2 + 90, WH_ * 0.5 + 90), fill=(255, 240, 200))
    for col, amp, base, fr in (((130, 175, 125), 60, 0.55, 140), ((90, 145, 95), 50, 0.66, 110), ((55, 115, 70), 40, 0.8, 90)):
        pts = [(x, WH_ * base + amp * math.sin(x / fr + base * 9)) for x in range(0, WW + 10, 10)]
        d.polygon(pts + [(WW, WH_), (0, WH_)], fill=col)
    for q in range(5):  # pepohonan kecil
        x = 80 + q * 180; y = WH_ * 0.8 - 10
        d.polygon([(x - 34, y), (x, y - 110), (x + 34, y)], fill=(40, 90, 56))
    _c["clear"] = v
    fog = v.filter(ImageFilter.GaussianBlur(26))
    fog = Image.blend(fog, Image.new("RGBA", fog.size, (228, 234, 238, 255)), 0.72)
    _c["fog"] = fog
    rng = np.random.default_rng(1021)
    _c["drops"] = rng.uniform(0, 1, (90, 3))
    # jalur usapan: 8 sapuan zig-zag yang menutup seluruh kaca
    paths = []
    for j in range(8):
        y = 60 + j * (WH_ - 120) / 7
        pts = [(40 + u * (WW - 80), y + 40 * math.sin(u * 7 + j)) for u in np.linspace(0, 1, 40)]
        if j % 2: pts = pts[::-1]
        paths.append(pts)
    _c["paths"] = paths
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c, "RGBA")
    # dinding & kusen
    d.rectangle((0, 760, W, H), fill=(70, 82, 92))
    d.rectangle((WX0 - 34, WY0 - 34, WX1 + 34, WY1 + 34), fill=(236, 230, 218))
    m = Image.new("L", (WW, WH_), 0); dm = ImageDraw.Draw(m)
    for j, (s, e, _) in enumerate(SEQ):
        p = 1.0 if cov else ease(lin(t, s, e + 0.4))
        if p <= 0: continue
        pts = A["paths"][j]
        n = max(2, int(len(pts) * p))
        dm.line(pts[:n], fill=255, width=150, joint="curve")
        for x, y in (pts[0], pts[n - 1]):
            dm.ellipse((x - 75, y - 75, x + 75, y + 75), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(18))
    win = A["fog"].copy(); win.paste(A["clear"], (0, 0), m)
    dw = ImageDraw.Draw(win, "RGBA")
    # titik embun pada bagian yang masih berembun
    ma = np.asarray(m)
    for fx, fy, fs in A["drops"]:
        x, y = int(fx * (WW - 1)), int(fy * (WH_ - 1))
        if ma[y, x] < 80:
            r = 3 + 6 * fs
            dw.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 120))
    c.alpha_composite(win, (WX0, WY0))
    d = ImageDraw.Draw(c, "RGBA")
    d.rectangle((WX0 + WW / 2 - 10, WY0, WX0 + WW / 2 + 10, WY1), fill=(236, 230, 218))
    d.rectangle((WX0, WY0 + WH_ / 2 - 10, WX1, WY0 + WH_ / 2 + 10), fill=(236, 230, 218))
    d.rectangle((WX0 - 60, WY1 + 34, WX1 + 60, WY1 + 70), fill=(210, 202, 188))
    # kilau kaca
    d.line([(WX0 + 60, WY0 + 300), (WX0 + 260, WY0 + 60)], fill=(255, 255, 255, 30), width=12)
    card_intro(c, t, 102, "Ampunan untuk Seluruh Dosa", "Doa Rasulullah dalam sujudnya", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Kecil, besar, lama, baru,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("yang tampak & yang tersembunyi…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 4, 4, 680, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mohon ampun untuk semuanya,", "serif", 68, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tanpa ada yang tersisa", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (30, 38, 46), 245)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa membaca dalam sujudnya: “Allaahummaghfir lii dzanbii kullah, diqqahu wa jillah, wa awwalahu wa aakhirah, wa ‘alaaniyatahu wa sirrah.”",
              "HR. MUSLIM NO. 483", INK, ACC, y=900, size=48, label="DALIL", says="Dari Abu Hurairah radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 1800, seed=1021, lfo=0.06, depth=0.4) * 0.010   # hujan lembut di luar
    rain = noise_bed(DUR, 3000, 9000, seed=1022, lfo=0.2, depth=0.3) * 0.004
    x += rain
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((164.8, 0.5), (246.9, 0.3), (329.6, 0.2))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        # usapan kain di kaca
        n = int((e - st + 0.4) * SR); uu = np.arange(n) / SR
        rub = _fft_filter(np.random.default_rng(1023 + i).standard_normal(n), 800, 4000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 1.6 * uu))) * np.sin(np.pi * uu / uu[-1]) * 0.006
        place(s, np.stack([rub, rub], 1).astype(np.float32), st, 1.0, pan=(-0.4, 0.4)[i % 2])
        place(s, sfx("sparkle", 1030 + i), e + 0.4, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ampunan untuk Seluruh Dosa 🪟
Seri Dzikir Harian #102

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Dari Abu Hurairah radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam biasa membaca doa ini dalam sujudnya. (HR. Muslim no. 483)

Sujud adalah saat terdekat seorang hamba dengan Rabbnya. Mohonlah ampunan untuk semua dosa, tanpa ada yang tersisa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasujud #istighfar #ampunandosa #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 102", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Ampunan untuk", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Seluruh Dosa", "serif", 116, INK, weight=600), W / 2, 460)
    paste(im, text_img("ighfir lii dzanbii kullah", "hand", 62, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
