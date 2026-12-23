"""57 · Doa ketika khawatir terhadap suatu kaum (HR. Abu Dawud 1537). Gaya: pixel art retro — perisai doa melindungi rumah dari bayangan ancaman."""
from common import *

NAME = "57_doa_ketika_khawatir_terhadap_suatu_kaum"
LIGHT = (240, 244, 255); CYAN = (120, 230, 255); GOLD = (255, 214, 102)
PH = [("اللَّهُمَّ إِنَّا نَجْعَلُكَ فِي نُحُورِهِمْ", "Allaahumma innaa naj‘aluka fii nuhuurihim",
       "Ya Allah, kami menjadikan Engkau di hadapan mereka (sebagai penghalang)", 80),
      ("وَنَعُوذُ بِكَ مِنْ شُرُورِهِمْ", "wa na‘uudzu bika min syuruurihim", "dan kami berlindung kepada-Mu dari kejahatan mereka", 90)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["nuhur1", "nuhur2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PX = 8; LW, LH = W // PX, H // PX
HC = (67, 178)
NT = 14


def power(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, e - 0.4, e + 0.3)) for s, e, nm in SEQ) / 6


def radius(p):
    return 44 + 12 * p


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(57)
    _c["stars"] = [(int(rng.integers(0, LW)), int(rng.integers(0, 150)), rng.uniform(0, 6)) for _ in range(60)]
    _c["thr"] = [dict(side=(-1 if j % 2 == 0 else 1), y=float(rng.uniform(140, 175)), ph=float(rng.uniform(0, 6)), v=float(rng.uniform(9, 14)),
                      col=[(90, 40, 110), (120, 30, 60), (60, 40, 90)][j % 3]) for j in range(NT)]
    _c["hills"] = [int(162 + 8 * math.sin(x * 0.09) + 5 * math.sin(x * 0.23 + 1)) for x in range(LW)]
    return _c


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    p = power(t)
    R = radius(p)
    day = 0.0 if cov else ease(lin(t, T_MSG[0], T_MSG[0] + 3))
    img = np.zeros((LH, LW, 3), np.uint8)
    bands = [mix((14, 12, 40), (60, 90, 170), day), mix((24, 22, 64), (110, 140, 210), day), mix((40, 34, 90), (240, 170, 140), day), mix((70, 50, 110), (255, 200, 150), day)]
    for y in range(LH):
        f = y / 200 * 3
        i = min(3, int(f)); fr = f - int(f)
        # dither antar pita warna
        for x in range(0, LW):
            j = i + (1 if (fr > 0.5 and (x + y) % 2 == 0) else 0)
            img[y, x] = bands[min(3, j)]
    for x, y, ph in A["stars"]:
        if (math.sin(t * 2 + ph) > -0.2) and day < 0.6: img[y, x] = (255, 255, 230)
    # bukit jauh
    for x, hy in enumerate(A["hills"]):
        img[hy:178, x] = mix((30, 30, 60), (90, 110, 120), day)
    # tanah
    img[178:, :] = (40, 110, 60); img[178:180, :] = (70, 160, 80)
    for x in range(0, LW, 3): img[184 + (x * 7) % 50, x] = (30, 90, 50)
    yy0, xx0 = np.ogrid[:LH, :LW]
    img[(xx0 - 112) ** 2 + (yy0 - 100) ** 2 <= 49] = (250, 240, 200)
    img[(xx0 - 115) ** 2 + (yy0 - 98) ** 2 <= 36] = bands[1]
    # pohon kiri
    img[156:178, 10:13] = (90, 60, 40)
    for (cx, cy, r) in ((11, 150, 9), (6, 157, 6), (16, 157, 6)):
        yy, xx = np.ogrid[:LH, :LW]
        m = (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
        img[m] = (40, 120, 70)
    # rumah
    x0 = HC[0] - 15
    img[160:178, x0:x0 + 30] = (220, 200, 160)
    img[160:178, x0 + 25:x0 + 30] = (190, 170, 130)
    for k in range(16):
        img[144 + k, HC[0] - k - 2:HC[0] + k + 2] = (170, 60, 50) if k % 4 else (140, 46, 40)
    img[167:178, HC[0] - 3:HC[0] + 3] = (110, 70, 40)
    img[164:170, x0 + 4:x0 + 10] = (255, 220, 120); img[164:170, x0 + 20:x0 + 26] = (255, 220, 120)
    # ancaman (bayangan) yang mendekat lalu pecah di perisai
    parts = []
    active = (not cov) and 1.0 < t < t1 + 0.5
    if active or cov:
        for j, th in enumerate(A["thr"]):
            P = 6.0; tau = (t + th["ph"]) % P
            x0e = -6 if th["side"] < 0 else LW + 6
            dy = th["y"] - HC[1]
            hitx = math.sqrt(max(1, R * R - dy * dy))
            dist0 = abs(x0e - HC[0]) - hitx
            th_hit = dist0 / th["v"]
            if cov: tau = th_hit * (0.4 + 0.5 * ((j * 0.37) % 1))
            if tau < th_hit:
                x = x0e - th["side"] * th["v"] * tau
                xi, yi = int(x), int(th["y"])
                for (ox, oy) in [(a, b) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1) if not (abs(a) == 2 and b == -2)]:
                    if 0 <= xi + ox < LW and 0 <= yi + oy < LH: img[yi + oy, xi + ox] = th["col"]
                if 0 <= xi < LW: img[yi - 1, xi] = (220, 80, 80)
            elif tau < th_hit + 0.7:
                q = (tau - th_hit) / 0.7
                bx = HC[0] - th["side"] * hitx
                for k in range(8):
                    a = k * math.pi / 4 + j
                    px = int(bx + math.cos(a) * 6 * q * (1 + k % 2)); py = int(th["y"] + math.sin(a) * 5 * q - 3 * q)
                    if 0 <= px < LW and 0 <= py < LH and q < 0.9: img[py, px] = (255, 240, 200) if k % 2 else CYAN
    # perisai kubah
    yy, xx = np.mgrid[0:LH, 0:LW]
    rr = np.sqrt((xx - HC[0]) ** 2 + (yy - HC[1]) ** 2)
    dome = (yy <= HC[1]) & (rr <= R)
    shimmer = ((xx + yy + int(t * 8)) % 6 == 0)
    a_in = 0.12 + 0.18 * p
    col = np.array(mix((80, 160, 255), CYAN, p), np.float32)
    img_f = img.astype(np.float32)
    img_f[dome] = img_f[dome] * (1 - a_in) + col * a_in
    img_f[dome & shimmer] = img_f[dome & shimmer] * 0.7 + col * 0.3 * (0.4 + 0.6 * p)
    nring = 1 + int(round(2 * p))
    for k in range(nring):
        ring = (yy <= HC[1]) & (np.abs(rr - (R - k * 3)) < 0.75)
        img_f[ring] = img_f[ring] * 0.2 + np.array((230, 250, 255), np.float32) * 0.8 * (1 - k * 0.25)
    img = img_f.clip(0, 255).astype(np.uint8)
    c = Image.fromarray(img).resize((W, H), Image.NEAREST).convert("RGBA")
    # HUD bar perisai
    d = ImageDraw.Draw(c, "RGBA")
    hx, hy = 140, 1660
    d.rectangle((hx - 16, hy - 56, W - hx + 16, hy + 40), fill=(10, 10, 30, 200), outline=(240, 240, 255, 255), width=4)
    paste(c, text_img("PERISAI DOA", "sans", 28, LIGHT, weight=800, track=6), hx + 4, hy - 28, 1, anchor="l")
    paste(c, text_img(f"{int(round(p * 100))}%", "sans", 30, GOLD, weight=800), W - hx - 4, hy - 28, 1, anchor="r")
    segs = 12; sw = (W - 2 * hx) / segs
    for k in range(segs):
        on = (k + 1) / segs <= p + 1e-6
        d.rectangle((hx + k * sw + 3, hy, hx + (k + 1) * sw - 3, hy + 24), fill=(CYAN if on else (50, 50, 80)) + (255,))
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 110).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 57, "Saat Khawatir pada Suatu Kaum", "Doa perlindungan dari Sunnah", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat merasa terancam", "serif", 60, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("oleh orang atau kelompok tertentu…", "hand", 58, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 650, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cukuplah Allah", "serif", 76, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("sebagai Pelindung", "serif", 76, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1740), (12, 12, 32), 244)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam apabila khawatir terhadap suatu kaum, beliau berdoa: “Allaahumma innaa naj‘aluka fii nuhuurihim, wa na‘uudzu bika min syuruurihim.”",
              "HR. ABU DAWUD NO. 1537 · SHAHIH", LIGHT, GOLD, y=860, size=48, label="DALIL", says="Abu Musa al-Asy‘ari radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def sq(f, n, duty=0.5):
    ph = (np.arange(n) * f / SR) % 1
    return np.where(ph < duty, 1.0, -1.0).astype(np.float32)


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = np.zeros((m, 2), np.float32)
    # bass chiptune lembut + arpeggio
    seq_notes = [(110, 164.8, 220), (98, 146.8, 196), (87.3, 130.8, 174.6), (98, 146.8, 196)]
    step = 0.25; nst = int(step * SR)
    k = 0; tt = 0.5
    while tt < DUR - 3:
        chord = seq_notes[(k // 16) % 4]; f = chord[k % 3] * 2
        st = int(tt * SR); n = min(nst, m - st)
        env = np.exp(-np.arange(n) / SR * 10)
        tone = sq(f, n, 0.25) * env * 0.012
        bass = sq(chord[0] / 2, n, 0.5) * 0.008 if k % 4 == 0 else 0
        x[st:st + n, 0] += tone + bass; x[st:st + n, 1] += tone * 0.8 + bass
        tt += step; k += 1
    x *= np.clip(u / 3, 0, 1)[:, None] * np.clip((DUR - u) / 3, 0, 1)[:, None]
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(0.3 * SR); f0 = 440 * 2 ** (i / 6)
        sw = sq(1, n) * 0
        v = np.arange(n) / SR
        blip = np.sign(np.sin(2 * np.pi * (f0 + 1200 * v) * v)).astype(np.float32) * np.exp(-v * 8) * 0.25
        place(s, np.stack([blip, blip], 1), e, 0.25)
    place(s, sfx("sparkle", 579), T_MSG[0], 0.24)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Khawatir terhadap Suatu Kaum 🛡️
Seri Dzikir Harian #57

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "Ya Allah, kami menjadikan Engkau di hadapan mereka (sebagai penghalang), dan kami berlindung kepada-Mu dari kejahatan mereka."

📖 Dalil
Abu Musa al-Asy'ari radhiyallahu 'anhu berkata: Nabi shallallahu 'alaihi wa sallam apabila khawatir terhadap suatu kaum, beliau berdoa: "Allaahumma innaa naj'aluka fii nuhuurihim, wa na'uudzu bika min syuruurihim." (HR. Abu Dawud no. 1537, shahih)

Baca saat merasa terancam oleh orang zalim, perundungan, atau kelompok yang berniat buruk — serahkan penjagaan kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #doatakut #doadarikejahatan #sunnah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 57", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Saat Khawatir", "serif", 124, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("pada Suatu Kaum", "serif", 108, LIGHT, weight=600), W / 2, 470)
    paste(im, text_img("allaahumma innaa naj‘aluka…", "sans", 42, GOLD, weight=600), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
