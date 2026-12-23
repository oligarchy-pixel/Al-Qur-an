"""83 · Doa taubat Nabi Musa (QS. Al-Qashash: 16). Gaya: komik pop-art halftone — panel-panel, awan gelap pecah jadi langit cerah."""
from common import *

NAME = "83_doa_taubat_nabi_musa"
INK = (20, 20, 30); ACC = (230, 40, 70); YEL = (255, 222, 40); CY_ = (40, 180, 230)
PH = [("رَبِّ إِنِّي ظَلَمْتُ نَفْسِي", "Rabbi innii zhalamtu nafsii", "Ya Rabb-ku, sungguh aku telah menzalimi diriku sendiri", 112),
      ("فَاغْفِرْ لِي", "faghfir lii", "maka ampunilah aku", 140)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.0) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PANEL = (70, 700, W - 70, 1760)


def halftone(w, h, col, bg, density, angle=0.0, cell=22, grad=None):
    """pola titik halftone; grad = array (h,w) 0..1 ukuran titik."""
    im = Image.new("RGBA", (w, h), bg + (255,)); d = ImageDraw.Draw(im)
    ca, sa = math.cos(angle), math.sin(angle)
    for gy in range(-cell, h + 2 * cell, cell):
        for gx in range(-cell, w + 2 * cell, cell):
            x = gx * ca - gy * sa * 0 + (cell / 2 if (gy // cell) % 2 else 0); y = gy
            k = density if grad is None else grad[min(h - 1, max(0, int(y))), min(w - 1, max(0, int(x)))]
            r = cell * 0.5 * k
            if r > 0.6: d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    return im


_c = {}
def assets():
    if _c: return _c
    pw, ph = PANEL[2] - PANEL[0], PANEL[3] - PANEL[1]
    yy = np.linspace(0, 1, ph)[:, None] * np.ones((1, pw))
    _c["dark"] = halftone(pw, ph, (60, 60, 90), (120, 120, 150), 0, grad=0.3 + 0.6 * yy)
    xx = np.linspace(-1, 1, pw)[None, :]; yv = np.linspace(-1, 1, ph)[:, None]
    rad = np.sqrt(xx ** 2 + (yv + 0.3) ** 2)
    _c["bright"] = halftone(pw, ph, (255, 180, 40), YEL, 0, grad=np.clip(rad * 0.9, 0, 1))
    _c["bg"] = halftone(W, H, (255, 200, 210), (255, 238, 240), 0.5, cell=26)
    return _c


def cloud(d, cx, cy, s, col, out=INK):
    for dx, dy, r in ((-1, 0.1, 0.55), (-0.4, -0.3, 0.7), (0.3, -0.25, 0.65), (0.9, 0.1, 0.5), (0, 0.25, 0.6)):
        d.ellipse((cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s), fill=out)
    for dx, dy, r in ((-1, 0.1, 0.55), (-0.4, -0.3, 0.7), (0.3, -0.25, 0.65), (0.9, 0.1, 0.5), (0, 0.25, 0.6)):
        r2 = r - 0.06
        d.ellipse((cx + dx * s - r2 * s, cy + dy * s - r2 * s, cx + dx * s + r2 * s, cy + dy * s + r2 * s), fill=col)


def burst(d, cx, cy, r0, r1, n, col, rot=0):
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n; r = r1 if i % 2 == 0 else r0
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=INK);
    pts2 = [(cx + (p[0] - cx) * 0.9, cy + (p[1] - cy) * 0.9) for p in pts]
    d.polygon(pts2, fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # progres pengampunan
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for s, e, _ in SEQ) / 6
    pw, ph = PANEL[2] - PANEL[0], PANEL[3] - PANEL[1]
    # panel: langit mendung → cerah (wipe melingkar dari tengah)
    pan = A["dark"].copy()
    if k > 0:
        m = Image.new("L", (pw, ph), 0)
        r = k * 1200
        ImageDraw.Draw(m).ellipse((pw / 2 - r, ph * 0.35 - r, pw / 2 + r, ph * 0.35 + r), fill=255)
        pan.paste(A["bright"], (0, 0), m)
    d = ImageDraw.Draw(pan)
    # matahari muncul
    if k > 0.05:
        burst(d, pw / 2, ph * 0.35, 120 + 60 * k, 220 + 90 * k, 16, (255, 250, 220), rot=t * 0.2)
        d.ellipse((pw / 2 - 110, ph * 0.35 - 110, pw / 2 + 110, ph * 0.35 + 110), fill=INK)
        d.ellipse((pw / 2 - 100, ph * 0.35 - 100, pw / 2 + 100, ph * 0.35 + 100), fill=(255, 255, 240))
    # awan gelap terdorong keluar
    for i, (cx, cy, s) in enumerate(((200, 260, 120), (700, 220, 140), (450, 420, 130), (180, 620, 110), (760, 600, 120))):
        dirx = -1 if cx < pw / 2 else 1
        x = cx + dirx * k * 700 + 10 * math.sin(t * 1.5 + i)
        col = mix((110, 110, 140), (255, 255, 255), k)
        cloud(d, x, cy, s, col)
    # tanah & bunga tumbuh di bawah
    d.rectangle((0, ph - 200, pw, ph), fill=INK)
    d.rectangle((0, ph - 194, pw, ph), fill=mix((90, 90, 110), (90, 200, 110), k))
    for j in range(9):
        fx = 60 + j * 105; gk = clamp(k * 1.4 - j * 0.05)
        if gk <= 0: continue
        hh = 120 * gk
        d.line([(fx, ph - 150), (fx, ph - 150 - hh)], fill=INK, width=8)
        cc = [ACC, CY_, (255, 140, 40)][j % 3]
        d.ellipse((fx - 28 * gk, ph - 150 - hh - 28 * gk, fx + 28 * gk, ph - 150 - hh + 28 * gk), fill=INK)
        d.ellipse((fx - 22 * gk, ph - 150 - hh - 22 * gk, fx + 22 * gk, ph - 150 - hh + 22 * gk), fill=cc)
    # bingkai panel komik (miring sedikit)
    c.alpha_composite(Image.new("RGBA", (pw + 24, ph + 24), INK + (255,)), (PANEL[0] - 12 + 10, PANEL[1] - 12 + 10))
    c.alpha_composite(Image.new("RGBA", (pw + 24, ph + 24), INK + (255,)), (PANEL[0] - 12, PANEL[1] - 12))
    c.alpha_composite(pan, (PANEL[0], PANEL[1]))
    # efek "POP" kata komik saat tiap bacaan dimulai
    d2 = ImageDraw.Draw(c)
    for i, (s, e, nm) in enumerate(SEQ):
        a = lin(t, s, s + 0.9)
        if 0 < a < 1 and not cov:
            sc = back_out(min(1, a * 2.5))
            x, y = (290, 1500) if i % 2 == 0 else (790, 1500)
            burst(d2, x, y, 95 * sc, 160 * sc, 12, YEL, rot=i)
            paste(c, text_img(["ISTIGHFAR!", "AMPUN!"][i % 2], "sans", int(40 * sc) + 1, INK, weight=800), x, y, 1 - max(0, a - 0.7) / 0.3)
    card_intro(c, t, 83, "Doa Taubat Nabi Musa", "Mengakui salah, memohon ampun", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat terlanjur berbuat salah…", "serif", 64, INK, weight=700), W / 2, 280, a)
        paste(c, text_img("segera kembali kepada Allah", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Allah langsung mengampuninya,", "serif", 64, INK, weight=700), W / 2, 300, a)
            paste(c, text_img("Dia Maha Pengampun", "serif", 76, ACC, weight=800), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (255, 248, 240), 252)
    card_text(c, t, *T_FAD, "“Dia (Musa) berdoa: Ya Rabb-ku, sungguh aku telah menzalimi diriku sendiri, maka ampunilah aku. Maka Allah mengampuninya. Sungguh, Dialah Yang Maha Pengampun, Maha Penyayang.”",
              "QS. AL-QASHASH: 16", INK, ACC, y=880, size=50, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 700, seed=831, lfo=0.08, depth=0.5) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (155.6, 0.3), (196, 0.3))) * 0.018 * np.clip(u / 5, 0, 1)
    br = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((261.6, 0.4), (329.6, 0.3), (392, 0.3), (523.3, 0.1))) * 0.016 * np.clip((u - SEQ[2][0]) / 20, 0, 1)
    x += np.stack([pad + br, (pad + br) * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("pop", 830 + i), st + 0.05, 0.16, pan=-0.4 if i % 2 == 0 else 0.4)
        place(s, sfx("whoosh", 836 + i), st + 0.3, 0.05)
    place(s, sfx("sparkle", 839), SEQ[-1][1] + 0.5, 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Taubat Nabi Musa — Rabbi Innii Zhalamtu Nafsii 💥
Seri Dzikir Harian #83

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dia (Musa) berdoa: Ya Rabb-ku, sungguh aku telah menzalimi diriku sendiri, maka ampunilah aku. Maka Allah mengampuninya. Sungguh, Dialah Yang Maha Pengampun, Maha Penyayang." (QS. Al-Qashash: 16)

Doa pendek untuk segera kembali setelah tergelincir. Jangan tunda taubat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doataubat #rabbiinnizhalamtunafsi #istighfar #alqashash16 #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 83", "sans", 32, ACC, weight=800, track=7), W / 2, 210)
    paste(im, text_img("Doa Taubat", "serif", 124, INK, weight=700), W / 2, 335)
    paste(im, text_img("Nabi Musa", "serif", 124, INK, weight=700), W / 2, 460)
    paste(im, text_img("rabbi innii zhalamtu nafsii", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
