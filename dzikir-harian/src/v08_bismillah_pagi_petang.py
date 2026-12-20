"""08 · Bismillahilladzi laa yadhurru… 3× pagi & petang (HR. Abu Dawud 5088, Tirmidzi 3388). Gaya: paper-cut berlapis."""
from common import *
from common import _fft_filter
from v04_kebun_kurma import birds
from v02_istighfar_100 import crickets

NAME = "08_bismillah_pagi_petang"
INK = (40, 46, 70); ACC_M = (214, 110, 80); ACC_E = (120, 80, 170)
AR = "بِسْمِ اللهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ"
LA = "Bismillaahilladzii laa yadhurru ma'asmihii syai-un fil ardhi wa laa fis samaa-i wa huwas samii'ul 'aliim"
ME = "Dengan nama Allah, yang bersama nama-Nya tidak ada sesuatu pun di bumi maupun di langit yang dapat membahayakan. Dia Maha Mendengar lagi Maha Mengetahui."
T0, DT = 3.6, 7.1
TM = [T0 + i * DT for i in range(3)]
TR = (TM[-1] + DT, TM[-1] + DT + 2.4)
TEV = [TR[1] + i * DT for i in range(3)]
TE = TEV[-1] + DT
T_FAD = (TE + 0.2, TE + 7.2)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4

SKY_M = [(0, (186, 224, 228)), (1, (255, 222, 200))]
SKY_E = [(0, (64, 56, 118)), (1, (250, 150, 112))]
HILL_M = [(176, 214, 204), (136, 194, 178), (100, 168, 152), (72, 142, 126), (52, 112, 100)]
HILL_E = [(156, 104, 150), (120, 82, 138), (88, 62, 118), (62, 46, 98), (40, 30, 72)]
BASE = [1180, 1320, 1470, 1620, 1770]

_c = {}
def assets():
    if _c: return _c
    xs = np.arange(-10, W + 20, 8)
    masks, shadows = [], []
    for i, b in enumerate(BASE):
        r = np.random.default_rng(i + 50)
        f1, f2, p1, p2 = 180 + r.random() * 160, 60 + r.random() * 50, r.random() * 6, r.random() * 6
        amp = 70 - i * 6
        pts = [(x, b + amp * math.sin(x / f1 + p1) + amp * 0.35 * math.sin(x / f2 + p2)) for x in xs]
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(pts + [(W + 20, H), (-10, H)], fill=255)
        sh = Image.new("L", (W, H), 0); sh.paste(m, (0, -10))
        masks.append(m); shadows.append(sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.45)))
    _c["masks"], _c["shadows"] = masks, shadows
    g = (np.random.default_rng(1).random((H, W)) * 255).astype(np.uint8)
    grain = Image.fromarray(g).filter(ImageFilter.GaussianBlur(0.6))
    gr = Image.new("RGBA", (W, H), (255, 255, 255, 0)); gr.putalpha(grain.point(lambda v: int(abs(v - 128) * 0.12)))
    _c["grain"] = gr
    # awan kertas
    cl = Image.new("L", (360, 160), 0); d = ImageDraw.Draw(cl)
    for x, y, r in ((90, 100, 55), (170, 75, 70), (250, 100, 55), (170, 115, 50)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    d.rectangle((60, 100, 300, 150), fill=255)
    _c["cloud"] = cl
    _c["cloudsh"] = cl.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.35))
    return _c


def solid(col, mask):
    im = Image.new("RGBA", mask.size, col + (0,)); im.putalpha(mask); return im


def daymix(t):
    m = ease(lin(t, TR[0], TR[1]))
    return m * (1 - ease(lin(t, T_OUT[1] - 0.2, DUR)))


def sun_pos(t):
    if t < TR[0]:
        u = ease(lin(t, T0 - 1, TM[-1] + DT)); return 200 + 300 * u, 1300 - 280 * u
    if t < TEV[0]:
        u = ease(lin(t, TR[0], TR[1])); return 500 + 80 * u, 1020
    u = ease(lin(t, TEV[0], TE + 2)); return 580 + 300 * u, 1020 + 330 * u


def frame(t):
    A = assets()
    m = daymix(t)
    top = mix(SKY_M[0][1], SKY_E[0][1], m); bot = mix(SKY_M[1][1], SKY_E[1][1], m)
    c = vgrad(W, H, [(0, top), (0.62, bot), (1, bot)])
    sx, sy = sun_pos(t)
    if t > T_OUT[1] - 0.2: sx, sy = sun_pos(T0 - 1)
    scol = mix((255, 236, 170), (255, 170, 110), m)
    for k, rr in enumerate((150, 118, 88)):   # matahari kertas berlapis
        paste(c, radial_glow(rr + 30, (0, 0, 0, 50), 2), sx, sy + 10)
        d = ImageDraw.Draw(c)
        cc = mix(scol, (255, 255, 240), k * 0.25)
        d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=cc + (255,))
    for i, (cx0, cy, sp, s) in enumerate(((100, 1110, 14, 0.8), (700, 1040, 9, 0.6), (420, 1170, 11, 0.5))):
        x = (cx0 + t * sp) % (W + 400) - 200
        cl = A["cloud"].resize((int(360 * s), int(160 * s)))
        paste(c, solid((0, 0, 0), A["cloudsh"].resize(cl.size)), x, cy + 10)
        paste(c, solid(mix((255, 250, 245), (235, 200, 220), m), cl), x, cy)
    for i in range(5):
        c.alpha_composite(solid((20, 10, 30), A["shadows"][i]))
        c.alpha_composite(solid(mix(HILL_M[i], HILL_E[i], m), A["masks"][i]))
    c.alpha_composite(A["grain"])
    acc = mix(ACC_M, ACC_E, m)

    card_intro(c, t, 8, "Perisai Pagi & Petang", "Bismillahilladzi laa yadhurru… 3× pagi, 3× petang", INK, acc, y=560)
    ha = window(t, T0 - 0.5, TE + 0.4, 0.5, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        card = Image.new("RGBA", (980, 640), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
        dc.rounded_rectangle((10, 10, 970, 630), 36, fill=(255, 252, 246, 245))
        sh = Image.new("RGBA", (1020, 680), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 30, 1000, 660), 36, fill=(30, 20, 40, 70))
        paste(c, sh.filter(ImageFilter.GaussianBlur(12)), W / 2, 470, ha)
        paste(c, card, W / 2, 460, ha)
        paste(c, text_img(AR, "amiri_b", 60, INK, max_w=900, gap=1.5), W / 2, 330, ha)
        paste(c, text_img(LA, "serif", 33, acc, max_w=880, weight=700, gap=1.1), W / 2, 560, ha)
        paste(c, text_img(ME, "sans", 23, INK, max_w=860, weight=400, gap=1.3), W / 2, 680, ha * 0.8)
        # sesi + titik
        eve = t >= TR[0] + 1.2
        times = TEV if eve else TM
        n = sum(1 for x in times if t >= x)
        lab_a = 1 - 0.0
        paste(c, text_img("PETANG" if eve else "PAGI", "sans", 34, acc, weight=700, track=10), W / 2, 880, ha * (1 - window(t, TR[0], TR[1] + 0.6, 0.5, 0.5) * 0.9))
        d = ImageDraw.Draw(c, "RGBA")
        for i in range(3):
            x = W / 2 + (i - 1) * 90; y = 960
            on = i < n
            pk = 1 + 0.25 * (1 - ease_out(lin(t, times[i], times[i] + 0.5))) if on else 1
            r = 26 * pk
            d.ellipse((x - r + 3, y - r + 6, x + r + 3, y + r + 6), fill=(30, 20, 40, int(60 * ha)))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(acc if on else (255, 252, 246)) + (int(255 * ha),))
            if not on: d.ellipse((x - r, y - r, x + r, y + r), outline=acc + (int(200 * ha),), width=3)
        if n and t - times[n - 1] < 0.8 or eve and n == 0:
            pass
    card_text(c, t, *T_FAD, "“Tidaklah seorang hamba mengucapkannya tiga kali di pagi hari dan tiga kali di petang hari, melainkan tidak ada sesuatu pun yang membahayakannya.”",
              "HR. ABU DAWUD 5088 · TIRMIDZI 3388", INK if m < 0.5 else (255, 250, 240), acc if m < 0.5 else (255, 214, 170), y=540, size=52)
    card_outro(c, t, *T_OUT, INK, acc, dy=-330)
    watermark(c)
    return c


def audio():
    n = int(DUR * SR); tt = np.arange(n) / SR
    m = np.clip((tt - TR[0]) / (TR[1] - TR[0]), 0, 1)
    m = m * (1 - np.clip((tt - (T_OUT[1] - 0.2)) / (DUR - T_OUT[1] + 0.2), 0, 1))
    x = noise_bed(DUR, 100, 1200, seed=44, lfo=0.06) * 0.05
    x += birds(DUR, seed=8) * 0.06 * (1 - m)[:, None] + crickets(DUR, seed=5) * 0.03 * m[:, None]
    s = np.zeros_like(x)
    for tm in TM + TEV:
        place(s, sfx("paper", int(tm * 10)), tm, 0.35)
        place(s, sfx("thump"), tm, 0.25)
    place(s, sfx("whoosh"), TR[0], 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.15)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.3, 0.2), np.zeros_like(x), [(tm + 0.25, 'bismillah') for tm in TM + TEV])))


CAPTION = f"""
Perisai Pagi & Petang 🌅🌇 Bismillahilladzi Laa Yadhurru
Seri Dzikir Harian #08

{AR}

{LA}

Artinya: "{ME}"

Dibaca 3× di pagi hari dan 3× di petang hari.

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Tidaklah seorang hamba mengucapkan di pagi setiap hari dan di petang setiap malam: Bismillaahilladzii laa yadhurru ma'asmihii syai-un fil ardhi wa laa fis samaa-i wa huwas samii'ul 'aliim tiga kali, melainkan tidak ada sesuatu pun yang membahayakannya." (HR. Abu Dawud no. 5088 & Tirmidzi no. 3388; Tirmidzi: hasan shahih)

Cuma butuh kurang dari 1 menit — jangan sampai terlewat ya 🤍

💾 Simpan · 📤 Bagikan, lindungi keluarga dengan dzikir
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirpagi #dzikirpetang #dzikirpagipetang #almatsurat #doaperlindungan #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #pengingatdiri
"""


def cover(im):
    a = np.zeros((820, W, 4), np.uint8); a[..., :3] = (255, 244, 236)
    a[..., 3] = np.linspace(235, 0, 820)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 08", "sans", 32, ACC_M, weight=700, track=7), W / 2, 170)
    paste(im, text_img("Perisai\nPagi & Petang", "serif", 128, INK, weight=700, gap=0.95), W / 2, 380)
    paste(im, text_img("3× pagi  ·  3× petang", "sans", 50, ACC_M, weight=700), W / 2, 600)
    paste(im, text_img("بِسْمِ اللهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ", "amiri_b", 62, INK), W / 2, 700)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TM[1] + 1.5, cover, DUR)
