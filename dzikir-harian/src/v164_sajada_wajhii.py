"""164 · Doa sujud tilawah "Sajada wajhii lilladzii khalaqahu wa syaqqa sam'ahu wa basharahu bihaulihi wa quwwatih" (HR. Abu Dawud 1414, Tirmidzi 580). Gaya: kaligrafi pena buluh (qalam) — tinta hitam ditorehkan dari kanan ke kiri di atas kertas ahar, satu baris per kalimat; putaran kedua menyepuh bingkai iluminasi emas."""
from common import *

NAME = "164_doa_sujud_tilawah_sajada_wajhii"
INK = (40, 28, 20); ACC = (170, 110, 30); BG = (240, 226, 196)
PH = [("سَجَدَ وَجْهِيَ لِلَّذِي خَلَقَهُ", "Sajada wajhiya lilladzii khalaqahu", "Wajahku bersujud kepada Dzat yang menciptakannya", 112),
      ("وَشَقَّ سَمْعَهُ وَبَصَرَهُ", "wa syaqqa sam‘ahu wa basharahu", "dan yang membuka pendengaran serta penglihatannya", 116),
      ("بِحَوْلِهِ وَقُوَّتِهِ", "bihaulihi wa quwwatih", "dengan daya dan kekuatan-Nya", 120)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LINES_Y = [1040, 1300, 1560]
FX0, FY0, FX1, FY1 = 70, 810, W - 70, 1770


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 90, 3, 1641)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = 1 - 0.25 * np.clip(np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 2 - 0.4, 0, 1)
    paper = np.array(BG, np.float32) * (0.96 + 0.06 * n[..., None]) * vig[..., None]
    _c["bg"] = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(_c["bg"])
    for y in LINES_Y: d.line([(FX0 + 60, y + 95), (FX1 - 60, y + 95)], fill=(214, 196, 160), width=2)
    lines = []
    for k, (ar, la, ti, sz) in enumerate(PH):
        im = text_img(ar, "amiri", 170, INK + (255,))
        if im.width > FX1 - FX0 - 120:
            r = (FX1 - FX0 - 120) / im.width; im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        a = np.asarray(im.split()[3]).astype(np.float32) / 255
        nz = value_noise(im.width // 6 + 2, im.height // 6 + 2, 4, 2, 1650 + k)
        nz = np.asarray(Image.fromarray((nz * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC)).astype(np.float32) / 255
        xs = np.arange(im.width, dtype=np.float32)[None, :] / im.width
        order = (1 - xs) * 0.9 + nz * 0.1  # kanan -> kiri
        lines.append((im, a, order))
    _c["lines"] = lines
    # bingkai iluminasi: daftar titik keliling
    per = []
    for v in np.linspace(0, 1, 400):
        L = 2 * (FX1 - FX0) + 2 * (FY1 - FY0); s = v * L
        if s < FX1 - FX0: per.append((FX1 - s, FY0))
        elif s < FX1 - FX0 + FY1 - FY0: per.append((FX0, FY0 + s - (FX1 - FX0)))
        elif s < 2 * (FX1 - FX0) + FY1 - FY0: per.append((FX0 + s - (FX1 - FX0) - (FY1 - FY0), FY1))
        else: per.append((FX1, FY1 - (s - 2 * (FX1 - FX0) - (FY1 - FY0))))
    _c["per"] = per
    return _c


def wprog(k, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[k]
    return clamp((t - s - 0.1) / (e - s - 0.2))


def gprog(t):
    if FLAGS["cover"]: return 1.0
    s = SEQ[3][0]; e = SEQ[-1][1]
    return clamp((t - s) / (e - s))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    pen = None
    for k, (im, a, order) in enumerate(A["lines"]):
        p = wprog(k, t)
        if p <= 0: continue
        m = np.clip((p * 1.08 - order) / 0.04, 0, 1) * a
        ink = np.zeros((im.height, im.width, 4), np.uint8)
        ink[..., :3] = INK; ink[..., 3] = (m * 255).astype(np.uint8)
        L = Image.fromarray(ink, "RGBA")
        x0 = W / 2 - im.width / 2; y0 = LINES_Y[k] - im.height / 2
        c.alpha_composite(L, (int(x0), int(y0)))
        # vokal / harakat kedua kali: kilau emas tipis (putaran 2)
        g2 = wprog(k + 3, t) if k + 3 < len(SEQ) else 0
        if g2 > 0:
            gm = np.clip((g2 * 1.08 - order) / 0.04, 0, 1) * a
            gl = Image.fromarray((gm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))
            G = Image.new("RGBA", im.size, (220, 170, 60, 0)); G.putalpha(gl.point(lambda v: int(v * 0.35)))
            c.alpha_composite(G, (int(x0), int(y0)))
        if 0 < p < 1:
            col = int(clamp(1 - p) * (im.width - 1))
            fx = x0 + col
            ys = np.nonzero(a[:, max(0, col - 6):col + 6].max(axis=1) > 0.3)[0]
            fy = y0 + (ys.mean() if len(ys) else im.height / 2)
            pen = (fx, fy)
    # bingkai emas
    G = gprog(t)
    if G > 0:
        per = A["per"]; n = int(len(per) * G)
        d = ImageDraw.Draw(c)
        if n > 1:
            d.line(per[:n], fill=(190, 140, 50), width=6)
            inner = [(x + (16 if x < W / 2 else -16), y + (16 if y < H / 2 else -16)) for x, y in per[:n]]
            d.line(inner, fill=(150, 100, 40), width=2)
            for j in range(0, n, 10):
                x, y = per[j]
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(210, 160, 60), outline=(140, 90, 30))
        if G >= 1:
            for (x, y) in ((FX0, FY0), (FX1, FY0), (FX0, FY1), (FX1, FY1)):
                for r, cc in ((26, (190, 140, 50)), (16, (240, 226, 196)), (9, (150, 40, 40))):
                    d.ellipse((x - r, y - r, x + r, y + r), fill=cc)
    if pen and not cov:
        fx, fy = pen
        q = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); qd = ImageDraw.Draw(q)
        qd.line([(40, 220), (230, 30)], fill=(150, 110, 60), width=16)
        qd.line([(40, 220), (230, 30)], fill=(190, 150, 90), width=8)
        qd.polygon([(28, 238), (40, 214), (56, 228)], fill=(30, 20, 14))
        paste(c, q, fx + 100, fy - 100)
    card_intro(c, t, 164, "Wajahku Bersujud", "Doa sujud tilawah · HR. Abu Dawud 1414", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat ayat sajdah dibaca,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("seluruh jiwa ikut bersujud…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mata & telinga ini", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("adalah karunia-Nya", "serif", 76, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (242, 230, 204), 250)
    card_text(c, t, *T_FAD, "Dari ‘Aisyah radhiyallahu ‘anha, Rasulullah shallallahu ‘alaihi wa sallam dalam sujud tilawah di malam hari membaca: “Sajada wajhiya lilladzii khalaqahu wa syaqqa sam‘ahu wa basharahu bihaulihi wa quwwatih.”",
              "HR. ABU DAWUD NO. 1414, AT-TIRMIDZI NO. 580", INK, ACC, y=920, size=46, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1642, lfo=0.05, depth=0.3) * 0.004
    act = np.zeros(m)
    for k in range(len(SEQ)):
        s, e, _ = SEQ[k]; act[int((s + 0.1) * SR):int((e - 0.1) * SR)] = 1.0 if k < 3 else 0.0
    scratch = noise_bed(DUR, 1800, 6000, seed=1643, lfo=3.0, depth=0.9)[:, 0] * 0.004 * act
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (146.8, 0.3), (164.8, 0.2), (220, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([scratch + pad, scratch * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop", 1644 + i), st, 0.08)
        if i >= 3: place(s, sfx("sparkle", 1660 + i), st + 0.5, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Sujud Tilawah: Wajahku Bersujud 🖋️
Seri Dzikir Harian #164

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari 'Aisyah radhiyallahu 'anha, Rasulullah shallallahu 'alaihi wa sallam membaca doa ini ketika sujud tilawah (sujud karena membaca ayat sajdah) di malam hari. (HR. Abu Dawud no. 1414, At-Tirmidzi no. 580)

Hafalkan untuk dibaca saat sujud tilawah: pengakuan bahwa mata dan telinga kita adalah karunia-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#sujudtilawah #ayatsajdah #doasujud #kaligrafi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 164", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Wajahku", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Bersujud", "serif", 128, ACC, weight=600), W / 2, 460)
    paste(im, text_img("doa sujud tilawah · sajada wajhiya", "hand", 52, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
