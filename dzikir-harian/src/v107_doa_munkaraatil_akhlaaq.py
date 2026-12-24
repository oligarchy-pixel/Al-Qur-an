"""107 · "Allaahumma innii a'uudzu bika min munkaraatil akhlaaq wal a'maal wal ahwaa'" (HR. Tirmidzi 3591). Gaya: synthwave/retrowave — matahari bergaris, jalan grid neon, rintangan glitch yang hancur."""
from common import *

NAME = "107_doa_berlindung_dari_akhlak_buruk"
INK = (250, 240, 255); ACC = (90, 240, 255); PINK = (255, 80, 190); SUNA = (255, 220, 90); SUNB = (255, 60, 150)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ مُنْكَرَاتِ الْأَخْلَاقِ", "Allaahumma innii a‘uudzu bika min munkaraatil akhlaaq", "Ya Allah, aku berlindung kepada-Mu dari akhlak yang mungkar", 68),
      ("وَالْأَعْمَالِ", "wal a‘maal", "amal-amal (yang mungkar)", 124),
      ("وَالْأَهْوَاءِ", "wal ahwaa’", "dan hawa nafsu (yang mungkar)", 124)]
LAB = ["AKHLAK BURUK", "AMAL MUNGKAR", "HAWA NAFSU"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.4) for p in PH] * 3, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HZ = 1180   # garis horizon
VPX = W / 2

_c = {}
def assets():
    if _c: return _c
    sky = vgrad(W, HZ, [(0, (14, 6, 40)), (0.55, (60, 14, 90)), (1, (160, 40, 120))])
    d = ImageDraw.Draw(sky)
    rng = np.random.default_rng(1071)
    for _ in range(120):
        x, y, r = rng.uniform(0, W), rng.uniform(0, HZ * 0.6), rng.uniform(0.6, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 220, 255))
    _c["sky"] = sky
    # matahari bergaris
    R = 260
    sun = vgrad(2 * R, 2 * R, [(0, SUNA), (1, SUNB)])
    m = Image.new("L", (2 * R, 2 * R), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((0, 0, 2 * R, 2 * R), fill=255)
    for k in range(7):
        y = R + 20 + k * 34; h = 4 + k * 3
        dm.rectangle((0, y, 2 * R, y + h), fill=0)
    sun.putalpha(m); _c["sun"] = sun
    # pegunungan wireframe
    mt = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); dmt = ImageDraw.Draw(mt)
    pts = [(x, 300 - (120 + 110 * abs(math.sin(x / 170)) + 50 * math.sin(x / 61) ** 2)) for x in range(0, W + 20, 20)]
    dmt.polygon(pts + [(W, 300), (0, 300)], fill=(30, 8, 50))
    dmt.line(pts, fill=PINK, width=4)
    for x, y in pts[::3]:
        dmt.line([(x, y), (x + 30, 300)], fill=PINK + (90,), width=2)
    _c["mt"] = mt
    return _c


def proj(x, z):
    """Koordinat jalan (x lateral, z kedalaman >0) -> layar."""
    f = 360 / z
    return VPX + x * f, HZ + 480 * f / 1.0 * 0.5


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), (10, 4, 24, 255))
    c.alpha_composite(A["sky"])
    nd = len(SEQ) if cov else sum(t >= e + 0.3 for s, e, _ in SEQ)
    rise = nd / len(SEQ)
    sy = int(HZ - 70 - 90 * rise)
    paste(c, radial_glow(420, (255, 90, 160, 110), 1.8), W / 2, sy, 1)
    sun = A["sun"].crop((0, 0, 520, max(1, HZ - (sy - 260))))
    c.alpha_composite(sun, (W // 2 - 260, sy - 260))
    c.alpha_composite(A["mt"], (0, HZ - 300))
    # lantai grid bergerak
    fl = Image.new("RGBA", (W, H - HZ), (14, 4, 30, 255)); df = ImageDraw.Draw(fl, "RGBA")
    spd = 0.6
    off = (t * spd) % 1
    for k in range(1, 26):   # garis horizontal
        z = (k - off) * 0.6 + 0.4
        y = 360 / z * 0.9
        if 0 < y < H - HZ:
            a = int(clamp(1.4 - z / 10) * 255)
            df.line([(0, y), (W, y)], fill=PINK + (a,), width=max(1, int(4 / z)))
    for k in range(-12, 13):  # garis menuju titik hilang
        df.line([(VPX, 0), (VPX + k * 260, H - HZ)], fill=PINK + (160,), width=3)
    glow = fl.filter(ImageFilter.GaussianBlur(6))
    c.alpha_composite(glow, (0, HZ)); c.alpha_composite(fl, (0, HZ))
    d = ImageDraw.Draw(c, "RGBA")
    d.line([(0, HZ), (W, HZ)], fill=(255, 160, 220), width=4)
    # rintangan glitch mendekat lalu hancur
    if not cov:
        for i, (s, e, _) in enumerate(SEQ):
            if not (s - 0.3 < t < e + 1.2): continue
            k = lin(t, s - 0.3, e)
            z = 9 - 7.2 * ease(k)
            sc = 1.6 / z
            cx, cy = VPX, HZ + 360 / z * 0.9 - 120 * sc * 2
            lab = LAB[i % 3]
            ti = text_img(lab, "mono", int(36 + 60 * sc), (255, 60, 90), weight=700)
            bw, bh = ti.width + 60 * sc + 20, ti.height + 50 * sc + 10
            if t < e:
                jit = (math.sin(t * 50 + i) * 6 * (1 - k)) if (int(t * 12) % 5 == 0) else 0
                box = (cx - bw / 2 + jit, cy - bh / 2, cx + bw / 2 + jit, cy + bh / 2)
                d.rectangle(box, fill=(40, 0, 20, 220), outline=(255, 60, 90), width=max(2, int(6 * sc)))
                paste(c, ti, cx + jit, cy)
                # pemisah RGB
                if int(t * 9) % 4 == 0:
                    d.rectangle((box[0] - 8, box[1] + bh * 0.3, box[2] - 8, box[1] + bh * 0.36), fill=(90, 240, 255, 120))
            else:
                # hancur menjadi piksel
                p = lin(t, e, e + 1.2)
                rng = np.random.default_rng(1072 + i)
                for q in range(70):
                    vx, vy = rng.normal(0, 1, 2)
                    px = cx + rng.uniform(-bw / 2, bw / 2) + vx * 320 * p
                    py = cy + rng.uniform(-bh / 2, bh / 2) + vy * 220 * p + 300 * p * p
                    sz = 10 + rng.uniform(0, 16)
                    col = (255, 60, 90) if q % 3 else ACC
                    d.rectangle((px, py, px + sz, py + sz), fill=col + (int(255 * (1 - p)),))
                # gelombang perisai
                rr = 80 + 500 * p
                d.ellipse((cx - rr, cy - rr * 0.4, cx + rr, cy + rr * 0.4), outline=ACC + (int(220 * (1 - p)),), width=6)
    # garis pindai CRT
    sl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dsl = ImageDraw.Draw(sl)
    for y in range(0, H, 6): dsl.line([(0, y), (W, y)], fill=(0, 0, 0, 34))
    c.alpha_composite(sl)
    card_intro(c, t, 107, "Dari Akhlak yang Mungkar", "Doa berlindung: akhlak, amal & hawa nafsu buruk", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Akhlak, amal, dan hawa nafsu", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("bisa menyesatkan tanpa terasa…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 680, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mohon perlindungan Allah", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dari semua yang mungkar", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (16, 6, 34), 245)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma innii a‘uudzu bika min munkaraatil akhlaaq, wal a‘maal, wal ahwaa’.”",
              "HR. TIRMIDZI NO. 3591", INK, ACC, y=900, size=50, label="DALIL", says="Dari Qutbah bin Malik radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1071, lfo=0.05, depth=0.3) * 0.006
    # pad synth hangat (akord minor) dengan detune
    pad = np.zeros(m)
    chords = [(110, 130.8, 164.8), (87.3, 110, 130.8), (98, 123.5, 146.8), (82.4, 103.8, 123.5)]
    for k, ch in enumerate(chords * 20):
        st = k * 4.0
        if st > DUR: break
        a, b = int(st * SR), min(m, int((st + 4.2) * SR))
        uu = np.arange(b - a) / SR
        env = np.clip(uu / 0.8, 0, 1) * np.clip((4.2 - uu) / 0.8, 0, 1)
        for f in ch:
            pad[a:b] += (np.sin(2 * np.pi * f * uu) + np.sin(2 * np.pi * f * 1.004 * uu)) * env * 0.006
    pad *= np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(0.8 * SR); uu = np.arange(n) / SR
        zap = np.sin(2 * np.pi * np.cumsum(1400 - 1100 * uu / uu[-1]) / SR) * np.exp(-uu * 5) * 0.02
        place(s, np.stack([zap, zap], 1).astype(np.float32), e, 1.0)
        place(s, sfx("pop", 1073 + i), e + 0.05, 0.08)
        place(s, sfx("whoosh", 1080 + i), st - 0.4, 0.04)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Akhlak Buruk 🌆
Seri Dzikir Harian #107

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "Ya Allah, aku berlindung kepada-Mu dari akhlak, amal, dan hawa nafsu yang mungkar."

📖 Dalil
Dari Ziyad bin 'Ilaqah, dari pamannya, Qutbah bin Malik radhiyallahu 'anhu: Nabi shallallahu 'alaihi wa sallam biasa berdoa dengan doa ini. (HR. Tirmidzi no. 3591)

Akhlak buruk, amal mungkar, dan hawa nafsu sering datang tanpa terasa. Mohonlah perlindungan Allah setiap hari 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaakhlak #hawanafsu #munkaraatilakhlaq #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 107", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Akhlak Buruk", "serif", 120, ACC, weight=600), W / 2, 460)
    paste(im, text_img("munkaraatil akhlaaq wal a‘maal wal ahwaa’", "hand", 50, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
