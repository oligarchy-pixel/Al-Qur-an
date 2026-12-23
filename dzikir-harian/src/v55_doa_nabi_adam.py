"""55 · Doa taubat Nabi Adam (QS. Al-A'raf 23). Gaya: lukisan tinta sumi-e — lanskap tergambar goresan demi goresan, matahari merah harapan."""
from common import *

NAME = "55_doa_taubat_nabi_adam"
INK = (40, 36, 34); RED = (176, 52, 44); PAPER = (242, 236, 222)
PH = [("رَبَّنَا ظَلَمْنَا أَنْفُسَنَا", "Rabbanaa zhalamnaa anfusanaa", "Ya Rabb kami, kami telah menzalimi diri kami sendiri", 100),
      ("وَإِنْ لَمْ تَغْفِرْ لَنَا وَتَرْحَمْنَا لَنَكُونَنَّ مِنَ الْخَاسِرِينَ", "wa in lam taghfir lanaa wa tarhamnaa lanakuunanna minal khaasiriin",
       "jika Engkau tidak mengampuni dan merahmati kami, niscaya kami termasuk orang yang merugi", 56)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["adam1", "adam2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GW, GH = W // 2, H // 2
SUN = (720, 930, 80)


def rev(i, t):
    if FLAGS["cover"]: return 1.0
    s, e, nm = SEQ[i]
    return ease(lin(t, s + 0.1, e + 0.9))


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:GH, 0:GW].astype(np.float32)
    X, Y = xx * 2, yy * 2
    rng = np.random.default_rng(55)
    fib = value_noise(GW, GH, 3, 2, 551)
    paper = np.array(PAPER, np.float32)[None, None] * (0.95 + 0.07 * value_noise(GW, GH, 40, 3, 552)[..., None] + 0.03 * fib[..., None])
    _c["paper"] = paper
    n1 = value_noise(GW, 1, 60, 4, 553)[0]; n2 = value_noise(GW, 1, 35, 4, 554)[0]
    xsn = np.arange(GW) * 2
    ridge1 = 1230 - 180 * np.exp(-((xsn - 760) / 260) ** 2) - 120 * np.exp(-((xsn - 330) / 200) ** 2) - 60 * n1
    ridge2 = 1180 - 330 * np.exp(-((xsn - 200) / 230) ** 2) - 80 * np.exp(-((xsn - 560) / 160) ** 2) - 70 * n2 + 120
    mist = 1 - 0.85 * np.exp(-((Y - 1430) / 80) ** 2)
    tex = 0.8 + 0.4 * value_noise(GW, GH, 8, 3, 555)
    def mount(ridge, a, fall):
        dy = Y - ridge[None, :]
        dd = np.where(dy > 0, a * np.exp(-dy / fall) + 0.3 * a * np.exp(-dy / 10), 0)
        dd = np.asarray(Image.fromarray((np.clip(dd, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)), np.float32) / 255
        return np.clip(dd * tex * mist, 0, 1)
    D = [mount(ridge1, 0.32, 200), mount(ridge2, 0.62, 150)]
    # cabang pinus dari kanan atas
    br = Image.new("L", (W, H), 0); d = ImageDraw.Draw(br)
    pts = [(1100, 760), (980, 800), (880, 790), (780, 840), (690, 830)]
    for k in range(len(pts) - 1):
        d.line([pts[k], pts[k + 1]], fill=230, width=int(26 - k * 5))
    for k in range(60):
        f = rng.uniform(0, 1); i = int(f * (len(pts) - 1)); u = f * (len(pts) - 1) - i
        bx = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u; by = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u
        for j in range(5):
            a = math.radians(rng.uniform(200, 340)); L = rng.uniform(26, 50)
            d.line([(bx, by), (bx + math.cos(a) * L, by + math.sin(a) * L)], fill=int(rng.uniform(140, 210)), width=3)
    D.append(np.asarray(br.resize((GW, GH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255 * (0.85 + 0.3 * fib))
    # goresan air
    wa = Image.new("L", (W, H), 0); d = ImageDraw.Draw(wa)
    for k in range(6):
        y = 1580 + k * 38 + rng.uniform(-6, 6); x0 = rng.uniform(60, 380); x1 = x0 + rng.uniform(300, 560)
        xs = np.linspace(x0, x1, 30); ys = y + 6 * np.sin(np.linspace(0, 3, 30) + k)
        for j in range(29):
            wdt = 10 * math.sin(math.pi * j / 29) + 2
            d.line([(xs[j], ys[j]), (xs[j + 1], ys[j + 1])], fill=int(80 + 40 * (k % 3)), width=int(wdt))
    dry = 0.55 + 0.45 * value_noise(GW, GH, 3, 2, 556)
    D.append(np.asarray(wa.resize((GW, GH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255 * dry)
    # burung
    bi = Image.new("L", (W, H), 0); d = ImageDraw.Draw(bi)
    for bx, by, s in ((300, 860, 1.0), (380, 900, 0.8), (250, 930, 0.7)):
        d.line([(bx - 26 * s, by - 8 * s), (bx - 10 * s, by - 2 * s), (bx, by + 6 * s)], fill=220, width=4)
        d.line([(bx, by + 6 * s), (bx + 10 * s, by - 3 * s), (bx + 28 * s, by - 10 * s)], fill=220, width=4)
    D.append(np.asarray(bi.resize((GW, GH), Image.LANCZOS), np.float32) / 255)
    _c["D"] = D
    # arah sapuan per elemen (0..1)
    nz = value_noise(GW, GH, 30, 2, 557) * 0.12
    _c["dir"] = [X / W + nz, X / W + nz, (W - X) / 420 + nz, (X - 40) / 900 + nz, (X - 200) / 250 + nz]
    sm = np.sqrt((X - SUN[0]) ** 2 + (Y - SUN[1]) ** 2)
    _c["sun"] = np.clip((SUN[2] - sm) / 3, 0, 1) * (0.85 + 0.15 * fib)
    # stempel
    st = Image.new("RGBA", (120, 120), RED + (235,)); sd = ImageDraw.Draw(st)
    sd.rectangle((8, 8, 111, 111), outline=(250, 236, 226, 255), width=3)
    lab = text_img("غفران", "amiri_b", 46, (250, 240, 230))
    st.alpha_composite(lab, (60 - lab.width // 2, 60 - lab.height // 2))
    _c["seal"] = st.rotate(3, Image.BICUBIC, expand=True)
    return _c


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    ink = np.zeros((GH, GW), np.float32)
    for i, D in enumerate(A["D"]):
        p = rev(i, t)
        if p <= 0: continue
        m = np.clip((p * 1.25 - A["dir"][i]) / 0.25, 0, 1)
        # tinta merembes sedikit setelah tergores
        ink = 1 - (1 - ink) * (1 - D * m)
    img = A["paper"] * (1 - 0.88 * ink[..., None]) + np.array(INK, np.float32) * 0.88 * ink[..., None] * 0.2
    sp = rev(5, t)
    if sp > 0:
        sa = A["sun"] * sp
        img = img * (1 - sa[..., None] * 0.85) + np.array(RED, np.float32) * sa[..., None] * 0.85
    c = Image.fromarray(img.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    if sp > 0:
        paste(c, A["seal"], 930, 1740, clamp(sp * 1.5), 1.2 - 0.2 * ease(sp))
    # kuas kecil yang sedang menggores (penanda)
    if not cov:
        for i in range(6):
            s, e, nm = SEQ[i]
            if s < t < e + 0.9 and i < 5:
                p = rev(i, t)
                pass
    card_intro(c, t, 55, "Doa Taubat Nabi Adam", "Doa pertama manusia memohon ampun", INK, RED, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap anak Adam pernah bersalah…", "serif", 56, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("dan sebaik-baiknya adalah yang bertaubat", "hand", 54, RED), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, RED, t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 690, RED)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Pintu taubat", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("selalu terbuka", "serif", 76, RED, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1740), (246, 240, 228), 248)
    card_text(c, t, *T_FAD, "“Keduanya berkata: Ya Rabb kami, kami telah menzalimi diri kami sendiri. Jika Engkau tidak mengampuni kami dan tidak merahmati kami, niscaya kami termasuk orang-orang yang merugi.”",
              "QS. AL-A‘RAF: 23", INK, RED, y=860, size=48, label="DALIL", says="Allah Ta‘ala mengisahkan doa Nabi Adam ‘alaihissalam dan Hawa:")
    card_outro(c, t, *T_OUT, INK, RED, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=551, lfo=0.04, depth=0.3) * 0.012
    # nada pentatonik lembut (seperti petikan)
    notes = [220, 261.6, 293.7, 329.6, 392, 440]
    rng = np.random.default_rng(55)
    pl = np.zeros(m, np.float32); tt = 1.5
    while tt < DUR - 4:
        f = notes[rng.integers(len(notes))]; st = int(tt * SR); n = int(2.5 * SR)
        v = np.arange(n) / SR
        if st + n < m: pl[st:st + n] += (np.sin(2 * np.pi * f * v) * np.exp(-v * 2.2) + 0.25 * np.sin(4 * np.pi * f * v) * np.exp(-v * 4)) * 0.018
        tt += rng.uniform(1.6, 3.0)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.3))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pl + pad, pl * 0.85 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("pen", 550 + i), st + 0.15, 0.1, pan=(-1) ** i * 0.3)       # sapuan kuas
        place(s, sfx("paper", 560 + i), st + 0.5, 0.05)
    place(s, sfx("thump", 569), SEQ[5][0] + 1.0, 0.1)                            # stempel
    place(s, sfx("sparkle", 570), T_MSG[0], 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Taubat Nabi Adam ‘alaihissalam 🖌️
Seri Dzikir Harian #55

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "Ya Rabb kami, kami telah menzalimi diri kami sendiri. Jika Engkau tidak mengampuni kami dan tidak merahmati kami, niscaya kami termasuk orang-orang yang merugi."

📖 Dalil
Allah Ta'ala mengisahkan doa Nabi Adam 'alaihissalam dan Hawa setelah keduanya tergelincir: "Keduanya berkata: Ya Rabb kami, kami telah menzalimi diri kami sendiri. Jika Engkau tidak mengampuni kami dan tidak merahmati kami, niscaya kami termasuk orang-orang yang merugi." (QS. Al-A'raf: 23)

Doa pertama manusia memohon ampun — mengakui salah, lalu berharap penuh kepada rahmat Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doataubat #doanabiadam #rabbanazhalamna #istighfar #dzikir #dzikirharian #amalanharian #alquran #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 55", "sans", 32, RED, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Taubat", "serif", 130, INK, weight=600), W / 2, 350)
    paste(im, text_img("Nabi Adam", "serif", 130, INK, weight=600), W / 2, 478)
    paste(im, text_img("rabbanaa zhalamnaa anfusanaa", "hand", 56, RED), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
