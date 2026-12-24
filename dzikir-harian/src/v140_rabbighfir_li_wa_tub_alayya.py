"""140 · "Rabbighfir lii wa tub 'alayya, innaka antat tawwaabur rahiim" — dihitung Rasulullah 100× dalam satu majelis (HR. Abu Dawud 1516, At-Tirmidzi 3434). Gaya: sempoa kayu — tiap bacaan menggeser satu baris manik (10), hingga genap 100."""
from common import *

NAME = "140_rabbighfir_lii_wa_tub_alayya"
INK = (250, 242, 226); ACC = (240, 196, 110); BG = (40, 30, 24)
PH = [("رَبِّ اغْفِرْ لِي وَتُبْ عَلَيَّ إِنَّكَ أَنْتَ التَّوَّابُ الرَّحِيمُ", "Rabbighfir lii wa tub ‘alayya, innaka antat tawwaabur rahiim", "Ya Rabbku, ampunilah aku dan terimalah taubatku, sungguh Engkau Maha Penerima taubat lagi Maha Penyayang", 80)]
REPS = 10
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], k=0.5, base=3.0)] * REPS, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FX0, FX1, FY0 = 90, 990, 930
ROWH = 76; BW = 56
COLS = [(196, 70, 50), (226, 150, 60), (232, 200, 90), (110, 160, 90), (70, 140, 170)]


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (52, 38, 30)), (1, (28, 20, 16))])
    d = ImageDraw.Draw(bg)
    fy1 = FY0 + ROWH * 10 + 20
    d.rounded_rectangle((FX0 - 30, FY0 - 50, FX1 + 30, fy1 + 30), 26, fill=(120, 74, 40))
    d.rounded_rectangle((FX0, FY0 - 20, FX1, fy1), 14, fill=(64, 40, 26))
    rng = np.random.default_rng(140)
    for k in range(60):
        y = rng.uniform(FY0 - 50, fy1 + 30); d.line([(FX0 - 30, y), (FX0, y + rng.uniform(-3, 3))], fill=(100, 60, 32), width=2)
        d.line([(FX1, y), (FX1 + 30, y + rng.uniform(-3, 3))], fill=(100, 60, 32), width=2)
    for r in range(10):
        y = FY0 + 20 + r * ROWH
        d.line([(FX0, y), (FX1, y)], fill=(200, 190, 170), width=5)
    _c["bg"] = bg
    _c["bead"] = [sphere(28, col, gloss=30, ambient=0.35) for col in COLS]
    _c["beadw"] = [b.resize((BW, 44), Image.BICUBIC) for b in _c["bead"]]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    count = 0
    for r in range(10):
        y = FY0 + 20 + r * ROWH
        s, e, _ = SEQ[r]
        for j in range(10):
            # manik j bergeser dari kanan ke kiri selama bacaan baris r
            if cov: k = 1.0
            else:
                st = s + 0.2 + j * (e - s - 0.6) / 10
                k = ease(clamp((t - st) / 0.35))
            if k >= 1: count += 1
            xr = FX1 - 40 - (9 - j) * BW
            xl = FX0 + 40 + j * BW
            x = xr + (xl - xr) * k
            paste(c, A["beadw"][r // 2], x, y)
    # penghitung
    if not cov and t > SEQ[0][0] - 0.5:
        paste(c, text_img(f"{count:3d}", "mono", 64, ACC), W / 2, 830, window(t, SEQ[0][0] - 0.5, T_FAD[0], 0.4, 0.5))
        paste(c, text_img("/ 100", "mono", 30, INK), W / 2 + 110, 845, window(t, SEQ[0][0] - 0.5, T_FAD[0], 0.4, 0.5))
    if cov:
        paste(c, text_img("100×", "mono", 64, ACC), W / 2, 830)
    card_intro(c, t, 140, "Istighfar 100× dalam\nSatu Majelis", "Rabbighfir lii wa tub ‘alayya", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Para sahabat menghitung,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("seratus kali dalam satu majelis…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 320, INK, ACC, t1 + 0.1)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Rasulullah yang telah diampuni", "serif", 62, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("pun beristighfar sebanyak ini", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (34, 26, 20), 246)
    card_text(c, t, *T_FAD, "“Kami pernah menghitung dalam satu majelis, Rasulullah shallallahu ‘alaihi wa sallam mengucapkan seratus kali: Rabbighfir lii wa tub ‘alayya, innaka antat tawwaabur rahiim.”",
              "HR. ABU DAWUD 1516 · AT-TIRMIDZI 3434 (SHAHIH)", INK, ACC, y=900, size=50, label="DALIL", says="Ibnu ‘Umar radhiyallahu ‘anhuma berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1401, lfo=0.05, depth=0.4) * 0.007
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (146.8, 0.3), (174.6, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1402)
    for r, (st, en, nm) in enumerate(SEQ):
        for j in range(10):
            tt = st + 0.2 + j * (en - st - 0.6) / 10 + 0.32
            place(s, sfx("bead", 1403 + r * 10 + j), tt, 0.3, -0.5 + j * 0.1)
    place(s, sfx("sparkle", 1520), SEQ[-1][1] + 0.5, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.3, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Istighfar 100× dalam Satu Majelis 🧮🤲
Seri Dzikir Harian #140

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Ibnu 'Umar radhiyallahu 'anhuma berkata: "Kami pernah menghitung dalam satu majelis, Rasulullah shallallahu 'alaihi wa sallam mengucapkan seratus kali: Rabbighfir lii wa tub 'alayya, innaka antat tawwaabur rahiim." (HR. Abu Dawud no. 1516, At-Tirmidzi no. 3434, dishahihkan Al-Albani)

Dalam video dibaca 10 kali; tiap bacaan menggeser 10 manik sebagai pengingat bahwa Rasulullah membacanya hingga 100 kali dalam satu majelis 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#istighfar #taubat #istighfar100 #dzikirnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 140", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Istighfar 100×", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("dalam Satu Majelis", "serif", 96, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbighfir lii wa tub ‘alayya", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
