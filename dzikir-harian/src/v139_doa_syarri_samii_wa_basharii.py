"""139 · "Allaahumma innii a'uudzu bika min syarri sam'ii, wa min syarri basharii, wa min syarri lisaanii, wa min syarri qalbii, wa min syarri maniyyii" (HR. Abu Dawud 1551, At-Tirmidzi 3492). Gaya: desain grid Swiss (International Typographic Style) — blok merah-hitam, angka tebal, ikon geometris."""
from common import *

NAME = "139_doa_berlindung_dari_keburukan_anggota_tubuh"
INK = (20, 20, 22); ACC = (220, 40, 36); BG = (242, 240, 234)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ شَرِّ سَمْعِي", "Allaahumma innii a‘uudzu bika min syarri sam‘ii", "Ya Allah, aku berlindung kepada-Mu dari keburukan pendengaranku", 88),
      ("وَمِنْ شَرِّ بَصَرِي", "wa min syarri basharii", "dari keburukan penglihatanku", 114),
      ("وَمِنْ شَرِّ لِسَانِي", "wa min syarri lisaanii", "dari keburukan lisanku", 114),
      ("وَمِنْ شَرِّ قَلْبِي", "wa min syarri qalbii", "dari keburukan hatiku", 114),
      ("وَمِنْ شَرِّ مَنِيِّي", "wa min syarri maniyyii", "dan dari keburukan syahwatku", 114)]
LAB = ["PENDENGARAN", "PENGLIHATAN", "LISAN", "HATI", "SYAHWAT"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GX0, GY0, CWD, CHT, GUT = 70, 830, 460, 300, 20


def cell(i):
    r, c = divmod(i, 2)
    x = GX0 + c * (CWD + GUT); y = GY0 + r * (CHT + GUT)
    return x, y, x + CWD, y + CHT


def icon(d, i, cx, cy, s, col, bg):
    if i == 0:   # telinga
        d.arc((cx - 60 * s, cy - 80 * s, cx + 60 * s, cy + 80 * s), 200, 160 + 360, fill=col, width=int(16 * s))
        d.arc((cx - 28 * s, cy - 40 * s, cx + 28 * s, cy + 30 * s), 220, 140 + 360, fill=col, width=int(12 * s))
    elif i == 1:   # mata
        d.chord((cx - 90 * s, cy - 70 * s, cx + 90 * s, cy + 40 * s), 200, 340, fill=col)
        d.chord((cx - 90 * s, cy - 40 * s, cx + 90 * s, cy + 70 * s), 20, 160, fill=col)
        d.ellipse((cx - 34 * s, cy - 34 * s, cx + 34 * s, cy + 34 * s), fill=bg)
        d.ellipse((cx - 16 * s, cy - 16 * s, cx + 16 * s, cy + 16 * s), fill=col)
    elif i == 2:   # mulut / lisan
        d.chord((cx - 90 * s, cy - 50 * s, cx + 90 * s, cy + 60 * s), 0, 180, fill=col)
        d.rectangle((cx - 90 * s, cy - 6 * s, cx + 90 * s, cy + 6 * s), fill=col)
        d.ellipse((cx - 30 * s, cy + 10 * s, cx + 30 * s, cy + 50 * s), fill=bg)
    elif i == 3:   # hati
        d.ellipse((cx - 70 * s, cy - 60 * s, cx, cy + 10 * s), fill=col); d.ellipse((cx, cy - 60 * s, cx + 70 * s, cy + 10 * s), fill=col)
        d.polygon([(cx - 68 * s, cy - 12 * s), (cx + 68 * s, cy - 12 * s), (cx, cy + 80 * s)], fill=col)
    else:   # tetes / benih
        d.ellipse((cx - 50 * s, cy - 20 * s, cx + 50 * s, cy + 80 * s), fill=col)
        d.polygon([(cx - 46 * s, cy + 14 * s), (cx + 46 * s, cy + 14 * s), (cx, cy - 80 * s)], fill=col)


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # garis grid tipis
    for k in range(13):
        x = GX0 + k * (CWD * 2 + GUT) / 12
        d.line([(x, 790), (x, 1800)], fill=(226, 222, 214), width=1)
    fnum = font("sans", 96, 800); flab = font("sans", 30, 700)
    for i in range(6):
        x0, y0, x1, y1 = cell(i)
        if i == 5:   # blok merah pernyataan
            p = 1.0 if cov else ease(clamp((t - 6) / 1.2))
            d.rectangle((x0, y1 - CHT * p, x1, y1), fill=ACC)
            if p > 0.8:
                ti = text_img("أَعُوذُ بِكَ", "amiri_b", 84, (255, 255, 255, 255))
                paste(c, ti, (x0 + x1) / 2, (y0 + y1) / 2 - 10, clamp((p - 0.8) / 0.2))
                d.text((x0 + 24, y1 - 24), "AKU BERLINDUNG KEPADA-MU", font=font("sans", 22, 700), fill=(255, 255, 255), anchor="ls")
            continue
        s = 0 if cov else SEQ[i][0]
        p = 1.0 if cov else ease(clamp((t - s + 0.2) / 0.9))
        on = p > 0
        hi = 0 if cov else window(t, SEQ[i + 5][0] - 0.2, SEQ[i + 5][0] + 2.4, 0.3, 0.8)
        # kotak: hitam ketika aktif
        if not on:
            d.rectangle((x0, y0, x1, y1), outline=(200, 196, 188), width=3)
            d.text((x0 + 24, y0 + 10), f"0{i + 1}", font=fnum, fill=(214, 210, 202), anchor="lt")
            continue
        h = CHT * p
        d.rectangle((x0, y0, x1, y0 + h), fill=INK)
        if p > 0.6:
            a = clamp((p - 0.6) / 0.4)
            colt = mix(INK, (255, 255, 255), a)
            d.text((x0 + 24, y0 + 10), f"0{i + 1}", font=fnum, fill=mix(INK, ACC, a), anchor="lt")
            d.text((x0 + 24, y1 - 24), LAB[i], font=flab, fill=colt, anchor="ls")
            icon(d, i, x1 - 110, (y0 + y1) / 2 - 6, 0.78 + 0.08 * hi, colt, INK)
            # cincin perlindungan
            r = 104 + 6 * hi
            d.arc((x1 - 110 - r, (y0 + y1) / 2 - 6 - r, x1 - 110 + r, (y0 + y1) / 2 - 6 + r), -90, -90 + 360 * a, fill=ACC, width=8)
    card_intro(c, t, 139, "Berlindung dari\nKeburukan Diri", "Lima pintu keburukan dalam diri", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Keburukan tak selalu dari luar,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kadang dari diri sendiri…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 5, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Jagalah lima pintu ini", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan doa dan takwa", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 246, 242), 250)
    card_text(c, t, *T_FAD, "Aku berkata: “Wahai Rasulullah, ajarkan aku sebuah doa.” Beliau bersabda: “Ucapkanlah: Allaahumma innii a‘uudzu bika min syarri sam‘ii, wa min syarri basharii, wa min syarri lisaanii, wa min syarri qalbii, wa min syarri maniyyii.”",
              "HR. ABU DAWUD 1551 · AT-TIRMIDZI 3492 (SHAHIH)", INK, ACC, y=920, size=44, label="DALIL", says="Syakal bin Humaid radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1391, lfo=0.05, depth=0.3) * 0.005
    beat = np.zeros(m)
    for k in range(int(DUR / 0.5)):
        a = int(k * 0.5 * SR); n = int(0.06 * SR)
        if a + n < m and k % 4 == 0: beat[a:a + n] += np.sin(2 * np.pi * 880 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 80) * 0.01
    beat *= np.clip((u - 9) / 2, 0, 1) * np.clip((T_FAD[0] - u) / 2, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (164.8, 0.3), (220, 0.2))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([beat + pad, beat + pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1392 + i), st, 0.2 if i < 5 else 0.08, (-0.4 if i % 2 == 0 else 0.4))
        place(s, sfx("tick", 1400 + i), st + 0.5, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.2, 0.15), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Keburukan Diri Sendiri 👂👁️👄🤍
Seri Dzikir Harian #139

{chr(10).join(p[0] for p in PH)}

{', '.join(p[1] for p in PH)}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}, {PH[4][2]}."

📖 Dalil
Syakal bin Humaid radhiyallahu 'anhu berkata, "Wahai Rasulullah, ajarkan aku sebuah doa." Beliau bersabda: "Ucapkanlah: Allaahumma innii a'uudzu bika min syarri sam'ii, wa min syarri basharii, wa min syarri lisaanii, wa min syarri qalbii, wa min syarri maniyyii." (HR. Abu Dawud no. 1551, At-Tirmidzi no. 3492, dishahihkan Al-Albani)

Pendengaran, penglihatan, lisan, hati, dan syahwat: lima pintu yang perlu dijaga setiap hari 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #menjagadiri #tazkiyatunnafs #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 139", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Keburukan Diri", "serif", 112, ACC, weight=600), W / 2, 455)
    paste(im, text_img("sam‘ii · basharii · lisaanii · qalbii", "hand", 54, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
