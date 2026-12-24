"""110 · "Yaa hayyu yaa qayyuum, birahmatika astaghiits" (HR. Tirmidzi 3524). Gaya: seni ASCII di layar terminal — awan badai karakter padat yang tersibak menjadi cahaya."""
from common import *

NAME = "110_ya_hayyu_ya_qayyum_birahmatika_astaghits"
BG = (6, 12, 10); INK = (220, 255, 230); ACC = (90, 255, 150); DIM = (40, 110, 70)
PH = [("يَا حَيُّ يَا قَيُّومُ", "Yaa hayyu yaa qayyuum", "Wahai Yang Mahahidup, wahai Yang terus-menerus mengurus (makhluk-Nya)", 104),
      ("بِرَحْمَتِكَ أَسْتَغِيثُ", "birahmatika astaghiits", "dengan rahmat-Mu aku memohon pertolongan", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 4, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
RAMP = " .,:;-=+*ox%#@"
CW, CH = 20, 30
COLS, ROWS = 46, 29
GX0, GY0 = (W - COLS * CW) // 2, 790

_c = {}
def assets():
    if _c: return _c
    f = font("mono", 26, 600)
    _c["glyph"] = {ch: None for ch in RAMP}
    for ch in RAMP:
        im = Image.new("L", (CW, CH), 0); ImageDraw.Draw(im).text((CW / 2, CH / 2), ch, font=f, fill=255, anchor="mm")
        _c["glyph"][ch] = np.asarray(im).astype(np.float32) / 255
    _c["noise"] = [value_noise(COLS, ROWS, 7, 3, 1101 + k) for k in range(3)]
    return _c


def prog(t):
    if FLAGS["cover"]: return 0.85
    return sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / len(SEQ)


def field(t, k):
    """Kecerahan 0..1 tiap sel: badai (padat) -> sinar matahari terbit."""
    A = assets()
    yy, xx = np.mgrid[0:ROWS, 0:COLS].astype(np.float32)
    sh = int(t * 3) % COLS
    n1 = np.roll(A["noise"][0], sh, 1); n2 = np.roll(A["noise"][1], -sh // 2, 1)
    storm = np.clip(0.55 + 0.6 * (n1 * 0.6 + n2 * 0.4 - 0.5) + 0.15 * np.sin(xx * 0.3 + t * 1.5) * 0.3, 0, 1)
    # hujan miring
    rain = ((xx * 2 + yy * 1 + int(t * 18)) % 9 == 0) * 0.5 * (1 - k)
    # matahari & sinar
    cx, cy = COLS / 2, ROWS * 0.5
    dx, dy = (xx - cx) / 1.0, (yy - cy) * 1.5
    r = np.sqrt(dx * dx + dy * dy)
    ang = np.arctan2(dy, dx)
    rays = np.clip(np.cos(ang * 10 + t * 0.4), 0, 1) ** 2 * np.clip(1 - r / 34, 0, 1)
    sun = np.clip(1.25 - r / 8, 0, 1)
    light = np.clip(sun * 1.3 + rays * 0.85 + 0.22 * np.clip(1 - r / 30, 0, 1), 0, 1)
    # tanah/cakrawala
    ground = (yy > ROWS * 0.68 + 1.2 * np.sin(xx * 0.25)).astype(np.float32)
    sky = storm * (1 - k) + light * k + rain
    sky = np.where(ground > 0, 0.25 + 0.1 * np.sin(xx * 0.7 + yy), sky)
    return np.clip(sky, 0, 1), ground


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c, "RGBA")
    k = prog(t)
    F, G = field(t, k)
    idx = np.clip((F * (len(RAMP) - 1)).round().astype(int), 0, len(RAMP) - 1)
    # komposisi glyph secara vektor (numpy)
    canvas = np.zeros((ROWS * CH, COLS * CW), np.float32)
    colmap = np.zeros((ROWS * CH, COLS * CW), np.float32)
    for gi, ch in enumerate(RAMP):
        if ch == " ": continue
        m = (idx == gi)
        if not m.any(): continue
        tile = np.kron(m.astype(np.float32), np.ones((CH, CW), np.float32))
        canvas += tile * np.tile(A["glyph"][ch], (ROWS, COLS))
    bright = np.kron(F, np.ones((CH, CW)))
    gmask = np.kron(G, np.ones((CH, CW)))
    rgb = np.zeros((ROWS * CH, COLS * CW, 3), np.float32)
    sky_col = np.array(ACC, np.float32) * (0.35 + 0.65 * bright[..., None]) * (1 - k) + np.array((255, 220, 120), np.float32) * (0.4 + 0.6 * bright[..., None]) * k
    grd_col = np.array(DIM, np.float32)
    col = sky_col * (1 - gmask[..., None]) + grd_col * gmask[..., None]
    rgb = col * canvas[..., None]
    img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    glow = img.filter(ImageFilter.GaussianBlur(6))
    c.paste(glow, (GX0, GY0), None)
    base = np.asarray(c).astype(np.float32)
    reg = base[GY0:GY0 + ROWS * CH, GX0:GX0 + COLS * CW, :3]
    base[GY0:GY0 + ROWS * CH, GX0:GX0 + COLS * CW, :3] = np.clip(reg * 0.6 + rgb, 0, 255)
    c = Image.fromarray(base.astype(np.uint8))
    d = ImageDraw.Draw(c, "RGBA")
    # bingkai terminal
    d.rounded_rectangle((GX0 - 26, GY0 - 70, GX0 + COLS * CW + 26, GY0 + ROWS * CH + 26), 18, outline=DIM, width=3)
    for q, cc in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse((GX0 + q * 34, GY0 - 50, GX0 + q * 34 + 20, GY0 - 30), fill=cc)
    stat = "status: BADAI" if k < 0.5 else "status: TERANG"
    paste(c, text_img(f"~/doa $ istighatsah --rahmat   [{stat}]", "mono", 24, ACC), GX0 + 560, GY0 - 40)
    # garis pindai
    sl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dsl = ImageDraw.Draw(sl)
    for y in range(0, H, 4): dsl.line([(0, y), (W, y)], fill=(0, 0, 0, 40))
    c.alpha_composite(sl)
    card_intro(c, t, 110, "Yaa Hayyu Yaa Qayyuum", "Doa saat ditimpa kesusahan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat badai masalah datang…", "serif", 66, INK, weight=600), W / 2, 280, a)
        typed = "> mohon pertolongan dengan rahmat-Nya_"
        nch = int(len(typed) * lin(t, T_CUE[0] + 0.3, T_CUE[1] - 1.5))
        paste(c, text_img(typed[:max(1, nch)], "mono", 40, ACC, weight=600), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 4, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 4, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dengan rahmat-Nya,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("badai pun berlalu", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (4, 10, 8), 245)
    card_text(c, t, *T_FAD, "Apabila Nabi shallallahu ‘alaihi wa sallam ditimpa suatu perkara yang menyusahkan, beliau berdoa: “Yaa hayyu yaa qayyuum, birahmatika astaghiits.”",
              "HR. TIRMIDZI NO. 3524", INK, ACC, y=900, size=50, label="DALIL", says="Dari Anas bin Malik radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.zeros(m)
    for st, e, _ in SEQ:
        k += np.clip((u - st) / (e + 0.6 - st), 0, 1)
    k /= len(SEQ)
    rain = noise_bed(DUR, 1500, 8000, seed=1101, lfo=0.15, depth=0.3) * 0.016 * (1 - k)[:, None]
    hum = noise_bed(DUR, 60, 300, seed=1102, lfo=0.05, depth=0.3) * 0.010 * (1 - k)[:, None]
    x = (rain + hum).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.35), (261.6, 0.25), (329.6, 0.15))) * 0.018 * (0.3 + 0.7 * k)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    # ketikan terminal di awal
    for q in range(26):
        place(s, sfx("tick", 1103 + q), T_CUE[0] + 0.3 + q * 0.11, 0.05, pan=(q % 3 - 1) * 0.2)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (261.6, 329.6, 392, 523.3)[(i // 2) % 4] * (1 if i % 2 == 0 else 1.5)
        tone = np.sign(np.sin(2 * np.pi * f * uu)) * 0.15 * np.exp(-uu * 3) * 0.04 + np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.2) * 0.02
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("thump", 1130), SEQ[0][0] - 1.0, 0.08)   # guntur jauh
    place(s, sfx("sparkle", 1131), t1 - 0.4, 0.16)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Yaa Hayyu Yaa Qayyuum, Birahmatika Astaghiits 💻
Seri Dzikir Harian #110

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Anas bin Malik radhiyallahu 'anhu: Apabila Nabi shallallahu 'alaihi wa sallam ditimpa suatu perkara yang menyusahkan, beliau berdoa dengan doa ini. (HR. Tirmidzi no. 3524)

Ketika masalah datang bertubi-tubi, panggillah Allah dengan nama-Nya Al-Hayyu dan Al-Qayyum. Mintalah pertolongan dengan rahmat-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#yahayyuyaqayyum #doakesusahan #istighatsah #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 110", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Yaa Hayyu", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Yaa Qayyuum", "serif", 128, ACC, weight=600), W / 2, 470)
    paste(im, text_img("birahmatika astaghiits", "hand", 62, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
