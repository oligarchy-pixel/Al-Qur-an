"""72 · Doa saat melihat yang disukai & yang tidak disukai (HR. Ibnu Majah 3803). Gaya: kepingan puzzle yang menyempurnakan gambar."""
from common import *
from PIL import ImageChops

NAME = "72_doa_melihat_yang_disukai"
BG = (40, 46, 70); INK = (246, 240, 228); ACC = (250, 196, 96)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي بِنِعْمَتِهِ تَتِمُّ الصَّالِحَاتُ", "Alhamdulillaahil ladzii bi ni‘matihi tatimmush shaalihaat",
       "Segala puji bagi Allah yang dengan nikmat-Nya sempurnalah segala kebaikan", 76),
      ("الْحَمْدُ لِلَّهِ عَلَى كُلِّ حَالٍ", "Alhamdulillaahi ‘alaa kulli haal", "Segala puji bagi Allah dalam setiap keadaan", 92)]
T_CUE = (4.6, 9.4)
NAMES = [rlen(PH[0][0])] * 3 + [rlen(PH[1][0])] * 2
SEQ, t1 = seq(NAMES, 10.0, 1.5)
PHS = [PH[0]] * 3 + [PH[1]] * 2
T_MSG = (t1 + 0.1, t1 + 5.2)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
COLS, ROWS, P = 5, 6, 170
GX, GY = (W - COLS * P) // 2, 720


def picture():
    w, h = COLS * P, ROWS * P
    g = np.linspace(0, 1, h)[:, None, None]
    sky = np.array((255, 196, 140)) * (1 - g) + np.array((120, 170, 220)) * g
    sky = np.where(g < 0.5, np.array((120, 150, 220)) * (1 - g * 2) + np.array((255, 190, 140)) * (g * 2), np.array((255, 190, 140)))
    im = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((w * 0.55, h * 0.36, w * 0.55 + 200, h * 0.36 + 200), fill=(255, 236, 170))
    for k, (yb, col) in enumerate(((0.55, (94, 140, 120)), (0.64, (70, 120, 96)), (0.75, (52, 100, 78)))):
        pts = [(x, h * yb + 40 * math.sin(x * 0.01 + k * 2)) for x in range(0, w + 10, 10)]
        d.polygon(pts + [(w, h), (0, h)], fill=col)
    # sungai
    d.polygon([(w * 0.42, h * 0.62), (w * 0.5, h * 0.62), (w * 0.75, h), (w * 0.15, h)], fill=(140, 190, 220))
    # pohon & bunga
    for x, y, r in ((120, 0.7, 70), (720, 0.72, 90), (300, 0.8, 50)):
        d.rectangle((x - 8, h * y, x + 8, h * y + r * 1.4), fill=(90, 60, 40)); d.ellipse((x - r, h * y - r * 1.2, x + r, h * y + r * 0.4), fill=(70, 150, 90))
    rng = np.random.default_rng(721)
    for _ in range(40):
        x, y = rng.uniform(0, w), rng.uniform(h * 0.82, h)
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=[(250, 120, 120), (250, 220, 90), (255, 255, 255)][int(rng.integers(3))])
    for _ in range(5):
        x, y = rng.uniform(50, w - 50), rng.uniform(80, h * 0.3)
        d.arc((x - 20, y - 10, x, y + 10), 200, 340, fill=(60, 60, 80), width=4); d.arc((x, y - 10, x + 20, y + 10), 200, 340, fill=(60, 60, 80), width=4)
    return im


def piece_mask(c, r, knobs):
    m = Image.new("L", (P + 80, P + 80), 0); d = ImageDraw.Draw(m)
    o = 40; d.rectangle((o, o, o + P, o + P), fill=255)
    kr = 26
    # knobs: (top,right,bottom,left) +1 keluar, -1 masuk, 0 datar
    t, rt, b, l = knobs
    for val, (cx, cy) in ((t, (o + P / 2, o)), (rt, (o + P, o + P / 2)), (b, (o + P / 2, o + P)), (l, (o, o + P / 2))):
        if val == 0: continue
        dx, dy = cx - (o + P / 2), cy - (o + P / 2)
        nx, ny = (dx / (P / 2), dy / (P / 2))
        ccx, ccy = cx + nx * kr * 0.6 * val, cy + ny * kr * 0.6 * val
        d.ellipse((ccx - kr, ccy - kr, ccx + kr, ccy + kr), fill=255 if val > 0 else 0)
    return m


_c = {}
def assets():
    if _c: return _c
    pic = picture()
    rng = np.random.default_rng(722)
    H_ = [[int(rng.choice([-1, 1])) for c in range(COLS)] for r in range(ROWS + 1)]
    V_ = [[int(rng.choice([-1, 1])) for c in range(COLS + 1)] for r in range(ROWS)]
    pieces = []
    big = Image.new("RGBA", (COLS * P + 80, ROWS * P + 80), (0, 0, 0, 0)); big.paste(pic, (40, 40))
    for r in range(ROWS):
        for c in range(COLS):
            kn = (0 if r == 0 else -H_[r][c], 0 if c == COLS - 1 else V_[r][c + 1], 0 if r == ROWS - 1 else H_[r + 1][c], 0 if c == 0 else -V_[r][c])
            m = piece_mask(c, r, kn)
            crop = big.crop((c * P, r * P, c * P + P + 80, r * P + P + 80))
            pc = Image.new("RGBA", m.size, (0, 0, 0, 0)); pc.paste(crop, (0, 0), m)
            edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
            hl = Image.new("RGBA", m.size, (255, 255, 255, 0)); hl.putalpha(edge.point(lambda v: int(v * 0.5)))
            pc.alpha_composite(hl)
            sh = Image.new("RGBA", m.size, (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.45)))
            pieces.append((c, r, pc, sh))
    order = sorted(range(len(pieces)), key=lambda i: (rng.random()))
    _c.update(pic=pic, pieces=pieces, order=order)
    return _c


def placed(t):
    """jumlah keping terpasang (float)."""
    if FLAGS["cover"]: return len(assets()["pieces"]) - 3
    n = len(assets()["pieces"])
    s0, e1 = SEQ[0][0] - 0.3, SEQ[-1][1] + 0.4
    return clamp((t - s0) / (e1 - s0)) * n


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # papan alas dengan garis bayangan keping
    d.rounded_rectangle((GX - 30, GY - 30, GX + COLS * P + 30, GY + ROWS * P + 30), 24, fill=(54, 62, 92))
    for r in range(ROWS + 1): d.line([(GX, GY + r * P), (GX + COLS * P, GY + r * P)], fill=(66, 76, 110), width=2)
    for k in range(COLS + 1): d.line([(GX + k * P, GY), (GX + k * P, GY + ROWS * P)], fill=(66, 76, 110), width=2)
    n = placed(t); N = len(A["pieces"])
    for rank, i in enumerate(A["order"]):
        cc, rr, pc, sh = A["pieces"][i]
        k = clamp(n - rank)
        tx, ty = GX + cc * P - 40, GY + rr * P - 40
        if k <= 0:
            continue
        e = ease_out(k)
        # datang dari luar layar sambil berputar
        rng = np.random.default_rng(800 + i)
        sx, sy = rng.uniform(-300, W + 100), rng.choice([-400, H + 200])
        x = sx + (tx - sx) * e; y = sy + (ty - sy) * e
        rot = (1 - e) * rng.uniform(-90, 90)
        im = pc.rotate(rot, Image.BICUBIC) if abs(rot) > 0.5 else pc
        if k < 1:
            c.alpha_composite(sh, (int(x + 10), int(y + 16)))
        c.alpha_composite(im, (int(x), int(y)))
    # kilau saat gambar lengkap
    if n >= N and not cov:
        g = ease(lin(t, SEQ[-1][1] + 0.4, SEQ[-1][1] + 1.6))
        sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
        xx = GX - 300 + g * (COLS * P + 600)
        sd.polygon([(xx, GY), (xx + 120, GY), (xx - 200, GY + ROWS * P), (xx - 320, GY + ROWS * P)], fill=(255, 255, 255, int(70 * math.sin(g * math.pi))))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((GX, GY, GX + COLS * P, GY + ROWS * P), fill=255)
        sw.putalpha(ImageChops.multiply(sw.getchannel("A"), m)); c.alpha_composite(sw)
    if not cov and SEQ[0][0] - 0.3 < t < t1 + 0.4:
        paste(c, text_img(f"{min(N, int(n))} / {N} KEPING", "sans", 26, ACC, weight=800, track=6), W / 2, GY + ROWS * P + 70, 0.9)
    card_intro(c, t, 72, "Saat Melihat yang Disukai", "dan yang tidak disukai", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat nikmat terasa lengkap…", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("kembalikan pujian kepada-Nya", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PHS, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < SEQ[3][0] - 0.3:
            counter_dots(c, sum(t >= SEQ[i][0] for i in range(3)), 3, 640, ACC)
        if SEQ[3][0] - 0.3 < t < t1 + 0.1:
            paste(c, text_img("SAAT MELIHAT YANG TIDAK DISUKAI", "sans", 24, ACC, weight=800, track=5), W / 2, 640, 0.9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Senang atau susah,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("lisan tetap memuji Allah", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (30, 34, 54), 246)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam apabila melihat sesuatu yang beliau sukai, beliau mengucapkan: “Alhamdulillaahil ladzii bi ni‘matihi tatimmush shaalihaat.” Dan apabila melihat sesuatu yang tidak beliau sukai, beliau mengucapkan: “Alhamdulillaahi ‘alaa kulli haal.”",
              "HR. IBNU MAJAH NO. 3803 · HASAN", INK, ACC, y=880, size=44, label="DALIL", says="‘Aisyah radhiyallahu ‘anha berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=721, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.3), (293.7, 0.3), (392, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    N = len(assets()["pieces"]); s0, e1 = SEQ[0][0] - 0.3, SEQ[-1][1] + 0.4
    for rank in range(N):
        tt = s0 + (rank + 1) / N * (e1 - s0)
        place(s, sfx("tick", 720 + rank), tt, 0.05, pan=math.sin(rank) * 0.5)
    place(s, sfx("sparkle", 729), e1 + 0.5, 0.24)
    place(s, sfx("sparkle", 728), T_MSG[0], 0.16)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Saat Melihat yang Disukai & Tidak Disukai 🧩
Seri Dzikir Harian #72

Saat melihat yang disukai:
{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

Saat melihat yang tidak disukai:
{PH[1][0]}
{PH[1][1]}
"{PH[1][2]}"

📖 Dalil
'Aisyah radhiyallahu 'anha berkata: Rasulullah shallallahu 'alaihi wa sallam apabila melihat sesuatu yang beliau sukai, beliau mengucapkan: "Alhamdulillaahil ladzii bi ni'matihi tatimmush shaalihaat." Dan apabila melihat sesuatu yang tidak beliau sukai, beliau mengucapkan: "Alhamdulillaahi 'alaa kulli haal." (HR. Ibnu Majah no. 3803, dihasankan Syaikh Al-Albani)

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#alhamdulillah #syukur #alhamdulillahalakullihal #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 72", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Melihat", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("yang Disukai", "serif", 120, INK, weight=600), W / 2, 460)
    paste(im, text_img("bi ni‘matihi tatimmush shaalihaat", "hand", 52, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
