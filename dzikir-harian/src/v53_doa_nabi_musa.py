"""53 · Doa Nabi Musa (QS. Thaha 25–28). Gaya: tali bersimpul yang terurai perlahan menjadi lurus."""
from common import *

NAME = "53_doa_nabi_musa_lapangkan_dada"
LIGHT = (244, 238, 226); GOLD = (240, 200, 120); ROPE = (206, 160, 98)
PH = [("رَبِّ اشْرَحْ لِي صَدْرِي", "Rabbisyrah lii shadrii", "Ya Rabbku, lapangkanlah dadaku", 104),
      ("وَيَسِّرْ لِي أَمْرِي", "wa yassir lii amrii", "dan mudahkanlah untukku urusanku", 104),
      ("وَاحْلُلْ عُقْدَةً مِنْ لِسَانِي", "wahlul ‘uqdatan min lisaanii", "dan lepaskanlah kekakuan dari lidahku", 96),
      ("يَفْقَهُوا قَوْلِي", "yafqahuu qaulii", "agar mereka mengerti perkataanku", 110)]
CHIPS = ["Lapangkan dada", "Mudahkan urusan", "Lepaskan kekakuan lidah", "Agar mereka paham"]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["musa1", "musa2", "musa3", "musa4"] * 3, 9.4, 1.1)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CY = 1170


def untie(t):
    if FLAGS["cover"]: return 0.35
    return sum(ease(lin(t, s, e + 0.6)) for s, e, nm in SEQ) / len(SEQ)


_c = {}
def assets():
    if _c: return _c
    ts = np.linspace(0, 2 * math.pi, 600, endpoint=False)
    kx = np.sin(ts) + 2 * np.sin(2 * ts); ky = -(np.cos(ts) - 2 * np.cos(2 * ts)); kz = np.sin(3 * ts)
    i0 = int(np.argmax(ky))                       # titik potong di bagian bawah
    kx = np.roll(kx, -i0); ky = np.roll(ky, -i0); kz = np.roll(kz, -i0)
    S = 105
    kx = W / 2 + kx * S; ky = CY - 60 + ky * S
    nL = 90
    lx = np.linspace(-90, kx[0], nL, endpoint=False); ly = np.linspace(CY + 140, ky[0], nL, endpoint=False)
    lz = np.linspace(0, kz[0] + 0.6, nL, endpoint=False)
    rx = np.linspace(kx[-1], W + 90, nL); ry = np.linspace(ky[-1], CY + 140, nL); rz = np.linspace(kz[-1] - 0.6, 0, nL)
    X = np.concatenate([lx, kx, rx]); Y = np.concatenate([ly, ky, ry]); Z = np.concatenate([lz, kz, rz])
    seg = np.hypot(np.diff(X), np.diff(Y)); acc = np.concatenate([[0], np.cumsum(seg)]); q = acc / acc[-1]
    SX = -90 + q * (W + 180); SY = np.full_like(SX, CY + 40.0)
    _c.update(X=X, Y=Y, Z=Z, SX=SX, SY=SY)
    n = value_noise(W // 4, H // 4, 30, 3, 531)
    yy = np.linspace(0, 1, H // 4)[:, None, None]
    bg = (np.array((16, 34, 44), np.float32) * (1 - yy) + np.array((40, 52, 56), np.float32) * yy) * (0.9 + 0.2 * n[..., None])
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    pts = [(-20, 1500), (180, 1380), (300, 1420), (470, 1250), (560, 1290), (700, 1180), (860, 1330), (1100, 1260), (1100, H), (-20, H)]
    d.polygon(pts, fill=(28, 40, 44, 255))
    _c["bg"] = im
    return _c


def rope(c, X, Y, Z, k, t):
    d = ImageDraw.Draw(c, "RGBA")
    nb = 10
    zz = np.clip(((Z + 1.6) / 3.2 * nb).astype(int), 0, nb - 1)
    dx = np.gradient(X); dy = np.gradient(Y); L = np.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    for b in range(nb):
        idx = np.where(zz == b)[0]
        if len(idx) == 0: continue
        runs = np.split(idx, np.where(np.diff(idx) != 1)[0] + 1)
        for r in runs:
            if len(r) < 2:
                r = np.array([max(0, r[0] - 1), r[0]])
            pts = list(zip(X[r], Y[r]))
            shade = 0.75 + 0.25 * (b / (nb - 1))
            col = tuple(int(v * shade) for v in ROPE)
            d.line(pts, fill=(60, 40, 22, 255), width=50, joint="curve")
            d.line(pts, fill=col + (255,), width=40, joint="curve")
            hl = list(zip(X[r] + nx[r] * 9, Y[r] + ny[r] * 9))
            d.line(hl, fill=tuple(min(255, int(v * 1.2)) for v in col) + (200,), width=6, joint="curve")
            for j in r:
                if j % 5: continue
                ux, uy = dx[j] / L[j], dy[j] / L[j]
                ax, ay = nx[j] * 14 + ux * 7, ny[j] * 14 + uy * 7
                d.line([(X[j] - ax, Y[j] - ay), (X[j] + ax, Y[j] + ay)], fill=tuple(int(v * 0.62) for v in col) + (255,), width=4)


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = untie(t)
    kk = k ** 1.7
    jig = 0 if cov else math.sin(t * 9) * 2 * (1 - k)
    X = A["X"] * (1 - kk) + A["SX"] * kk
    Y = A["Y"] * (1 - kk) + A["SY"] * kk + jig
    Z = A["Z"] * (1 - kk)
    done = 1.0 if cov else ease(lin(t, SEQ[-1][1], SEQ[-1][1] + 1.5))
    if done > 0 or k > 0.5:
        paste(c, radial_glow(600, (255, 220, 150, int(110 * max(done, (k - 0.5) * 0.6))), 1.3), W / 2, CY, 1)
    rope(c, X, Y, Z, k, t)
    # chip empat permohonan
    d = ImageDraw.Draw(c, "RGBA")
    cur = -1
    for i, (s, e, nm) in enumerate(SEQ):
        if s - 0.2 <= t <= e + 1.0: cur = i % 4
    nround = sum(t >= SEQ[i][0] for i in range(0, 12, 4))
    for j, lab in enumerate(CHIPS):
        cx = 290 + (j % 2) * 500; cy = 1560 + (j // 2) * 100
        on = 1.0 if (cov or j == cur) else 0.0
        past = (not cov) and t > SEQ[j][1] and j != cur
        bcol = mix((70, 90, 96), GOLD, on) if not past else (150, 126, 84)
        d.rounded_rectangle((cx - 225, cy - 36, cx + 225, cy + 36), 36, fill=(20, 36, 44, 230), outline=bcol + (255,), width=3)
        paste(c, text_img(lab, "sans", 28, mix((170, 186, 190), LIGHT, on) if not past else (226, 196, 140), weight=600), cx, cy, 1)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 110).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 53, "Doa Nabi Musa", "Saat urusan terasa sulit", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat hati sempit & lisan kelu,", "serif", 58, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("berdoalah seperti Nabi Musa…", "hand", 64, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, nround, 3, 640, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Setiap simpul kesulitan", "serif", 68, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("terurai dengan pertolongan-Nya", "serif", 60, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1740), (12, 26, 34), 244)
    card_text(c, t, *T_FAD, "“Musa berkata: Ya Rabbku, lapangkanlah dadaku, mudahkanlah untukku urusanku, dan lepaskanlah kekakuan dari lidahku, agar mereka mengerti perkataanku.”",
              "QS. THAHA: 25–28", LIGHT, GOLD, y=860, size=48, label="DALIL", says="Allah Ta‘ala mengisahkan doa Nabi Musa ‘alaihissalam:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 900, seed=531, lfo=0.05, depth=0.4) * 0.03
    k = np.clip((u - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0]), 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (174.6 + 10 * k, 0.3), (220, 0.3))) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("paper", 530 + i), e + 0.2, 0.07, pan=(-1) ** i * 0.3)     # gesek tali
    place(s, sfx("sparkle", 549), SEQ[-1][1] + 0.6, 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Musa: Lapangkan Dada & Mudahkan Urusan 🪢
Seri Dzikir Harian #53

{PH[0][0]} ۝ {PH[1][0]} ۝ {PH[2][0]} ۝ {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Allah Ta'ala mengisahkan doa Nabi Musa 'alaihissalam ketika diperintah menghadapi Fir'aun: "Musa berkata: Ya Rabbku, lapangkanlah dadaku, mudahkanlah untukku urusanku, dan lepaskanlah kekakuan dari lidahku, agar mereka mengerti perkataanku." (QS. Thaha: 25–28)

Cocok dibaca sebelum presentasi, ujian lisan, berdakwah, wawancara, atau saat menghadapi urusan berat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabimusa #rabbisyrahlishadri #doadimudahkan #doaujian #dzikir #dzikirharian #amalanharian #alquran #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 53", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Nabi Musa", "serif", 124, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("rabbisyrah lii shadrii", "hand", 70, GOLD), W / 2, 480)
    paste(im, text_img("lapangkan dada · mudahkan urusan", "sans", 38, LIGHT, weight=600), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
