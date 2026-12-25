"""158 · Doa pemuda beriman dalam kisah Ashabul Ukhdud "Allaahummakfiniihim bimaa syi'ta" (HR. Muslim no. 3005). Gaya: layar radar/sonar — sapuan hijau berputar, titik-titik ancaman merah muncul lalu lenyap satu per satu setiap doa dipanjatkan."""
from common import *

NAME = "158_allaahummakfiniihim_bimaa_syita"
INK = (220, 255, 230); ACC = (90, 240, 150); BG = (4, 14, 10)
PH = [("اللَّهُمَّ اكْفِنِيهِمْ بِمَا شِئْتَ", "Allaahummakfiniihim bimaa syi’ta", "Ya Allah, lindungilah aku dari (kejahatan) mereka dengan apa saja yang Engkau kehendaki", 104)]
REPS = 6
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=3.8)] * REPS, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, RR = 540, 1290, 440


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(158)
    blips = []
    for k in range(18):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.35, 0.95)
        blips.append((a, r, k % REPS, rng.uniform(-0.05, 0.05), rng.uniform(-0.04, 0.04)))
    _c["blips"] = blips
    bg = vgrad(W, H, [(0, (6, 18, 14)), (1, (2, 8, 6))])
    d = ImageDraw.Draw(bg)
    d.ellipse((CX - RR - 40, CY - RR - 40, CX + RR + 40, CY + RR + 40), fill=(26, 30, 30), outline=(60, 70, 66), width=6)
    d.ellipse((CX - RR, CY - RR, CX + RR, CY + RR), fill=(6, 26, 16))
    for k in range(1, 5):
        r = RR * k / 4
        d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=(30, 90, 56), width=2)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(CX, CY), (CX + math.cos(a) * RR, CY + math.sin(a) * RR)], fill=(24, 70, 44), width=2)
    for k in range(72):
        a = k * math.pi / 36; l = 18 if k % 6 == 0 else 8
        d.line([(CX + math.cos(a) * (RR - l), CY + math.sin(a) * (RR - l)), (CX + math.cos(a) * RR, CY + math.sin(a) * RR)], fill=(60, 160, 100), width=2)
    _c["bg"] = bg
    yy, xx = np.mgrid[0:2 * RR, 0:2 * RR].astype(np.float32) - RR
    _c["ang"] = np.arctan2(yy, xx); _c["rad"] = np.hypot(xx, yy)
    return _c


def gone(k, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[k]
    return clamp((t - s - 1.0) / 1.5)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    sweep = (t * 1.6) % (2 * math.pi)
    # sapuan (gradasi ekor)
    da = (sweep - A["ang"]) % (2 * math.pi)
    tail = np.exp(-da / 0.9) * (A["rad"] < RR)
    sw = np.zeros((2 * RR, 2 * RR, 4), np.uint8)
    sw[..., 1] = 255; sw[..., 0] = 90; sw[..., 2] = 140
    sw[..., 3] = np.clip(tail * 110, 0, 255).astype(np.uint8)
    c.alpha_composite(Image.fromarray(sw, "RGBA"), (CX - RR, CY - RR))
    d = ImageDraw.Draw(c)
    d.line([(CX, CY), (CX + math.cos(sweep) * RR, CY + math.sin(sweep) * RR)], fill=(160, 255, 190), width=4)
    threats = 0
    for (a, r, k, va, vr) in A["blips"]:
        g = gone(k, t)
        if g >= 1: continue
        threats += 1
        aa = a + va * t; rr = r + vr * math.sin(t * 0.3)
        x, y = CX + math.cos(aa) * rr * RR, CY + math.sin(aa) * rr * RR
        since = ((sweep - aa) % (2 * math.pi)) / 1.6
        br = math.exp(-since / 1.4) * (1 - g)
        col = (255, 70, 60)
        paste(c, radial_glow(30, col + (int(200 * br),), 2.0), x, y)
        dd = ImageDraw.Draw(c)
        rr2 = 9 * (1 - g) + 2
        dd.ellipse((x - rr2, y - rr2, x + rr2, y + rr2), fill=mix((20, 40, 30), col, 0.35 + 0.65 * br))
        if 0 < g < 1:
            ring = 30 + 80 * g
            dd.ellipse((x - ring, y - ring, x + ring, y + ring), outline=(120, 255, 170), width=3)
    dd = ImageDraw.Draw(c)
    dd.text((CX - RR, CY + RR + 46), f"ANCAMAN TERDETEKSI: {threats:02d}", font=font("mono", 30), fill=(255, 110, 90) if threats else ACC)
    dd.text((CX + RR, CY + RR + 46), "AMAN" if threats == 0 else "WASPADA", font=font("mono", 30), fill=ACC if threats == 0 else (255, 110, 90), anchor="ra")
    dd.ellipse((CX - 8, CY - 8, CX + 8, CY + 8), fill=(200, 255, 220))
    if threats == 0 and not cov:
        g = window(t, SEQ[-1][1], T_FAD[0], 0.6, 0.6)
        paste(c, radial_glow(RR, (90, 240, 150, int(60 * g)), 2.0), CX, CY)
    card_intro(c, t, 158, "Cukupkan Aku\ndari Mereka", "Doa pemuda beriman · HR. Muslim 3005", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Dibawa ke puncak gunung, lalu ke tengah laut,", "serif", 50, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("sang pemuda hanya mengucap satu doa…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, REPS, 700, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Cukuplah Allah", "serif", 82, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dengan cara yang Dia kehendaki", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (4, 18, 12), 246)
    card_text(c, t, *T_FAD, "Pemuda itu dibawa ke puncak gunung untuk dijatuhkan, lalu ia berdoa: “Allaahummakfiniihim bimaa syi’ta.” Gunung pun berguncang dan mereka berjatuhan. Kemudian ia dibawa ke tengah laut untuk ditenggelamkan, ia berdoa lagi dengan doa yang sama, maka perahu terbalik dan mereka tenggelam, sedangkan ia selamat.",
              "HR. MUSLIM NO. 3005", INK, ACC, y=920, size=44, label="DALIL", says="Dalam hadits panjang tentang kisah Ashabul Ukhdud:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 40, 300, seed=1581, lfo=0.05, depth=0.4) * 0.01
    ping = np.zeros(m)
    per = 2 * math.pi / 1.6
    for k in range(int(DUR / per) + 1):
        a = int(k * per * SR); n = int(1.6 * SR)
        if a + n < m:
            uu = np.arange(n) / SR
            ping[a:a + n] += np.sin(2 * np.pi * 1200 * uu) * np.exp(-uu * 3) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((73.4, 0.5), (110, 0.35), (146.8, 0.25))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([ping + pad, ping * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for j in range(3): place(s, sfx("pop", 1582 + i * 3 + j), st + 1.2 + j * 0.25, 0.1, -0.4 + j * 0.4)
    place(s, sfx("sparkle", 1610), SEQ[-1][1] + 0.4, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Allaahummakfiniihim bimaa Syi'ta 🛡️
Seri Dzikir Harian #158

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Dalam kisah Ashabul Ukhdud, seorang pemuda beriman hendak dibunuh oleh raja zalim: dibawa ke puncak gunung lalu ke tengah laut. Setiap kali ia berdoa dengan doa ini, Allah menyelamatkannya dan membinasakan orang-orang yang hendak mencelakainya. (HR. Muslim no. 3005)

Doa singkat ketika merasa terancam oleh orang-orang yang berniat jahat. Serahkan caranya kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #ashabulukhdud #doanabi #tawakal #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 158", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Cukupkan Aku", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("dari Mereka", "serif", 116, ACC, weight=600), W / 2, 460)
    paste(im, text_img("allaahummakfiniihim bimaa syi’ta", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
