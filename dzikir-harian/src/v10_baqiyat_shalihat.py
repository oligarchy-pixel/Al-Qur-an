"""10 · Al-Baqiyat ash-Shalihat (HR. Muslim 2137 & 2695). Gaya: tipografi kinetik blok warna."""
from common import *

NAME = "10_empat_kalimat_dicintai_allah"
WHITE = (250, 248, 242); BLACK = (20, 20, 24)
PH = [("سُبْحَانَ اللهِ", "SUBHANALLAH", "Mahasuci Allah", (24, 110, 80)),
      ("الْحَمْدُ لِلَّهِ", "ALHAMDULILLAH", "Segala puji bagi Allah", (236, 128, 40)),
      ("لَا إِلَٰهَ إِلَّا اللهُ", "LAA ILAAHA ILLALLAH", "Tiada tuhan selain Allah", (28, 44, 110)),
      ("اللهُ أَكْبَرُ", "ALLAHU AKBAR", "Allah Mahabesar", (176, 38, 52))]
T0, P, R = 3.2, 1.85, 10
NP = 4 * R
TE = T0 + NP * P
T_GRID = (TE, TE + 4.2)
T_FAD = (T_GRID[1] + 0.2, T_GRID[1] + 7.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4


def circle_mask(r):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=255); return m


def deco(c, idx, u, col, t):
    """bentuk geometris tebal yang bergerak berbeda untuk tiap kalimat"""
    d = ImageDraw.Draw(c, "RGBA")
    lt = mix(col, (255, 255, 255), 0.18) + (255,)
    if idx == 0:   # cincin berputar
        a = t * 90
        d.arc((W / 2 - 470, H / 2 - 470, W / 2 + 470, H / 2 + 470), a, a + 250, fill=lt, width=46)
    elif idx == 1:  # batang naik
        for i in range(6):
            h = 300 + 160 * math.sin(i * 1.3 + t * 4)
            x = 90 + i * 180
            d.rectangle((x, H - h, x + 90, H), fill=lt)
    elif idx == 2:  # garis diagonal bergeser
        off = (t * 300) % 160
        for i in range(-12, 16):
            x = i * 160 + off
            d.line([(x, 0), (x + 700, H)], fill=lt, width=26)
    else:          # persegi berputar
        sq = Image.new("RGBA", (760, 760), (0, 0, 0, 0)); ImageDraw.Draw(sq).rectangle((60, 60, 700, 700), outline=lt, width=50)
        paste(c, sq.rotate(t * 70 % 360, resample=Image.BICUBIC), W / 2, H / 2)


def phrase_card(idx, t, k_local):
    ar, la, me, col = PH[idx]
    c = Image.new("RGBA", (W, H), col + (255,))
    deco(c, idx, k_local, col, t)
    s = 1 + 0.35 * (1 - back_out(lin(k_local, 0, 0.35), 2.0))
    paste(c, text_img(ar, "kufi", 170, WHITE, weight=700), W / 2, H / 2 - 120, 1, s)
    paste(c, text_img(la, "sans", 64 if len(la) < 14 else 50, WHITE, weight=800, track=4), W / 2, H / 2 + 110, ease(lin(k_local, 0.1, 0.4)))
    paste(c, text_img(me, "sans", 32, WHITE, weight=500), W / 2, H / 2 + 185, ease(lin(k_local, 0.2, 0.5)) * 0.9)
    return c


def frame(t):
    c = Image.new("RGBA", (W, H), WHITE + (255,))
    if t < T0:   # intro tipografis
        a = ease(lin(t, 0.15, 0.6)) * (1 - ease(lin(t, T0 - 0.3, T0)))
        paste(c, text_img("DZIKIR HARIAN · 10/10", "sans", 30, (150, 150, 150), weight=700, track=7), W / 2, 640, a)
        paste(c, text_img("4", "sans", 400, BLACK, weight=900), W / 2, 880, a, 0.9 + 0.1 * back_out(lin(t, 0.1, 0.7)))
        paste(c, text_img("KALIMAT", "sans", 110, BLACK, weight=900, track=10), W / 2, 1120, ease(lin(t, 0.4, 0.9)) * a)
        paste(c, text_img("yang paling dicintai Allah", "serif", 64, BLACK, weight=600), W / 2, 1230, ease(lin(t, 0.7, 1.2)) * a)
        sq = 70
        d = ImageDraw.Draw(c)
        for i in range(4):
            f = ease(lin(t, 0.9 + i * 0.12, 1.2 + i * 0.12)) * a
            x = W / 2 + (i - 1.5) * 100
            if f > 0: d.rectangle((x - sq / 2 * f, 1370 - sq / 2 * f, x + sq / 2 * f, 1370 + sq / 2 * f), fill=PH[i][3] + (255,))
    elif t < TE:
        k = (t - T0) / P
        j = int(k); idx = j % 4; kl = k - j
        cur = phrase_card(idx, t, kl)
        if j > 0 and kl < 0.3:   # wipe lingkaran dari kalimat sebelumnya
            prev = phrase_card((j - 1) % 4, t, 1.0)
            r = ease_out(kl / 0.3) * 1150
            prev.paste(cur, (0, 0), circle_mask(r))
            cur = prev
        c = cur
        if not FLAGS["cover"]:
            rnd = j // 4 + 1
            paste(c, text_img(f"PUTARAN {rnd}/{R}", "sans", 28, WHITE, weight=700, track=6), W / 2, 1560, 0.9)
            d = ImageDraw.Draw(c, "RGBA")
            for i in range(R):
                x = W / 2 + (i - 4.5) * 46
                on = i < rnd - 1 or (i == rnd - 1 and idx == 3)
                d.rectangle((x - 16, 1610, x + 16, 1620), fill=(255, 255, 255, 230 if on else 70))
    else:
        tg = t - TE
        if t < T_GRID[1] + 0.4:   # grid 2x2 semua kalimat
            for i in range(4):
                ar, la, me, col = PH[i]
                f = ease_out(lin(tg, i * 0.12, 0.5 + i * 0.12))
                x0, y0 = (i % 2) * W // 2, (i // 2) * H // 2
                tile = Image.new("RGBA", (W // 2, H // 2), col + (255,))
                paste(tile, text_img(ar, "kufi", 86, WHITE, weight=700), W / 4, H / 4 - 30)
                paste(tile, text_img(la, "sans", 26 if len(la) > 13 else 30, WHITE, weight=800, track=3), W / 4, H / 4 + 70)
                c.alpha_composite(fade(tile, f), (x0, int(y0 + (1 - f) * 80)))
            ga = ease(lin(tg, 0.9, 1.4)) * (1 - ease(lin(t, T_GRID[1] - 0.3, T_GRID[1] + 0.3)))
            if ga > 0:
                pill = Image.new("RGBA", (860, 150), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle((0, 0, 859, 149), 75, fill=WHITE + (255,))
                paste(c, pill, W / 2, H / 2, ga)
                paste(c, text_img("Lebih dicintai dari dunia seisinya", "serif", 50, BLACK, weight=700), W / 2, H / 2, ga)
            if t > T_GRID[1] - 0.3:
                c = Image.blend(c, Image.new("RGBA", (W, H), WHITE + (255,)), ease(lin(t, T_GRID[1] - 0.3, T_GRID[1] + 0.3)))
    card_text(c, t, *T_FAD, "“Sungguh, aku mengucapkan subhanallah, walhamdulillah, wa laa ilaaha illallah, wallahu akbar lebih aku cintai daripada segala sesuatu yang matahari terbit padanya.”",
              "HR. MUSLIM NO. 2695", BLACK, PH[3][3], y=900, size=54)
    if window(t, *T_FAD, 0.7, 0.6) > 0:
        d = ImageDraw.Draw(c, "RGBA"); a = window(t, *T_FAD, 0.7, 0.6)
        for i in range(4):
            x = W / 2 + (i - 1.5) * 70
            d.rectangle((x - 22, 1360, x + 22, 1404), fill=PH[i][3] + (int(255 * a),))
    card_outro(c, t, *T_OUT, BLACK, PH[1][3])
    watermark(c, col=(255, 255, 255) if T0 <= t < T_GRID[1] else (120, 120, 120))
    return c


def audio():
    x = noise_bed(DUR, 60, 300, seed=61, lfo=0.05) * 0.03
    s = np.zeros_like(x)
    for j in range(NP):
        tt = T0 + j * P
        place(s, sfx("thump"), tt, 0.5 if j % 4 == 0 else 0.35)
        place(s, sfx("whoosh", j)[: int(0.3 * SR)] * np.linspace(1, 0, int(0.3 * SR))[:, None], tt - 0.02, 0.12)
        place(s, sfx("tick"), tt + 0.02, 0.15)
    for i in range(4):
        place(s, sfx("pop"), TE + i * 0.12, 0.3)
    place(s, sfx("sparkle"), TE + 0.9, 0.3)
    for i in range(4):
        place(s, sfx("pop"), 0.9 + i * 0.12, 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.15)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 0.8, 0.12), np.zeros_like(x), [(T0 + j * P + 0.18, ['subhanallah', 'alhamdulillah', 'lailahaillallah', 'allahuakbar'][j % 4]) for j in range(NP)])))


CAPTION = f"""
4 Kalimat yang Paling Dicintai Allah 🟩🟧🟦🟥
Seri Dzikir Harian #10

سُبْحَانَ اللهِ، وَالْحَمْدُ لِلَّهِ، وَلَا إِلَٰهَ إِلَّا اللهُ، وَاللهُ أَكْبَرُ
Subhaanallaah, walhamdulillaah, wa laa ilaaha illallaah, wallaahu akbar
Artinya: "Mahasuci Allah, segala puji bagi Allah, tiada tuhan selain Allah, dan Allah Mahabesar."

✨ Keutamaan
• Rasulullah shallallahu 'alaihi wa sallam bersabda: "Kalimat yang paling dicintai Allah ada empat: subhanallah, alhamdulillah, laa ilaaha illallah, dan Allahu akbar. Tidak masalah engkau mulai dari mana saja." (HR. Muslim no. 2137)
• Beliau shallallahu 'alaihi wa sallam juga bersabda: "Sungguh, aku mengucapkan subhanallah, walhamdulillah, wa laa ilaaha illallah, wallahu akbar lebih aku cintai daripada segala sesuatu yang matahari terbit padanya." (HR. Muslim no. 2695)

Di video ini kita ulang 10 putaran — lanjutkan sebanyak yang kamu mampu 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#albaqiyatusshalihat #subhanallah #alhamdulillah #laailahaillallah #allahuakbar #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #pengingatdiri
"""


def cover_frame_fn(t):
    return frame(TE + 2.0)


def cover(im):
    d = ImageDraw.Draw(im, "RGBA")
    band = Image.new("RGBA", (W, 520), WHITE + (250,))
    paste(im, band, W / 2, H / 2)
    paste(im, text_img("DZIKIR HARIAN · 10", "sans", 30, (140, 140, 140), weight=700, track=7), W / 2, H / 2 - 200)
    paste(im, text_img("4 KALIMAT", "sans", 140, BLACK, weight=900, track=4), W / 2, H / 2 - 60)
    paste(im, text_img("yang paling dicintai Allah", "serif", 70, BLACK, weight=700), W / 2, H / 2 + 80)
    for i in range(4):
        x = W / 2 + (i - 1.5) * 80
        d.rectangle((x - 26, H / 2 + 170, x + 26, H / 2 + 222), fill=PH[i][3] + (255,))


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE + 0.8, cover, DUR)
