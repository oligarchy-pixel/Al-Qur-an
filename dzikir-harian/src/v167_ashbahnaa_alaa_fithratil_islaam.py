"""167 · Dzikir pagi "Ashbahnaa 'alaa fithratil islaam…" (HR. Ahmad no. 15360). Gaya: pemandangan jendela pesawat — langit malam di atas lautan awan perlahan berubah menjadi fajar; matahari terbit dan sayap pesawat berkilau keemasan."""
from common import *

NAME = "167_dzikir_pagi_ashbahnaa_alaa_fithratil_islaam"
INK = (250, 246, 240); ACC = (255, 196, 120); BG = (30, 34, 50)
PH = [("أَصْبَحْنَا عَلَىٰ فِطْرَةِ الْإِسْلَامِ وَعَلَىٰ كَلِمَةِ الْإِخْلَاصِ", "Ashbahnaa ‘alaa fithratil islaam, wa ‘alaa kalimatil ikhlaash", "Kami memasuki waktu pagi di atas fitrah Islam dan kalimat ikhlas (tauhid)", 54),
      ("وَعَلَىٰ دِينِ نَبِيِّنَا مُحَمَّدٍ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ", "wa ‘alaa diini nabiyyinaa Muhammadin shallallaahu ‘alaihi wa sallam", "dan di atas agama Nabi kami, Muhammad shallallahu ‘alaihi wa sallam", 54),
      ("وَعَلَىٰ مِلَّةِ أَبِينَا إِبْرَاهِيمَ حَنِيفًا مُسْلِمًا", "wa ‘alaa millati abiinaa Ibraahiima haniifam muslimaa", "dan di atas millah bapak kami, Ibrahim, yang lurus dan berserah diri", 76),
      ("وَمَا كَانَ مِنَ الْمُشْرِكِينَ", "wa maa kaana minal musyrikiin", "dan ia bukanlah termasuk orang-orang musyrik", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
WX0, WY0, WX1, WY1 = 190, 790, 890, 1730
HOR = 1260


_c = {}
def assets():
    if _c: return _c
    w, h = WX1 - WX0, WY1 - WY0
    n1 = value_noise(w * 2 // 4, (h - (HOR - WY0)) // 4, 14, 5, 1671)
    n1 = np.asarray(Image.fromarray((n1 * 255).astype(np.uint8)).resize((w * 2, WY1 - HOR + 40), Image.BICUBIC)).astype(np.float32) / 255
    yy = np.linspace(0, 1, n1.shape[0])[:, None]
    n1 = np.asarray(Image.fromarray((n1 * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
    dens = np.clip((n1 - 0.3 + 0.35 * yy) * 3.0, 0, 1) * np.clip(yy * 5, 0, 1)
    _c["cloud"] = np.maximum(dens, np.clip((yy - 0.15) * 3, 0, 1))
    _c["cloud_top"] = np.clip(0.75 + (n1 - 0.5) * 1.0 + np.gradient(n1, axis=0) * -30, 0, 1)
    # dinding kabin
    cab = vgrad(W, H, [(0, (40, 42, 52)), (1, (24, 26, 34))])
    d = ImageDraw.Draw(cab)
    d.rounded_rectangle((WX0 - 80, WY0 - 80, WX1 + 80, WY1 + 80), 260, fill=(220, 220, 216))
    d.rounded_rectangle((WX0 - 40, WY0 - 40, WX1 + 40, WY1 + 40), 230, fill=(196, 196, 190))
    d.rounded_rectangle((WX0 - 14, WY0 - 14, WX1 + 14, WY1 + 14), 210, fill=(150, 150, 146))
    _c["cab"] = cab
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 200, fill=255)
    _c["mask"] = m
    return _c


def prog(t):
    if FLAGS["cover"]: return 0.8
    return clamp((t - SEQ[0][0] + 1) / (SEQ[-1][1] - SEQ[0][0] + 3))


def lerpc(stops, p):
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if a <= p <= b:
            f = (p - a) / (b - a); return np.array(ca) * (1 - f) + np.array(cb) * f
    return np.array(stops[-1][1])


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["cab"].copy()
    w, h = WX1 - WX0, WY1 - WY0
    P = prog(t)
    top = lerpc([(0, (8, 12, 34)), (0.4, (40, 50, 110)), (0.7, (90, 140, 210)), (1, (120, 180, 240))], P)
    hor = lerpc([(0, (30, 30, 70)), (0.35, (240, 120, 70)), (0.65, (255, 200, 130)), (1, (220, 236, 250))], P)
    ys = np.linspace(0, 1, HOR - WY0)[:, None, None]
    sky = top * (1 - ys ** 1.6) + hor * ys ** 1.6
    img = np.zeros((h, w, 3), np.float32)
    img[:HOR - WY0] = sky
    img[HOR - WY0:] = hor * 0.6
    # matahari
    sy = HOR + 60 - P * 360; sx = WX0 + w * 0.62
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist = np.hypot(xx - (sx - WX0), yy - (sy - WY0))
    sun = np.exp(-dist / 30) * 1.0 + np.exp(-dist / 160) * 0.45
    img += sun[..., None] * np.array((255, 220, 160)) * clamp(P * 3)
    # bintang (pudar saat fajar)
    if P < 0.5:
        rng = np.random.default_rng(1672)
        for k in range(80):
            x, y = int(rng.uniform(0, w)), int(rng.uniform(0, HOR - WY0 - 40))
            img[y:y + 2, x:x + 2] += 200 * (1 - P * 2)
    # awan
    off = int((t * 14) % w) if not cov else 0
    cl = A["cloud"][:, off:off + w]; ct = A["cloud_top"][:, off:off + w]
    ch = min(cl.shape[0], h - (HOR - WY0) + 40)
    y0 = HOR - WY0 - 40
    shade = lerpc([(0, (50, 56, 96)), (0.4, (190, 120, 130)), (0.7, (225, 200, 200)), (1, (215, 222, 235))], P)
    lit = lerpc([(0, (70, 70, 110)), (0.4, (255, 170, 110)), (0.7, (255, 230, 190)), (1, (255, 255, 255))], P)
    reg = img[y0:y0 + ch]
    a = cl[:ch, :, None]
    col = shade * (1 - ct[:ch, :, None]) + lit * ct[:ch, :, None]
    img[y0:y0 + ch] = reg * (1 - a) + col * a
    img = np.clip(img, 0, 255)
    win = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    # sayap
    wd = ImageDraw.Draw(win)
    wc = lerpc([(0, (50, 55, 70)), (0.4, (170, 140, 130)), (0.7, (220, 210, 200)), (1, (230, 232, 236))], P)
    wing = [(w * 0.05, h * 0.82), (w * 1.05, h * 0.60), (w * 1.05, h * 0.70), (w * 0.15, h * 0.95)]
    wd.polygon(wing, fill=tuple(int(v) for v in wc) + (255,))
    wd.line([(w * 0.05, h * 0.82), (w * 1.05, h * 0.60)], fill=tuple(int(min(255, v * 1.15)) for v in wc) + (255,), width=6)
    wd.polygon([(w * 0.02, h * 0.83), (w * 0.08, h * 0.70), (w * 0.12, h * 0.70), (w * 0.08, h * 0.84)], fill=tuple(int(v * 0.85) for v in wc) + (255,))
    if not cov and int(t * 1.2) % 2 == 0:
        wd.ellipse((w * 0.06 - 7, h * 0.705 - 7, w * 0.06 + 7, h * 0.705 + 7), fill=(255, 60, 60, 255))
    win.putalpha(A["mask"])
    c.alpha_composite(win, (WX0, WY0))
    # pantulan kaca
    R = Image.new("RGBA", (w, h), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
    rd.polygon([(w * 0.1, 0), (w * 0.3, 0), (w * 0.0, h * 0.5), (0, h * 0.3)], fill=(255, 255, 255, 18))
    R.putalpha(ImageChops_mul(R.split()[3], A["mask"]))
    c.alpha_composite(R, (WX0, WY0))
    card_intro(c, t, 167, "Pagi di Atas Fitrah", "Dzikir pagi · HR. Ahmad 15360", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di atas awan, fajar menyingsing,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("perbarui ikrar di awal hari…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 4, 2, 676, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mulai hari dengan tauhid,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("di atas millah Ibrahim", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (26, 30, 46), 246)
    card_text(c, t, *T_FAD, "Dari ‘Abdurrahman bin Abza radhiyallahu ‘anhu, Rasulullah shallallahu ‘alaihi wa sallam apabila memasuki waktu pagi membaca: “Ashbahnaa ‘alaa fithratil islaam, wa ‘alaa kalimatil ikhlaash, wa ‘alaa diini nabiyyinaa Muhammadin shallallaahu ‘alaihi wa sallam, wa ‘alaa millati abiinaa Ibraahiima haniifam muslimaa, wa maa kaana minal musyrikiin.” Dan apabila sore, beliau membaca “Amsainaa…”",
              "HR. AHMAD NO. 15360 (SHAHIH)", INK, ACC, y=920, size=40, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def ImageChops_mul(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    hum = noise_bed(DUR, 60, 400, seed=1673, lfo=0.03, depth=0.2) * 0.02
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.4), (185, 0.3), (220, 0.25), (293.7, 0.1))) * 0.012 * np.clip(u / 6, 0, 1)
    x = hum + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    a = int(2.0 * SR); n = int(0.9 * SR); uu = np.arange(n) / SR
    ding = (np.sin(2 * np.pi * 880 * uu) * (uu < 0.45) + np.sin(2 * np.pi * 660 * uu) * (uu >= 0.45)) * np.exp(-((uu % 0.45) * 5)) * 0.03
    s[a:a + n] += ding[:, None]
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1674 + i), st + 0.2, 0.07, (-1) ** i * 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Pagi: Di Atas Fitrah Islam ☀️
Seri Dzikir Harian #167

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Dari 'Abdurrahman bin Abza radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam membaca dzikir ini ketika memasuki waktu pagi, dan membaca "Amsainaa…" ketika sore. (HR. Ahmad no. 15360)

Setiap pagi adalah kesempatan untuk memperbarui ikrar: hidup di atas tauhid, sunnah Nabi, dan millah Ibrahim 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirpagi #fitrahislam #almatsurat #millahibrahim #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 167", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Pagi di Atas", "serif", 122, INK, weight=600), W / 2, 340)
    paste(im, text_img("Fitrah Islam", "serif", 122, ACC, weight=600), W / 2, 460)
    paste(im, text_img("ashbahnaa ‘alaa fithratil islaam", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
