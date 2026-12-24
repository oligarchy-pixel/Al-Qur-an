"""133 · "Rabbanaa aamannaa faktubnaa ma'asy syaahidiin" (QS. Al-Ma'idah: 83). Gaya: mesin tik antik — huruf diketik satu per satu di kertas, kereta bergeser, tuts ditekan, dentang bel di ujung baris."""
from common import *
from common import _fft_filter

NAME = "133_doa_rabbana_amanna_faktubna_maasy_syahidin"
INK = (40, 36, 34); ACC = (150, 60, 50); BG = (214, 200, 176)
PH = [("رَبَّنَا آمَنَّا", "Rabbanaa aamannaa", "Ya Rabb kami, kami telah beriman", 124),
      ("فَاكْتُبْنَا مَعَ الشَّاهِدِينَ", "faktubnaa ma‘asy syaahidiin", "maka catatlah kami bersama orang-orang yang menjadi saksi", 108)]
LINES = ["YA RABB, KAMI TELAH BERIMAN.", "CATAT KAMI BERSAMA PARA SAKSI."]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CW = 21; LH = 62; HEADX = 540; PLATEN = 1360


def typed(i, t):
    s, e, _ = SEQ[i]; L = LINES[i % 2]
    if FLAGS["cover"]: return len(L)
    return int(clamp((t - s - 0.2) / ((e - s) * 0.85)) * len(L))


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(133)
    bg = vgrad(W, H, [(0, (226, 214, 192)), (1, (180, 160, 132))])
    d = ImageDraw.Draw(bg)
    for k in range(200):   # serat meja kayu
        y = rng.uniform(800, H); d.line([(0, y), (W, y + rng.uniform(-10, 10))], fill=(170, 146, 116), width=1)
    _c["bg"] = bg
    # badan mesin tik
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle((70, 1400, 1010, 1900), 60, fill=(36, 70, 66))
    d.rounded_rectangle((90, 1410, 990, 1460), 20, fill=(56, 96, 90))
    d.text((540, 1435), "TAQWA · 1958", font=font("sans", 24, 700), fill=(214, 190, 120), anchor="mm")
    _c["body"] = body
    keys = []
    rows = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
    for r, row in enumerate(rows):
        for k, ch in enumerate(row):
            x = 540 + (k - (len(row) - 1) / 2) * 84 + r * 14; y = 1530 + r * 86
            keys.append((ch, x, y))
    keys.append((" ", 540, 1530 + 3 * 86))
    _c["keys"] = keys
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # baris yang sudah selesai & sedang diketik
    done = [i for i in range(len(SEQ)) if cov or t >= SEQ[i][0]]
    cur = done[-1] if done else -1
    ncur = typed(cur, t) if cur >= 0 else 0
    shift = ncur * CW
    # gulungan kertas: baris lama naik
    scroll = 0.0
    for i in done:
        if i < cur or cov: scroll += LH
    if not cov and cur >= 1:
        k = ease(clamp((t - SEQ[cur][0]) / 0.5)); scroll -= LH * (1 - k)
    x0 = 540 - 31 * CW // 2
    hx = x0 + shift
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    top = PLATEN - 60 - scroll - LH * 3
    d.rectangle((x0 - 50, min(top, 840), x0 + 720, PLATEN + 30), fill=(250, 246, 236, 255))
    d.line([(x0 - 50, min(top, 840)), (x0 - 50, PLATEN + 30)], fill=(220, 210, 190, 255), width=2)
    f = font("mono", 34)
    rng = np.random.default_rng(1331)
    jit = rng.normal(0, 1.2, (len(SEQ), 40, 2)); dark = rng.uniform(0.7, 1.0, (len(SEQ), 40))
    for i in done:
        L_txt = LINES[i % 2]; n = len(L_txt) if (i < cur or cov) else ncur
        y = PLATEN - 20 - (len([j for j in done if j > i]) * LH) - (0 if cov or cur == 0 or i == cur else 0)
        y = PLATEN - 20 - (scroll - (len([j for j in done if j <= i]) - 1) * LH) if False else y
        if not cov and cur >= 1 and i < cur:
            k = ease(clamp((t - SEQ[cur][0]) / 0.5)); y = y + LH * (1 - k)
        for j in range(n):
            ch = L_txt[j]
            if ch == " ": continue
            v = int(30 + 60 * (1 - dark[i, j]))
            d.text((x0 + j * CW + jit[i, j, 0], y + jit[i, j, 1]), ch, font=f, fill=(v, v - 4, v - 6, 255), anchor="lm")
    c.alpha_composite(L)
    # rol platen & kereta
    L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L2)
    px = 60
    d.rounded_rectangle((px, PLATEN + 10, px + 960, PLATEN + 70), 30, fill=(24, 24, 26, 255))
    d.rounded_rectangle((px + 10, PLATEN + 18, px + 950, PLATEN + 34), 8, fill=(70, 70, 76, 255))
    d.ellipse((px - 40, PLATEN, px + 20, PLATEN + 80), fill=(190, 170, 120, 255))
    d.ellipse((px + 940, PLATEN, px + 1000, PLATEN + 80), fill=(190, 170, 120, 255))
    d.line([(px - 10, PLATEN + 40), (px - 90, PLATEN - 30)], fill=(190, 170, 120, 255), width=14)   # tuas
    d.polygon([(hx - 4, PLATEN + 4), (hx + 24, PLATEN + 4), (hx + 10, PLATEN - 14)], fill=(200, 60, 50, 255))   # penanda kepala ketik
    c.alpha_composite(L2)
    c.alpha_composite(A["body"])
    # tuts
    L3 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L3)
    pressed = None
    if not cov and cur >= 0 and 0 < ncur <= len(LINES[cur % 2]):
        s, e, _ = SEQ[cur]; per = (e - s) * 0.85 / len(LINES[cur % 2])
        frac = ((t - s - 0.2) / per) % 1
        if frac < 0.45: pressed = LINES[cur % 2][ncur - 1]
    fk = font("sans", 26, 700)
    for ch, x, y in A["keys"]:
        dn = 6 if ch == pressed else 0
        if ch == " ":
            d.rounded_rectangle((300, y - 22 + dn, 780, y + 22 + dn), 20, fill=(20, 20, 22, 255), outline=(200, 190, 160, 255), width=3)
            continue
        d.ellipse((x - 32, y - 32 + dn + 6, x + 32, y + 32 + dn + 6), fill=(14, 14, 16, 255))
        d.ellipse((x - 32, y - 32 + dn, x + 32, y + 32 + dn), fill=(30, 30, 32, 255), outline=(206, 196, 168, 255), width=4)
        d.text((x, y + dn), ch, font=fk, fill=(240, 236, 220, 255), anchor="mm")
    # lengan huruf menghantam
    if pressed:
        d.line([(hx + 10, 1395), (hx + 8, PLATEN + 4)], fill=(150, 150, 156, 255), width=8)
    c.alpha_composite(L3)
    card_intro(c, t, 133, "Catatlah Kami\nBersama Para Saksi", "QS. Al-Ma’idah: 83", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap pengakuan iman", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("ingin tercatat di sisi-Nya…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 340, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, cur // 2, 3, 640, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Air mata mereka berlinang", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("karena mengenal kebenaran", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 240, 228), 250)
    card_text(c, t, *T_FAD, "“Dan apabila mereka mendengarkan apa (Al-Qur’an) yang diturunkan kepada Rasul, kamu lihat mata mereka mencucurkan air mata disebabkan kebenaran yang telah mereka ketahui; seraya berkata: ‘Ya Rabb kami, kami telah beriman, maka catatlah kami bersama orang-orang yang menjadi saksi.’”",
              "QS. AL-MA’IDAH: 83", INK, ACC, y=920, size=44, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 800, seed=1332, lfo=0.05, depth=0.3) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.1))) * 0.010 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1333)
    for i, (st, en, nm) in enumerate(SEQ):
        L = LINES[i % 2]; per = (en - st) * 0.85 / len(L)
        place(s, sfx("paper", 1334 + i), st - 0.1, 0.12)
        for j, ch in enumerate(L):
            if ch == " ": continue
            place(s, sfx("tick", 1340 + (j % 7)), st + 0.2 + j * per, 0.22, rng.uniform(-0.2, 0.2))
            place(s, sfx("thump", 1350 + (j % 3)), st + 0.2 + j * per, 0.05)
        n = int(1.2 * SR); uu = np.arange(n) / SR
        bell = (np.sin(2 * np.pi * 2093 * uu) + 0.4 * np.sin(2 * np.pi * 5230 * uu)) * np.exp(-uu * 4)
        place(s, np.stack([bell, bell], 1).astype(np.float32), st + 0.2 + len(L) * per + 0.1, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.2, 0.15), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaa Aamannaa Faktubnaa Ma'asy Syaahidiin ⌨️📜
Seri Dzikir Harian #133

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan apabila mereka mendengarkan apa (Al-Qur'an) yang diturunkan kepada Rasul, kamu lihat mata mereka mencucurkan air mata disebabkan kebenaran yang telah mereka ketahui; seraya berkata: 'Ya Rabb kami, kami telah beriman, maka catatlah kami bersama orang-orang yang menjadi saksi.'" (QS. Al-Ma'idah: 83)

Doa orang-orang yang hatinya tersentuh oleh Al-Qur'an. Semoga nama kita tercatat bersama mereka 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #almaidah #iman #alquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (226, 214, 192), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 133", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Catatlah Kami", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Bersama Para Saksi", "serif", 96, ACC, weight=600), W / 2, 460)
    paste(im, text_img("رَبَّنَا آمَنَّا فَاكْتُبْنَا مَعَ الشَّاهِدِينَ", "amiri", 70, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
