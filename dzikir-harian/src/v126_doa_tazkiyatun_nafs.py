"""126 · "Allaahumma aati nafsii taqwaahaa wa zakkihaa anta khairu man zakkaahaa, anta waliyyuhaa wa maulaahaa" (HR. Muslim 2722). Gaya: penampang kolam teratai — kuncup tumbuh dari lumpur, air makin jernih, kelopak mekar lapis demi lapis saat fajar."""
from common import *

NAME = "126_doa_mensucikan_jiwa_tazkiyatun_nafs"
INK = (52, 40, 60); ACC = (196, 80, 120)
PH = [("اللَّهُمَّ آتِ نَفْسِي تَقْوَاهَا", "Allaahumma aati nafsii taqwaahaa", "Ya Allah, berikanlah ketakwaan kepada jiwaku", 104),
      ("وَزَكِّهَا أَنْتَ خَيْرُ مَنْ زَكَّاهَا", "wa zakkihaa anta khairu man zakkaahaa", "dan sucikanlah ia, Engkaulah sebaik-baik yang menyucikannya", 96),
      ("أَنْتَ وَلِيُّهَا وَمَوْلَاهَا", "anta waliyyuhaa wa maulaahaa", "Engkaulah Pelindung dan Penguasanya", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SURF = 1300; MUD = 1720; LX = 540


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


def leaf(cx, cy, length, width, ang):
    pts = []
    for k in range(21):
        u = k / 20; r = math.sin(math.pi * u) ** 0.8 * width
        pts.append((u * length, r))
    for k in range(20, -1, -1):
        u = k / 20; r = math.sin(math.pi * u) ** 0.8 * width
        pts.append((u * length, -r))
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + px * sa + py * ca, cy - px * ca + py * sa) for px, py in pts]


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(126)
    _c["sky0"] = np.asarray(vgrad(W, SURF, [(0, (40, 44, 80)), (1, (110, 96, 140))]))[..., :3].astype(np.float32)
    _c["sky1"] = np.asarray(vgrad(W, SURF, [(0, (250, 214, 200)), (0.7, (252, 236, 214)), (1, (255, 244, 226))]))[..., :3].astype(np.float32)
    _c["water"] = np.asarray(vgrad(W, MUD - SURF, [(0, (110, 170, 170)), (1, (60, 110, 110))]))[..., :3].astype(np.float32)
    n = value_noise(W // 4, (H - SURF) // 4, 8, 3, 126)
    _c["murk"] = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H - SURF), Image.BICUBIC)).astype(np.float32) / 255
    _c["specks"] = rng.random((160, 3))
    _c["pads"] = [(140, SURF + 6, 120), (900, SURF + 10, 140), (330, SURF + 30, 90), (760, SURF + 34, 80)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    s0, e0 = SEQ[0][0], SEQ[-1][1]
    P = 1.0 if cov else clamp((t - s0 + 1) / (e0 - s0 + 2))
    dawn = 1.0 if cov else ease(clamp((t - 2.4) / 2.6))
    clear = P
    img = np.zeros((H, W, 3), np.float32)
    img[:SURF] = A["sky0"] * (1 - dawn) + A["sky1"] * dawn
    murkcol = np.array((120, 96, 60), np.float32)
    wtr = A["water"] * (1 - 0.15 * (1 - clear))
    m = A["murk"][: MUD - SURF, :, None] * (0.85 - 0.75 * clear)
    img[SURF:MUD] = wtr * (1 - m) + murkcol * m
    mud = np.array((92, 70, 50), np.float32) * (0.8 + 0.3 * A["murk"][MUD - SURF:, :, None])
    img[MUD:] = mud
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # matahari terbit
    sy = SURF - 60 - 260 * (1.0 if cov else ease(clamp((t - 2.4) / (e0 - 2.4))))
    paste(c, radial_glow(300, (255, 220, 170, int(200 * dawn)), 1.6), 820, sy)
    L, d = lay()
    d.ellipse((820 - 70, sy - 70, 820 + 70, sy + 70), fill=(255, 226, 180, int(255 * dawn)))
    # lumpur mengendap
    for (x0, y0, sp) in A["specks"]:
        y = SURF + ((y0 * (MUD - SURF) + t * 18 * sp) % (MUD - SURF))
        d.ellipse((x0 * W - 3, y - 3, x0 * W + 3, y + 3), fill=(110, 90, 60, int(200 * (1 - clear) + 20)))
    c.alpha_composite(L)
    L, d = lay()
    # batang & kuncup tumbuh
    grow = 1.0 if cov else ease(clamp((t - 2) / (s0 + 4 - 2)))
    top = MUD - (MUD - SURF + 240) * grow
    for k in range(40):
        y = MUD - (MUD - top) * k / 39; x = LX + 10 * math.sin(k * 0.25 + 0.4)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(70, 120, 70, 255))
    # daun teratai di permukaan
    for (x, y, r) in A["pads"]:
        rr = r * (0.6 + 0.4 * grow)
        d.pieslice((x - rr, y - rr * 0.28, x + rr, y + rr * 0.28), 20, 340, fill=(70, 140, 80, 255))
        d.arc((x - rr, y - rr * 0.28, x + rr, y + rr * 0.28), 20, 340, fill=(50, 110, 60, 255), width=3)
    # pantulan di bawah permukaan
    d.rectangle((0, SURF - 2, W, SURF + 3), fill=(230, 240, 236, 160))
    # kelopak: 3 lapis, masing-masing mekar saat frasa ke-k (putaran 1), mantap di putaran 2
    if grow > 0.95:
        bx, by = LX + 10 * math.sin(39 * 0.25 + 0.4), top
        layers = [(7, 210, 64, (226, 120, 150)), (5, 180, 56, (240, 160, 180)), (3, 150, 48, (252, 206, 216))]
        for li, (n, ln, wd, col) in enumerate(layers):
            s = SEQ[li][0] if not cov else 0
            op = 1.0 if cov else ease(clamp((t - s) / 3.5))
            spread = 0.18 + (0.55 + 0.25 * (2 - li)) * op
            # setelah putaran 2 makin terbuka
            if not cov:
                op2 = ease(clamp((t - SEQ[li + 3][0]) / 3.5)); spread += 0.18 * op2
            else: spread += 0.18
            for k in range(n):
                a = (k - (n - 1) / 2) / max(1, (n - 1) / 2) * spread
                pts = leaf(bx, by, ln * (0.75 + 0.25 * op), wd, a)
                d.polygon(pts, fill=mix(col, (255, 255, 255), 0.12 * (1 - abs(a))) + (255,), outline=mix(col, (150, 60, 90), 0.5) + (255,))
        oc = 1.0 if cov else ease(clamp((t - SEQ[2][0] - 1) / 3))
        d.ellipse((bx - 30 * oc, by - 70 - 22 * oc, bx + 30 * oc, by - 70 + 22 * oc), fill=(250, 210, 90, int(255 * oc)))
    c.alpha_composite(L)
    # riak tiap bacaan
    if not cov:
        L, d = lay()
        for s, e, _ in SEQ:
            k = (t - s) / 2.5
            if 0 <= k <= 1:
                r = 60 + 420 * k; d.ellipse((LX - r, SURF - r * 0.12, LX + r, SURF + r * 0.12), outline=(255, 255, 255, int(150 * (1 - k))), width=3)
        c.alpha_composite(L)
    txt = (236, 230, 246) if dawn < 0.5 else INK
    acc = (250, 190, 210) if dawn < 0.5 else ACC
    card_intro(c, t, 126, "Doa Mensucikan Jiwa", "Tazkiyatun nafs", txt, acc, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Teratai tumbuh dari lumpur,", "serif", 62, txt, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi kelopaknya tetap suci…", "hand", 62, acc), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, txt, acc, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 650, acc, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hanya Allah yang mampu", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("menyucikan hati kita", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (254, 246, 242), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma aati nafsii taqwaahaa, wa zakkihaa anta khairu man zakkaahaa, anta waliyyuhaa wa maulaahaa.”",
              "HR. MUSLIM NO. 2722", INK, ACC, y=900, size=50, label="DALIL", says="Zaid bin Arqam radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1261, lfo=0.07, depth=0.4) * 0.008
    rng = np.random.default_rng(1262)
    frog = np.zeros(m)
    for k in range(30):
        st = rng.uniform(1, 20); a = int(st * SR); n = int(0.18 * SR)
        uu = np.arange(n) / SR
        frog[a:a + n] += np.sin(2 * np.pi * 380 * uu) * (np.sin(2 * np.pi * 30 * uu) > 0) * np.sin(np.pi * uu / uu[-1]) * 0.006
    birds = np.zeros(m)
    for k in range(50):
        st = rng.uniform(22, DUR - 6); a = int(st * SR); n = int(0.1 * SR)
        if a + n >= m: continue
        uu = np.arange(n) / SR; f = 2800 + 1200 * uu / uu[-1]
        birds[a:a + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) * 0.005
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.4), (185, 0.3), (220, 0.25), (293.7, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([frog + birds + pad, frog * 0.7 + birds * 1.1 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("drop", 1263 + i), st, 0.14)
        place(s, sfx("sparkle", 1270 + i), st + 1.5, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Mensucikan Jiwa 🪷
Seri Dzikir Harian #126

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}."

📖 Dalil
Zaid bin Arqam radhiyallahu 'anhu berkata, Rasulullah shallallahu 'alaihi wa sallam biasa berdoa dengan doa ini. (HR. Muslim no. 2722)

Seperti teratai yang tumbuh dari lumpur namun tetap bersih, mohonlah kepada Allah agar jiwa kita disucikan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tazkiyatunnafs #doamensucikanjiwa #takwa #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 126", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Mensucikan", "serif", 116, INK, weight=600), W / 2, 340)
    paste(im, text_img("Jiwa", "serif", 120, ACC, weight=600), W / 2, 465)
    paste(im, text_img("aati nafsii taqwaahaa wa zakkihaa", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
