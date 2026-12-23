"""68 · Doa Nabi Ibrahim agar menegakkan shalat (QS. Ibrahim: 40). Gaya: batik kawung — malam dicanting, lalu diwarnai sogan & nila."""
from common import *
from PIL import ImageChops

NAME = "68_doa_nabi_ibrahim_mendirikan_shalat"
MORI = (242, 234, 216); SOGAN = (140, 84, 44); NILA = (34, 46, 84); INK = (52, 34, 22); ACC = (168, 98, 40); GOLD = (214, 170, 90)
PH = [("رَبِّ اجْعَلْنِي مُقِيمَ الصَّلَاةِ وَمِنْ ذُرِّيَّتِي", "Rabbij‘alnii muqiimash shalaati wa min dzurriyyatii",
       "Ya Rabbku, jadikanlah aku dan anak keturunanku orang yang tetap mendirikan shalat", 78),
      ("رَبَّنَا وَتَقَبَّلْ دُعَاءِ", "rabbanaa wa taqabbal du‘aa’", "Ya Rabb kami, perkenankanlah doaku", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["ibrahim1", "ibrahim2"] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
S = 150  # ukuran sel kawung
Y0 = 760


def stage(t):
    """tiga tahap: canting garis (putaran 1), sogan (putaran 2), nila (putaran 3)."""
    if FLAGS["cover"]: return 1.0, 1.0, 1.0
    r = [(SEQ[2 * j][0] - 0.2, SEQ[2 * j + 1][1] + 0.6) for j in range(3)]
    return tuple(ease(lin(t, a, b)) for a, b in r)


CELLS = [(gx, gy) for gy in range(8) for gx in range(8)]
ORDER = sorted(range(len(CELLS)), key=lambda i: math.hypot(CELLS[i][0] * S + S / 2 - 540, Y0 + CELLS[i][1] * S + S / 2 - 1300))


def kawung(d, cx, cy, wax, fill_sogan, fill_nila, k_line):
    """satu motif kawung: empat elips mengelilingi titik tengah."""
    r1, r2 = S * 0.42, S * 0.2
    for j in range(4):
        a = j * math.pi / 2 + math.pi / 4
        ex, ey = cx + math.cos(a) * S * 0.3, cy + math.sin(a) * S * 0.3
        pts = []
        for u in np.linspace(0, 2 * math.pi * k_line, 40):
            x = r1 * math.cos(u); y = r2 * math.sin(u)
            pts.append((ex + x * math.cos(a) - y * math.sin(a), ey + x * math.sin(a) + y * math.cos(a)))
        if fill_sogan > 0 and k_line >= 1:
            d.polygon(pts, fill=mix(MORI, SOGAN, fill_sogan) + (255,))
        if len(pts) > 1:
            d.line(pts, fill=wax + (255,), width=4)
        if k_line >= 1:
            d.ellipse((ex - 6, ey - 6, ex + 6, ey + 6), fill=(mix(MORI, GOLD, fill_nila)) + (255,))
    if k_line >= 1:
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=wax + (255,))


def frame(t):
    cov = FLAGS["cover"]
    s1, s2, s3 = stage(t)
    c = Image.new("RGBA", (W, H), MORI + (255,))
    d = ImageDraw.Draw(c)
    # latar nila meresap dari bawah (tahap 3)
    if s3 > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        top = H - (H - Y0 + 40) * s3
        ld.rectangle((0, top, W, H), fill=NILA + (255,))
        lay = lay.filter(ImageFilter.GaussianBlur(30))
        c.alpha_composite(lay)
        d = ImageDraw.Draw(c)
    wax = mix((196, 170, 120), (250, 240, 214), s3)
    n = len(CELLS)
    for rank, i in enumerate(ORDER):
        gx, gy = CELLS[i]
        kl = clamp(s1 * n * 1.15 / 8 - rank / 8)
        if kl <= 0: continue
        cx, cy = gx * S + S / 2 - 60 + S / 2, Y0 + gy * S + S / 2
        fs = clamp(s2 * 1.4 - rank / n * 0.4)
        kawung(d, cx, cy, wax if s2 < 1 else mix(wax, (250, 238, 210), s3), fs, s3, kl)
    # bingkai mihrab di tengah (lambang shalat)
    mk = 1.0 if cov else ease(lin(t, 0.8, 3.0))
    if mk > 0:
        box = (300, 1000, 780, 1660)
        m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
        md.rectangle((box[0], 1180, box[2], box[3]), fill=255); md.ellipse((box[0], 1000 - 60, box[2], 1420), fill=255)
        pane = Image.new("RGBA", (W, H), mix(MORI, NILA, s3 * 0.8) + (int(235 * mk),))
        pane.putalpha(m.point(lambda v: int(v * mk * 0.92)))
        c.alpha_composite(pane)
        d = ImageDraw.Draw(c)
        col = mix(SOGAN, GOLD, s3) + (int(255 * mk),)
        d.arc((box[0], 940, box[2], 1420), 180, 360, fill=col, width=10)
        d.line([(box[0], 1180), (box[0], box[3])], fill=col, width=10); d.line([(box[2], 1180), (box[2], box[3])], fill=col, width=10)
        d.line([(box[0] - 30, box[3]), (box[2] + 30, box[3])], fill=col, width=10)
        d.arc((box[0] + 30, 975, box[2] - 30, 1390), 180, 360, fill=col[:3] + (int(140 * mk),), width=3)
        # lampu gantung di mihrab
        d.line([(540, 940), (540, 1110)], fill=col, width=3)
        lk = (s1 + s2 + s3) / 3
        paste(c, radial_glow(110, (255, 210, 120, int(160 * lk)), 1.5), 540, 1150, 1)
        d.polygon([(510, 1110), (570, 1110), (555, 1170), (525, 1170)], fill=mix(SOGAN, GOLD, lk) + (255,))
        # sajadah sederhana di bawah mihrab
        d.rounded_rectangle((380, 1500, 700, 1640), 10, fill=mix((176, 70, 56), (190, 60, 50), s3) + (int(255 * mk),))
        d.rounded_rectangle((396, 1514, 684, 1626), 6, outline=GOLD + (int(255 * mk),), width=4)
        d.polygon([(540, 1524), (580, 1560), (540, 1600), (500, 1560)], outline=GOLD + (int(255 * mk),))
    # canting yang bergerak (tahap 1)
    if 0 < s1 < 1 and not cov:
        rank = int(s1 * len(CELLS) * 1.15 / 8 * 8) % len(ORDER)
        gx, gy = CELLS[ORDER[min(rank, len(ORDER) - 1)]]
        cx, cy = gx * S + S / 2 - 60 + S / 2 + 40 * math.cos(t * 6), Y0 + gy * S + S / 2 + 30 * math.sin(t * 6)
        cv = Image.new("RGBA", (260, 80), (0, 0, 0, 0)); cd = ImageDraw.Draw(cv)
        cd.rectangle((70, 30, 250, 46), fill=(150, 100, 50, 255)); cd.ellipse((30, 20, 80, 56), fill=(190, 150, 70, 255)); cd.line([(34, 40), (4, 60)], fill=(190, 150, 70, 255), width=5)
        cv = cv.rotate(-30, Image.BICUBIC, expand=True)
        c.alpha_composite(cv, (int(cx - 10), int(cy - cv.height + 30)))
    band = Image.new("RGBA", (W, 240), mix(MORI, NILA, s3) + (int(235 * clamp(s1 * 3)),))
    bm = np.zeros((240, W), np.uint8); bm[:] = (np.clip(np.arange(240) / 50, 0, 1) * 255).astype(np.uint8)[:, None]
    band.putalpha(ImageChops.multiply(band.getchannel("A"), Image.fromarray(bm)))
    c.alpha_composite(band, (0, 1690))
    labs = ["MENCANTING MALAM", "PEWARNAAN SOGAN", "PEWARNAAN NILA"]
    if not cov and SEQ[0][0] - 0.5 < t < t1:
        j = min(2, sum(t >= SEQ[2 * q][0] for q in range(3)) - 1)
        if j >= 0: paste(c, text_img(labs[j], "sans", 26, mix(INK, MORI, s3), weight=800, track=8), W / 2, 1745, 0.85)
    card_intro(c, t, 68, "Doa Nabi Ibrahim", "Agar tetap mendirikan shalat", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Doa seorang ayah teladan,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("untuk dirinya & keturunannya…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Shalat yang terjaga,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("warisan terbaik untuk anak cucu", "serif", 60, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 242, 228), 250)
    card_text(c, t, *T_FAD, "“Ya Rabbku, jadikanlah aku dan anak cucuku orang yang tetap mendirikan shalat. Ya Rabb kami, perkenankanlah doaku.”",
              "QS. IBRAHIM: 40", INK, ACC, y=880, size=50, label="DALIL", says="Allah ta‘ala berfirman (doa Nabi Ibrahim ‘alaihissalam):")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK if s3 < 0.5 else (240, 232, 214))
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2400, seed=681, lfo=0.05, depth=0.2) * 0.008
    # gamelan lembut: nada pentatonik slendro-ish
    notes = [293.7, 330, 392, 440, 523.3]
    g = np.zeros(m, np.float32)
    for k in range(int(DUR / 1.6)):
        tt = 2 + k * 1.6
        if tt > DUR - 3: break
        f = notes[(k * 3) % 5]; i0 = int(tt * SR); L = int(1.5 * SR)
        if i0 + L > m: break
        w = np.arange(L) / SR
        g[i0:i0 + L] += (np.sin(2 * np.pi * f * w) + 0.3 * np.sin(2 * np.pi * f * 2.76 * w)) * np.exp(-w * 2.5) * 0.02
    x += np.stack([g, g * 0.95], 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.3))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for j in range(3):
        place(s, sfx("drop", 680 + j), SEQ[2 * j][0], 0.14)
    place(s, sfx("sparkle", 689), T_MSG[0], 0.2)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Ibrahim agar Tetap Mendirikan Shalat 🕌
Seri Dzikir Harian #68

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}."

📖 Dalil
Doa Nabi Ibrahim 'alaihissalam yang diabadikan dalam Al-Qur'an (QS. Ibrahim: 40).

Doa seorang ayah untuk dirinya dan anak keturunannya — warisan terbaik adalah shalat yang terjaga. Baca setelah shalat atau saat berdoa untuk keluarga 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiibrahim #rabbijalnimuqimashshalah #shalat #doaanak #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 68", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Ibrahim", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Rabbij‘alnii muqiimash shalaah", "serif", 60, INK, weight=500), W / 2, 445)
    paste(im, text_img("agar tetap mendirikan shalat", "hand", 56, ACC), W / 2, 560)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
