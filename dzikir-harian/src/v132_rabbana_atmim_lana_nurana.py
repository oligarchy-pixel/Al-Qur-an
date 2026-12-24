"""132 · "Rabbanaa atmim lanaa nuuranaa waghfir lanaa, innaka 'alaa kulli syai-in qadiir" (QS. At-Tahrim: 8). Gaya: fase bulan — deretan bulan dari sabit tipis hingga purnama, cahaya disempurnakan sedikit demi sedikit di atas laut tenang."""
from common import *

NAME = "132_doa_rabbana_atmim_lana_nurana"
INK = (236, 238, 248); ACC = (250, 220, 150); BG = (8, 12, 30)
PH = [("رَبَّنَا أَتْمِمْ لَنَا نُورَنَا", "Rabbanaa atmim lanaa nuuranaa", "Ya Rabb kami, sempurnakanlah untuk kami cahaya kami", 106),
      ("وَاغْفِرْ لَنَا", "waghfir lanaa", "dan ampunilah kami", 120),
      ("إِنَّكَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "innaka ‘alaa kulli syai-in qadiir", "sungguh, Engkau Mahakuasa atas segala sesuatu", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MCX, MCY, MR = 540, 1150, 190
HOR = 1500


def moon_img(r, phase, glow=1.0):
    """phase 0 (sabit tipis) .. 1 (purnama). Disinari dari kanan."""
    s = 2 * r + 4
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    x = (xx - s / 2) / r; y = (yy - s / 2) / r
    d2 = x * x + y * y; inside = d2 <= 1
    z = np.sqrt(np.clip(1 - d2, 0, 1))
    ang = math.pi * (1 - (0.08 + 0.92 * phase))   # sudut terminator
    lx, lz = math.sin(ang), math.cos(ang)
    lit = np.clip((x * lx + z * lz) * 6, 0, 1)
    n = value_noise(s, s, max(6, r // 2), 4, 132)
    maria = np.clip((n - 0.5) * 1.1, 0, 0.13)
    base = np.array((252, 244, 220), np.float32) * (1 - maria[..., None])
    dark = np.array((34, 40, 64), np.float32)
    col = dark * (1 - lit[..., None]) + base * lit[..., None]
    a = np.clip((1 - np.sqrt(d2)) * r + 0.5, 0, 1)
    return Image.fromarray(np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8), "RGBA")


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(132)
    sky = vgrad(W, HOR, [(0, (6, 8, 24)), (1, (24, 34, 70))])
    sea = vgrad(W, H - HOR, [(0, (16, 24, 52)), (1, (6, 10, 24))])
    c = Image.new("RGBA", (W, H)); c.paste(sky, (0, 0)); c.paste(sea, (0, HOR))
    d = ImageDraw.Draw(c)
    for k in range(260):
        x, y = rng.uniform(0, W), rng.uniform(0, HOR - 20); v = int(rng.uniform(60, 220))
        r = rng.choice([1, 1, 1, 2])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 25)))
    _c["bg"] = c
    _c["phases"] = [moon_img(MR, k / 24) for k in range(25)]
    _c["small"] = [moon_img(34, k / 6) for k in range(7)]
    return _c


def phase(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0] + 0.5) / (SEQ[-1][1] - SEQ[0][0] + 1.5))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    p = phase(t)
    c = A["bg"].copy()
    paste(c, radial_glow(MR + 260, (200, 210, 255, int(30 + 110 * p)), 1.8), MCX, MCY)
    im = A["phases"][int(round(p * 24))]
    paste(c, im, MCX, MCY)
    # pantulan di laut: kolom cahaya bergetar
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(34):
        y = HOR + 12 + k * 12
        w = (40 + k * 7) * (0.25 + 0.75 * p) * (0.7 + 0.3 * math.sin(t * 2 + k))
        dx = 8 * math.sin(t * 1.3 + k * 0.7)
        d.line([(MCX - w / 2 + dx, y), (MCX + w / 2 + dx, y)], fill=(250, 236, 200, int((120 - k * 3) * p + 10)), width=4)
    c.alpha_composite(L)
    # deretan fase kecil di bawah (penanda kemajuan)
    for k in range(7):
        x = 150 + k * 130; y = 1760
        on = (k / 6) <= p + 1e-6
        paste(c, A["small"][k], x, y, 1.0 if on else 0.25)
    if not cov:
        for s, e, _ in SEQ:
            q = (t - s) / 1.8
            if 0 <= q <= 1:
                paste(c, radial_glow(int(MR + 120 + 200 * q), (255, 240, 200, int(80 * (1 - q))), 2.5), MCX, MCY)
    card_intro(c, t, 132, "Sempurnakan Cahaya Kami", "QS. At-Tahrim: 8", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di hari ketika cahaya", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("orang beriman berjalan di depannya…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 340, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 650, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cahaya iman bertambah", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan taubat & amal", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 12, 30), 244)
    card_text(c, t, *T_FAD, "“…pada hari ketika Allah tidak menghinakan Nabi dan orang-orang yang beriman bersamanya; cahaya mereka bersinar di hadapan dan di sebelah kanan mereka, sambil mereka berkata: ‘Ya Rabb kami, sempurnakanlah untuk kami cahaya kami dan ampunilah kami; sungguh Engkau Mahakuasa atas segala sesuatu.’”",
              "QS. AT-TAHRIM: 8", INK, ACC, y=920, size=44, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    sea = ocean(DUR, seed=1321, period=9.0) * 0.35
    x = sea + noise_bed(DUR, 60, 300, seed=1322, lfo=0.04, depth=0.4) * 0.006
    pad = np.zeros(m)
    for k, f in enumerate((130.8, 164.8, 196, 246.9, 329.6)):
        st = SEQ[min(k, len(SEQ) - 1)][0]
        pad += np.sin(2 * np.pi * f * u + 0.5 * np.sin(2 * np.pi * 0.05 * u * (k + 1))) * 0.006 * np.clip((u - st + 1) / 4, 0, 1)
    pad += np.sin(2 * np.pi * 65.4 * u) * 0.007 * np.clip(u / 5, 0, 1)
    pad *= np.clip((DUR - 1 - u) / 6, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 1323 + i), st + 0.2, 0.09)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x.astype(np.float32), 2.0, 0.28), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaa Atmim Lanaa Nuuranaa 🌒🌕
Seri Dzikir Harian #132

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}; {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "…pada hari ketika Allah tidak menghinakan Nabi dan orang-orang yang beriman bersama dengannya; cahaya mereka bersinar di hadapan dan di sebelah kanan mereka, sambil mereka berkata: 'Ya Rabb kami, sempurnakanlah untuk kami cahaya kami dan ampunilah kami; sungguh Engkau Mahakuasa atas segala sesuatu.'" (QS. At-Tahrim: 8)

Doa orang beriman di hari kiamat. Amalkan sejak sekarang, sambil memperbanyak taubat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #attahrim #cahayaiman #taubat #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 132", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Sempurnakan", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Cahaya Kami", "serif", 112, ACC, weight=600), W / 2, 460)
    paste(im, text_img("رَبَّنَا أَتْمِمْ لَنَا نُورَنَا", "amiri", 84, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
