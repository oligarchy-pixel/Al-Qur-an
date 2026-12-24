"""123 · "Allaahumma innii a'uudzu bika minal barashi wal junuuni wal judzaami wa min sayyi-il asqaam" (HR. Abu Dawud 1554, Nasa'i 5493). Gaya: pandangan mikroskop — lingkaran lensa, sel-sel sehat bercahaya, partikel penyakit tertolak oleh membran pelindung."""
from common import *
from common import _fft_filter

NAME = "123_doa_berlindung_dari_penyakit_buruk"
INK = (226, 240, 236); ACC = (120, 230, 200); BG = (10, 22, 26)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبَرَصِ وَالْجُنُونِ", "Allaahumma innii a‘uudzu bika minal barashi wal junuun", "Ya Allah, aku berlindung kepada-Mu dari penyakit belang dan gila", 72),
      ("وَالْجُذَامِ وَمِنْ سَيِّئِ الْأَسْقَامِ", "wal judzaami wa min sayyi-il asqaam", "kusta, dan dari penyakit-penyakit yang buruk", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R = 540, 1260, 430


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(123)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.sqrt((xx - CX) ** 2 + (yy - CY) ** 2)
    _c["lens"] = np.clip((R - dist) / 3, 0, 1)
    _c["vig"] = np.clip(1 - (dist / R) ** 4 * 0.55, 0, 1)
    n = value_noise(W // 4, H // 4, 14, 3, 123)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    field = np.array((214, 236, 226), np.float32) * (0.85 + 0.2 * n[..., None])
    _c["field"] = field
    # sel sehat
    cells = []
    for _ in range(20000):
        if len(cells) >= 16: break
        a = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.random()) * (R - 90)
        x, y = CX + r * math.cos(a), CY + r * math.sin(a)
        if all(math.hypot(x - u, y - v) > 140 for u, v, _ in cells): cells.append((x, y, rng.uniform(56, 74)))
    _c["cells"] = cells
    _c["germs"] = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.6, 1.1), rng.integers(0, 4), rng.uniform(0, 1)) for _ in range(28)]
    return _c


def germ(d, x, y, kind, s, a):
    cols = [(200, 80, 90), (180, 110, 60), (150, 90, 170), (120, 120, 60)]
    col = cols[kind] + (int(230 * a),)
    if kind == 0:
        for k in range(10):
            ang = k * math.pi / 5
            d.line([(x, y), (x + 26 * s * math.cos(ang), y + 26 * s * math.sin(ang))], fill=col, width=4)
        d.ellipse((x - 16 * s, y - 16 * s, x + 16 * s, y + 16 * s), fill=col)
    elif kind == 1:
        d.rounded_rectangle((x - 28 * s, y - 10 * s, x + 28 * s, y + 10 * s), int(10 * s), fill=col)
    elif kind == 2:
        for k in range(3): d.ellipse((x - 30 * s + k * 20 * s, y - 9 * s, x - 12 * s + k * 20 * s, y + 9 * s), fill=col)
    else:
        d.polygon([(x + 20 * s * math.cos(k * 2.1 + 0.3), y + 20 * s * math.sin(k * 2.1 + 0.3)) for k in range(3)], fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    s0, e0 = SEQ[0][0], SEQ[-1][1]
    shield = 1.0 if cov else ease(clamp((t - s0 + 0.5) / (e0 - s0)))
    nseen = len(SEQ) if cov else sum(t >= s for s, e, _ in SEQ)
    health = 1.0 if cov else clamp((t - s0) / (e0 - s0 + 4))
    img = np.empty((H, W, 3), np.float32); img[:] = BG
    fld = A["field"] * A["vig"][..., None]
    lens = A["lens"][..., None]
    img = img * (1 - lens) + fld * lens
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    L, d = lay()
    # sel: membran (cincin perisai) makin tebal tiap bacaan
    for i, (x, y, r) in enumerate(A["cells"]):
        wob = 3 * math.sin(t * 1.3 + i)
        x2, y2 = x + 6 * math.sin(t * 0.3 + i), y + 6 * math.cos(t * 0.27 + i)
        body = mix((200, 170, 170), (150, 214, 190), health)
        d.ellipse((x2 - r - wob, y2 - r + wob, x2 + r + wob, y2 + r - wob), fill=body + (220,))
        d.ellipse((x2 - r * 0.32, y2 - r * 0.32, x2 + r * 0.32, y2 + r * 0.32), fill=mix((140, 90, 120), (60, 140, 120), health) + (240,))
        th = int(2 + 7 * shield)
        d.ellipse((x2 - r - 8, y2 - r - 8, x2 + r + 8, y2 + r + 8), outline=(60, 190, 160, int(80 + 160 * shield)), width=th)
    c.alpha_composite(L)
    # kuman: mendekat lalu terpental keluar lensa
    L, d = lay()
    for j, (ang, sp, kind, ph) in enumerate(A["germs"]):
        cyc = (t * 0.07 * sp + ph) % 1
        rr = R + 40 - cyc * (R * 0.9) * (1 - shield * 0.55)
        if shield > 0.15 and cyc > 0.55: rr = R + 40 - (1.1 - cyc) * (R * 0.9) * (1 - shield * 0.55)   # memantul
        a = clamp(1.4 - shield * 1.1) * clamp((R + 40 - rr) / 60)
        if cov: a = 0.15
        if a <= 0.02: continue
        gx, gy = CX + rr * math.cos(ang + t * 0.05), CY + rr * math.sin(ang + t * 0.05)
        germ(d, gx, gy, kind, 0.9 + 0.2 * math.sin(t + j), a)
    c.alpha_composite(L)
    # gelombang perlindungan tiap bacaan
    if not cov:
        L, d = lay()
        for s, e, _ in SEQ:
            k = (t - s) / 1.6
            if 0 <= k <= 1:
                r = 40 + k * R; d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=(120, 240, 210, int(200 * (1 - k))), width=6)
        c.alpha_composite(L)
    # bingkai lensa mikroskop
    L, d = lay()
    d.ellipse((CX - R - 22, CY - R - 22, CX + R + 22, CY + R + 22), outline=(60, 76, 80, 255), width=30)
    d.ellipse((CX - R - 8, CY - R - 8, CX + R + 8, CY + R + 8), outline=(140, 160, 160, 255), width=4)
    for k in range(60):
        a = k * math.pi / 30; r1 = R + 44; r2 = R + (60 if k % 5 == 0 else 52)
        d.line([(CX + r1 * math.cos(a), CY + r1 * math.sin(a)), (CX + r2 * math.cos(a), CY + r2 * math.sin(a))], fill=(80, 110, 110, 255), width=3)
    d.text((CX, CY + R + 100), f"PERBESARAN 400×   ·   PERLINDUNGAN {int(shield * 100):3d}%", font=font("mono", 26), fill=(120, 200, 180, 255), anchor="mm")
    c.alpha_composite(L)
    card_intro(c, t, 123, "Berlindung dari\nPenyakit Buruk", "Doa memohon kesehatan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Penyakit tak terlihat mata,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi Allah Maha Melindungi…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, (nseen - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ikhtiar dengan berobat,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("bertawakal dengan doa", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 20, 24), 245)
    card_text(c, t, *T_FAD, "Bahwasanya Nabi shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma innii a‘uudzu bika minal barashi, wal junuuni, wal judzaami, wa min sayyi-il asqaam.”",
              "HR. ABU DAWUD 1554 · AN-NASA’I 5493 (SHAHIH)", INK, ACC, y=900, size=50, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 400, seed=1231, lfo=0.06, depth=0.4) * 0.012
    hum = np.sin(2 * np.pi * 55 * u) * 0.006 + np.sin(2 * np.pi * 110 * u) * 0.003
    pad = sum(np.sin(2 * np.pi * f * u + 0.3 * np.sin(2 * np.pi * 0.1 * u)) * a for f, a in ((174.6, 0.4), (220, 0.3), (261.6, 0.2), (349.2, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([hum + pad, hum + pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        n = int(1.6 * SR); uu = np.arange(n) / SR
        sw = np.sin(2 * np.pi * np.cumsum(300 + 500 * uu) / SR) * np.exp(-uu * 2.2) * 0.4
        place(s, np.stack([sw, sw], 1).astype(np.float32), st, 0.15)
        place(s, sfx("pop", 1232 + i), st + 0.7, 0.08)
    place(s, sfx("sparkle", 1240), SEQ[-1][1] + 1.0, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Penyakit Buruk 🔬🤲
Seri Dzikir Harian #123

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Anas bin Malik radhiyallahu 'anhu, bahwasanya Nabi shallallahu 'alaihi wa sallam biasa berdoa dengan doa ini. (HR. Abu Dawud no. 1554, An-Nasa'i no. 5493, dishahihkan Al-Albani)

Berobat adalah ikhtiar, doa adalah senjata. Mohonlah kesehatan kepada Allah untuk diri dan keluarga 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doakesehatan #doaperlindungan #sehat #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 123", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Berlindung", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("dari Penyakit Buruk", "serif", 92, ACC, weight=600), W / 2, 460)
    paste(im, text_img("wa min sayyi-il asqaam", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
