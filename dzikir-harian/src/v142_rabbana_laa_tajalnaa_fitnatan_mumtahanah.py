"""142 · "Rabbanaa laa taj'alnaa fitnatan lilladziina kafaruu waghfir lanaa rabbanaa, innaka antal 'aziizul hakiim" (QS. Al-Mumtahanah: 5). Gaya: pantulan danau simetris — pegunungan & hutan pinus tercermin sempurna, riak tiap bacaan lalu kembali jernih."""
from common import *

NAME = "142_doa_rabbana_laa_tajalnaa_fitnatan_lilladziina_kafaru"
INK = (240, 240, 246); ACC = (250, 200, 160)
PH = [("رَبَّنَا لَا تَجْعَلْنَا فِتْنَةً لِلَّذِينَ كَفَرُوا", "Rabbanaa laa taj‘alnaa fitnatan lilladziina kafaruu", "Ya Rabb kami, janganlah Engkau jadikan kami sasaran fitnah orang-orang kafir", 86),
      ("وَاغْفِرْ لَنَا رَبَّنَا", "waghfir lanaa rabbanaa", "dan ampunilah kami, ya Rabb kami", 114),
      ("إِنَّكَ أَنْتَ الْعَزِيزُ الْحَكِيمُ", "innaka antal ‘aziizul hakiim", "sungguh, Engkaulah Yang Mahaperkasa, Mahabijaksana", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HZ = 1320   # garis air


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(142)
    top = vgrad(W, HZ, [(0, (40, 34, 70)), (0.55, (150, 110, 140)), (1, (246, 180, 150))])
    d = ImageDraw.Draw(top)
    d.ellipse((640, 820, 780, 960), fill=(255, 236, 214))
    for k, (base, amp, col) in enumerate(((1080, 220, (120, 96, 130)), (1180, 160, (86, 70, 104)), (1260, 110, (56, 48, 74)))):
        pts = [(0, HZ)]
        for x in range(0, W + 1, 12):
            y = base - amp * (0.5 + 0.5 * math.sin(x / (160 + k * 40) + k * 1.3)) * (0.7 + 0.3 * math.sin(x / 47 + k))
            pts.append((x, y))
        pts.append((W, HZ)); d.polygon(pts, fill=col)
    for k in range(34):   # pinus di tepi
        x = rng.uniform(0, W); h = rng.uniform(60, 150)
        if 300 < x < 780: h *= 0.6
        y = HZ
        d.polygon([(x - h * 0.22, y), (x, y - h), (x + h * 0.22, y)], fill=(30, 28, 44))
    arr = np.asarray(top.convert("RGB")).astype(np.float32)
    _c["top"] = arr
    _c["refl"] = arr[::-1] * np.array((0.78, 0.8, 0.9), np.float32)
    return _c


def ripple_amp(t):
    if FLAGS["cover"]: return 0.0
    a = 1.2
    for s, e, _ in SEQ:
        k = t - s
        if k >= 0: a += 18 * math.exp(-k / 1.8) * (k < 9)
    return a


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    img = np.empty((H, W, 3), np.float32)
    img[:HZ] = A["top"]
    rh = H - HZ
    rows = np.arange(rh)
    amp = ripple_amp(t)
    off = (amp * np.sin(rows / (6 + rows * 0.03) - t * 3.2) * (0.3 + rows / rh)).astype(int)
    src = A["refl"][:rh]
    cols = (np.arange(W)[None, :] + off[:, None]) % W
    img[HZ:] = src[rows[:, None], cols]
    # garis kilau horizontal
    img[HZ:HZ + 3] = img[HZ:HZ + 3] * 0.6 + 255 * 0.4
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # lingkaran riak di permukaan
    if not cov:
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for s, e, _ in SEQ:
            k = (t - s) / 3.0
            if 0 <= k <= 1:
                for j in range(3):
                    r = 40 + (k * 600) - j * 50
                    if r > 0: d.ellipse((540 - r, 1500 - r * 0.18, 540 + r, 1500 + r * 0.18), outline=(255, 240, 230, int(140 * (1 - k))), width=3)
        c.alpha_composite(L)
    card_intro(c, t, 142, "Jangan Jadikan Kami\nSasaran Fitnah", "QS. Al-Mumtahanah: 5", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Air yang tenang memantulkan", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kebenaran dengan jernih…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Doa Nabi Ibrahim", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan orang-orang bersamanya", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (34, 28, 56), 244)
    card_text(c, t, *T_FAD, "“Ya Rabb kami, janganlah Engkau jadikan kami (sasaran) fitnah bagi orang-orang kafir. Dan ampunilah kami, ya Rabb kami. Sungguh, Engkau Yang Mahaperkasa, Mahabijaksana.”",
              "QS. AL-MUMTAHANAH: 5", INK, ACC, y=900, size=50, label="DALIL", says="Allah Ta‘ala berfirman tentang doa Nabi Ibrahim dan pengikutnya:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 700, seed=1421, lfo=0.05, depth=0.4) * 0.006
    rng = np.random.default_rng(1422)
    crick = np.zeros(m)
    for k in range(int(DUR)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); n = int(0.3 * SR)
        uu = np.arange(n) / SR
        crick[a:a + n] += np.sin(2 * np.pi * 4500 * uu) * (np.sin(2 * np.pi * 35 * uu) > 0.2) * np.sin(np.pi * uu / uu[-1]) * 0.002
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((116.5, 0.4), (146.8, 0.3), (174.6, 0.25), (233.1, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([crick + pad, crick * 0.6 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop", 1423 + i), st, 0.2)
        place(s, sfx("drop", 1430 + i), st + 0.25, 0.08, 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Agar Tidak Dijadikan Sasaran Fitnah 🏞️
Seri Dzikir Harian #142

{PH[0][0]}
{PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang doa Nabi Ibrahim 'alaihissalam dan orang-orang yang bersamanya: "Ya Rabb kami, janganlah Engkau jadikan kami (sasaran) fitnah bagi orang-orang kafir. Dan ampunilah kami, ya Rabb kami. Sungguh, Engkau Yang Mahaperkasa, Mahabijaksana." (QS. Al-Mumtahanah: 5)

Semoga kita tidak menjadi sebab orang lain menjauh dari kebenaran 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #almumtahanah #doanabiibrahim #istighfar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (34, 28, 56), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 142", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Jangan Jadikan Kami", "serif", 100, INK, weight=600), W / 2, 335)
    paste(im, text_img("Sasaran Fitnah", "serif", 104, ACC, weight=600), W / 2, 455)
    paste(im, text_img("waghfir lanaa rabbanaa", "hand", 60, INK), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
