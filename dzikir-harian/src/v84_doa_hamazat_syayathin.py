"""84 · Berlindung dari bisikan setan (QS. Al-Mu'minun: 97–98). Gaya: radio tabung retro — derau statis menjadi gelombang jernih."""
from common import *

NAME = "84_berlindung_dari_bisikan_setan"
INK = (250, 236, 210); ACC = (240, 170, 80); WOOD = (110, 64, 36); WOOD_D = (70, 38, 20)
PH = [("رَبِّ أَعُوذُ بِكَ مِنْ هَمَزَاتِ الشَّيَاطِينِ", "Rabbi a‘uudzu bika min hamazaatisy syayaathiin", "Ya Rabb-ku, aku berlindung kepada-Mu dari bisikan-bisikan setan", 78),
      ("وَأَعُوذُ بِكَ رَبِّ أَنْ يَحْضُرُونِ", "wa a‘uudzu bika rabbi ay yahdhuruun", "dan aku berlindung kepada-Mu, ya Rabb-ku, dari kedatangan mereka kepadaku", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
RX0, RY0, RX1, RY1 = 110, 820, W - 110, 1660   # badan radio
SX0, SY0, SX1, SY1 = 190, 900, W - 190, 1150    # layar osiloskop


def clarity(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.3)) for s, e, _ in SEQ) / 6


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array((40, 28, 30)) * (1 - g) + np.array((20, 14, 18)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    # wallpaper motif garis
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(52, 36, 38), width=2)
    # meja
    d.rectangle((0, 1640, W, H), fill=(60, 36, 24))
    d.line([(0, 1640), (W, 1640)], fill=(100, 64, 40), width=6)
    # radio kayu dengan serat
    wn = value_noise(RX1 - RX0, RY1 - RY0, 3, 2, 841)
    yy = np.linspace(0, 1, RY1 - RY0)[:, None]
    grain = 0.5 + 0.5 * np.sin((yy * 60 + wn * 8) * 2)
    wood = np.array(WOOD, np.float32)[None, None] * (0.8 + 0.25 * grain[..., None])
    wim = Image.fromarray(wood.clip(0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", wim.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, wim.width - 1, wim.height - 1), 80, fill=255)
    wim.putalpha(m)
    im.alpha_composite(Image.new("RGBA", (wim.width, 30), (0, 0, 0, 0)), (RX0, RY1))
    d.ellipse((RX0 + 20, RY1 - 20, RX1 - 20, RY1 + 30), fill=(30, 18, 12))
    im.alpha_composite(wim, (RX0, RY0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((RX0, RY0, RX1, RY1), 80, outline=WOOD_D, width=8)
    # bezel layar
    d.rounded_rectangle((SX0 - 22, SY0 - 22, SX1 + 22, SY1 + 22), 34, fill=(200, 170, 110), outline=(120, 90, 50), width=4)
    # kain speaker
    d.rounded_rectangle((SX0, 1200, SX1, 1480), 30, fill=(150, 120, 80))
    for y in range(1210, 1480, 9):
        d.line([(SX0 + 10, y), (SX1 - 10, y)], fill=(130, 100, 64), width=2)
    for x in range(SX0 + 20, SX1, 70):
        d.line([(x, 1205), (x, 1475)], fill=(110, 80, 50), width=6)
    _c["bg"] = im
    # kenop
    kn = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); dk = ImageDraw.Draw(kn)
    dk.ellipse((4, 4, 126, 126), fill=(220, 190, 130), outline=(120, 90, 50), width=5)
    dk.ellipse((24, 24, 106, 106), fill=(190, 160, 100))
    dk.rectangle((60, 8, 70, 50), fill=(80, 50, 30))
    _c["knob"] = kn
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = clarity(t)
    # layar osiloskop
    sw, sh = SX1 - SX0, SY1 - SY0
    rng = np.random.default_rng(int(t * 10))
    noise = rng.random((sh // 3, sw // 3)) * (1 - k)
    base = np.array((20, 40, 30), np.float32)
    scr = base[None, None] + noise[..., None] * np.array((150, 200, 160))[None, None]
    sim = Image.fromarray(scr.clip(0, 255).astype(np.uint8)).resize((sw, sh), Image.NEAREST).convert("RGBA")
    d = ImageDraw.Draw(sim)
    for x in range(0, sw, 50): d.line([(x, 0), (x, sh)], fill=(40, 80, 60), width=1)
    for y in range(0, sh, 50): d.line([(0, y), (sw, y)], fill=(40, 80, 60), width=1)
    pts = []
    for x in range(0, sw, 4):
        clean = math.sin(x * 0.03 - t * 4) * 50 * (0.3 + 0.7 * k)
        jag = (rng.random() - 0.5) * 160 * (1 - k)
        pts.append((x, sh / 2 + clean + jag))
    gl = (120 + int(135 * k), 255, 160 + int(60 * k))
    d.line(pts, fill=gl + (90,), width=10); d.line(pts, fill=gl + (255,), width=4)
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw - 1, sh - 1), 24, fill=255)
    sim.putalpha(m)
    c.alpha_composite(sim, (SX0, SY0))
    paste(c, radial_glow(300, (120, 255, 160, int(40 + 50 * k)), 1.6), W / 2, (SY0 + SY1) / 2, 1)
    # label & jarum skala
    d = ImageDraw.Draw(c)
    paste(c, text_img("TENANG", "mono", 30, (120, 255, 170) if k > 0.95 else (90, 140, 110), weight=700, track=4), SX1 - 90, SY0 + 30)
    # kenop berputar
    for i, (kx, ang) in enumerate(((RX0 + 140, -150 + 300 * k), (RX1 - 140, 40 * math.sin(t * 0.7)))):
        kr = A["knob"].rotate(-ang, Image.BICUBIC)
        c.alpha_composite(kr, (int(kx - 65), 1530 - 65))
    # tabung lampu indikator
    lamp = mix((90, 40, 30), (255, 180, 80), k)
    paste(c, radial_glow(60, lamp + (200,), 1.4), W / 2, 1530, 1)
    d.ellipse((W / 2 - 22, 1508, W / 2 + 22, 1552), fill=lamp)
    # gelombang suara jernih keluar dari speaker
    for j in range(4):
        ph = (t * 0.5 + j / 4) % 1
        r = 140 + ph * 320
        a = int(100 * k * (1 - ph))
        if a > 4:
            d2 = ImageDraw.Draw(c, "RGBA")
            d2.arc((W / 2 - r, 1340 - r, W / 2 + r, 1340 + r), 200, 340, fill=ACC + (a,), width=5)
    card_intro(c, t, 84, "Berlindung dari Bisikan Setan", "Doa saat hati gelisah", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Pikiran bising, hati gelisah?", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("putar kembali ke frekuensi-Nya", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 730, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bisikan memudar,", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("hati kembali jernih", "serif", 74, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (30, 20, 22), 246)
    card_text(c, t, *T_FAD, "“Dan katakanlah: Ya Rabb-ku, aku berlindung kepada-Mu dari bisikan-bisikan setan, dan aku berlindung kepada-Mu, ya Rabb-ku, dari kedatangan mereka kepadaku.”",
              "QS. AL-MU'MINUN: 97–98", INK, ACC, y=880, size=50, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    # derau statis yang memudar sesuai kejernihan
    kk = np.array([clarity(tt) for tt in np.arange(0, DUR, 0.05)])
    env = np.interp(u, np.arange(len(kk)) * 0.05, kk)
    stat = noise_bed(DUR, 1500, 7000, seed=841, lfo=0.6, depth=0.6) * (0.03 * (1 - env))[:, None]
    tone = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((220, 0.5), (277.2, 0.3), (329.6, 0.3), (440, 0.1))) * 0.022 * (0.2 + 0.8 * env)
    x = stat + np.stack([tone, tone * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("tick", 840 + i), st - 0.05, 0.12)  # klik kenop
    place(s, sfx("sparkle", 847), SEQ[-1][1] + 0.5, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Bisikan Setan 📻
Seri Dzikir Harian #84

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Dan katakanlah: Ya Rabb-ku, aku berlindung kepada-Mu dari bisikan-bisikan setan, dan aku berlindung kepada-Mu, ya Rabb-ku, dari kedatangan mereka kepadaku." (QS. Al-Mu'minun: 97–98)

Baca saat was-was, marah, atau pikiran terasa bising 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaberlindung #bisikansetan #almuminun97 #waswas #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 84", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Bisikan Setan", "serif", 120, INK, weight=600), W / 2, 460)
    paste(im, text_img("rabbi a‘uudzu bika min hamazaatisy syayaathiin", "hand", 42, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
