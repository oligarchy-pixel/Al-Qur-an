"""22 · Tasbih Fatimah sebelum tidur: 33-33-34 (HR. Bukhari 3705, Muslim 2727). Gaya: mozaik 100 bintang segi delapan yang menyala."""
from common import *

NAME = "22_tasbih_fatimah"
CREAM = (244, 238, 224); BG = (14, 18, 22)
GROUPS = [
    ("subhanallah", "سُبْحَانَ اللهِ", "Subhaanallaah", "Mahasuci Allah", 33, (70, 200, 160)),
    ("alhamdulillah", "الْحَمْدُ لِلَّهِ", "Alhamdulillaah", "Segala puji bagi Allah", 33, (236, 192, 98)),
    ("allahuakbar", "اللهُ أَكْبَرُ", "Allaahu akbar", "Allah Mahabesar", 34, (240, 130, 120)),
]
GAP, PAUSE = 0.52, 1.6
EV = []           # (mulai, nama, grup, indeks dalam grup, indeks global)
t = 5.2; g_i = 0
for gi, (clip, ar, la, me, n, col) in enumerate(GROUPS):
    for j in range(n):
        EV.append((t, clip, gi, j, len(EV))); t += voice_len(clip) + GAP
    t += PAUSE
TE = t
T_FAD = (TE + 0.2, TE + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GX0, GY0, SP = W / 2 - 4.5 * 92, 660, 92
GOLD = (236, 192, 98)


def lit_count(t):
    if FLAGS["cover"]: return 100
    k = 0
    for e in EV:
        if t >= e[0]: k = e[4] + 1
        else: break
    return k


def star_mask(r, S=4, inner=0.0):
    s = int(r * 2 * S)
    m = Image.new("L", (s, s), 0); d = ImageDraw.Draw(m)
    c = s / 2
    for rot in (0, math.pi / 4):
        pts = [(c + r * S * math.cos(rot + k * math.pi / 2 + math.pi / 4), c + r * S * math.sin(rot + k * math.pi / 2 + math.pi / 4)) for k in range(4)]
        d.polygon(pts, fill=255)
    if inner:
        d.ellipse((c - inner * S, c - inner * S, c + inner * S, c + inner * S), fill=0)
    return m.resize((int(r * 2), int(r * 2)), Image.LANCZOS)


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 14, 18)), (0.5, (18, 24, 30)), (1, (8, 10, 14))])
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(-20, 40):        # kisi diagonal halus
        d.line([(i * 60, 0), (i * 60 + H, H)], fill=(255, 255, 255, 255), width=1)
        d.line([(i * 60, 0), (i * 60 - H, H)], fill=(255, 255, 255, 255), width=1)
    bg.alpha_composite(fade(lay, 0.025))
    # bingkai panel mozaik
    pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(pnl)
    x0, y0 = GX0 - 66, GY0 - 66; x1, y1 = GX0 + 9 * SP + 66, GY0 + 9 * SP + 66
    d.rounded_rectangle((x0, y0, x1, y1), 30, fill=(22, 28, 34, 255), outline=(236, 192, 98, 90), width=2)
    d.rounded_rectangle((x0 + 14, y0 + 14, x1 - 14, y1 - 14), 22, outline=(236, 192, 98, 40), width=1)
    bg.alpha_composite(pnl)
    _c["bg"] = bg
    off = star_mask(34); on = star_mask(36); hole = star_mask(36, inner=10)
    _c["off"] = Image.new("RGBA", off.size, (60, 70, 78, 0)); _c["off"].putalpha(off.point(lambda v: int(v * 0.55)))
    inner = star_mask(26)
    _c["offin"] = Image.new("RGBA", inner.size, (18, 24, 30, 0)); _c["offin"].putalpha(inner)
    for gi, g in enumerate(GROUPS):
        col = g[5]
        st = Image.new("RGBA", on.size, col + (0,)); st.putalpha(on)
        hm = star_mask(14); hi = Image.new("RGBA", hm.size, mix(col, (255, 255, 255), 0.55) + (0,)); hi.putalpha(hm)
        st.alpha_composite(hi, ((st.width - hi.width) // 2, (st.height - hi.height) // 2))
        _c[f"on{gi}"] = st
        _c[f"glow{gi}"] = radial_glow(70, col + (110,), 2.0)
    return _c


def pos(i):
    r, c = divmod(i, 10)
    return GX0 + c * SP, GY0 + r * SP


def frame(t):
    A = assets()
    c = A["bg"].copy()
    n = lit_count(t)
    for i in range(100):
        x, y = pos(i)
        if i < n:
            gi = 0 if i < 33 else 1 if i < 66 else 2
            t_on = EV[i][0] if not FLAGS["cover"] else -9
            u = t - t_on
            sc = 1 + 0.35 * math.exp(-u * 6) * math.cos(u * 14) if u < 1.2 else 1
            paste(c, A[f"glow{gi}"], x, y, 0.55 + 0.45 * math.exp(-u * 2.5))
            paste(c, A[f"on{gi}"], x, y, 1, sc)
        else:
            paste(c, A["off"], x, y)
            paste(c, A["offin"], x, y)
    # gelombang cahaya saat grup selesai
    for gi, gend in ((0, 33), (1, 66), (2, 100)):
        if FLAGS["cover"]: break
        te = EV[gend - 1][0]
        u = (t - te) / 1.8
        if 0 < u < 1:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            rr = 80 + u * 700; cx, cy = W / 2, GY0 + 4.5 * SP
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=GROUPS[gi][5] + (int(160 * (1 - u)),), width=4)
            c.alpha_composite(lay)

    card_intro(c, t, 22, "Tasbih Fatimah", "33 · 33 · 34 — lebih baik dari seorang pembantu", CREAM, GOLD, y=300)
    if not FLAGS["cover"] and t > 4.4 and t < TE + 0.3:
        cur = max(0, n - 1) if n else 0
        gi = EV[cur][2] if n else 0
        # transisi teks per grup
        for gj, g in enumerate(GROUPS):
            first = EV[[e[2] for e in EV].index(gj)][0]
            last = EV[[e[2] for e in EV].index(gj) + g[4] - 1][0] + voice_len(g[0]) + GAP
            a = window(t, first - 0.8, last + PAUSE * 0.6, 0.5, 0.5)
            if a <= 0: continue
            paste(c, text_img(g[1], "amiri_b", 120, g[5], shadow=4), W / 2, 270, a)
            paste(c, text_img(g[2], "serif", 46, CREAM, weight=700), W / 2, 410, a)
            paste(c, text_img(g[3], "sans", 30, CREAM, weight=400), W / 2, 465, a * 0.8)
            k = sum(1 for e in EV if e[2] == gj and t >= e[0])
            paste(c, text_img(f"{k}", "sans", 120, g[5], weight=700), W / 2 - 40, 1660, a, anchor="r")
            paste(c, text_img(f"/ {g[4]}", "sans", 56, CREAM, weight=500), W / 2 - 20, 1680, a * 0.8, anchor="l")
        paste(c, text_img(f"TOTAL  {n} / 100", "sans", 28, GOLD, weight=600, track=6), W / 2, 1770, 0.9)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 240, W - 60, 1640), BG, 225)
    card_text(c, t, *T_FAD, "“Maukah aku tunjukkan kepada kalian berdua sesuatu yang lebih baik daripada apa yang kalian minta? Apabila kalian hendak tidur, bertakbirlah 34 kali, bertasbihlah 33 kali, dan bertahmidlah 33 kali. Itu lebih baik bagi kalian berdua daripada seorang pembantu.”",
              "HR. BUKHARI NO. 3705 · MUSLIM NO. 2727", CREAM, GOLD, y=960, size=44, says="Rasulullah shallallahu ‘alaihi wa sallam bersabda kepada Ali dan Fatimah:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-560)
    watermark(c)
    return c


def chime(f, seed):
    m = int(0.9 * SR); u = np.arange(m) / SR
    x = (np.sin(2 * np.pi * f * u) + 0.4 * np.sin(2 * np.pi * f * 2.01 * u) + 0.15 * np.sin(2 * np.pi * f * 3.02 * u)) * env_exp(m, 0.002, 0.28)
    x /= np.abs(x).max()
    return np.stack([x, x], 1).astype(np.float32)


def audio():
    x = noise_bed(DUR, 100, 600, seed=221, lfo=0.05, depth=0.3) * 0.035 + noise_bed(DUR, 3000, 8000, seed=222, lfo=0.1) * 0.006
    s = np.zeros_like(x)
    scale = [523.3, 587.3, 659.3, 784.0, 880.0]
    for st, clip, gi, j, k in EV:
        place(s, chime(scale[(j + gi * 2) % 5] * (1, 0.75, 1.5)[gi] ** 0 * (1.0 if gi != 1 else 0.89), k), st + voice_len(clip) + 0.05, 0.10, pan=(k % 10 - 4.5) / 9)
    for gend in (33, 66, 100):
        place(s, sfx("sparkle", gend), EV[gend - 1][0] + 1.0, 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(e[0], e[1]) for e in EV]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.9)))


CAPTION = f"""
Tasbih Fatimah — Dzikir Sebelum Tidur ✨
Seri Dzikir Harian #22

سُبْحَانَ اللهِ ×33
الْحَمْدُ لِلَّهِ ×33
اللهُ أَكْبَرُ ×34

Subhaanallaah (33×), Alhamdulillaah (33×), Allaahu akbar (34×)

✨ Keutamaan
Ketika Fatimah radhiyallahu 'anha meminta seorang pembantu, Rasulullah shallallahu 'alaihi wa sallam bersabda kepada Ali dan Fatimah: "Maukah aku tunjukkan kepada kalian berdua sesuatu yang lebih baik daripada apa yang kalian minta? Apabila kalian hendak tidur, bertakbirlah 34 kali, bertasbihlah 33 kali, dan bertahmidlah 33 kali. Itu lebih baik bagi kalian berdua daripada seorang pembantu." (HR. Bukhari no. 3705, Muslim no. 2727)

Lelah seharian? Inilah "penguat" yang diajarkan Rasulullah untuk putri tercintanya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tasbihfatimah #dzikirsebelumtidur #subhanallah #alhamdulillah #allahuakbar #dzikir #dzikirharian #amalanharian #sunnah #reelsislami
"""


def cover(im):
    a = np.zeros((620, W, 4), np.uint8); a[..., :3] = BG
    a[..., 3] = np.linspace(250, 0, 620)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 22", "sans", 32, GOLD, weight=700, track=7), W / 2, 130)
    paste(im, text_img("Tasbih Fatimah", "serif", 116, CREAM, weight=600, shadow=6), W / 2, 260)
    paste(im, text_img("33 · 33 · 34 sebelum tidur", "sans", 44, GOLD, weight=600), W / 2, 380)
    paste(im, text_img("lebih baik dari seorang pembantu", "serif", 50, CREAM, weight=500), W / 2, 1660)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.6, cover, DUR)
