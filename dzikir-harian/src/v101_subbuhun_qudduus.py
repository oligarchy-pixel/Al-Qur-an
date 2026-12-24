"""101 · "Subbuuhun qudduus, rabbul malaa-ikati war ruuh" (HR. Muslim 487). Gaya: lukisan cahaya (light painting) — jejak sinar long-exposure di langit malam."""
from common import *

NAME = "101_subbuhun_qudduus"
BG = (6, 8, 16); INK = (240, 244, 255); ACC = (130, 220, 255)
PH = [("سُبُّوحٌ قُدُّوسٌ", "Subbuuhun qudduus", "Mahasuci, Mahaqudus (bersih dari segala kekurangan)", 110),
      ("رَبُّ الْمَلَائِكَةِ وَالرُّوحِ", "rabbul malaa-ikati war ruuh", "Rabb para malaikat dan ar-Ruh (Jibril)", 94)]
COLS = [(120, 220, 255), (255, 140, 220), (255, 210, 120), (150, 255, 190), (180, 150, 255), (255, 170, 120)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1260
CURVES = [(3, 2, 0.0, 330, 360), (5, 4, 0.6, 300, 330), (2, 3, 1.2, 340, 300), (4, 5, 0.3, 280, 360), (3, 4, 1.6, 320, 340), (1, 2, 0.9, 360, 300)]


def curve_pts(i, u0, u1, n=220):
    a, b, dl, rx, ry = CURVES[i]
    us = np.linspace(u0, u1, max(2, int(n * (u1 - u0)) + 2)) * 2 * math.pi
    return [(CX + rx * math.sin(a * u + dl), CY + ry * math.sin(b * u)) for u in us]


_c = {}
def frame(t):
    cov = FLAGS["cover"]
    if "bg" not in _c:
        bg = vgrad(W, H, [(0, BG), (0.7, (14, 18, 36)), (1, (24, 22, 40))])
        d0 = ImageDraw.Draw(bg)
        rng = np.random.default_rng(1011)
        for _ in range(220):
            x, y, r = rng.uniform(0, W), rng.uniform(0, 1700), rng.uniform(0.6, 2.2)
            d0.ellipse((x - r, y - r, x + r, y + r), fill=(200, 210, 240))
        # siluet bukit
        pts = [(x, 1700 + 50 * math.sin(x / 210) + 20 * math.sin(x / 70)) for x in range(0, W + 20, 20)]
        d0.polygon(pts + [(W, H), (0, H)], fill=(4, 4, 10))
        _c["bg"] = bg
    c = _c["bg"].copy()
    # lapisan cahaya setengah resolusi
    gl = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    sharp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sharp)
    for i, (s, e, _) in enumerate(SEQ):
        p = 1.0 if cov else ease(lin(t, s, e + 0.6))
        if p <= 0: continue
        fade_k = 1.0 if cov else 0.55 + 0.45 * (1 - ease(lin(t, e + 2, e + 8)))
        col = COLS[i % len(COLS)]
        pts = curve_pts(i % len(CURVES), 0, p)
        dg.line([(x / 2, y / 2) for x, y in pts], fill=col + (int(200 * fade_k),), width=9)
        ds.line(pts, fill=mix(col, (255, 255, 255), 0.6) + (int(255 * fade_k),), width=4)
        if 0 < p < 1:   # ujung "senter" yang sedang melukis
            x, y = pts[-1]
            paste(sharp, radial_glow(40, (255, 255, 255, 230), 1.4), x, y, 1)
    gl = gl.filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR)
    c.alpha_composite(gl); c.alpha_composite(gl); c.alpha_composite(sharp)
    card_intro(c, t, 101, "Subbuuhun Qudduus", "Dzikir rukuk & sujud Rasulullah", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Dalam rukuk dan sujudnya…", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("Rasulullah menyucikan Rabb para malaikat", "hand", 52, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 2, 2, 680, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mahasuci dari segala kekurangan,", "serif", 62, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Rabb seluruh alam", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (6, 8, 18), 240)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa membaca dalam rukuk dan sujudnya: “Subbuuhun qudduus, rabbul malaa-ikati war ruuh.”",
              "HR. MUSLIM NO. 487", INK, ACC, y=900, size=52, label="DALIL", says="Dari ‘Aisyah radhiyallahu ‘anha:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 700, seed=1011, lfo=0.04, depth=0.4) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u + 0.3 * np.sin(2 * np.pi * 0.1 * u)) * a for f, a in ((110, 0.5), (164.8, 0.35), (246.9, 0.2), (329.6, 0.12))) * 0.018 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        # sapuan cahaya: desis naik
        n = int((e - st + 0.6) * SR); uu = np.arange(n) / SR
        f = 600 + 900 * uu / uu[-1]
        sw = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) ** 2 * 0.006
        place(s, np.stack([sw, sw], 1).astype(np.float32), st, 1.0, pan=(-0.4, 0.4)[i % 2])
        place(s, sfx("sparkle", 1012 + i), e + 0.5, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.4, 0.28), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Subbuuhun Qudduus, Rabbul Malaa-ikati war Ruuh ✨
Seri Dzikir Harian #101

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "Mahasuci, Mahaqudus, Rabb para malaikat dan ar-Ruh (Jibril)."

📖 Dalil
Dari 'Aisyah radhiyallahu 'anha: Rasulullah shallallahu 'alaihi wa sallam biasa membaca dalam rukuk dan sujudnya: "Subbuuhun qudduus, rabbul malaa-ikati war ruuh." (HR. Muslim no. 487)

Bisa dibaca saat rukuk dan sujud, sebagai variasi tasbih yang diajarkan Nabi 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#subbuhunqudduus #bacaanrukuk #bacaansujud #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 101", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Subbuuhun", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Qudduus", "serif", 128, ACC, weight=600), W / 2, 470)
    paste(im, text_img("rabbul malaa-ikati war ruuh", "hand", 60, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
