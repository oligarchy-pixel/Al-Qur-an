"""35 · Doa ketika tertimpa musibah (HR. Muslim 918). Gaya: kintsugi — mangkuk retak yang disambung dengan emas."""
from common import *

NAME = "35_doa_ketika_musibah"
PAPER = (236, 228, 214); INK = (44, 36, 32); GOLD = (196, 146, 54); GOLDL = (240, 200, 110); GLAZE = (36, 48, 76)
PH = [("إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ", "Innaa lillaahi wa innaa ilaihi raaji‘uun", "Sesungguhnya kami milik Allah dan kepada-Nya kami kembali", 76),
      ("اللَّهُمَّ أْجُرْنِي فِي مُصِيبَتِي، وَأَخْلِفْ لِي خَيْرًا مِنْهَا", "Allaahumma’jurnii fii mushiibatii, wa akhlif lii khairan minhaa",
       "Ya Allah, berilah aku pahala dalam musibahku, dan gantilah untukku dengan yang lebih baik darinya", 66)]
T_CRACK = (4.6, 5.6)
SEQ, t1 = seq(["musibah1", "musibah2", "musibah1", "musibah2"], 7.4, 1.7)
T_GOLD = (SEQ[1][0], SEQ[1][1] + 1.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BX, BY, RX, RY = W / 2, 1010, 340, 92
BOT = BY + 330


def bowl_outline():
    pts = []
    for k in range(41):            # tepi depan (setengah elips bawah)
        a = math.pi * k / 40
        pts.append((BX + RX * math.cos(a), BY + RY * math.sin(a)))
    body = []
    for k in range(41):            # badan: dari kanan ke kiri lewat bawah
        u = k / 40
        a = math.pi * u
        x = BX + RX * math.cos(a) * (1 - 0.42 * math.sin(a) ** 0.8 * 0)  # tetap lebar
        y = BY + (BOT - BY) * math.sin(a) ** 0.9
        rx = RX * (1 - 0.55 * math.sin(a) ** 3)
        body.append((BX + rx * math.cos(a), y))
    return body


def gen_cracks(seed=35):
    rng = np.random.default_rng(seed)
    cr = []
    starts = [(-0.85, 0.15), (-0.3, 0.9), (0.25, 0.95), (0.7, 0.55), (0.05, 0.2)]
    for sx, sy in starts:
        x, y = BX + sx * RX, BY + sy * RY
        ang = math.pi / 2 + rng.uniform(-0.5, 0.5)
        pts = [(x, y)]
        for i in range(26):
            ang += rng.uniform(-0.45, 0.45)
            x += 13 * math.cos(ang); y += 13 * abs(math.sin(ang)) + 2
            pts.append((x, y))
            if rng.random() < 0.12:
                b = [(x, y)]; a2 = ang + rng.choice([-1, 1]) * rng.uniform(0.6, 1.1); bx, by = x, y
                for j in range(8):
                    a2 += rng.uniform(-0.3, 0.3); bx += 10 * math.cos(a2); by += 10 * abs(math.sin(a2)); b.append((bx, by))
                cr.append(b)
        cr.append(pts)
    return cr


CRACKS = gen_cracks()


def plen(p):
    return sum(math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]) for i in range(len(p) - 1))


def partial(p, u):
    if u >= 1: return p
    L = plen(p) * u; out = [p[0]]; acc = 0
    for i in range(len(p) - 1):
        s = math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1])
        if acc + s >= L:
            f = (L - acc) / max(s, 1e-6); out.append((p[i][0] + (p[i + 1][0] - p[i][0]) * f, p[i][1] + (p[i + 1][1] - p[i][1]) * f)); break
        out.append(p[i + 1]); acc += s
    return out


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 5, 2, seed=35); n2 = value_noise(W, H, 160, 3, seed=36)
    a = np.zeros((H, W, 4), np.float32)
    for ch in range(3): a[..., ch] = PAPER[ch] * (0.95 + 0.04 * n + 0.04 * n2)
    a[..., 3] = 255
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    S = 2
    # bayangan di bawah mangkuk
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse((BX - 260, BOT - 30, BX + 260, BOT + 40), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    shi = Image.new("RGBA", (W, H), (60, 40, 30, 0)); shi.putalpha(sh)
    bg.alpha_composite(shi)
    _c["bg"] = bg
    # mangkuk
    m = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(m)
    body = bowl_outline()
    d.polygon([(x * S, y * S) for x, y in body], fill=255)
    d.ellipse(((BX - RX) * S, (BY - RY) * S, (BX + RX) * S, (BY + RY) * S), fill=255)
    mask = m.resize((W, H), Image.LANCZOS)
    _c["mask"] = mask
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - BX) / RX
    light = np.clip(0.55 + 0.45 * (-nx * 0.6 + 0.4) - 0.3 * np.clip((yy - BY) / (BOT - BY), 0, 1), 0.15, 1.1)
    glz = value_noise(W, H, 30, 3, seed=37)
    col = np.zeros((H, W, 4), np.float32)
    for ch in range(3):
        col[..., ch] = GLAZE[ch] * (0.6 + 0.8 * light) * (0.92 + 0.16 * glz)
    # kilau spekular
    spec = np.exp(-(((xx - (BX - 170)) / 60) ** 2 + ((yy - (BY + 160)) / 120) ** 2))
    col[..., :3] += spec[..., None] * 120
    col[..., 3] = np.asarray(mask, np.float32)
    bowl = Image.fromarray(col.clip(0, 255).astype(np.uint8))
    # bagian dalam (elips atas)
    inner = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(inner)
    d.ellipse(((BX - RX + 14) * S, (BY - RY + 8) * S, (BX + RX - 14) * S, (BY + RY - 8) * S), fill=(22, 30, 50, 255))
    d.ellipse(((BX - RX) * S, (BY - RY) * S, (BX + RX) * S, (BY + RY) * S), outline=(150, 160, 190, 255), width=5 * S)
    d.ellipse(((BX - RX + 60) * S, (BY - RY + 10) * S, (BX + RX - 60) * S, (BY + RY + 40) * S), outline=(60, 74, 110, 120), width=3 * S)
    bowl.alpha_composite(inner.resize((W, H), Image.LANCZOS))
    # kaki mangkuk
    ft = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(ft)
    d.rounded_rectangle(((BX - 130) * S, (BOT - 14) * S, (BX + 130) * S, (BOT + 14) * S), 10 * S, fill=(30, 38, 60, 255))
    _c["foot"] = ft.resize((W, H), Image.LANCZOS)
    _c["bowl"] = bowl
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    cov = FLAGS["cover"]
    ck = 1.0 if cov else ease_out(lin(t, *T_CRACK))
    gk = 1.0 if cov else ease(lin(t, *T_GOLD))
    shake = 0 if cov else 7 * math.exp(-(t - T_CRACK[0]) * 5) * math.sin(t * 60) if t > T_CRACK[0] else 0
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lay.alpha_composite(A["foot"]); lay.alpha_composite(A["bowl"])
    S = 2
    if ck > 0:
        L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for p in CRACKS:
            q = partial(p, ck)
            if len(q) > 1: d.line([(x * S, y * S) for x, y in q], fill=(10, 12, 20, 255), width=4 * S, joint="curve")
        G = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); g = ImageDraw.Draw(G)
        if gk > 0:
            for p in CRACKS:
                q = partial(p, gk)
                if len(q) > 1:
                    g.line([(x * S, y * S) for x, y in q], fill=GOLD + (255,), width=7 * S, joint="curve")
                    g.line([(x * S, y * S) for x, y in q], fill=GOLDL + (255,), width=3 * S, joint="curve")
        L.alpha_composite(G)
        L = L.resize((W, H), Image.LANCZOS)
        al = np.minimum(np.asarray(L.getchannel("A")), np.asarray(A["mask"]))
        L.putalpha(Image.fromarray(al))
        lay.alpha_composite(L)
        if gk > 0:
            glow = L.filter(ImageFilter.GaussianBlur(14))
            ga = np.asarray(glow, np.float32).copy(); ga[..., :3] = GOLDL; ga[..., 3] *= 0.8 * gk
            lay.alpha_composite(Image.fromarray(ga.astype(np.uint8)))
    c.alpha_composite(lay, (int(shake), 0))
    # serbuk emas berkilau
    if gk > 0:
        d = ImageDraw.Draw(c, "RGBA")
        for i in range(36):
            ph = (i * 0.173 + t * 0.12) % 1.0
            x = BX + 380 * math.sin(i * 2.7) * (0.5 + 0.5 * ph)
            y = BY + 200 - ph * 600
            r = 2 + (i % 3)
            d.ellipse((x - r, y - r, x + r, y + r), fill=GOLDL + (int(200 * math.sin(math.pi * ph) * gk),))
    card_intro(c, t, 35, "Doa Ketika Musibah", "Diganti dengan yang lebih baik", INK, GOLD, y=420)
    if not cov:
        a = window(t, T_CRACK[0] - 0.2, SEQ[0][0] - 0.2, 0.4, 0.4)
        paste(c, text_img("Saat tertimpa musibah…", "serif", 66, INK, weight=600), W / 2, 420, a)
        show_seq(c, t, SEQ, PH + PH, 330, INK, GOLD, t1 + 0.1)
        paste(c, text_img("Ulangi bersama", "hand", 48, GOLD), W / 2, 200, window(t, SEQ[2][0] - 0.3, SEQ[3][1] + 0.4, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("…melainkan Allah", "serif", 62, INK, weight=600), W / 2, 330, a)
            paste(c, text_img("menggantinya dengan", "serif", 62, INK, weight=600), W / 2, 410, a)
            paste(c, text_img("yang lebih baik", "serif", 76, GOLD, weight=700), W / 2, 500, a)
    for kk in range(1):
        dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 200, W - 60, 1460), PAPER, 246)
    card_text(c, t, *T_FAD, "“Tidaklah seorang muslim ditimpa musibah lalu mengucapkan apa yang Allah perintahkan: Innaa lillaahi wa innaa ilaihi raaji‘uun, Allaahumma’jurnii fii mushiibatii wa akhlif lii khairan minhaa, melainkan Allah akan memberinya ganti yang lebih baik darinya.”",
              "HR. MUSLIM NO. 918", INK, GOLD, y=830, size=44)
    card_outro(c, t, *T_OUT, INK, GOLD, dy=-460)
    watermark(c, col=INK)
    return c


def audio():
    x = noise_bed(DUR, 100, 900, seed=351, lfo=0.05, depth=0.3) * 0.025
    s = np.zeros_like(x)
    rng = np.random.default_rng(35)
    m = int(0.5 * SR); u = np.arange(m) / SR
    from common import _fft_filter
    crk = _fft_filter(rng.standard_normal(m), 1200, 9000) * np.exp(-u / 0.05) + np.sin(2 * np.pi * 2400 * u) * np.exp(-u / 0.08) * 0.4
    crk /= np.abs(crk).max()
    place(s, np.stack([crk, crk], 1).astype(np.float32), T_CRACK[0], 0.4)
    for j in range(6):
        place(s, sfx("tick", j), T_CRACK[0] + 0.08 + j * 0.07, 0.15 * (1 - j / 7))
    m = int(4 * SR); u = np.arange(m) / SR
    bell = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((528, 1), (792, 0.5), (1056, 0.3), (1320, 0.15))) * np.exp(-u / 1.6)
    bell /= np.abs(bell).max()
    place(s, np.stack([bell, bell], 1).astype(np.float32), T_GOLD[0], 0.2)
    place(s, sfx("sparkle", 5), T_GOLD[0] + 1.5, 0.2)
    place(s, sfx("sparkle", 6), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Tertimpa Musibah 🤲
Seri Dzikir Harian #35

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}. {PH[1][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}."

✨ Keutamaan
Ummu Salamah radhiyallahu 'anha meriwayatkan, Rasulullah shallallahu 'alaihi wa sallam bersabda: "Tidaklah seorang muslim ditimpa musibah lalu mengucapkan apa yang Allah perintahkan: Innaa lillaahi wa innaa ilaihi raaji'uun, Allaahumma'jurnii fii mushiibatii wa akhlif lii khairan minhaa, melainkan Allah akan memberinya ganti yang lebih baik darinya." (HR. Muslim no. 918)

Seperti mangkuk yang disambung emas, luka yang dihadapi dengan sabar bisa menjadi sesuatu yang lebih indah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamusibah #innalillahi #sabar #ujianhidup #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 35", "sans", 32, GOLD, weight=700, track=7), W / 2, 170)
    paste(im, text_img("Doa Ketika Musibah", "serif", 98, INK, weight=600), W / 2, 290)
    paste(im, text_img("akan diganti dengan yang lebih baik", "sans", 40, GOLD, weight=600), W / 2, 400)
    paste(im, text_img("إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ", "amiri_b", 84, INK), W / 2, 1560)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
