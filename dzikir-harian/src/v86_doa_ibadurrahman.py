"""86 · Doa ‘Ibadurrahman (QS. Al-Furqan: 65). Gaya: peta kontur topografi — jalur aman menjauh dari kawah, garis-garis kontur beranimasi."""
from common import *

NAME = "86_doa_ibadurrahman"
PAPER = (240, 236, 222); INK = (40, 50, 50); ACC = (30, 130, 110); HOT = (210, 90, 60)
PH = [("رَبَّنَا اصْرِفْ عَنَّا عَذَابَ جَهَنَّمَ", "Rabbanash rif ‘annaa ‘adzaaba jahannam", "Ya Rabb kami, jauhkanlah azab Jahanam dari kami", 100),
      ("إِنَّ عَذَابَهَا كَانَ غَرَامًا", "inna ‘adzaabahaa kaana gharaamaa", "sungguh, azabnya itu adalah kebinasaan yang kekal", 108)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.8) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MAP = (70, 720, W - 70, 1740)
MW, MH = MAP[2] - MAP[0], MAP[3] - MAP[1]
CRATER = (MW * 0.72, MH * 0.25)   # kawah (bahaya)
SAFE = (MW * 0.25, MH * 0.82)     # taman (aman)
ROUTE = [(MW * 0.62, MH * 0.38), (MW * 0.48, MH * 0.36), (MW * 0.38, MH * 0.48), (MW * 0.52, MH * 0.6), (MW * 0.40, MH * 0.72), SAFE]


def height_field():
    yy, xx = np.mgrid[0:MH // 2, 0:MW // 2].astype(np.float32) * 2
    h = value_noise(MW // 2, MH // 2, 140, 2, 861) * 0.6
    for (cx, cy), amp, sig in ((CRATER, 1.3, 170), ((MW * 0.2, MH * 0.3), 0.7, 200), ((MW * 0.8, MH * 0.75), 0.6, 180)):
        h += amp * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * sig ** 2))
    h -= 0.9 * np.exp(-((xx - CRATER[0]) ** 2 + (yy - CRATER[1]) ** 2) / (2 * 50 ** 2))  # cekungan kawah
    return h


_c = {}
def assets():
    if _c: return _c
    paper = value_noise(W, H, 50, 3, 862)
    base = np.array(PAPER, np.float32)[None, None] * (0.95 + 0.06 * paper[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((MAP[0] - 6, MAP[1] - 6, MAP[2] + 6, MAP[3] + 6), outline=INK, width=4)
    d.rectangle(MAP, outline=INK, width=1)
    # kisi koordinat
    for k in range(1, 6):
        x = MAP[0] + k * MW / 6; d.line([(x, MAP[1]), (x, MAP[3])], fill=(200, 196, 182), width=1)
        y = MAP[1] + k * MH / 6; d.line([(MAP[0], y), (MAP[2], y)], fill=(200, 196, 182), width=1)
    # kompas mawar
    cx, cy = MAP[2] - 90, MAP[3] - 110
    for a, L in ((0, 60), (90, 40), (180, 40), (270, 40)):
        r = math.radians(a - 90)
        d.polygon([(cx + L * math.cos(r), cy + L * math.sin(r)), (cx + 10 * math.cos(r + 1.57), cy + 10 * math.sin(r + 1.57)), (cx + 10 * math.cos(r - 1.57), cy + 10 * math.sin(r - 1.57))], fill=INK)
    _c["N"] = (cx, cy - 86)
    _c["bg"] = im
    _c["h"] = height_field()
    return _c


def contours(h, levels, phase):
    """kembalikan RGBA garis kontur dari medan tinggi (deteksi tepi kuantisasi)."""
    q = np.floor(h * levels + phase)
    e = (np.abs(np.diff(q, axis=0, prepend=q[:1])) + np.abs(np.diff(q, axis=1, prepend=q[:, :1]))) > 0
    return e, q


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    h = A["h"]
    e, q = contours(h, 14, (t * 0.12) % 1)
    hh = h / h.max()
    # warna: panas di dekat kawah, hijau di dekat taman
    yy, xx = np.mgrid[0:h.shape[0], 0:h.shape[1]].astype(np.float32) * 2
    dc = np.sqrt((xx - CRATER[0]) ** 2 + (yy - CRATER[1]) ** 2)
    heat = np.clip(1 - dc / 360, 0, 1)
    pulse = 0.75 + 0.25 * math.sin(t * 3)
    col = np.array(INK, np.float32)[None, None] * (1 - heat[..., None]) + np.array(HOT, np.float32)[None, None] * heat[..., None] * pulse
    fill = np.zeros(h.shape + (4,), np.uint8)
    fill[..., :3] = col.clip(0, 255).astype(np.uint8)
    fill[..., 3] = (e * (110 + 120 * (q % 5 == 0))).astype(np.uint8)
    lay = Image.fromarray(fill).resize((MW, MH), Image.BILINEAR)
    # bayangan bukit lembut
    sh = np.zeros(h.shape + (4,), np.uint8); sh[..., 3] = (hh * 40).astype(np.uint8)
    sh[..., :3] = (120, 110, 90)
    c.alpha_composite(Image.fromarray(sh).resize((MW, MH), Image.BILINEAR), (MAP[0], MAP[1]))
    c.alpha_composite(lay, (MAP[0], MAP[1]))
    d = ImageDraw.Draw(c, "RGBA")
    ox, oy = MAP[0], MAP[1]
    # kawah: lingkaran bahaya berdenyut
    for j in range(3):
        ph = (t * 0.4 + j / 3) % 1; r = 40 + ph * 120
        d.ellipse((ox + CRATER[0] - r, oy + CRATER[1] - r, ox + CRATER[0] + r, oy + CRATER[1] + r), outline=HOT + (int(160 * (1 - ph)),), width=4)
    # taman (tujuan aman)
    sx, sy = ox + SAFE[0], oy + SAFE[1]
    for j in range(7):
        a = j * 2 * math.pi / 7
        d.polygon([(sx + 34 * math.cos(a), sy + 34 * math.sin(a) - 40), (sx + 34 * math.cos(a) - 14, sy + 34 * math.sin(a) - 10), (sx + 34 * math.cos(a) + 14, sy + 34 * math.sin(a) - 10)], fill=(60, 150, 90))
    # jalur bertahap tiap bacaan (garis putus-putus)
    k = 1.0 if cov else sum(ease(lin(t, s, e1 + 0.3)) for s, e1, _ in SEQ) / 6
    pts = [(ox + CRATER[0], oy + CRATER[1])] + [(ox + x, oy + y) for x, y in ROUTE]
    segs = len(pts) - 1; prog = k * segs
    path = []
    for i in range(segs):
        f = clamp(prog - i)
        if f <= 0: break
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        n = 20
        for j in range(int(n * f) + 1):
            u = j / n
            path.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
    for j in range(0, len(path) - 1, 2):
        d.line([path[j], path[j + 1]], fill=ACC + (255,), width=8)
    for i in range(1, min(segs, int(prog)) + 1):
        x, y = pts[i]
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=PAPER + (255,), outline=ACC + (255,), width=5)
    if path:
        x, y = path[-1]
        paste(c, radial_glow(40, ACC + (180,), 1.2), x, y, 1)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=ACC + (255,))
    # label peta
    paste(c, text_img("N", "sans", 34, INK, weight=700), *A["N"])
    paste(c, text_img("BAHAYA", "mono", 26, HOT, weight=700, track=4), ox + CRATER[0], oy + CRATER[1] + 190)
    paste(c, text_img("SELAMAT", "mono", 26, ACC, weight=700, track=4), sx, sy + 70)
    card_intro(c, t, 86, "Doa ‘Ibadurrahman", "Memohon dijauhkan dari Jahanam", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Hamba Ar-Rahman di malam hari…", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mereka memohon dijauhkan dari neraka", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Setiap doa adalah langkah", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("menjauh dari bahaya", "serif", 74, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 242, 230), 250)
    card_text(c, t, *T_FAD, "“Dan orang-orang yang berkata: Ya Rabb kami, jauhkanlah azab Jahanam dari kami, sungguh azabnya itu adalah kebinasaan yang kekal.”",
              "QS. AL-FURQAN: 65", INK, ACC, y=880, size=52, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=861, lfo=0.07, depth=0.4) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.35), (220, 0.2), (329.6, 0.08))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("pen", 860 + i), st + 0.2, 0.1, pan=-0.3 + 0.12 * i)
        place(s, sfx("tick", 866 + i), e + 0.3, 0.08)
    place(s, sfx("sparkle", 869), SEQ[-1][1] + 0.5, 0.2)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa ‘Ibadurrahman — Dijauhkan dari Azab Jahanam 🗺️
Seri Dzikir Harian #86

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dan orang-orang yang berkata: Ya Rabb kami, jauhkanlah azab Jahanam dari kami, sungguh azabnya itu adalah kebinasaan yang kekal." (QS. Al-Furqan: 65)

Salah satu sifat ‘Ibadurrahman (hamba-hamba Allah Yang Maha Pengasih) yang Allah puji dalam surat Al-Furqan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ibadurrahman #alfurqan65 #doaterhindarneraka #rabbanashrif #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 86", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("‘Ibadurrahman", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("rabbanash rif ‘annaa ‘adzaaba jahannam", "hand", 48, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
