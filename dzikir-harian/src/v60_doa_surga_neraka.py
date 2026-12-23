"""60 · Memohon surga & berlindung dari neraka 3× (HR. Tirmidzi 2572). Gaya: poster art-deco — gerbang bertingkat menyala, palang emas menutup api."""
from common import *

NAME = "60_doa_memohon_surga_berlindung_dari_neraka"
CREAM = (246, 234, 208); GOLD = (224, 184, 100); TEAL = (40, 112, 112); BG = (14, 28, 36); FL1 = (232, 96, 50); FL2 = (248, 170, 64)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْجَنَّةَ", "Allaahumma innii as’alukal jannah", "Ya Allah, sungguh aku memohon surga kepada-Mu", 92),
      ("اللَّهُمَّ أَجِرْنِي مِنَ النَّارِ", "Allaahumma ajirnii minan naar", "Ya Allah, lindungilah aku dari neraka", 96)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["jannah"] * 3 + ["naar"] * 3, 9.4, 1.5)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GC = (540, 1120); GB = 1400
TIERS = [330, 270, 210]
BARS = [1510, 1580, 1650]


def tier_on(i, t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[i][0] + 0.2, SEQ[i][0] + 1.0))


def bar_on(i, t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[3 + i][0] + 0.2, SEQ[3 + i][0] + 1.0))


def arch_pts(r, top, bot, cx=540):
    pts = [(cx - r, bot), (cx - r, top)]
    for a in np.linspace(math.pi, 2 * math.pi, 40): pts.append((cx + r * math.cos(a), top + r * math.sin(a)))
    pts += [(cx + r, top), (cx + r, bot)]
    return pts


_c = {}
def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im, "RGBA")
    # pola kipas art-deco
    for row in range(0, 44):
        y = 700 + row * 34
        for col in range(-1, 20):
            x = col * 64 + (32 if row % 2 else 0)
            for k in range(3):
                r = 30 - k * 9
                d.arc((x - r, y - r, x + r, y + r), 180, 360, fill=(30, 52, 60, 255), width=2)
    # bingkai samping bertingkat
    for x0, sgn in ((40, 1), (W - 40, -1)):
        d.line([(x0, 720), (x0, 1840)], fill=GOLD + (160,), width=3)
        d.line([(x0 + sgn * 16, 740), (x0 + sgn * 16, 1820)], fill=GOLD + (90,), width=2)
        for y in (720, 1840):
            d.line([(x0, y), (x0 + sgn * 60, y)], fill=GOLD + (160,), width=3)
    d.line([(40, 1840), (W - 40, 1840)], fill=GOLD + (160,), width=3)
    _c["bg"] = im
    return _c


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c, "RGBA")
    jk = sum(tier_on(i, t) for i in range(3)) / 3
    nk = sum(bar_on(i, t) for i in range(3)) / 3
    # pancaran sinar di dalam gerbang
    if jk > 0:
        paste(c, radial_glow(int(380 + 120 * jk), (255, 220, 150, int(120 * jk)), 1.3), GC[0], GC[1] + 60, 1)
        rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rays)
        n = 25
        for k in range(n):
            a = math.pi + math.pi * (k + 0.5) / n
            L = 200 * jk
            rd.line([(GC[0], GB - 40), (GC[0] + math.cos(a) * (L + 60), GB - 40 + math.sin(a) * (L + 60) * 1.4)], fill=GOLD + (int(200 * jk),), width=3 if k % 2 else 2)
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(arch_pts(TIERS[-1] - 10, GC[1], GB), fill=255)
        rays.putalpha(ImageChops_mul(rays.getchannel("A"), m))
        c.alpha_composite(rays)
        # bintang delapan di puncak
        cx, cy = GC[0], GC[1] - 90
        pts = []
        for k in range(16):
            r = 46 if k % 2 == 0 else 20
            a = -math.pi / 2 + k * math.pi / 8
            pts.append((cx + r * math.cos(a) * jk, cy + r * math.sin(a) * jk))
        d.polygon(pts, fill=CREAM + (int(255 * jk),))
    # tingkatan gerbang (luar ke dalam)
    for i, r in enumerate(TIERS):
        on = tier_on(i, t)
        col = mix((50, 70, 74), GOLD, on)
        d.line(arch_pts(r, GC[1], GB), fill=col + (255,), width=10 - i * 2)
        d.line(arch_pts(r - 16, GC[1], GB), fill=col + (int(120 + 100 * on),), width=2)
        # anak tangga di kaki gerbang
        for s_ in range(2):
            d.rectangle((GC[0] - r - 20 - s_ * 14, GB + s_ * 14, GC[0] + r + 20 + s_ * 14, GB + 14 + s_ * 14), fill=col + (int(80 + 150 * on),))
    # label surga
    paste(c, text_img("AL-JANNAH", "sans", 34, mix((90, 110, 110), GOLD, jk), weight=800, track=14), GC[0], GC[1] - TIERS[0] - 50, 1)
    # api di bawah (gaya deco: lidah api bertumpuk)
    fl = 1 - 0.88 * nk
    if fl > 0.02:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for k in range(11):
            x = 110 + k * 86
            hgt = (90 + 40 * math.sin(t * 5 + k * 1.3) + 30 * math.sin(t * 7.7 + k)) * fl
            for layer, (col, sc) in enumerate(((FL1, 1.0), (FL2, 0.62), ((255, 226, 140), 0.3))):
                h = hgt * sc; w = 44 * (1 - layer * 0.28)
                base = 1790
                ld.polygon([(x - w, base), (x - w * 0.55, base - h * 0.55), (x, base - h), (x + w * 0.55, base - h * 0.55), (x + w, base)], fill=col + (235,))
        c.alpha_composite(lay)
        paste(c, radial_glow(520, (240, 110, 50, int(110 * fl)), 1.4), W / 2, 1800, 1)
    # palang emas penghalang
    for i, y in enumerate(BARS):
        on = bar_on(i, t)
        if on <= 0: continue
        half = 390 * on
        for sgn in (-1, 1):
            x_in = W / 2 - sgn * (390 - half) * 0
            xa = W / 2 + sgn * (390 - half) * 0
        x0 = W / 2 - 390; x1 = W / 2 + 390
        lx = x0 - (1 - on) * 500; rx = x1 + (1 - on) * 500
        d.rectangle((lx, y - 16, W / 2 - (1 - on) * 0, y + 16), fill=GOLD + (255,))
        d.rectangle((W / 2, y - 16, rx, y + 16), fill=GOLD + (255,))
        if on < 1:
            d.rectangle((W / 2 - 390 * (1 - on), y - 18, W / 2 + 390 * (1 - on), y + 18), fill=BG + (255,))
        d.line([(lx, y - 6), (rx, y - 6)], fill=(255, 236, 180, 255), width=2)
        for e in (lx, rx):
            d.rectangle((e - 14, y - 24, e + 14, y + 24), fill=(180, 140, 70, 255))
    paste(c, text_img("AJIRNII MINAN NAAR", "sans", 26, mix((120, 90, 70), CREAM, nk), weight=800, track=10), W / 2, 1460, 1 if (nk > 0 or cov) else 0.6)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 60).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 60, "Memohon Surga, Berlindung dari Neraka", "Tiga kali, surga & neraka ikut berdoa", CREAM, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Mohonlah surga tiga kali,", "serif", 60, CREAM, weight=500), W / 2, 280, a)
        paste(c, text_img("dan berlindunglah dari neraka tiga kali…", "hand", 56, GOLD), W / 2, 380, a)
        show_seq(c, t, SEQ, [PH[0]] * 3 + [PH[1]] * 3, 330, CREAM, GOLD, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= SEQ[i][0] for i in range(6))
            counter_dots(c, n if n <= 3 else n - 3, 3, 640, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Surga memohonkan untukmu,", "serif", 64, CREAM, weight=600), W / 2, 300, a)
            paste(c, text_img("neraka memohon agar kau dijauhkan", "serif", 56, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (10, 20, 26), 246)
    card_text(c, t, *T_FAD, "“Barang siapa memohon surga kepada Allah tiga kali, surga berkata: Ya Allah, masukkanlah ia ke dalam surga. Dan barang siapa memohon perlindungan dari neraka tiga kali, neraka berkata: Ya Allah, lindungilah ia dari neraka.”",
              "HR. TIRMIDZI NO. 2572 · SHAHIH", CREAM, GOLD, y=880, size=46)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-260)
    watermark(c)
    return c


def ImageChops_mul(a, b):
    from PIL import ImageChops
    return ImageChops.multiply(a, b)


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1500, seed=601, lfo=0.04, depth=0.3) * 0.012
    jk = np.clip((u - SEQ[0][0]) / (SEQ[2][1] - SEQ[0][0]), 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (164.8, 0.3), (196, 0.3), (246.9, 0.15 * 1))) * 0.022 * np.clip(u / 5, 0, 1)
    hi = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((523.3, 0.1), (659.3, 0.08))) * 0.02 * jk
    # gemuruh api yang mereda
    fire = noise_bed(DUR, 60, 500, seed=602, lfo=3, depth=0.6) * 0.06
    fk = np.clip((u - SEQ[3][0]) / (SEQ[5][1] + 1 - SEQ[3][0]), 0, 1)
    fire *= ((1 - 0.9 * fk) * np.clip((u - 2) / 3, 0, 1) * (u < T_FAD[0]))[:, None]
    x += np.stack([pad + hi, pad * 0.96 + hi], 1).astype(np.float32) + fire
    s = np.zeros_like(x)
    for i in range(3):
        place(s, sfx("sparkle", 600 + i), SEQ[i][0] + 0.3, 0.16)
        place(s, sfx("thump", 610 + i), SEQ[3 + i][0] + 0.9, 0.22)
    place(s, sfx("sparkle", 619), T_MSG[0], 0.24)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Memohon Surga & Berlindung dari Neraka (3×) 🕌
Seri Dzikir Harian #60

🌿 Baca 3 kali:
{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

🔥 Baca 3 kali:
{PH[1][0]}
{PH[1][1]}
"{PH[1][2]}"

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa memohon surga kepada Allah tiga kali, surga berkata: Ya Allah, masukkanlah ia ke dalam surga. Dan barang siapa memohon perlindungan dari neraka tiga kali, neraka berkata: Ya Allah, lindungilah ia dari neraka." (HR. Tirmidzi no. 2572, shahih)

Amalan ringan, doa yang diaminkan oleh surga dan neraka sendiri. Jadikan rutinitas setiap selesai shalat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamemohonsurga #berlindungdarineraka #jannah #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 60", "sans", 32, GOLD, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Memohon Surga", "serif", 116, CREAM, weight=600), W / 2, 335)
    paste(im, text_img("Berlindung dari Neraka", "serif", 84, CREAM, weight=600), W / 2, 455)
    paste(im, text_img("masing-masing tiga kali", "sans", 42, GOLD, weight=600), W / 2, 570)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
