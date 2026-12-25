"""161 · Doa ketika takut/terkejut dalam tidur "A'uudzu bikalimaatillaahit taammaati min ghadhabihi wa 'iqaabihi wa syarri 'ibaadihi, wa min hamazaatisy syayaathiini wa an yahdhuruun" (HR. Abu Dawud 3893, Tirmidzi 3528). Gaya: lampu proyektor bintang di kamar tidur gelap — bayang-bayang menakutkan di sudut kamar memudar, digantikan bintang dan bulan sabit yang berputar lembut di dinding."""
from common import *

NAME = "161_doa_ketika_takut_dalam_tidur"
INK = (236, 236, 255); ACC = (255, 210, 130); BG = (10, 10, 26)
PH = [("أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ غَضَبِهِ وَعِقَابِهِ", "A‘uudzu bikalimaatillaahit taammaati min ghadhabihi wa ‘iqaabihi", "Aku berlindung dengan kalimat-kalimat Allah yang sempurna dari murka-Nya dan siksa-Nya", 60),
      ("وَشَرِّ عِبَادِهِ", "wa syarri ‘ibaadihi", "dan dari kejahatan hamba-hamba-Nya", 120),
      ("وَمِنْ هَمَزَاتِ الشَّيَاطِينِ وَأَنْ يَحْضُرُونِ", "wa min hamazaatisy syayaathiini wa an yahdhuruun", "dan dari bisikan setan-setan serta dari kedatangan mereka kepadaku", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LX, LY = 540, 1640


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(161)
    room = vgrad(W, H, [(0, (14, 14, 32)), (0.55, (20, 18, 40)), (1, (12, 10, 22))])
    d = ImageDraw.Draw(room)
    d.polygon([(0, 1400), (W, 1400), (W, H), (0, H)], fill=(18, 14, 28))
    d.line([(0, 1400), (W, 1400)], fill=(34, 30, 52), width=3)
    # jendela bertirai
    d.rounded_rectangle((680, 820, 960, 1180), 10, fill=(22, 24, 50), outline=(40, 40, 70), width=6)
    d.line([(820, 820), (820, 1180)], fill=(40, 40, 70), width=5)
    d.polygon([(660, 800), (760, 800), (720, 1220), (650, 1220)], fill=(36, 26, 50))
    d.polygon([(880, 800), (980, 800), (990, 1220), (920, 1220)], fill=(36, 26, 50))
    # meja nakas
    d.rounded_rectangle((LX - 170, LY + 50, LX + 170, LY + 260), 12, fill=(46, 30, 28))
    d.rectangle((LX - 170, LY + 40, LX + 170, LY + 64), fill=(60, 40, 34))
    _c["room"] = room
    # lapisan bintang lebar (dua kali lebar layar untuk diputar)
    SW = 2 * W
    L = Image.new("RGBA", (SW, 1400), (0, 0, 0, 0))
    for k in range(260):
        x, y = rng.uniform(0, SW), rng.uniform(60, 1380)
        r = rng.uniform(6, 18) if rng.random() < 0.25 else rng.uniform(2, 6)
        col = (255, 230, 170) if rng.random() < 0.5 else (190, 210, 255)
        g = radial_glow(int(r * 3), col + (255,), 1.6)
        L.alpha_composite(g, (int(x - g.width / 2) % SW, int(y - g.height / 2)))
        if r > 10:
            star = star_poly(x % SW, y, r * 1.2, r * 0.5, 5)
            ImageDraw.Draw(L).polygon(star, fill=col + (255,))
    for x, y in ((300, 260), (1400, 520), (1900, 900)):
        m = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
        md.ellipse((10, 10, 110, 110), fill=(255, 230, 170, 255)); md.ellipse((40, 0, 130, 100), fill=(0, 0, 0, 0))
        L.alpha_composite(m.filter(ImageFilter.GaussianBlur(1)), (x, y))
        L.alpha_composite(radial_glow(120, (255, 220, 150, 60), 2.0), (x - 60, y - 60))
    _c["stars"] = L
    # bayangan menakutkan di sudut
    S = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(S)
    for k in range(40):
        side = k % 2
        x = rng.uniform(-60, 260) if side == 0 else rng.uniform(W - 260, W + 60)
        y = rng.uniform(700, 1500)
        r = rng.uniform(60, 180)
        sd.ellipse((x - r, y - r * 1.4, x + r, y + r * 1.4), fill=255)
    _c["shadow"] = S.filter(ImageFilter.GaussianBlur(40))
    yy, xx = np.mgrid[0:1400, 0:W].astype(np.float32)
    beam = np.clip(1 - np.hypot((xx - LX) / 1300, (yy - LY) / 1500), 0, 1) ** 0.35
    _c["beam"] = Image.fromarray((beam * 255).astype(np.uint8))
    return _c


def star_poly(cx, cy, R, r, n):
    pts = []
    for k in range(2 * n):
        a = -math.pi / 2 + k * math.pi / n
        rr = R if k % 2 == 0 else r
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return pts


def calm(t):
    if FLAGS["cover"]: return 1.0
    return sum(clamp((t - s) / (e - s + 0.5)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["room"].copy()
    C = calm(t)
    on = 1.0 if cov else clamp((t - SEQ[0][0] + 0.8) / 1.2)
    # bayangan
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    wob = 0 if cov else int(12 * math.sin(t * 0.8))
    sh.putalpha(A["shadow"].point(lambda v: int(v * 0.7 * (1 - C))))
    c.alpha_composite(sh, (wob, 0))
    # bintang berputar
    off = 0 if cov else int(t * 18) % (2 * W)
    st = A["stars"]
    crop = Image.new("RGBA", (W, 1400), (0, 0, 0, 0))
    crop.alpha_composite(st.crop((off, 0, min(off + W, 2 * W), 1400)), (0, 0))
    if off + W > 2 * W: crop.alpha_composite(st.crop((0, 0, off + W - 2 * W, 1400)), (2 * W - off, 0))
    k = on * (0.25 + 0.75 * C)
    msk = A["beam"].point(lambda v: int(v * k))
    from PIL import ImageChops
    crop.putalpha(ImageChops.multiply(crop.split()[3], msk))
    c.alpha_composite(crop, (0, 0))
    # lampu
    paste(c, radial_glow(int(220 + 60 * C), (255, 200, 120, int(150 * on)), 2.0), LX, LY)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((LX - 70, LY, LX + 70, LY + 44), 10, fill=(50, 40, 60))
    d.chord((LX - 90, LY - 120, LX + 90, LY + 60), 180, 360, fill=mix((60, 50, 70), (255, 220, 160), on * 0.9))
    for kx in range(-3, 4):
        for ky in range(3):
            a = math.pi + (kx + 3.5) / 7.5 * math.pi
            r = 30 + ky * 22
            hx, hy = LX + math.cos(a) * r * (1.6 - ky * 0.2), LY - 30 + math.sin(a) * r * 0.9
            if hy < LY - 4: d.ellipse((hx - 4, hy - 4, hx + 4, hy + 4), fill=mix((80, 70, 90), (255, 255, 230), on))
    card_intro(c, t, 161, "Saat Terbangun\nKetakutan", "Doa ketika takut dalam tidur · HR. Abu Dawud", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Terbangun di tengah malam, dada berdebar,", "serif", 52, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kamar terasa gelap dan sunyi…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 720, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tenanglah,", "serif", 84, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("kalimat Allah menjagamu", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (12, 12, 30), 246)
    card_text(c, t, *T_FAD, "“Apabila salah seorang dari kalian terkejut (ketakutan) dalam tidurnya, hendaklah ia mengucapkan: A‘uudzu bikalimaatillaahit taammaati min ghadhabihi wa ‘iqaabihi wa syarri ‘ibaadihi, wa min hamazaatisy syayaathiini wa an yahdhuruun. Maka sungguh, ia tidak akan membahayakannya.”",
              "HR. ABU DAWUD NO. 3893, AT-TIRMIDZI NO. 3528", INK, ACC, y=920, size=44, label="DALIL")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    cv = np.array([calm(tt) for tt in np.arange(0, DUR, 0.1)]); cv = np.interp(u, np.arange(len(cv)) * 0.1, cv)
    wind = noise_bed(DUR, 60, 400, seed=1611, lfo=0.15, depth=0.8) * (0.014 * (1 - cv) + 0.003)[:, None]
    crick = np.sin(2 * np.pi * 4300 * u) * (np.sin(2 * np.pi * 22 * u) > 0.6) * (np.sin(2 * np.pi * 0.4 * u) > 0.2) * 0.0015 * cv
    box = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((523.3, 0.4), (659.3, 0.3), (784, 0.25))) * (np.sin(2 * np.pi * 0.5 * u) * 0.5 + 0.5) * 0.004 * cv
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((87.3, 0.45), (110, 0.3), (130.8, 0.25))) * 0.011 * np.clip(u / 5, 0, 1)
    x = wind + np.stack([crick + box + pad, crick * 0.7 + box + pad], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("tick", 1612), SEQ[0][0] - 0.8, 0.15)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1613 + i), st + 0.3, 0.08, (-1) ** i * 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Takut atau Terkejut dalam Tidur 🌙
Seri Dzikir Harian #161

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila salah seorang dari kalian terkejut (ketakutan) dalam tidurnya, hendaklah ia membaca doa ini, maka sungguh hal itu tidak akan membahayakannya." (HR. Abu Dawud no. 3893, At-Tirmidzi no. 3528)

Ajarkan juga kepada anak-anak yang sering takut gelap atau mimpi buruk 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doatidur #doamimpiburuk #doaanak #perlindungan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 161", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Terbangun", "serif", 116, INK, weight=600), W / 2, 340)
    paste(im, text_img("Ketakutan", "serif", 124, ACC, weight=600), W / 2, 460)
    paste(im, text_img("a‘uudzu bikalimaatillaahit taammaati", "hand", 52, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
