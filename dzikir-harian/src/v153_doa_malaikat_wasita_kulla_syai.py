"""153 · Doa para malaikat pemikul 'Arsy untuk orang beriman "Rabbanaa wasi'ta kulla syai-ir rahmataw wa 'ilmaa…" (QS. Ghafir: 7). Gaya: galaksi spiral & nebula — jutaan titik cahaya berputar, lengan galaksi kian meluas tiap bacaan, meliputi seluruh layar."""
from common import *

NAME = "153_doa_malaikat_rabbana_wasita_kulla_syai"
INK = (240, 238, 252); ACC = (180, 200, 255); BG = (6, 6, 16)
PH = [("رَبَّنَا وَسِعْتَ كُلَّ شَيْءٍ رَحْمَةً وَعِلْمًا", "Rabbanaa wasi‘ta kulla syai-ir rahmataw wa ‘ilmaa", "Ya Rabb kami, rahmat dan ilmu-Mu meliputi segala sesuatu", 90),
      ("فَاغْفِرْ لِلَّذِينَ تَابُوا وَاتَّبَعُوا سَبِيلَكَ", "faghfir lilladziina taabuu wattaba‘uu sabiilak", "maka ampunilah orang-orang yang bertaubat dan mengikuti jalan-Mu", 90),
      ("وَقِهِمْ عَذَابَ الْجَحِيمِ", "wa qihim ‘adzaabal jahiim", "dan peliharalah mereka dari azab neraka", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.3) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1250
NP = 15000


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(153)
    arm = rng.integers(0, 3, NP)
    r = rng.exponential(0.42, NP); r = np.where(r > 1.4, rng.uniform(0.1, 1.2, NP), r); r = np.clip(r, 0.02, 1.4)
    th = arm * 2 * math.pi / 3 + np.log(r + 0.05) * 2.6 + rng.normal(0, 0.28, NP) * (0.4 + r)
    _c["r"] = r.astype(np.float32); _c["th"] = th.astype(np.float32)
    hue = rng.random(NP)
    col = np.where(hue[:, None] < 0.45, np.array([150, 180, 255]), np.where(hue[:, None] < 0.8, np.array([255, 160, 210]), np.array([255, 220, 160])))
    core = np.exp(-r / 0.12)[:, None]
    _c["col"] = (col * (1 - core) + np.array([255, 240, 220]) * core).astype(np.float32)
    _c["br"] = (rng.uniform(0.3, 1.0, NP) * (0.6 + 1.2 * np.exp(-r / 0.25))).astype(np.float32)
    # bintang latar & nebula
    bg = np.zeros((H, W, 3), np.float32) + np.array(BG, np.float32)
    n1 = value_noise(W // 6, H // 6, 3, 2, 1531); n2 = value_noise(W // 6, H // 6, 4, 2, 1532)
    n1 = np.asarray(Image.fromarray((n1 * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))).astype(np.float32) / 255
    n2 = np.asarray(Image.fromarray((n2 * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))).astype(np.float32) / 255
    bg += (np.clip(n1 - 0.4, 0, 1) ** 1.2)[..., None] * np.array([120, 40, 120]) * 2.2
    bg += (np.clip(n2 - 0.45, 0, 1) ** 1.2)[..., None] * np.array([30, 70, 160]) * 2.4
    for k in range(700):
        x, y = rng.integers(0, W), rng.integers(0, H); b = rng.uniform(80, 255)
        bg[y, x] = b
    _c["bg"] = np.clip(bg, 0, 255)
    return _c


def spread(t):
    if FLAGS["cover"]: return 1.0
    s = 0.4
    for st, en, _ in SEQ:
        s += 0.6 / len(SEQ) * ease(clamp((t - st) / (en - st)))
    return s


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    S = spread(t)
    R = 640 * S
    r, th = A["r"], A["th"]
    ang = th + t * (0.06 + 0.03 / (r + 0.5))
    x = (CX + np.cos(ang) * r * R).astype(np.int32)
    y = (CY + np.sin(ang) * r * R * 0.62).astype(np.int32)
    ok = (x >= 0) & (x < W) & (y >= 0) & (y < H)
    acc = np.zeros((H, W, 3), np.float32)
    np.add.at(acc, (y[ok], x[ok]), A["col"][ok] * A["br"][ok, None] * 0.9)
    a8 = Image.fromarray(np.clip(acc * 1.6, 0, 255).astype(np.uint8))
    glow = np.asarray(a8.filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    acc = np.asarray(a8.filter(ImageFilter.GaussianBlur(1.4))).astype(np.float32) * 2.2
    core = np.exp(-(((np.arange(W)[None, :] - CX) / (60 + 40 * S)) ** 2 + ((np.arange(H)[:, None] - CY) / (40 + 25 * S)) ** 2))
    img = A["bg"] + acc + glow * 1.6 + core[..., None] * np.array([255, 230, 200]) * 0.9
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # vinyet atas agar teks terbaca
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(top)
    for yy in range(0, 760, 8): td.rectangle((0, yy, W, yy + 8), fill=(6, 6, 16, int(200 * (1 - yy / 760))))
    c.alpha_composite(top)
    card_intro(c, t, 153, "Doa Malaikat\nuntuk Orang Beriman", "QS. Ghafir: 7", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Para malaikat pemikul ‘Arsy", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("memohonkan ampun untuk kita…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Rahmat-Nya lebih luas", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dari seluruh semesta", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 8, 20), 240)
    card_text(c, t, *T_FAD, "“(Malaikat-malaikat) yang memikul ‘Arsy dan (malaikat) yang berada di sekelilingnya bertasbih dengan memuji Rabbnya dan mereka beriman kepada-Nya serta memohonkan ampunan untuk orang-orang yang beriman (seraya berkata): ‘Ya Rabb kami, rahmat dan ilmu-Mu meliputi segala sesuatu, maka berilah ampunan kepada orang-orang yang bertaubat dan mengikuti jalan-Mu, dan peliharalah mereka dari azab neraka.’”",
              "QS. GHAFIR: 7", INK, ACC, y=920, size=42, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 40, 300, seed=1533, lfo=0.03, depth=0.5) * 0.01
    sv = np.array([spread(tt) for tt in np.arange(0, DUR, 0.1)]); sv = np.interp(u, np.arange(len(sv)) * 0.1, sv)
    pad = sum(np.sin(2 * np.pi * f * u + 0.3 * np.sin(2 * np.pi * 0.07 * u * (i + 1))) * a for i, (f, a) in enumerate(((65.4, 0.5), (98, 0.35), (130.8, 0.3), (196, 0.2), (261.6, 0.12)))) * 0.012 * np.clip(u / 6, 0, 1) * (0.5 + 0.5 * sv)
    shimmer = sum(np.sin(2 * np.pi * f * u) for f in (1568, 1760, 2093)) * 0.0012 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * u)) * sv
    x += np.stack([pad + shimmer, pad * 0.95 + shimmer * 0.8], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 1534 + i), st, 0.07)
        place(s, sfx("sparkle", 1540 + i), st + 0.4, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.4, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Para Malaikat untuk Orang Beriman 🌌
Seri Dzikir Harian #153

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Allah Ta'ala menyebutkan bahwa para malaikat pemikul 'Arsy dan yang berada di sekelilingnya bertasbih, beriman, dan memohonkan ampunan untuk orang-orang beriman dengan doa ini. (QS. Ghafir: 7)

Bayangkan: makhluk mulia di sekitar 'Arsy mendoakan orang yang bertaubat. Jadilah bagian dari mereka yang didoakan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamalaikat #ghafir #taubat #rahmatallah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 153", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Malaikat", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("untuk Orang Beriman", "serif", 92, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbanaa wasi‘ta kulla syai-in", "hand", 58, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
