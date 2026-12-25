"""159 · Doa melepas orang bepergian "Astaudi'ullaaha diinaka wa amaanataka wa khawaatiima 'amalik" (HR. Abu Dawud 2600, Tirmidzi 3443). Gaya: papan keberangkatan split-flap — huruf-huruf berputar klak-klak lalu berhenti; status setiap perjalanan berubah menjadi "DITITIPKAN KEPADA ALLAH"."""
from common import *

NAME = "159_doa_melepas_musafir_astaudiullaaha_diinaka"
INK = (250, 246, 230); ACC = (255, 196, 40); BG = (14, 16, 20)
PH = [("أَسْتَوْدِعُ اللَّهَ دِينَكَ وَأَمَانَتَكَ", "Astaudi‘ullaaha diinaka wa amaanataka", "Aku titipkan kepada Allah agamamu dan amanahmu", 96),
      ("وَخَوَاتِيمَ عَمَلِكَ", "wa khawaatiima ‘amalik", "serta akhir dari amal-amalmu", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
ROWS = [("06:15", "MADINAH"), ("07:40", "MAKKAH"), ("09:05", "KAIRO"), ("10:30", "ISTANBUL"), ("12:20", "JAKARTA"), ("14:45", "KUALA LUMPUR")]
CW, CH, GAP = 40, 64, 4
BX, BY = 46, 860
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-"


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (24, 26, 32)), (1, (10, 11, 14))])
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((BX - 20, BY - 110, W - BX + 20, BY + 6 * 150 + 40), 20, fill=(28, 30, 34), outline=(60, 62, 70), width=4)
    d.text((BX + 8, BY - 82), "KEBERANGKATAN", font=font("sans", 38, 800), fill=ACC)
    d.text((W - BX - 8, BY - 74), "DEPARTURES", font=font("sans", 26, 600), fill=(150, 150, 160), anchor="ra")
    d.line([(BX, BY - 24), (W - BX, BY - 24)], fill=(70, 72, 80), width=2)
    _c["bg"] = bg
    _c["f"] = font("mono", 46)
    _c["fs"] = font("mono", 30)
    return _c


def settle_time(k):
    if FLAGS["cover"]: return -1e9
    s, e, _ = SEQ[k]
    return s + 0.6


def cell(d, x, y, ch, flip, f, col=(250, 246, 230), w=CW, h=CH):
    d.rounded_rectangle((x, y, x + w, y + h), 5, fill=(22, 22, 24))
    d.text((x + w / 2, y + h / 2 + 2), ch, font=f, fill=col, anchor="mm")
    d.line([(x, y + h / 2), (x + w, y + h / 2)], fill=(6, 6, 8), width=2)
    if flip > 0:
        fh = int(h / 2 * flip)
        d.rectangle((x, y + h / 2 - fh, x + w, y + h / 2), fill=(36, 36, 40))


def flap_text(d, x, y, target, t0, t, f, n, col, seed):
    rng = np.random.default_rng(seed)
    for i in range(n):
        tg = target[i] if i < len(target) else " "
        st = t0 + i * 0.05 + rng.uniform(0, 0.4)
        if t >= st + 0.0 or t0 < -1e8:
            ch, fl = tg, 0
        elif t >= t0 - 0.2:
            ph = (t - t0 + 0.2) * 22 + rng.uniform(0, 10)
            ch = CHARS[int(ph) % len(CHARS)]; fl = (ph % 1)
        else:
            ch, fl = None, 0
        if ch is None: continue
        cell(d, x + i * (CW + GAP), y, ch, fl, f, col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    done = 0
    for k, (tm, dest) in enumerate(ROWS):
        y = BY + k * 150
        d.text((BX + 4, y + 2), tm, font=A["fs"], fill=(200, 200, 210))
        flap_text(d, BX + 120, y - 10, dest, -1e9, t, A["f"], 12, INK, 0)
        st = settle_time(k)
        ok = t >= st + 0.9 or cov
        status = "DITITIPKAN KEPADA ALLAH" if t >= st - 0.2 or cov else "MENUNGGU"
        col = ACC if ok else (230, 120, 90)
        # status kecil di baris bawah
        sx, sy = BX + 120, y + 64
        if t >= st - 0.2 or cov:
            rng = np.random.default_rng(k)
            for i, ch in enumerate(status):
                s2 = st + i * 0.035 + rng.uniform(0, 0.25); off = rng.uniform(0, 38)
                if t >= s2 or cov: cc = ch; fl = 0
                else:
                    ph = (t - st + 0.2) * 24 + off; cc = CHARS[int(ph) % len(CHARS)]; fl = ph % 1
                cell(d, sx + i * 34, sy, cc, fl, font("mono", 30), col, 30, 44)
            if ok: done += 1
        else:
            for i, ch in enumerate("MENUNGGU"):
                cell(d, sx + i * 34, sy, ch, 0, font("mono", 30), (230, 120, 90), 30, 44)
        if ok:
            d.ellipse((W - BX - 36, y + 8, W - BX - 10, y + 34), fill=(90, 220, 120))
        else:
            d.ellipse((W - BX - 36, y + 8, W - BX - 10, y + 34), fill=(80, 40, 36))
    card_intro(c, t, 159, "Kutitipkan Engkau\nkepada Allah", "Doa melepas musafir · HR. Abu Dawud", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat mengantar orang tercinta pergi,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("titipkan ia kepada Penjaga terbaik…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Titipan kepada Allah", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tak akan pernah hilang", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (16, 18, 22), 246)
    card_text(c, t, *T_FAD, "Dari Ibnu ‘Umar radhiyallahu ‘anhuma, apabila Rasulullah shallallahu ‘alaihi wa sallam melepas seseorang yang hendak bepergian, beliau memegang tangannya dan tidak melepaskannya hingga orang itu yang melepaskan, lalu beliau mengucapkan: “Astaudi‘ullaaha diinaka wa amaanataka wa khawaatiima ‘amalik.”",
              "HR. ABU DAWUD NO. 2600, AT-TIRMIDZI NO. 3443", INK, ACC, y=920, size=44, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1591, lfo=0.05, depth=0.3) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (164.8, 0.3), (220, 0.15), (277.2, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1592)
    for k in range(6):
        st = settle_time(k)
        for j in range(26):
            place(s, sfx("tick", 1600 + k * 30 + j), st - 0.2 + j * 0.04 + rng.uniform(0, 0.02), 0.05, rng.uniform(-0.6, 0.6))
        place(s, sfx("bead", 1800 + k), st + 1.0, 0.1)
    place(s, sfx("sparkle", 1810), SEQ[-1][1], 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Melepas Orang yang Bepergian ✈️
Seri Dzikir Harian #159

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}."

📖 Dalil
Dari Ibnu 'Umar radhiyallahu 'anhuma, Rasulullah shallallahu 'alaihi wa sallam apabila melepas seseorang yang hendak bepergian, beliau memegang tangannya lalu membaca doa ini. (HR. Abu Dawud no. 2600, At-Tirmidzi no. 3443)

Saat mengantar keluarga, sahabat, atau jamaah haji dan umrah, titipkan mereka kepada Allah. Titipan kepada-Nya tak akan pernah hilang 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasafar #doamusafir #astaudiullah #doaharian #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 159", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Kutitipkan Engkau", "serif", 108, INK, weight=600), W / 2, 340)
    paste(im, text_img("kepada Allah", "serif", 118, ACC, weight=600), W / 2, 460)
    paste(im, text_img("astaudi‘ullaaha diinaka wa amaanataka", "hand", 50, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
