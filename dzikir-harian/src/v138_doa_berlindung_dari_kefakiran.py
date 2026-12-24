"""138 · "Allaahumma innii a'uudzu bika minal faqri wal qillati wadz dzillah, wa a'uudzu bika min an azhlima au uzhlam" (HR. Abu Dawud 1544, An-Nasa'i 5460). Gaya: gembok & rantai kuningan — tiga gembok terbuka satu per satu oleh anak kunci, rantai pun jatuh."""
from common import *
from common import _fft_filter

NAME = "138_doa_berlindung_dari_kefakiran_dan_kezaliman"
INK = (244, 236, 220); ACC = (232, 190, 100); BG = (24, 26, 30)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْفَقْرِ", "Allaahumma innii a‘uudzu bika minal faqri", "Ya Allah, aku berlindung kepada-Mu dari kefakiran", 92),
      ("وَالْقِلَّةِ وَالذِّلَّةِ", "wal qillati wadz dzillah", "kekurangan, dan kehinaan", 112),
      ("وَأَعُوذُ بِكَ مِنْ أَنْ أَظْلِمَ أَوْ أُظْلَمَ", "wa a‘uudzu bika min an azhlima au uzhlam", "dan aku berlindung kepada-Mu dari menzalimi atau dizalimi", 90)]
LAB = ["KEFAKIRAN", "KEKURANGAN\n& KEHINAAN", "MENZALIMI\n& DIZALIMI"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LX = [190, 540, 890]; LY = 1360; CHAIN_Y = 1150


def brass(w, h, r):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = 0.65 + 0.35 * np.cos((xx / w - 0.35) * 3.0) + 0.12 * np.sin(yy / h * 9)
    col = np.array((210, 160, 70), np.float32)[None, None, :] * g[..., None]
    hl = np.exp(-((xx / w - 0.28) / 0.07) ** 2) * 0.6
    col = col + 255 * hl[..., None] * 0.6
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA"); im.putalpha(m)
    d = ImageDraw.Draw(im)
    d.ellipse((w / 2 - 16, h * 0.42 - 16, w / 2 + 16, h * 0.42 + 16), fill=(30, 22, 14))
    d.polygon([(w / 2 - 9, h * 0.42), (w / 2 + 9, h * 0.42), (w / 2 + 14, h * 0.7), (w / 2 - 14, h * 0.7)], fill=(30, 22, 14))
    d.rounded_rectangle((3, 3, w - 4, h - 4), r, outline=(120, 84, 34), width=4)
    return im


_c = {}
def assets():
    if _c: return _c
    _c["body"] = brass(260, 220, 32)
    k = Image.new("RGBA", (220, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.ellipse((0, 5, 60, 65), outline=(230, 190, 90), width=14)
    d.rectangle((54, 28, 200, 42), fill=(230, 190, 90))
    for x in (150, 175, 195): d.rectangle((x, 42, x + 12, 60), fill=(230, 190, 90))
    _c["key"] = k
    bg = vgrad(W, H, [(0, (30, 32, 38)), (1, (16, 16, 20))])
    d = ImageDraw.Draw(bg)
    for y in range(820, H, 90):
        d.line([(0, y), (W, y)], fill=(36, 38, 44), width=2)
    _c["bg"] = bg
    return _c


def unlock(k, t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[k][0] - 1.6) / 0.6)


def chain(d, x0, x1, y, sag, fall, t, seed):
    rng = np.random.default_rng(seed)
    n = int(abs(x1 - x0) / 34)
    for i in range(n):
        u = (i + 0.5) / n
        x = x0 + (x1 - x0) * u
        yy = y + sag * math.sin(math.pi * u)
        if fall > 0:
            yy += 1600 * fall * fall * (0.6 + 0.4 * rng.random()); x += rng.normal(0, 40) * fall
        if yy > H + 40: continue
        col = (170, 170, 176) if i % 2 else (130, 130, 138)
        if i % 2:
            d.ellipse((x - 20, yy - 9, x + 20, yy + 9), outline=col, width=6)
        else:
            d.ellipse((x - 9, yy - 18, x + 9, yy + 18), outline=col, width=6)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # rantai di antara gembok
    pts = [-60] + LX + [W + 60]
    for i in range(4):
        x0, x1 = pts[i], pts[i + 1]
        fa = []
        if i > 0: fa.append(unlock(i - 1, t))
        if i < 3: fa.append(unlock(i, t))
        fall = clamp((max(fa) - 0.4) / 0.6) if fa else 0
        fall = ease(clamp((t - SEQ[min(i, 2)][0] - 2.2) / 1.2)) if not cov and max(fa) >= 1 else (1.0 if cov else 0)
        chain(d, x0 + 30, x1 - 30, CHAIN_Y, 50, fall, t, 1380 + i)
    c.alpha_composite(L)
    for k, x in enumerate(LX):
        u = unlock(k, t)
        glow = 0 if cov else window(t, SEQ[k + 3][0], SEQ[k + 3][0] + 2.5, 0.3, 1.5)
        if glow > 0 or (cov and True):
            paste(c, radial_glow(220, (255, 210, 120, int(120 * (glow if not cov else 0.5))), 1.6), x, LY)
        # sengkang (shackle) terangkat & berputar saat terbuka
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        lift = 55 * ease(u)
        sx = x - 72; sy = LY - 110 - lift
        d.arc((sx - 12, sy - 140, sx + 156, sy + 40), 180, 360, fill=(190, 190, 200), width=30)
        d.line([(sx + 3, sy - 50), (sx + 3, sy + 50 + lift)], fill=(190, 190, 200), width=30)
        if u < 0.5:
            d.line([(sx + 141, sy - 50), (sx + 141, sy + 50 + lift)], fill=(190, 190, 200), width=30)
        else:
            d.line([(sx + 141, sy - 50), (sx + 141, sy + 12)], fill=(190, 190, 200), width=30)
        c.alpha_composite(L)
        paste(c, A["body"], x, LY)
        paste(c, text_img(LAB[k], "sans", 28, ACC, weight=700, track=3, gap=1.1), x, LY + 185, 0.9)
        # anak kunci datang, masuk, berputar
        if not cov:
            s = SEQ[k][0]
            p_in = ease(clamp((t - s - 0.2) / 1.2)); rot = ease(clamp((t - s - 1.4) / 0.5)); out = ease(clamp((t - s - 2.4) / 0.8))
            if 0 < p_in and out < 1:
                ki = A["key"].rotate(90 - 90 * rot, expand=True, resample=Image.BICUBIC)
                ky = LY + 300 - (300 - 70) * p_in + 200 * out
                paste(c, ki.rotate(0), x, ky, 1 - out)
    card_intro(c, t, 138, "Berlindung dari\nKefakiran & Kezaliman", "Doa perlindungan harta & kehormatan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Kemiskinan bisa membelenggu,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kezaliman bisa merantai…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hanya Allah yang mampu", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("membuka setiap belenggu", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (20, 20, 24), 246)
    card_text(c, t, *T_FAD, "“Berlindunglah kalian kepada Allah dari kefakiran, kekurangan, dan kehinaan, serta dari menzalimi atau dizalimi.”",
              "HR. ABU DAWUD NO. 1544 · AN-NASA’I NO. 5460 (SHAHIH)", INK, ACC, y=900, size=52, label="DALIL")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 400, seed=1381, lfo=0.05, depth=0.4) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (116.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1382)
    for k in range(3):
        st = SEQ[k][0]
        place(s, sfx("tick", 1383 + k), st + 1.3, 0.25, (LX[k] - 540) / 600)
        place(s, sfx("tick", 1390 + k), st + 1.6, 0.25, (LX[k] - 540) / 600)
        place(s, sfx("thump", 1395 + k), st + 1.9, 0.25, (LX[k] - 540) / 600)
        for j in range(8):
            place(s, sfx("bead", 1400 + k * 10 + j), st + 2.4 + j * 0.07 + rng.uniform(0, 0.05), 0.12, rng.uniform(-0.6, 0.6))
    for k in range(3, 6):
        place(s, sfx("sparkle", 1430 + k), SEQ[k][0] + 0.2, 0.08)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Kefakiran & Kezaliman 🔓
Seri Dzikir Harian #138

{PH[0][0]} {PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Berlindunglah kalian kepada Allah dari kefakiran, kekurangan, dan kehinaan, serta dari menzalimi atau dizalimi." (HR. Abu Dawud no. 1544, An-Nasa'i no. 5460, dishahihkan Al-Albani)

Bukan hanya berlindung dari dizalimi, tetapi juga dari menzalimi orang lain 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #doarezeki #kezaliman #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (24, 26, 30), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 138", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Kefakiran & Kezaliman", "serif", 86, ACC, weight=600), W / 2, 455)
    paste(im, text_img("min an azhlima au uzhlam", "hand", 60, INK), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
