"""76 · Doa Nabi Nuh untuk diri, orang tua & kaum mukminin (QS. Nuh: 28). Gaya: cetak kayu ukiyo-e — bahtera di atas gelombang besar."""
from common import *

NAME = "76_doa_nabi_nuh"
PAPER = (238, 226, 200); INK = (34, 40, 64); ACC = (186, 52, 40); NAVY = (30, 52, 96); BLUE = (70, 110, 160); FOAM = (246, 240, 226)
PH = [("رَبِّ اغْفِرْ لِي وَلِوَالِدَيَّ", "Rabbighfir lii wa liwaalidayya", "Ya Rabbku, ampunilah aku dan kedua orang tuaku", 104),
      ("وَلِمَنْ دَخَلَ بَيْتِيَ مُؤْمِنًا", "wa liman dakhala baitiya mu’minan", "dan siapa pun yang memasuki rumahku dengan beriman", 98),
      ("وَلِلْمُؤْمِنِينَ وَالْمُؤْمِنَاتِ", "wa lil mu’miniina wal mu’minaat", "dan semua orang beriman, laki-laki dan perempuan", 98)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.7) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def phase(j, t):
    """tingkat cahaya untuk bacaan jenis j (0,1,2) — dua putaran."""
    if FLAGS["cover"]: return 1.0
    a = ease(lin(t, SEQ[j][0], SEQ[j][1] + 0.6)) * 0.6
    b = ease(lin(t, SEQ[j + 3][0], SEQ[j + 3][1] + 0.6)) * 0.4
    return a + b


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 40, 3, 761)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    p = np.array(PAPER, np.float32)[None, None] * (0.93 + 0.1 * n[..., None])
    im = Image.fromarray(p.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    # gunung jauh bergaya cetak kayu
    d.polygon([(500, 1180), (640, 1040), (700, 1070), (800, 990), (880, 1050), (1080, 1180)], fill=(150, 146, 156))
    d.polygon([(620, 1180), (720, 1100), (800, 1130), (900, 1180)], fill=(126, 124, 140))
    _c["bg"] = im
    # serat kayu halus untuk tekstur cetak
    g = value_noise(W // 2, H // 8, 3, 2, 762)
    g = Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    a = np.asarray(g).astype(np.float32) / 255.0
    ov = np.zeros((H, W, 4), np.uint8); ov[..., :3] = (120, 90, 60); ov[..., 3] = (np.abs(np.sin(a * 40)) < 0.08) * 26
    _c["grain"] = Image.fromarray(ov.astype(np.uint8))
    return _c


def wave_band(d, y0, amp, wl, ph, col, foam, t, k=0):
    pts = []
    for x in range(-20, W + 40, 12):
        y = y0 + amp * math.sin(x / wl * 2 * math.pi + ph) + amp * 0.35 * math.sin(x / wl * 4.4 * math.pi + ph * 1.7)
        pts.append((x, y))
    d.polygon(pts + [(W + 40, H), (-20, H)], fill=col)
    d.line(pts, fill=INK, width=4)
    # buih bercakar di puncak
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        if y < pts[i - 1][1] and y <= pts[i + 1][1]:
            for f in range(5):
                a = -math.pi / 2 + (f - 2) * 0.42
                L = 26 + 6 * (f % 2)
                d.line([(x, y), (x + math.cos(a) * L + 12, y + math.sin(a) * L)], fill=foam, width=6)
                d.ellipse((x + math.cos(a) * L + 6, y + math.sin(a) * L - 6, x + math.cos(a) * L + 18, y + math.sin(a) * L + 6), fill=foam)
    # garis arus di dalam ombak
    for r in range(1, 4):
        d.line([(x, y + r * 34) for x, y in pts[::2]], fill=tuple(min(255, c + 30) for c in col[:3]) + (255,), width=3)


def ark(c, t, k1, k2):
    lay = Image.new("RGBA", (620, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # lambung kapal
    d.polygon([(20, 250), (600, 250), (520, 380), (100, 380)], fill=(120, 70, 42), outline=INK)
    for k in range(4): d.line([(40 + k * 18, 270 + k * 28), (580 - k * 18, 270 + k * 28)], fill=INK, width=3)
    # rumah di atas bahtera
    d.rectangle((140, 140, 480, 250), fill=(150, 92, 54), outline=INK, width=4)
    d.polygon([(110, 150), (310, 50), (510, 150)], fill=(96, 56, 36), outline=INK)
    for i in range(5):
        x = 170 + i * 62
        col = mix((60, 40, 30), (255, 214, 120), k2)
        d.rectangle((x, 175, x + 34, 215), fill=col, outline=INK, width=3)
    # tiga lentera
    for i, x in enumerate((60, 310, 560)):
        d.line([(x, 250), (x, 200)], fill=INK, width=3)
        col = mix((90, 60, 40), (255, 200, 90), k1)
        d.ellipse((x - 16, 170, x + 16, 206), fill=col, outline=INK, width=3)
    bob = 18 * math.sin(t * 1.3); rot = 3 * math.sin(t * 1.3 + 0.6)
    lay = lay.rotate(rot, Image.BICUBIC, expand=True)
    x, y = W / 2 - lay.width / 2, 1190 - lay.height / 2 + bob
    if k1 > 0:
        for xx in (60, 310, 560):
            paste(c, radial_glow(90, (255, 200, 100, int(120 * k1)), 1.4), x + xx * lay.width / 620, y + 188 + 10, 1)
    c.alpha_composite(lay, (int(x), int(y)))
    if k2 > 0:
        paste(c, radial_glow(260, (255, 210, 120, int(70 * k2)), 1.5), W / 2, y + 200, 1)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k1, k2, k3 = phase(0, t), phase(1, t), phase(2, t)
    d = ImageDraw.Draw(c)
    # matahari merah
    d.ellipse((150, 760, 330, 940), fill=ACC)
    # bintang-bintang (semua mukminin) muncul
    rng = np.random.default_rng(763)
    for j in range(70):
        x, y = rng.uniform(40, W - 40), rng.uniform(680, 1060)
        if (x - 240) ** 2 + (y - 850) ** 2 < 120 ** 2: continue
        a = clamp(k3 * 70 - j) * (0.6 + 0.4 * math.sin(t * 2 + j))
        if a > 0:
            r = 4 + (j % 3) * 2
            d.polygon([(x, y - r * 2), (x + r * 0.6, y - r * 0.6), (x + r * 2, y), (x + r * 0.6, y + r * 0.6), (x, y + r * 2), (x - r * 0.6, y + r * 0.6), (x - r * 2, y), (x - r * 0.6, y - r * 0.6)], fill=(200, 150, 60, int(255 * a)) if False else mix(PAPER, (214, 150, 60), a))
    # ombak belakang
    ph = t * 0.6
    wave_band(d, 1240, 46, 520, ph, BLUE, FOAM, t)
    ark(c, t, k1, k2)
    d = ImageDraw.Draw(c)
    wave_band(d, 1420, 60, 640, -ph * 1.2 + 1.3, NAVY, FOAM, t)
    wave_band(d, 1620, 70, 760, ph * 0.9 + 2.6, (24, 40, 76), FOAM, t)
    c.alpha_composite(A["grain"])
    # cap merah ala cetak kayu
    d.rectangle((900, 1700, 1000, 1800), fill=ACC)
    paste(c, text_img("نوح", "amiri_b", 54, PAPER), 950, 1745)
    card_intro(c, t, 76, "Doa Nabi Nuh", "Untuk diri, orang tua & mukminin", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Doa yang meluas lingkarannya:", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dari diri sendiri hingga seluruh umat", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (n - 1) % 3 + 1, 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Satu doa,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("pahala untuk jutaan mukmin", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 238, 220), 250)
    card_text(c, t, *T_FAD, "“Ya Rabbku, ampunilah aku, kedua orang tuaku, siapa pun yang memasuki rumahku dengan beriman, dan semua orang yang beriman laki-laki dan perempuan.”",
              "QS. NUH: 28", INK, ACC, y=880, size=50, label="DALIL", says="Allah ta‘ala berfirman (doa Nabi Nuh ‘alaihissalam):")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=FOAM)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    sea = noise_bed(DUR, 80, 1400, seed=761, lfo=0.21, depth=0.8) * 0.03
    x = sea + noise_bed(DUR, 2000, 7000, seed=762, lfo=0.21, depth=0.9) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (146.8, 0.3), (164.8, 0.3), (220, 0.1))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("sparkle", 760 + i), st + 0.4, 0.1, pan=-0.4 + 0.16 * i)
    place(s, sfx("thump", 769), SEQ[0][0] - 0.6, 0.12)
    place(s, sfx("sparkle", 768), T_MSG[0], 0.18)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Nuh untuk Diri, Orang Tua & Seluruh Mukminin 🌊
Seri Dzikir Harian #76

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Doa Nabi Nuh 'alaihissalam yang diabadikan dalam Al-Qur'an (QS. Nuh: 28).

Doa yang lingkarannya meluas: dimulai dari diri sendiri, orang tua, keluarga, hingga seluruh kaum mukminin 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabinuh #doaorangtua #rabbighfirli #istighfar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 76", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Nuh", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("rabbighfir lii wa liwaalidayya", "hand", 58, ACC), W / 2, 480)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
