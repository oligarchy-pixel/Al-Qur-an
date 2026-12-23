"""80 · Doa penutup Al-Baqarah (QS. Al-Baqarah: 286). Gaya: claymation/plastisin — beban batu diangkat balon, tunas kembali tegak."""
from common import *

NAME = "80_doa_akhir_al_baqarah"
BG = (250, 222, 196); INK = (70, 44, 40); ACC = (214, 84, 70)
PH = [("رَبَّنَا لَا تُؤَاخِذْنَا إِنْ نَسِينَا أَوْ أَخْطَأْنَا", "Rabbanaa laa tu’aakhidznaa in nasiinaa au akhtha’naa", "Ya Rabb kami, jangan hukum kami jika kami lupa atau tersalah", 76),
      ("رَبَّنَا وَلَا تُحَمِّلْنَا مَا لَا طَاقَةَ لَنَا بِهِ", "rabbanaa wa laa tuhammilnaa maa laa thaaqata lanaa bih", "Ya Rabb kami, jangan pikulkan kepada kami apa yang tak sanggup kami pikul", 76),
      ("وَاعْفُ عَنَّا وَاغْفِرْ لَنَا وَارْحَمْنَا", "wa‘fu ‘annaa waghfir lanaa warhamnaa", "Maafkanlah kami, ampunilah kami, dan rahmatilah kami", 90)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.4) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GY = 1560
ROCKS = [(600, 1330, 150, (150, 140, 150)), (450, 1240, 110, (130, 124, 140)), (760, 1250, 110, (160, 150, 140)),
         (600, 1110, 105, (140, 136, 150)), (470, 1030, 80, (150, 140, 150)), (720, 1020, 78, (130, 124, 140))]
BALL = [(230, 90, 90), (90, 160, 220), (250, 196, 80), (130, 190, 110), (200, 110, 200), (250, 140, 80)]


def clay(mask, col, seed):
    """beri bayangan & tekstur sidik jari ala plastisin pada sebuah mask L."""
    w, h = mask.size
    m = np.asarray(mask.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
    gy, gx = np.gradient(m)
    light = np.clip(0.75 + (-gx - gy) * 18, 0.45, 1.25)
    n = value_noise(w // 3 + 1, h // 3 + 1, 4, 3, seed)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.0
    rgb = np.array(col, np.float32)[None, None] * light[..., None] * (0.92 + 0.12 * n[..., None])
    out = np.dstack([rgb.clip(0, 255), np.asarray(mask)]).astype(np.uint8)
    return Image.fromarray(out)


def blob(size, seed, rx=1.0, ry=0.8):
    m = Image.new("L", (size, size), 0); d = ImageDraw.Draw(m)
    rng = np.random.default_rng(seed); c = size / 2
    pts = []
    for a in np.linspace(0, 2 * math.pi, 18, endpoint=False):
        r = size * 0.44 * (0.85 + 0.15 * rng.random())
        pts.append((c + r * math.cos(a) * rx, c + r * math.sin(a) * ry))
    d.polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 128 else 0)


_c = {}
def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), BG + (255,))
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rounded_rectangle((-40, GY, W + 40, H + 40), 60, fill=255)
    im.alpha_composite(clay(g, (120, 180, 100), 801))
    _c["bg"] = im
    _c["rocks"] = [clay(blob(int(r * 2.3), 810 + i), col, 820 + i) for i, (x, y, r, col) in enumerate(ROCKS)]
    bl = []
    for i, col in enumerate(BALL):
        m = Image.new("L", (160, 200), 0); ImageDraw.Draw(m).ellipse((10, 6, 150, 170), fill=255); ImageDraw.Draw(m).polygon([(70, 166), (90, 166), (80, 186)], fill=255)
        bl.append(clay(m, col, 830 + i))
    _c["balloons"] = bl
    sps = []
    for q in range(9):
        bend = 1 - q / 8
        m = Image.new("L", (460, 460), 0); d = ImageDraw.Draw(m)
        pts = [(160 + bend * 190 * (u ** 2), 450 - 330 * u * (1 - 0.55 * bend)) for u in np.linspace(0, 1, 20)]
        d.line(pts, fill=255, width=26, joint="curve")
        tx, ty = pts[-1]
        d.ellipse((tx - 90, ty - 40, tx + 10, ty + 20), fill=255); d.ellipse((tx - 10, ty - 50, tx + 90, ty + 10), fill=255)
        sps.append((clay(m, (110, 190, 90), 840), (tx, ty)))
    _c["sprouts"] = sps
    return _c


def lift(i, t):
    if FLAGS["cover"]: return [0.3, 0.38, 0.44, 0.34, 0.42, 0.3][i]
    s, e, n = SEQ[i]
    return ease(lin(t, s + 0.3, e + 1.4))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    ts = math.floor(t * 12) / 12  # gerak patah ala stop-motion
    c = A["bg"].copy()
    lifted = [lift(i, ts) for i in range(6)]
    k_all = 1.0 if cov else sum(lifted) / 6
    sp, (tx, ty) = A["sprouts"][int(round(k_all * 8))]
    c.alpha_composite(sp, (540 - 160, GY - 450))
    # batu & balon (batu teratas diangkat dulu)
    order = [5, 4, 3, 2, 1, 0]
    for j, ri in enumerate(order[::-1]):
        pass
    for slot in range(6):
        ri = order[slot]
        x, y, r, col = ROCKS[ri]
        k = lifted[slot]
        jit = (np.random.default_rng(int(ts * 12) + ri).random(2) - 0.5) * 3
        sgn = -1 if ri in (1, 4) else 1
        yy = y - k * 760; xx = x + k * sgn * (700 + 60 * ri)
        rock = A["rocks"][ri]
        if k >= 1: continue
        if k > 0:
            bx, by = xx + 30 * math.sin(ts * 2 + ri), yy - r - 260
            d = ImageDraw.Draw(c)
            d.line([(xx, yy - r * 0.6), (bx, by + 90)], fill=(80, 60, 50), width=4)
            c.alpha_composite(A["balloons"][slot], (int(bx - 80 + jit[0]), int(by - 90 + jit[1])))
        c.alpha_composite(rock, (int(xx - rock.width / 2 + jit[0]), int(yy - rock.height / 2 + jit[1])))
    # bunga mekar saat semua beban terangkat
    fk = 1.0 if cov else ease(lin(t, SEQ[-1][1] + 1.0, SEQ[-1][1] + 2.4))
    if fk > 0:
        fx, fy = 540 - 160 + tx, GY - 450 + ty - 20
        m = Image.new("L", (240, 240), 0); d = ImageDraw.Draw(m)
        for a in range(6):
            aa = a * math.pi / 3
            d.ellipse((120 + 60 * math.cos(aa) - 44, 120 + 60 * math.sin(aa) - 44, 120 + 60 * math.cos(aa) + 44, 120 + 60 * math.sin(aa) + 44), fill=255)
        if "flower" not in _c: _c["flower"] = clay(m, (250, 130, 150), 850)
        fl = _c["flower"].resize((max(1, int(240 * fk)), max(1, int(240 * fk))))
        if fl.width > 2:
            c.alpha_composite(fl, (int(fx - fl.width / 2), int(fy - fl.height / 2)))
            ImageDraw.Draw(c).ellipse((fx - 30 * fk, fy - 30 * fk, fx + 30 * fk, fy + 30 * fk), fill=(250, 210, 90))
    card_intro(c, t, 80, "Doa Penutup Al-Baqarah", "Dua ayat yang mencukupi", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Allah tak membebani di luar kemampuan,", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lalu Dia ajarkan doa ini…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (n - 1) % 3 + 1, 3, 700, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dibaca di malam hari,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("keduanya mencukupimu", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 240, 228), 250)
    card_text(c, t, *T_FAD, "“Siapa yang membaca dua ayat terakhir dari surat Al-Baqarah pada suatu malam, maka keduanya telah mencukupinya.”",
              "HR. BUKHARI NO. 5009 · MUSLIM NO. 807", INK, ACC, y=880, size=52)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=801, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.3), (261.6, 0.3), (349.2, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("pop", 800 + i), st + 0.3, 0.14, pan=-0.4 + 0.16 * i)  # balon terikat
        place(s, sfx("whoosh", 806 + i), st + 0.6, 0.06)
    place(s, sfx("sparkle", 809), SEQ[-1][1] + 1.2, 0.22)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Penutup Surat Al-Baqarah 🎈
Seri Dzikir Harian #80

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}. {PH[2][2]}." (QS. Al-Baqarah: 286)

📖 Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Siapa yang membaca dua ayat terakhir dari surat Al-Baqarah pada suatu malam, maka keduanya telah mencukupinya." (HR. Bukhari no. 5009, Muslim no. 807)

Amalkan setiap malam sebelum tidur 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#albaqarah286 #amanarrasul #doasebelumtidur #rabbanalatuakhidzna #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 80", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Penutup", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Al-Baqarah", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("dua ayat yang mencukupi", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
