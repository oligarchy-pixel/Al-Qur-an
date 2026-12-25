"""151 · Doa Nabi Musa ketika keluar dari Mesir "Rabbi najjinii minal qaumizh zhaalimiin" dan "'Asaa rabbii ay yahdiyanii sawaa-as sabiil" (QS. Al-Qashash: 21–22). Gaya: peta jalur transit (diagram stasiun) — garis rute tergambar dari Mesir menuju Madyan, stasiun menyala satu per satu."""
from common import *

NAME = "151_doa_nabi_musa_rabbi_najjinii"
INK = (28, 32, 40); ACC = (230, 80, 50); BG = (246, 244, 238)
PH = [("رَبِّ نَجِّنِي مِنَ الْقَوْمِ الظَّالِمِينَ", "Rabbi najjinii minal qaumizh zhaalimiin", "Ya Rabbku, selamatkanlah aku dari kaum yang zalim", 96),
      ("عَسَىٰ رَبِّي أَنْ يَهْدِيَنِي سَوَاءَ السَّبِيلِ", "‘asaa rabbii ay yahdiyanii sawaa-as sabiil", "Mudah-mudahan Rabbku menunjukkan aku jalan yang lurus", 78)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
ROUTE = [(160, 1700), (160, 1520), (300, 1380), (520, 1380), (640, 1260), (640, 1100), (760, 960), (860, 960)]
STN = [(0, "MESIR", "berangkat dengan rasa takut", "R"), (2, "PERBATASAN", "menjauh dari kaum zalim", "UR"), (4, "GURUN SINAI", "sendirian, hanya bersama doa", "R"), (5, "JALAN LURUS", "sawaa-as sabiil", "L"), (7, "MADYAN", "sampai di sumur, selamat", "C")]


def seglens():
    L = [0]
    for (a, b), (c, d) in zip(ROUTE, ROUTE[1:]): L.append(L[-1] + math.hypot(c - a, d - b))
    return L


LENS = seglens()


def at(dist):
    for i in range(len(ROUTE) - 1):
        if dist <= LENS[i + 1]:
            k = (dist - LENS[i]) / (LENS[i + 1] - LENS[i])
            (a, b), (c, d) = ROUTE[i], ROUTE[i + 1]
            return a + (c - a) * k, b + (d - b) * k, i
    return ROUTE[-1][0], ROUTE[-1][1], len(ROUTE) - 2


def progress(t):
    if FLAGS["cover"]: return 1.0
    p = 0.0
    for s, e, _ in SEQ:
        p += clamp((t - s) / (e - s + 0.8)) / len(SEQ)
    return p


_c = {}
def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(bg)
    for x in range(0, W, 60): d.line([(x, 760), (x, H)], fill=(234, 232, 224), width=1)
    for y in range(760, H, 60): d.line([(0, y), (W, y)], fill=(234, 232, 224), width=1)
    # garis-garis lain (pudar) sebagai konteks peta
    for pts, col in (([(0, 1060), (240, 1060), (400, 820), (1080, 820)], (200, 220, 236)),
                     ([(1030, 760), (1030, 1300), (1080, 1350)], (220, 230, 206)),
                     ([(0, 1600), (420, 1600), (560, 1740), (1080, 1740)], (236, 220, 236))):
        d.line(pts, fill=col, width=16, joint="curve")
    # rute penuh (pudar)
    d.line(ROUTE, fill=(232, 216, 208), width=18, joint="curve")
    d.text((W - 60, 800), "N ↑", font=font("sans", 30, 700), fill=(170, 170, 170), anchor="rm")
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = progress(t); dist = P * LENS[-1]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x, y, seg = at(dist)
    pts = ROUTE[:seg + 1] + [(x, y)]
    if len(pts) >= 2: d.line(pts, fill=ACC, width=18, joint="curve")
    fl = font("sans", 30, 800); fs = font("sans", 24, 500)
    for idx, name, sub, *_ in STN:
        sx, sy = ROUTE[idx]
        reached = dist >= LENS[idx] - 1
        r = 22
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 255), outline=ACC if reached else (200, 190, 184), width=8)
        col = INK if reached else (180, 176, 170)
        pl = [q[3] for q in STN if q[0] == idx][0]
        sc = ACC if reached else (190, 186, 180)
        if pl == "C":
            d.text((sx - 20, sy - 76), name, font=fl, fill=col, anchor="ms"); d.text((sx - 20, sy - 64), sub, font=fs, fill=sc, anchor="mt")
        elif pl == "UR":
            d.text((sx - 40, sy - 100), name, font=fl, fill=col, anchor="ls"); d.text((sx - 40, sy - 90), sub, font=fs, fill=sc, anchor="lt")
        else:
            right = pl == "R"
            ax = sx + 44 if right else sx - 44; anc = "l" if right else "r"
            d.text((ax, sy - 6), name, font=fl, fill=col, anchor=anc + "s")
            d.text((ax, sy + 6), sub, font=fs, fill=sc, anchor=anc + "t")
    c.alpha_composite(L)
    # penanda posisi (kereta)
    if 0 < P < 1 or cov:
        pulse = 1 + 0.25 * math.sin(t * 6)
        paste(c, radial_glow(int(50 * pulse), (230, 80, 50, 140), 2.0), x, y)
        dd = ImageDraw.Draw(c); dd.ellipse((x - 14, y - 14, x + 14, y + 14), fill=INK)
    if P >= 1 and not cov:
        g = window(t, SEQ[-1][1], T_FAD[0], 0.5, 0.5)
        paste(c, radial_glow(140, (230, 80, 50, int(120 * g)), 2.0), *ROUTE[-1])
    card_intro(c, t, 151, "Doa Nabi Musa\nMenuju Madyan", "QS. Al-Qashash: 21–22", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Keluar dari kota dalam keadaan takut,", "serif", 56, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tanpa peta, hanya doa sebagai penunjuk…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Allah-lah penunjuk jalan", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("bagi yang bersandar kepada-Nya", "serif", 60, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 249, 245), 250)
    card_text(c, t, *T_FAD, "“Maka keluarlah dia (Musa) dari kota itu dengan rasa takut, waspada (kalau ada yang menyusul), dia berdoa: ‘Ya Rabbku, selamatkanlah aku dari orang-orang yang zalim itu.’ Dan ketika dia menuju ke arah negeri Madyan, dia berdoa (lagi): ‘Mudah-mudahan Rabbku memimpinku ke jalan yang benar.’”",
              "QS. AL-QASHASH: 21–22", INK, ACC, y=920, size=46, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 300, seed=1511, lfo=0.05, depth=0.3) * 0.006
    pv = np.array([progress(tt) for tt in np.arange(0, DUR, 0.05)]); vel = np.gradient(pv) / 0.05
    vel = np.interp(u, np.arange(len(vel)) * 0.05, np.clip(vel * 40, 0, 1))
    rumble = noise_bed(DUR, 40, 200, seed=1512, lfo=1.5, depth=0.6) * (0.03 * vel)[:, None]
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (146.8, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x = x + rumble + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    # bunyi "ding" saat mencapai stasiun
    tt = np.arange(0, DUR, 0.02); dd = np.array([progress(q) for q in tt]) * LENS[-1]
    for idx, name, sub, *_ in STN:
        hit = np.argmax(dd >= LENS[idx] - 1)
        if dd[hit] >= LENS[idx] - 1: place(s, sfx("sparkle", 1513 + idx), tt[hit], 0.12)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1520 + i), st, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Musa: Selamatkan Aku & Tunjukkan Jalan yang Lurus 🧭
Seri Dzikir Harian #151

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}
{PH[1][1]}

Artinya: "{PH[0][2]}." "{PH[1][2]}."

📖 Dalil
Ketika Nabi Musa 'alaihissalam keluar dari Mesir dalam keadaan takut, beliau berdoa memohon keselamatan; dan ketika menuju Madyan, beliau memohon ditunjukkan jalan yang lurus. (QS. Al-Qashash: 21–22)

Saat tak tahu arah, jadikan doa sebagai peta perjalanan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabimusa #alqashash #doaperjalanan #doaquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 151", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Musa", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Menuju Madyan", "serif", 108, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbi najjinii minal qaumizh zhaalimiin", "hand", 50, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
