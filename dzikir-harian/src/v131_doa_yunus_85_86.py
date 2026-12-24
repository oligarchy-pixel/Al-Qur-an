"""131 · "Rabbanaa laa taj'alnaa fitnatal lil qaumizh zhaalimiin, wa najjinaa birahmatika minal qaumil kaafiriin" (QS. Yunus: 85–86). Gaya: pola gelombang sisik (seigaiha) nila — lautan bergolak mereda, perahu kecil berlayar selamat menuju fajar."""
from common import *
from common import _fft_filter

NAME = "131_doa_rabbana_laa_tajalnaa_fitnatan_yunus"
INK = (240, 236, 226); ACC = (240, 190, 110)
PH = [("رَبَّنَا لَا تَجْعَلْنَا فِتْنَةً لِلْقَوْمِ الظَّالِمِينَ", "Rabbanaa laa taj‘alnaa fitnatal lil qaumizh zhaalimiin", "Ya Rabb kami, janganlah Engkau jadikan kami sasaran fitnah bagi kaum yang zalim", 80),
      ("وَنَجِّنَا بِرَحْمَتِكَ مِنَ الْقَوْمِ الْكَافِرِينَ", "wa najjinaa birahmatika minal qaumil kaafiriin", "dan selamatkanlah kami dengan rahmat-Mu dari kaum yang kafir", 80)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SEA = 1240; R = 62
WAVE = [(22, 40, 84), (40, 70, 130), (70, 110, 170), (200, 214, 230)]


_c = {}
def sky(k):
    key = int(k * 20)
    if key not in _c:
        a = vgrad(W, SEA + 80, [(0, mix((14, 18, 40), (60, 80, 140), key / 20)), (1, mix((40, 40, 80), (250, 200, 150), key / 20))])
        _c[key] = a
    return _c[key]


def calm(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0] + 2))


def frame(t):
    cov = FLAGS["cover"]
    k = calm(t)
    c = Image.new("RGBA", (W, H), WAVE[0] + (255,))
    c.paste(sky(k), (0, 0))
    d = ImageDraw.Draw(c)
    # bulan/matahari terbit
    sy = SEA - 40 - 200 * k
    paste(c, radial_glow(260, mix((200, 210, 255), (255, 210, 150), k) + (int(120 + 60 * k),), 1.6), 800, sy)
    d.ellipse((800 - 60, sy - 60, 800 + 60, sy + 60), fill=mix((230, 232, 250), (255, 222, 170), k))
    # kilat saat bergolak
    if k < 0.4 and not cov:
        fl = max(0, math.sin(t * 2.3) ** 40) * (1 - k / 0.4)
        if fl > 0.05:
            d.line([(250, 860), (220, 980), (270, 1000), (230, 1150)], fill=(255, 255, 230), width=5)
    amp = 46 * (1 - k) + 6
    rows = 14
    boat_x = 160 + (720 - 160) * (1.0 if cov else ease(clamp((t - 6) / (SEQ[-1][1] - 6 + 3))))
    boat_y = None
    for r in range(rows):
        y0 = SEA + r * 48
        off = (r % 2) * R
        for col in range(-1, W // (2 * R) + 2):
            x = col * 2 * R + off
            yy = y0 + amp * (0.35 + 0.65 * (1 - r / rows)) * math.sin(t * (1.6 - 0.8 * k) + col * 0.7 + r * 0.9)
            for j, cc in enumerate(WAVE[:3]):
                rr = R - j * 17
                d.pieslice((x - rr, yy - rr, x + rr, yy + rr), 180, 360, fill=cc)
                d.arc((x - rr, yy - rr, x + rr, yy + rr), 180, 360, fill=WAVE[3], width=3)
            d.ellipse((x - 6, yy - 6, x + 6, yy + 6), fill=WAVE[3])
            if r == 2 and abs(x - boat_x) < R: boat_y = yy - R + 10
        if r == 2:
            by = boat_y if boat_y else y0 - R
            tilt = amp * 0.012 * math.sin(t * 1.4)
            hull = [(boat_x - 110, by - 10), (boat_x + 110, by - 10), (boat_x + 70, by + 40), (boat_x - 70, by + 40)]
            ca, sa = math.cos(tilt), math.sin(tilt)
            rot = lambda p: (boat_x + (p[0] - boat_x) * ca - (p[1] - by) * sa, by + (p[0] - boat_x) * sa + (p[1] - by) * ca)
            d.polygon([rot(p) for p in hull], fill=(150, 90, 50))
            d.line([rot((boat_x, by - 10)), rot((boat_x, by - 220))], fill=(90, 60, 40), width=8)
            d.polygon([rot((boat_x + 6, by - 210)), rot((boat_x + 6, by - 30)), rot((boat_x + 120, by - 40))], fill=(245, 236, 214))
            d.polygon([rot((boat_x - 6, by - 190)), rot((boat_x - 6, by - 40)), rot((boat_x - 90, by - 40))], fill=(230, 200, 140))
    card_intro(c, t, 131, "Selamatkan Kami\ndari Kaum Zalim", "Doa kaum Nabi Musa · QS. Yunus: 85–86", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat kezaliman bergelombang,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("serahkan perahu kepada Allah…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Badai pasti berlalu", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("bagi yang bertawakal", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (16, 22, 46), 244)
    card_text(c, t, *T_FAD, "Lalu mereka berkata: “Kepada Allah-lah kami bertawakal. Ya Rabb kami, janganlah Engkau jadikan kami sasaran fitnah bagi kaum yang zalim, dan selamatkanlah kami dengan rahmat-Mu dari kaum yang kafir.”",
              "QS. YUNUS: 85–86", INK, ACC, y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    calmv = np.array([calm(tt) for tt in np.arange(0, DUR, 0.1)]); calmv = np.interp(u, np.arange(len(calmv)) * 0.1, calmv)
    sea = ocean(DUR, seed=1311, period=7.0 - 2.0 * 0)
    storm = noise_bed(DUR, 80, 900, seed=1312, lfo=0.15, depth=0.6)
    x = sea * (0.6 + 0.4 * calmv[:, None]) * 0.5 + storm * (0.03 * (1 - calmv))[:, None]
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (146.8, 0.3), (164.8, 0.25), (220, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x = x + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("thump", 1313), 3.0, 0.3); place(s, sfx("thump", 1314), 7.5, 0.25)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 1315 + i), st, 0.05 * (1 - i / len(SEQ)) + 0.02)
    place(s, sfx("sparkle", 1330), SEQ[-1][1] + 1.0, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Diselamatkan dari Kaum Zalim 🌊⛵
Seri Dzikir Harian #131

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang kaum Nabi Musa 'alaihissalam: Lalu mereka berkata, "Kepada Allah-lah kami bertawakal. Ya Rabb kami, janganlah Engkau jadikan kami sasaran fitnah bagi kaum yang zalim, dan selamatkanlah kami dengan rahmat-Mu dari kaum yang kafir." (QS. Yunus: 85–86)

Doa orang-orang beriman yang tertindas: bertawakal dulu, lalu memohon keselamatan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #doanabimusa #tawakal #suratyunus #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (16, 22, 46), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 131", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Selamatkan Kami", "serif", 116, INK, weight=600), W / 2, 340)
    paste(im, text_img("dari Kaum Zalim", "serif", 100, ACC, weight=600), W / 2, 460)
    paste(im, text_img("wa najjinaa birahmatika", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
