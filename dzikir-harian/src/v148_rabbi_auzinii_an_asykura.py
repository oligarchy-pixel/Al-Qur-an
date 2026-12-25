"""148 · "Rabbi auzi'nii an asykura ni'matakal latii an'amta 'alayya wa 'alaa waalidayya…" (QS. Al-Ahqaf: 15). Gaya: sarang lebah heksagonal — sel lilin terisi madu keemasan satu per satu, lebah kecil beterbangan, sel penuh ditutup lilin."""
from common import *

NAME = "148_doa_rabbi_auzinii_an_asykura_nimatak"
INK = (255, 246, 222); ACC = (255, 200, 80); BG = (60, 34, 10)
PH = [("رَبِّ أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ", "Rabbi auzi‘nii an asykura ni‘matak", "Ya Rabbku, tuntunlah aku agar mampu mensyukuri nikmat-Mu", 96),
      ("الَّتِي أَنْعَمْتَ عَلَيَّ وَعَلَى وَالِدَيَّ", "allatii an‘amta ‘alayya wa ‘alaa waalidayya", "yang telah Engkau anugerahkan kepadaku dan kepada kedua orang tuaku", 96),
      ("وَأَنْ أَعْمَلَ صَالِحًا تَرْضَاهُ", "wa an a‘mala shaalihan tardhaah", "dan agar aku dapat beramal saleh yang Engkau ridai", 104),
      ("وَأَصْلِحْ لِي فِي ذُرِّيَّتِي", "wa ashlih lii fii dzurriyyatii", "dan berilah kebaikan kepadaku dengan (memberi kebaikan) kepada anak cucuku", 104),
      ("إِنِّي تُبْتُ إِلَيْكَ وَإِنِّي مِنَ الْمُسْلِمِينَ", "innii tubtu ilaika wa innii minal muslimiin", "sungguh aku bertaubat kepada-Mu, dan sungguh aku termasuk orang muslim", 90)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
R = 64   # jari-jari hex
HW = R * math.sqrt(3)
CY0 = 820


def hexpts(cx, cy, r):
    return [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]


_c = {}
def assets():
    if _c: return _c
    cells = []
    row = 0; y = CY0
    while y < H - 60:
        off = HW / 2 if row % 2 else 0
        x = -HW / 2 + off
        while x < W + HW:
            cells.append((x, y))
            x += HW
        y += R * 1.5; row += 1
    cx, cy = W / 2, 1300
    rng = np.random.default_rng(148)
    cells.sort(key=lambda p: math.hypot(p[0] - cx, (p[1] - cy) * 1.2) + rng.uniform(0, 60))
    _c["cells"] = cells
    bg = vgrad(W, H, [(0, (70, 40, 12)), (0.45, (110, 64, 16)), (1, (52, 28, 8))])
    d = ImageDraw.Draw(bg)
    for (x, y) in cells:
        d.polygon(hexpts(x, y, R - 2), fill=(150, 96, 30), outline=(214, 160, 70))
        d.polygon(hexpts(x, y, R - 12), fill=(88, 52, 16))
    # gradasi agar teks atas terbaca
    top = vgrad(W, 900, [(0, (60, 34, 10)), (0.8, (60, 34, 10)), (1, (60, 34, 10))])
    m = Image.new("L", (W, 900), 0); ImageDraw.Draw(m).rectangle((0, 0, W, 740), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(40))
    bg.paste(top, (0, 0), m)
    _c["bg"] = bg
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0] + 1.0))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    cells = A["cells"]; N = len(cells)
    p = progress(t) * (N * 0.75 + 6)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(L2)
    for i, (x, y) in enumerate(cells):
        k = clamp((p - i) / 6.0)
        if k <= 0: continue
        if y < 700: continue
        # madu naik dari bawah sel
        r = R - 12
        hpts = hexpts(x, y, r)
        lvl = y + r - 2 * r * ease(k)
        poly = []
        for j in range(6):
            a, b = hpts[j], hpts[(j + 1) % 6]
            for q in np.linspace(0, 1, 6):
                px, py = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
                poly.append((px, max(py, lvl)))
        d.polygon(poly, fill=(236, 156, 30, 235))
        if k >= 1:
            d.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2), fill=(255, 226, 140, 160))
        cap = clamp((p - i - 30) / 8.0)
        if cap > 0:
            d2.polygon(hexpts(x, y, (R - 12) * cap), fill=(255, 226, 150, int(110 * cap)))
    c.alpha_composite(L); c.alpha_composite(L2)
    # lebah
    if not cov:
        for b in range(4):
            bx = W / 2 + 380 * math.sin(t * (0.5 + b * 0.13) + b * 1.7)
            by = 1150 + 300 * math.sin(t * (0.7 + b * 0.11) + b) + 80 * math.sin(t * 3 + b)
            B = Image.new("RGBA", (90, 70), (0, 0, 0, 0)); g = ImageDraw.Draw(B)
            fl = abs(math.sin(t * 40 + b))
            g.ellipse((30, 4, 60, 30 - 14 * fl), fill=(240, 246, 255, 170)); g.ellipse((40, 4, 70, 30 - 14 * fl), fill=(240, 246, 255, 150))
            g.ellipse((14, 24, 76, 58), fill=(250, 196, 40))
            for sx in (32, 48, 62): g.rectangle((sx, 26, sx + 7, 56), fill=(40, 24, 10))
            g.ellipse((8, 30, 26, 50), fill=(40, 24, 10))
            dirx = math.cos(t * (0.5 + b * 0.13) + b * 1.7)
            if dirx > 0: B = B.transpose(Image.FLIP_LEFT_RIGHT)
            paste(c, B, bx, by, 1.0, 1.5)
    card_intro(c, t, 148, "Tuntun Aku\nuntuk Bersyukur", "QS. Al-Ahqaf: 15 · doa usia 40 tahun", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Nikmat untuk orang tua, diri,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan anak cucu, seperti madu yang terus mengalir…", "hand", 50, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 5, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Syukur yang manis", "serif", 78, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("lintas generasi", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (46, 26, 8), 246)
    card_text(c, t, *T_FAD, "“…Sehingga apabila dia (anak itu) telah dewasa dan umurnya mencapai empat puluh tahun, dia berdoa: ‘Ya Rabbku, tuntunlah aku agar mampu mensyukuri nikmat-Mu yang telah Engkau anugerahkan kepadaku dan kepada kedua orang tuaku, dan agar aku dapat beramal saleh yang Engkau ridai, dan berilah kebaikan kepadaku dengan (memberi kebaikan) kepada anak cucuku. Sungguh aku bertaubat kepada-Mu dan sungguh aku termasuk orang muslim.’”",
              "QS. AL-AHQAF: 15", INK, ACC, y=920, size=40, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 500, seed=1481, lfo=0.05, depth=0.4) * 0.006
    buzz = np.sin(2 * np.pi * 220 * u + 3 * np.sin(2 * np.pi * 6 * u)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * u)) * 0.0025
    buzz *= np.clip((u - 9) / 2, 0, 1) * np.clip((T_FAD[0] - u) / 2, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([buzz + pad, buzz * 0.7 + pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1482)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop", 1483 + i), st + 0.2, 0.14)
        for k in range(3): place(s, sfx("drop", 1500 + i * 3 + k), st + rng.uniform(1, en - st), 0.06, rng.uniform(-0.5, 0.5))
    place(s, sfx("sparkle", 1530), SEQ[-1][1] + 0.4, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Syukur untuk Diri, Orang Tua & Anak Cucu 🍯
Seri Dzikir Harian #148

{PH[0][0]} {PH[1][0]}
{PH[2][0]} {PH[3][0]}
{PH[4][0]}

{', '.join(p[1] for p in PH)}.

Artinya: "{PH[0][2]} {PH[1][2]}, {PH[2][2]}, {PH[3][2]}. {PH[4][2]}."

📖 Dalil
QS. Al-Ahqaf: 15. Allah menyebutkan doa ini sebagai doa seorang hamba ketika telah dewasa dan mencapai usia empat puluh tahun.

Syukur kita, bakti kepada orang tua, dan kebaikan untuk anak cucu: semuanya dalam satu doa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasyukur #alahqaf #doaorangtua #doaquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 148", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tuntun Aku", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("untuk Bersyukur", "serif", 108, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbi auzi‘nii an asykura ni‘matak", "hand", 54, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
