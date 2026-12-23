"""78 · Rabbanaa taqabbal minnaa — doa Nabi Ibrahim & Ismail saat meninggikan fondasi Baitullah (QS. Al-Baqarah: 127). Gaya: susunan balok batu, lanskap lembah gurun."""
from common import *

NAME = "78_rabbana_taqabbal_minna"
INK = (60, 40, 30); ACC = (176, 96, 40); SKY = (246, 226, 196)
PH = [("رَبَّنَا تَقَبَّلْ مِنَّا", "Rabbanaa taqabbal minnaa", "Ya Rabb kami, terimalah (amal) dari kami", 118),
      ("إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ", "innaka antas samii‘ul ‘aliim", "Sungguh Engkaulah Yang Maha Mendengar, Maha Mengetahui", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.8) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BX0, BY = 160, 1640  # kiri bawah dinding
BW, BH = 110, 70
ROWS, COLS = 8, 7


def blocks():
    out = []
    rng = np.random.default_rng(781)
    for r in range(ROWS):
        off = (BW / 2) if r % 2 else 0
        n = COLS if r % 2 == 0 else COLS - 1
        for c in range(n):
            x = BX0 + off + c * BW; y = BY - (r + 1) * BH
            tone = rng.uniform(0.85, 1.08)
            out.append((x, y, tone, r))
    return out


BL = blocks()


def placed(t):
    if FLAGS["cover"]: return len(BL)
    s0, e1 = SEQ[0][0] - 0.2, SEQ[-1][1] + 0.4
    return clamp((t - s0) / (e1 - s0)) * len(BL)


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    sky = np.array((200, 210, 230)) * (1 - g) + np.array(SKY) * g
    im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    # gunung batu lembah (latar)
    for k, (yb, col) in enumerate(((1250, (190, 150, 120)), (1380, (170, 128, 98)))):
        pts = [(0, yb)]
        rng = np.random.default_rng(782 + k)
        x = 0
        while x < W:
            x += rng.uniform(60, 140); pts.append((x, yb - rng.uniform(80, 260)))
        pts += [(W, yb), (W, H), (0, H)]
        d.polygon(pts, fill=col)
    d.rectangle((0, BY, W, H), fill=(214, 180, 136))
    for _ in range(60):
        x, y = np.random.uniform(0, W), np.random.uniform(BY + 10, H)
        d.ellipse((x - 3, y - 2, x + 3, y + 2), fill=(190, 156, 116))
    _c["bg"] = im
    # tekstur batu satu balok
    n = value_noise(BW, BH, 6, 3, 783)
    stone = np.array((176, 160, 140), np.float32)[None, None] * (0.85 + 0.3 * n[..., None])
    st = Image.fromarray(stone.clip(0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (BW, BH), 0); ImageDraw.Draw(m).rounded_rectangle((2, 2, BW - 3, BH - 3), 8, fill=255)
    st.putalpha(m)
    dd = ImageDraw.Draw(st)
    dd.line([(6, 6), (BW - 8, 6)], fill=(220, 206, 186, 200), width=3)
    dd.line([(6, BH - 6), (BW - 8, BH - 6)], fill=(110, 96, 80, 200), width=3)
    _c["stone"] = st
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    n = placed(t)
    for i, (x, y, tone, r) in enumerate(BL):
        k = clamp(n - i)
        if k <= 0: break
        e = back_out(k) if k < 1 else 1
        yy = y - (1 - min(1, k * 1.3)) * 260
        st = A["stone"]
        if abs(tone - 1) > 0.01:
            st = Image.eval(st, lambda v, tn=tone: int(min(255, v * tn)))
            st.putalpha(A["stone"].getchannel("A"))
        c.alpha_composite(st, (int(x), int(yy)))
        if 0.6 < k < 1:
            paste(c, radial_glow(70, (255, 240, 200, int(160 * (1 - k) / 0.4)), 1.2), x + BW / 2, y + BH, 1)
    # cahaya diterima (setelah selesai)
    done = 1.0 if cov else ease(lin(t, SEQ[-1][1] + 0.4, SEQ[-1][1] + 2.4))
    if done > 0:
        top = BY - ROWS * BH
        paste(c, radial_glow(520, (255, 230, 160, int(110 * done)), 1.6), BX0 + COLS * BW / 2, top + 40, 1)
        d = ImageDraw.Draw(c, "RGBA")
        for j in range(10):
            a = -math.pi / 2 + (j - 4.5) * 0.18
            L = 300 + 60 * math.sin(t * 2 + j)
            ox, oy = BX0 + COLS * BW / 2, top - 10
            d.line([(ox, oy), (ox + math.cos(a) * L, oy + math.sin(a) * L)], fill=(255, 236, 180, int(90 * done)), width=5)
    card_intro(c, t, 78, "Rabbanaa Taqabbal Minnaa", "Doa Nabi Ibrahim & Ismail", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sambil menyusun batu demi batu,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mereka berharap amalnya diterima…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bukan banyaknya amal,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tetapi diterimanya amal", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 242, 228), 250)
    card_text(c, t, *T_FAD, "“Dan (ingatlah) ketika Ibrahim meninggikan fondasi Baitullah bersama Ismail (seraya berdoa): Ya Rabb kami, terimalah (amal) dari kami. Sungguh Engkaulah Yang Maha Mendengar, Maha Mengetahui.”",
              "QS. AL-BAQARAH: 127", INK, ACC, y=880, size=48, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 1000, seed=781, lfo=0.1, depth=0.5) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (164.8, 0.3), (196, 0.3), (261.6, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    N = len(BL); s0, e1 = SEQ[0][0] - 0.2, SEQ[-1][1] + 0.4
    for i in range(N):
        tt = s0 + (i + 0.77) / N * (e1 - s0)
        place(s, sfx("thump", 7800 + i), tt, 0.08, pan=-0.4 + 0.8 * (BL[i][0] - BX0) / (COLS * BW))
    place(s, sfx("sparkle", 789), e1 + 0.5, 0.24)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaa Taqabbal Minnaa — Doa Agar Amal Diterima 🧱
Seri Dzikir Harian #78

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}."

📖 Dalil
"Dan (ingatlah) ketika Ibrahim meninggikan fondasi Baitullah bersama Ismail (seraya berdoa): Ya Rabb kami, terimalah (amal) dari kami. Sungguh Engkaulah Yang Maha Mendengar, Maha Mengetahui." (QS. Al-Baqarah: 127)

Dua nabi membangun rumah Allah, namun tetap khawatir amalnya tidak diterima. Baca setiap selesai beramal 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#rabbanataqabbalminna #doaamaliterima #nabiibrahim #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 78", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Rabbanaa", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Taqabbal Minnaa", "serif", 112, INK, weight=600), W / 2, 460)
    paste(im, text_img("doa agar amal diterima", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
