"""165 · Bacaan tasyahud "At-tahiyyaatu lillaah…" (riwayat Ibnu Mas'ud, HR. Al-Bukhari 6265, Muslim 402). Gaya: taman L-system — sepuluh tanaman algoritmik tumbuh bercabang satu per satu dari tanah, lalu kuncup di ujungnya mekar menjadi bunga."""
from common import *

NAME = "165_bacaan_tasyahud_attahiyyaat"
INK = (40, 50, 40); ACC = (190, 80, 110); BG = (246, 240, 226)
PH = [("التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ وَالطَّيِّبَاتُ", "At-tahiyyaatu lillaahi wash shalawaatu wath thayyibaat", "Segala penghormatan, shalawat, dan kebaikan hanya milik Allah", 80),
      ("السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "As-salaamu ‘alaika ayyuhan nabiyyu wa rahmatullaahi wa barakaatuh", "Semoga keselamatan, rahmat Allah, dan berkah-Nya tercurah kepadamu wahai Nabi", 64),
      ("السَّلَامُ عَلَيْنَا وَعَلَىٰ عِبَادِ اللَّهِ الصَّالِحِينَ", "As-salaamu ‘alainaa wa ‘alaa ‘ibaadillaahish shaalihiin", "Semoga keselamatan tercurah kepada kami dan hamba-hamba Allah yang shalih", 72),
      ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ", "Asyhadu al laa ilaaha illallaah", "Aku bersaksi bahwa tiada ilah yang berhak disembah selain Allah", 100),
      ("وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", "wa asyhadu anna Muhammadan ‘abduhu wa rasuuluh", "dan aku bersaksi bahwa Muhammad adalah hamba dan utusan-Nya", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.4)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GROUND = 1720
FLW = [(220, 80, 110), (240, 150, 40), (130, 90, 200), (230, 90, 60), (250, 200, 60), (90, 140, 210), (210, 70, 150), (240, 120, 90), (160, 60, 120), (250, 170, 80)]


def lsys(rng, x, y, L, depth, ang0, segs, tips, d=0, order=0.0, span=1.0):
    a = ang0 + rng.normal(0, 0.08)
    x2, y2 = x + math.cos(a) * L, y - math.sin(a) * L
    segs.append((x, y, x2, y2, order, order + span * 0.4, max(2, depth * 2.6)))
    if depth == 0:
        tips.append((x2, y2, order + span * 0.4)); return
    k = 3 if (rng.random() < 0.25 and d < 2) else 2
    angs = [ang0 - 0.45, ang0 + 0.45, ang0 + rng.normal(0, 0.1)][:k]
    for j, aa in enumerate(angs):
        lsys(rng, x2, y2, L * rng.uniform(0.66, 0.8), depth - 1, aa + rng.normal(0, 0.12), segs, tips, d + 1, order + span * 0.4, span * 0.6)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(165)
    plants = []
    xs = [110, 960, 330, 760, 540, 220, 870, 430, 650, 980][:10]
    xs = [120, 230, 340, 450, 560, 670, 780, 890, 980, 70]
    order_x = [540, 330, 760, 160, 920, 440, 650, 250, 840, 560]
    for k in range(10):
        x = order_x[k] + rng.uniform(-30, 30)
        segs, tips = [], []
        lsys(rng, x, GROUND, [200, 150, 170, 120, 140, 185, 125, 160, 115, 210][k] * rng.uniform(0.9, 1.1), 4 + (k % 3 == 0), math.pi / 2 + rng.normal(0, 0.1), segs, tips, span=0.72)
        plants.append((segs, tips, FLW[k]))
    _c["plants"] = plants
    bg = vgrad(W, H, [(0, (250, 244, 230)), (0.6, (246, 236, 214)), (1, (230, 214, 186))])
    d = ImageDraw.Draw(bg)
    d.rectangle((0, GROUND, W, H), fill=(170, 130, 90))
    for k in range(300):
        x, y = rng.uniform(0, W), rng.uniform(GROUND + 4, H)
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(140, 100, 70))
    d.line([(0, GROUND), (W, GROUND)], fill=(110, 80, 50), width=4)
    _c["bg"] = bg
    return _c


def grow(k, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[k]
    return clamp((t - s) / (e - s + 1.0))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    for k, (segs, tips, col) in enumerate(A["plants"]):
        g = grow(k, t)
        if g <= 0: continue
        for (x, y, x2, y2, o0, o1, w) in segs:
            f = clamp((g * 1.0 - o0) / (o1 - o0 + 1e-6))
            if f <= 0: continue
            ex, ey = x + (x2 - x) * f, y + (y2 - y) * f
            d.line([(x, y), (ex, ey)], fill=(70, 100, 60), width=int(w))
        for j, (x, y, o) in enumerate(tips):
            b = clamp((g - o) / 0.25) if not cov else 1
            if b <= 0: continue
            r = 5 + 17 * ease(b)
            if b < 0.5:
                d.ellipse((x - r * 0.6, y - r, x + r * 0.6, y + r * 0.2), fill=(90, 140, 80))
            else:
                for p in range(5):
                    a = p / 5 * 2 * math.pi + j
                    px, py = x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7
                    d.ellipse((px - r * 0.55, py - r * 0.55, px + r * 0.55, py + r * 0.55), fill=col)
                d.ellipse((x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3), fill=(250, 230, 120))
    card_intro(c, t, 165, "Bacaan Tasyahud", "Diajarkan seperti surah Al-Qur’an · HR. Al-Bukhari", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Dibaca minimal sembilan kali sehari,", "serif", 58, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("sudahkah kita meresapi maknanya?", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 5, 2, 720, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Salam untuk Nabi,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("untuk kita, dan hamba yang shalih", "serif", 60, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 244, 234), 250)
    card_text(c, t, *T_FAD, "‘Abdullah bin Mas‘ud radhiyallahu ‘anhu berkata: “Rasulullah shallallahu ‘alaihi wa sallam mengajariku tasyahud, telapak tanganku berada di antara kedua telapak tangan beliau, sebagaimana beliau mengajariku surah dari Al-Qur’an.” Beliau juga bersabda: “…Apabila ia mengucapkan ‘as-salaamu ‘alainaa wa ‘alaa ‘ibaadillaahish shaalihiin’, maka salam itu mengenai setiap hamba shalih di langit dan di bumi.”",
              "HR. AL-BUKHARI NO. 831 & 6265, MUSLIM NO. 402", INK, ACC, y=920, size=42, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=(250, 240, 220))
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=1651, lfo=0.1, depth=0.5) * 0.004
    birds = np.zeros(m); rng = np.random.default_rng(1652)
    for k in range(int(DUR / 2.5)):
        st = rng.uniform(0, DUR - 1); a = int(st * SR); n = int(0.18 * SR); uu = np.arange(n) / SR
        f0 = rng.uniform(2800, 4500)
        birds[a:a + n] += np.sin(2 * np.pi * (f0 - 2000 * uu / uu[-1]) * uu) * np.sin(np.pi * uu / uu[-1]) * 0.0025
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (246.9, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([birds + pad, birds * 0.6 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop", 1653 + i), st, 0.07)
        place(s, sfx("sparkle", 1670 + i), en + 0.3, 0.07, (-1) ** i * 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Bacaan Tasyahud: At-Tahiyyaatu Lillaah 🌸
Seri Dzikir Harian #165

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}
{PH[4][0]}

{PH[0][1]}. {PH[1][1]}. {PH[2][1]}. {PH[3][1]}, {PH[4][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}. {PH[2][2]}. {PH[3][2]}, {PH[4][2]}."

📖 Dalil
'Abdullah bin Mas'ud radhiyallahu 'anhu berkata: Rasulullah shallallahu 'alaihi wa sallam mengajariku tasyahud, telapak tanganku di antara kedua telapak tangan beliau, sebagaimana beliau mengajariku surah dari Al-Qur'an. (HR. Al-Bukhari no. 831 & 6265, Muslim no. 402)

Setiap kali mengucapkan "as-salaamu 'alainaa wa 'alaa 'ibaadillaahish shaalihiin", salam kita sampai kepada setiap hamba shalih di langit dan di bumi 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tasyahud #attahiyat #bacaanshalat #shalat #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 165", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Bacaan", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Tasyahud", "serif", 130, ACC, weight=600), W / 2, 460)
    paste(im, text_img("at-tahiyyaatu lillaah…", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
