"""114 · "Allaahumma musharrifal quluub, sharrif quluubanaa 'alaa thaa'atik" (HR. Muslim 2654). Gaya: vektor gradasi halus — kincir angin di bukit yang berputar mengikuti arah angin ketaatan."""
from common import *

NAME = "114_doa_allahumma_musharrifal_quluub"
INK = (255, 250, 244); ACC = (255, 214, 140)
PH = [("اللَّهُمَّ مُصَرِّفَ الْقُلُوبِ", "Allaahumma musharrifal quluub", "Ya Allah, Zat yang memalingkan (membolak-balikkan) hati", 96),
      ("صَرِّفْ قُلُوبَنَا عَلَى طَاعَتِكَ", "sharrif quluubanaa ‘alaa thaa‘atik", "palingkanlah hati kami kepada ketaatan kepada-Mu", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
MILLS = [(300, 1600, 1.0), (790, 1530, 0.72), (560, 1405, 0.5)]


def prog(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / len(SEQ)


_c = {}
def assets():
    if _c: return _c
    # dua palet langit: senja ungu (awal) -> fajar keemasan (akhir)
    _c["skyA"] = vgrad(W, H, [(0, (40, 30, 80)), (0.45, (110, 70, 140)), (0.7, (220, 120, 140)), (1, (60, 40, 80))])
    _c["skyB"] = vgrad(W, H, [(0, (90, 150, 220)), (0.45, (250, 200, 170)), (0.7, (255, 220, 150)), (1, (120, 90, 70))])
    hills = []
    for k, (base, amp, fr, colA, colB) in enumerate(((1380, 60, 260, (70, 50, 100), (140, 180, 120)),
                                                     (1500, 50, 190, (50, 36, 80), (100, 150, 90)),
                                                     (1640, 40, 150, (34, 24, 58), (70, 120, 70)))):
        m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
        pts = [(x, base + amp * math.sin(x / fr + k)) for x in range(0, W + 10, 10)]
        dm.polygon(pts + [(W, H), (0, H)], fill=255)
        hills.append((m, colA, colB))
    _c["hills"] = hills
    return _c


def windmill(c, x, y, sc, ang, k):
    d = ImageDraw.Draw(c, "RGBA")
    body = mix((60, 44, 70), (250, 244, 232), k)
    roof = mix((90, 50, 70), (200, 90, 70), k)
    w0, w1, h = 46 * sc, 80 * sc, 320 * sc
    d.polygon([(x - w0, y - h), (x + w0, y - h), (x + w1, y), (x - w1, y)], fill=body)
    d.polygon([(x - w0 - 14 * sc, y - h), (x, y - h - 80 * sc), (x + w0 + 14 * sc, y - h)], fill=roof)
    d.rounded_rectangle((x - 18 * sc, y - 90 * sc, x + 18 * sc, y), 14 * sc, fill=roof)
    hx, hy = x, y - h - 10 * sc
    blade = mix((80, 60, 90), (255, 255, 255), k)
    for b in range(4):
        a = math.radians(ang + b * 90)
        L = 230 * sc
        ex, ey = hx + L * math.cos(a), hy + L * math.sin(a)
        px, py = -math.sin(a), math.cos(a)
        d.line([(hx, hy), (ex, ey)], fill=mix(blade, (0, 0, 0), 0.3), width=max(2, int(8 * sc)))
        q = [(hx + 40 * sc * math.cos(a), hy + 40 * sc * math.sin(a)), (ex, ey), (ex + px * 44 * sc, ey + py * 44 * sc), (hx + 40 * sc * math.cos(a) + px * 34 * sc, hy + 40 * sc * math.sin(a) + py * 34 * sc)]
        d.polygon(q, fill=blade + (230,))
        for g in range(1, 5):   # kisi layar
            u = g / 5
            d.line([(q[0][0] + (q[1][0] - q[0][0]) * u, q[0][1] + (q[1][1] - q[0][1]) * u), (q[3][0] + (q[2][0] - q[3][0]) * u, q[3][1] + (q[2][1] - q[3][1]) * u)], fill=mix(blade, (0, 0, 0), 0.25), width=max(1, int(3 * sc)))
    d.ellipse((hx - 16 * sc, hy - 16 * sc, hx + 16 * sc, hy + 16 * sc), fill=roof)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    k = prog(t)
    c = Image.blend(A["skyA"], A["skyB"], k)
    # matahari terbit perlahan
    sy = 1300 - 260 * k
    paste(c, radial_glow(300, (255, 230, 170, int(60 + 120 * k)), 1.8), 760, sy, 1)
    d = ImageDraw.Draw(c, "RGBA")
    d.ellipse((760 - 80, sy - 80, 760 + 80, sy + 80), fill=mix((230, 140, 150), (255, 240, 200), k))
    # awan bergerak
    for q in range(4):
        cx = (q * 320 + t * (20 + q * 6)) % (W + 400) - 200; cy = 860 + q * 70
        col = mix((150, 110, 160), (255, 255, 255), k) + (200,)
        for e in range(3):
            d.ellipse((cx + e * 60 - 70, cy - 30 - (e % 2) * 20, cx + e * 60 + 30, cy + 30), fill=col)
    # bukit berlapis
    for m, ca, cb in A["hills"][:1]:
        c.paste(mix(ca, cb, k), (0, 0), m)
    # kincir: kecepatan putar naik seiring dzikir (angin ketaatan)
    spd = 20 + 160 * k
    base = 0.0 if cov else sum(max(0.0, min(t, e + 0.6) - s) for s, e, _ in SEQ) * 140 + t * 20
    for j, (x, y, sc) in enumerate(sorted(MILLS, key=lambda v: v[2])):
        if j == 1:
            for m, ca, cb in A["hills"][1:2]: c.paste(mix(ca, cb, k), (0, 0), m)
        windmill(c, x, y, sc, base * (1.1 - 0.2 * j) + j * 30, k)
    for m, ca, cb in A["hills"][2:]: c.paste(mix(ca, cb, k), (0, 0), m)
    # garis angin
    wl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(wl)
    for q in range(6):
        ph = (t * 0.5 + q / 6) % 1
        y = 1000 + q * 80
        x0 = -200 + ph * (W + 400)
        d.arc((x0, y - 30, x0 + 260, y + 30), 200, 340, fill=(255, 255, 255, int(120 * k * math.sin(math.pi * ph))), width=4)
    c.alpha_composite(wl)
    card_intro(c, t, 114, "Musharrifal Quluub", "Doa agar hati teguh dalam ketaatan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Hati mudah berbolak-balik,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("seperti kincir mengikuti angin…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Arahkan hati kami", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("kepada ketaatan, ya Allah", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (30, 26, 50), 240)
    card_text(c, t, *T_FAD, "Rasulullah bersabda: “Sesungguhnya hati seluruh anak Adam berada di antara dua jari dari jari-jemari ar-Rahman seperti satu hati; Dia memalingkannya sesuai kehendak-Nya.” Lalu beliau berdoa: “Allaahumma musharrifal quluub, sharrif quluubanaa ‘alaa thaa‘atik.”",
              "HR. MUSLIM NO. 2654", INK, ACC, y=900, size=44, label="DALIL", says="Dari ‘Abdullah bin ‘Amr radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.zeros(m)
    for st, e, _ in SEQ: k += np.clip((u - st) / (e + 0.6 - st), 0, 1)
    k /= len(SEQ)
    wind = noise_bed(DUR, 200, 2000, seed=1141, lfo=0.12, depth=0.6) * (0.006 + 0.012 * k)[:, None]
    x = wind.astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.35), (293.7, 0.2), (370, 0.1))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    # derit kayu kincir berirama (semakin cepat)
    s = np.zeros_like(x)
    tt = 3.0; q = 0
    while tt < T_FAD[0]:
        kk = float(np.interp(tt, u[::SR // 10], k[::SR // 10]))
        place(s, sfx("tick", 1142 + q % 31), tt, 0.025, pan=-0.3); q += 1
        tt += 1.4 - 0.9 * kk
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (293.7, 370)[i % 2] * (1 + 0.12 * (i // 2))
        tone = (np.sin(2 * np.pi * f * uu) + 0.25 * np.sin(2 * np.pi * f * 2 * uu)) * np.exp(-uu * 2.4) * 0.022
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.15, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Allaahumma Musharrifal Quluub 🌬️
Seri Dzikir Harian #114

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari 'Abdullah bin 'Amr radhiyallahu 'anhuma: Rasulullah shallallahu 'alaihi wa sallam bersabda: "Sesungguhnya hati seluruh anak Adam berada di antara dua jari dari jari-jemari ar-Rahman seperti satu hati; Dia memalingkannya sesuai kehendak-Nya." Kemudian beliau berdoa dengan doa ini. (HR. Muslim no. 2654)

Hati itu mudah berbolak-balik. Mintalah kepada Allah agar mengarahkannya selalu kepada ketaatan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#musharrifalquluub #doaketeguhanhati #istiqamah #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 114", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Musharrifal", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Quluub", "serif", 132, ACC, weight=600), W / 2, 470)
    paste(im, text_img("sharrif quluubanaa ‘alaa thaa‘atik", "hand", 56, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
