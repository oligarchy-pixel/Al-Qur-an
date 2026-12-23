"""47 · Doa memakai pakaian baru (HR. Abu Dawud 4023). Gaya: alat tenun — kain songket ditenun baris demi baris."""
from common import *

NAME = "47_doa_memakai_pakaian_baru"
INK = (64, 30, 30); MAROON = (140, 32, 46); GOLD = (214, 160, 60); PAPER = (246, 238, 222)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي كَسَانِي هَٰذَا الثَّوْبَ وَرَزَقَنِيهِ", "Alhamdulillaahil ladzii kasaanii haadzats tsauba wa razaqaniihi",
       "Segala puji bagi Allah yang telah memakaikan pakaian ini kepadaku dan menganugerahkannya kepadaku", 60),
      ("مِنْ غَيْرِ حَوْلٍ مِنِّي وَلَا قُوَّةٍ", "min ghairi haulin minnii wa laa quwwah", "tanpa daya dan kekuatan dariku", 90)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["libas1", "libas2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX0, CY0, CW, CHH = 150, 780, 780, 780
CELL = 10
NR = CHH // CELL


def woven(t):
    if FLAGS["cover"]: return 1.0
    for i, (s, e, nm) in enumerate(SEQ):
        if t < s: return i / 6
        if t < e + 0.3: return (i + ease(lin(t, s, e + 0.3))) / 6
    return 1.0


_c = {}
def assets():
    if _c: return _c
    cc, r = np.meshgrid(np.arange(CW // CELL), np.arange(NR))
    base = np.zeros((NR, CW // CELL, 3), np.float32); base[:] = MAROON
    d = np.abs((cc % 16) - 8) + np.abs((r % 16) - 8)
    gold = (d == 7) | ((d == 6) & ((r + cc) % 2 == 0)) | (d <= 1)
    band = (r % 26 < 2)
    smallm = (np.abs((cc % 8) - 4) + np.abs((r % 26) - 13 + 0) <= 1) & ((r % 26) > 9) & ((r % 26) < 17) & (d > 8)
    base[gold] = GOLD
    base[band] = (90, 20, 32)
    base[smallm] = (232, 196, 110)
    big = np.kron(base, np.ones((CELL, CELL, 1), np.float32))
    yy, xx = np.mgrid[0:CHH, 0:CW]
    # tekstur benang: sisi atas tiap baris lebih terang, selang-seling lungsin/pakan
    shade = 0.82 + 0.22 * np.sin((yy % CELL) / CELL * math.pi) * (0.9 + 0.1 * (((xx // CELL) + (yy // CELL)) % 2))
    big *= shade[..., None]
    _c["cloth"] = Image.fromarray(big.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # tiang & balok kayu
    def wood(w, h, seed):
        g = value_noise(w, h, 40, 3, seed)
        a = np.array((128, 82, 46), np.float32)[None, None] * (0.75 + 0.35 * g[..., None])
        return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    _c["post"] = wood(46, 1000, 471)
    _c["beam"] = wood(940, 54, 472)
    _c["beater"] = wood(860, 30, 473)
    rng = np.random.default_rng(47)
    _c["motes"] = [(rng.uniform(0, W), rng.uniform(700, 1700), rng.uniform(0.3, 1)) for _ in range(40)]
    bgn = value_noise(W // 4, H // 4, 30, 3, 474)
    bg = np.array(PAPER, np.float32)[None, None] * (0.95 + 0.07 * bgn[..., None])
    _c["bg"] = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    return _c


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    f = woven(t)
    rows = int(f * NR)
    d = ImageDraw.Draw(c, "RGBA")
    # bayangan alat tenun
    d.rectangle((CX0 - 40, CY0 - 50, CX0 + CW + 40, CY0 + CHH + 60), fill=(80, 50, 30, 30))
    # benang lungsin (vertikal)
    for k in range(CW // CELL):
        x = CX0 + k * CELL + CELL / 2
        d.line([(x, CY0 - 30), (x, CY0 + CHH + 30)], fill=(236, 222, 196, 255) if k % 2 else (222, 206, 178, 255), width=3)
    # kain yang sudah ditenun
    if rows > 0:
        part = A["cloth"].crop((0, 0, CW, rows * CELL))
        c.alpha_composite(part, (CX0, CY0))
        d.line([(CX0, CY0 + rows * CELL), (CX0 + CW, CY0 + rows * CELL)], fill=(60, 20, 20, 120), width=2)
    # balok pemukul (beater) & teropong (shuttle)
    weaving = (not cov) and SEQ[0][0] <= t <= SEQ[-1][1] + 0.3
    by = CY0 + rows * CELL + 18
    if f < 1:
        bump = 0
        if weaving: bump = max(0, math.sin(t * 2 * math.pi * 0.8)) ** 6 * 10
        c.alpha_composite(A["beater"], (int(CX0 - 40), int(by + 6 - bump)))
        if weaving:
            sx = CX0 + CW / 2 + (CW / 2 + 30) * math.sin(t * 2 * math.pi * 0.4)
            sh = Image.new("RGBA", (240, 60), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
            sd.polygon([(0, 30), (40, 8), (200, 8), (240, 30), (200, 52), (40, 52)], fill=(150, 98, 52, 255), outline=(90, 56, 28, 255))
            sd.ellipse((90, 20, 150, 40), fill=GOLD + (255,))
            sh = sh.resize((150, 38), Image.LANCZOS)
            paste(c, sh, sx, by - 14, 1)
            # benang emas yang ditarik
            d.line([(CX0 + (0 if math.cos(t * 2 * math.pi * 0.4) > 0 else CW), by - 14), (sx, by - 14)], fill=GOLD + (200,), width=2)
    # rangka kayu
    c.alpha_composite(A["post"], (CX0 - 70, CY0 - 120)); c.alpha_composite(A["post"], (CX0 + CW + 24, CY0 - 120))
    c.alpha_composite(A["beam"], (CX0 - 80, CY0 - 80)); c.alpha_composite(A["beam"], (CX0 - 80, CY0 + CHH + 30))
    # kilau emas saat selesai
    done = 1.0 if cov else ease(lin(t, SEQ[-1][1] + 0.3, SEQ[-1][1] + 2.0))
    if done > 0:
        sp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); spd = ImageDraw.Draw(sp)
        for mx, my, s in A["motes"]:
            if not (CX0 < mx < CX0 + CW and CY0 < my < CY0 + CHH): continue
            tw = 0.5 + 0.5 * math.sin(t * 3 * s + mx)
            rr = 2 + 5 * tw * s
            spd.line([(mx - rr * 2, my), (mx + rr * 2, my)], fill=(255, 240, 190, int(220 * done * tw)), width=2)
            spd.line([(mx, my - rr * 2), (mx, my + rr * 2)], fill=(255, 240, 190, int(220 * done * tw)), width=2)
        c.alpha_composite(sp)
    card_intro(c, t, 47, "Saat Memakai Pakaian Baru", "Doa syukur dari Sunnah", INK, MAROON, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap helai pakaian", "serif", 60, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("adalah rezeki dari Allah…", "hand", 66, MAROON), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, MAROON, t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 660, MAROON)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Syukuri yang dipakai,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("diampuni dosa yang lalu", "serif", 70, MAROON, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1720), (250, 244, 232), 248)
    card_text(c, t, *T_FAD, "“Barang siapa memakai pakaian lalu mengucapkan: Alhamdulillaahil ladzii kasaanii haadzats tsauba wa razaqaniihi min ghairi haulin minnii wa laa quwwah, maka diampuni dosanya yang telah lalu.”",
              "HR. ABU DAWUD NO. 4023 · HASAN", INK, MAROON, y=860, size=46)
    card_outro(c, t, *T_OUT, INK, MAROON, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=471, lfo=0.05, depth=0.3) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((220, 0.5), (261.6, 0.3), (329.6, 0.3), (440, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    tt = SEQ[0][0]
    while tt < SEQ[-1][1] + 0.3:              # ketukan balok tenun, lembut
        place(s, sfx("tick", int(tt * 7)), tt + 0.6, 0.07, pan=0)
        place(s, sfx("paper", int(tt * 7)), tt + 0.1, 0.04, pan=math.sin(tt * 2.5) * 0.6)
        tt += 1.25
    place(s, sfx("sparkle", 478), SEQ[-1][1] + 0.4, 0.28)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memakai Pakaian Baru 🧵
Seri Dzikir Harian #47

{PH[0][0]}
{PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa memakai pakaian lalu mengucapkan: Alhamdulillaahil ladzii kasaanii haadzats tsauba wa razaqaniihi min ghairi haulin minnii wa laa quwwah, maka diampuni dosanya yang telah lalu." (HR. Abu Dawud no. 4023, hasan)

Ucapkan setiap kali memakai pakaian, terutama yang baru — syukur kecil berpahala besar 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doapakaianbaru #doaharian #bersyukur #lebaran #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 47", "sans", 32, MAROON, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Saat Memakai", "serif", 124, INK, weight=600), W / 2, 350)
    paste(im, text_img("Pakaian Baru", "serif", 124, INK, weight=600), W / 2, 478)
    paste(im, text_img("doa syukur · diampuni dosa", "sans", 44, MAROON, weight=600), W / 2, 605)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
