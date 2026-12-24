"""120 · "Rabbanaa 'alaika tawakkalnaa wa ilaika anabnaa wa ilaikal mashiir" (QS. Al-Mumtahanah: 4). Gaya: kain flanel (felt craft) — potongan kain berbulu halus dengan jahitan tepi, ditempel satu per satu."""
from common import *

NAME = "120_doa_rabbanaa_alaika_tawakkalnaa"
BG = (232, 222, 206); INK = (60, 44, 40); ACC = (200, 90, 70)
PH = [("رَبَّنَا عَلَيْكَ تَوَكَّلْنَا", "Rabbanaa ‘alaika tawakkalnaa", "Ya Rabb kami, hanya kepada-Mu kami bertawakal", 100),
      ("وَإِلَيْكَ أَنَبْنَا", "wa ilaika anabnaa", "hanya kepada-Mu kami bertaubat (kembali)", 112),
      ("وَإِلَيْكَ الْمَصِيرُ", "wa ilaikal mashiir", "dan hanya kepada-Mu tempat kembali", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FX0, FY0, FX1, FY1 = 90, 790, 990, 1750


def pieces():
    """(fase, warna, fungsi gambar masker). Fase = indeks frasa (0..5)."""
    P = []
    def poly(pts): return lambda d: d.polygon(pts, fill=255)
    def ell(b): return lambda d: d.ellipse(b, fill=255)
    # frasa 1: laut & perahu (tawakal: berlayar menyerahkan arah kepada Allah)
    P.append((0, (90, 150, 190), poly([(FX0, 1520)] + [(x, 1500 + 18 * math.sin(x / 60)) for x in range(FX0, FX1 + 1, 30)] + [(FX1, FY1), (FX0, FY1)])))
    P.append((0, (170, 100, 70), poly([(330, 1470), (610, 1470), (560, 1540), (380, 1540)])))
    P.append((0, (250, 244, 230), poly([(470, 1460), (470, 1230), (600, 1450)])))
    P.append((0, (240, 180, 90), poly([(455, 1460), (455, 1270), (360, 1450)])))
    # frasa 2: bukit & jalan pulang (inabah: kembali)
    P.append((1, (130, 170, 100), poly([(FX0, 1520), (FX0, 1300), (260, 1240), (430, 1330), (430, 1520)])))
    P.append((1, (100, 150, 90), poly([(620, 1520), (700, 1310), (860, 1250), (FX1, 1300), (FX1, 1520)])))
    P.append((1, (230, 200, 150), poly([(150, 1520), (230, 1400), (300, 1330), (340, 1330), (290, 1420), (250, 1520)])))
    P.append((1, (210, 110, 90), poly([(240, 1300), (300, 1250), (360, 1300), (360, 1350), (240, 1350)])))   # rumah kecil
    # frasa 3: matahari & langit tempat kembali
    P.append((2, (250, 200, 110), ell((660, 920, 900, 1160))))
    P.append((2, (255, 250, 240), ell((140, 980, 340, 1070))))
    P.append((2, (255, 250, 240), ell((220, 950, 380, 1050))))
    # frasa 4–6: hiasan (burung, bunga, bintang) memperindah
    for k in range(3):
        bx = 420 + k * 70; by = 1040 + (k % 2) * 30
        P.append((3, (70, 70, 90), poly([(bx - 30, by), (bx, by + 12), (bx + 30, by), (bx, by + 4)])))
    for k in range(5):
        x = 140 + k * 70
        P.append((4, (240, 120, 150) if k % 2 else (250, 210, 90), ell((x - 18, 1440 - 18 + (k % 2) * 20, x + 18, 1440 + 18 + (k % 2) * 20))))
    P.append((5, (200, 90, 70), poly([(240, 820), (840, 820), (800, 880), (840, 940), (240, 940), (280, 880)])))   # spanduk
    return P


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1201)
    L = []
    for ph, col, fn in pieces():
        m = Image.new("L", (W, H), 0); fn(ImageDraw.Draw(m))
        bb = m.getbbox()
        if not bb: continue
        x0, y0, x1, y1 = bb[0] - 20, bb[1] - 20, bb[2] + 20, bb[3] + 20
        mm = m.crop((x0, y0, x1, y1))
        a = np.asarray(mm).astype(np.float32) / 255
        # tepi berbulu
        fuzz = rng.random(a.shape).astype(np.float32)
        edge = np.asarray(mm.filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
        alpha = np.clip(edge * 1.3 - fuzz * 0.25, 0, 1)
        tex = 0.9 + 0.12 * rng.random(a.shape) + 0.05 * np.sin(np.arange(a.shape[1])[None, :] * 0.8 + np.arange(a.shape[0])[:, None] * 0.3)
        rgb = np.array(col, np.float32)[None, None, :] * tex[..., None]
        # jahitan putus-putus di dalam tepi
        inner = np.asarray(mm.filter(ImageFilter.MinFilter(17))).astype(np.float32) / 255
        ring = np.asarray(Image.fromarray((inner * 255).astype(np.uint8)).filter(ImageFilter.FIND_EDGES)).astype(np.float32) / 255
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        dash = (((xx + yy) // 9) % 2 == 0)
        st = (ring > 0.3) & dash
        rgb[st] = mix(col, (255, 255, 255), 0.55)
        im = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)
        im = Image.fromarray(im, "RGBA")
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(Image.fromarray((alpha * 90).astype(np.uint8)))
        z = {0: 2, 1: 0, 2: -1}.get(ph, 3)
        if ph == 0 and col == (90, 150, 190): z = 1
        L.append((ph, im, sh.filter(ImageFilter.GaussianBlur(6)), x0, y0, rng.uniform(-8, 8), z))
    _c["L"] = L
    _c["order"] = sorted(range(len(L)), key=lambda j: L[j][6])
    # latar: kain goni / linen
    n = rng.random((H, W)).astype(np.float32)
    weave = 0.5 + 0.25 * np.sin(np.arange(W)[None, :] * 1.6) + 0.25 * np.sin(np.arange(H)[:, None] * 1.6)
    bg = np.array(BG, np.float32)[None, None, :] * (0.92 + 0.06 * weave[..., None] + 0.04 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c, "RGBA")
    # papan flanel biru langit
    d.rounded_rectangle((FX0 - 14, FY0 - 14, FX1 + 14, FY1 + 14), 30, fill=(160, 120, 90))
    d.rounded_rectangle((FX0, FY0, FX1, FY1), 22, fill=(176, 206, 222))
    for j in A["order"]:
        ph, im, sh, x0, y0, rot, z = A["L"][j]
        s, e, _ = SEQ[ph]
        same = [q for q in A["L"] if q[0] == ph]
        idx = [q[1] for q in same].index(im)
        st = s + (e - s) * idx / max(1, len(same)) * 0.8
        p = 1.0 if cov else ease(lin(t, st, st + 0.7))
        if p <= 0: continue
        dy = int((1 - p) * -60)
        r = rot * (1 - p)
        imr = im.rotate(r, resample=Image.BICUBIC, expand=False) if abs(r) > 0.2 else im
        shp = sh
        if p < 1:
            imr = imr.copy(); a = imr.getchannel("A").point(lambda v: int(v * p)); imr.putalpha(a)
            shp = sh.copy(); shp.putalpha(sh.getchannel("A").point(lambda v: int(v * p * p)))
        c.alpha_composite(shp, (x0 + 6, y0 + 8 + dy // 2))
        c.alpha_composite(imr, (x0, y0 + dy))
    kb = 1.0 if cov else ease(lin(t, SEQ[5][0], SEQ[5][1]))
    if kb > 0:
        paste(c, text_img("HANYA KEPADA-MU", "sans", 52, (255, 246, 230), weight=800, track=4), 540, 880, kb)
    card_intro(c, t, 120, "Hanya Kepada-Mu", "Doa Nabi Ibrahim & para pengikutnya", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Bersandar, kembali, dan berpulang…", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("semuanya hanya kepada Allah", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 680, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Episode ke-120", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("semoga istiqamah berdzikir", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 244, 234), 248)
    card_text(c, t, *T_FAD, "“Sungguh telah ada suri teladan yang baik bagimu pada Ibrahim dan orang-orang yang bersamanya… (mereka berdoa): Ya Rabb kami, hanya kepada-Mu kami bertawakal, hanya kepada-Mu kami bertaubat, dan hanya kepada-Mu tempat kembali.”",
              "QS. AL-MUMTAHANAH: 4", INK, ACC, y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1500, seed=1201, lfo=0.05, depth=0.4) * 0.006
    # ukulele/pluck lembut berirama hangat
    pl = np.zeros(m)
    prog = [(196, 246.9, 293.7), (220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7)]
    for k in range(int((DUR - 8) / 0.5)):
        st = 5 + k * 0.5; a = int(st * SR); n = int(1.0 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR
        ch = prog[(k // 8) % 4]; f = ch[k % 3] * (2 if k % 4 == 3 else 1)
        pl[a:b] += (np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(2 * np.pi * f * 2 * uu)) * np.exp(-uu * 5) * 0.008
    pl *= np.clip((T_FAD[1] + 4 - u) / 4, 0, 1)
    x += np.stack([pl * 0.9, pl], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.3))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    cnt = {}
    for ph, *_ in pieces(): cnt[ph] = cnt.get(ph, 0) + 1
    for i, (st, e, nm) in enumerate(SEQ):
        n_ = cnt.get(i, 1)
        for q in range(n_):
            place(s, sfx("paper", 1202 + i * 7 + q), st + (e - st) * q / n_ * 0.8 + 0.3, 0.05, pan=(q / max(1, n_ - 1) - 0.5) * 0.6)
        place(s, sfx("pop", 1240 + i), e + 0.2, 0.05)
    place(s, sfx("sparkle", 1250), t1 - 0.3, 0.18)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaa ‘Alaika Tawakkalnaa 🧵
Seri Dzikir Harian #120

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Sungguh telah ada suri teladan yang baik bagimu pada Ibrahim dan orang-orang yang bersamanya… (mereka berdoa): Ya Rabb kami, hanya kepada-Mu kami bertawakal, hanya kepada-Mu kami bertaubat, dan hanya kepada-Mu tempat kembali." (QS. Al-Mumtahanah: 4)

Episode ke-120 seri Dzikir Harian 🎉 Bersandar kepada Allah, kembali kepada-Nya, dan ingat bahwa kita semua akan berpulang kepada-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tawakal #doaquran #doanabiibrahim #taubat #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 120", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Hanya kepada-Mu", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Kami Bertawakal", "serif", 108, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbanaa ‘alaika tawakkalnaa", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
