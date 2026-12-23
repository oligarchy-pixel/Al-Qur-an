"""43 · Doa ketika merasakan sakit di badan (HR. Muslim 2202). Gaya: glassmorphism — kartu kaca buram di atas gradasi warna yang berubah hangat→sejuk."""
from common import *

NAME = "43_doa_ketika_sakit_di_badan"
WHITE = (255, 255, 255); INK = (30, 24, 50); ACC = (255, 236, 170)
PH = [("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah", 110),
      ("أَعُوذُ بِاللهِ وَقُدْرَتِهِ مِنْ شَرِّ مَا أَجِدُ وَأُحَاذِرُ", "A‘uudzu billaahi wa qudratihi min syarri maa ajidu wa uhaadzir",
       "Aku berlindung kepada Allah dan kekuasaan-Nya dari keburukan yang aku rasakan dan aku khawatirkan", 72)]
T_CUE = (4.6, 9.6)
SEQ1, ta = seq(["bismillah"] * 3, 10.0, 1.1)
T_MID = (ta + 0.1, ta + 3.4)
SEQ2, t1 = seq(["qudrah"] * 7, ta + 3.7, 1.3)
SEQ = SEQ1 + SEQ2
T_MSG = (t1 + 0.1, t1 + 4.6)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CARD = (130, 760, W - 130, 1400)
SW, SH = 270, 480
WARM = [(255, 94, 98), (255, 160, 80), (255, 70, 140), (250, 200, 90)]
COOL = [(90, 120, 255), (140, 220, 255), (170, 120, 255), (110, 230, 200)]


def calm(t):
    if FLAGS["cover"]: return 0.75
    return ease(lin(t, SEQ1[0][0], SEQ2[-1][1]))


def blobs(t, k):
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    img = np.zeros((SH, SW, 3), np.float32)
    base = np.array(mix((60, 20, 50), (20, 24, 70), k), np.float32)
    img[:] = base
    for i in range(4):
        col = np.array(mix(WARM[i], COOL[i], k), np.float32)
        cx = SW * (0.5 + 0.38 * math.sin(t * (0.11 + 0.03 * i) + i * 1.7))
        cy = SH * (0.5 + 0.36 * math.cos(t * (0.09 + 0.025 * i) + i * 2.3))
        r = SW * (0.42 + 0.08 * math.sin(t * 0.3 + i))
        g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r))
        img = img * (1 - g[..., None] * 0.85) + col * g[..., None] * 0.85
    img *= 0.78
    return Image.fromarray(img.clip(0, 255).astype(np.uint8))


_c = {}
def assets():
    if _c: return _c
    S = 2
    x0, y0, x1, y1 = CARD
    m = Image.new("L", ((x1 - x0) * S, (y1 - y0) * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, (x1 - x0) * S - 1, (y1 - y0) * S - 1), 56 * S, fill=255)
    _c["cmask"] = m.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    bd = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S), (0, 0, 0, 0))
    ImageDraw.Draw(bd).rounded_rectangle((1, 1, (x1 - x0) * S - 2, (y1 - y0) * S - 2), 56 * S, outline=(255, 255, 255, 120), width=3 * S)
    _c["border"] = bd.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 30, x1 - 10, y1 + 30), 56, fill=120)
    shi = Image.new("RGBA", (W, H), (10, 0, 30, 0)); shi.putalpha(sh.filter(ImageFilter.GaussianBlur(40)))
    _c["shadow"] = shi
    td = np.zeros((H, W, 4), np.uint8); td[..., 3] = (np.clip(1 - np.arange(H) / 700, 0, 1) ** 1.5 * 120).astype(np.uint8)[:, None]
    _c["topdark"] = Image.fromarray(td)
    _c["grain"] = Image.fromarray((np.random.default_rng(43).random((H, W)) * 18).astype(np.uint8))
    return _c


def ring(c, cx, cy, r, frac, col, w=14):
    S = 2; sz = int(r * 2 + 40)
    im = Image.new("RGBA", (sz * S, sz * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    o = 20 * S
    d.ellipse((o, o, sz * S - o, sz * S - o), outline=(255, 255, 255, 60), width=w * S)
    if frac > 0:
        d.arc((o, o, sz * S - o, sz * S - o), -90, -90 + 360 * frac, fill=col + (255,), width=w * S)
    im = im.resize((sz, sz), Image.LANCZOS)
    c.alpha_composite(im, (int(cx - sz / 2), int(cy - sz / 2)))


def frame(t):
    A = assets()
    k = calm(t)
    small = blobs(t, k)
    bg = small.resize((W, H), Image.BICUBIC).convert("RGBA")
    c = bg.copy()
    # butiran halus
    gr = Image.new("RGBA", (W, H), (255, 255, 255, 0)); gr.putalpha(A["grain"])
    c.alpha_composite(gr)
    c.alpha_composite(A["topdark"])
    c.alpha_composite(A["shadow"])
    # kartu kaca: latar diburamkan + lapisan putih
    x0, y0, x1, y1 = CARD
    blur = small.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BICUBIC).crop(CARD).convert("RGBA")
    wl = Image.new("RGBA", blur.size, (255, 255, 255, 46)); blur.alpha_composite(wl)
    hl = Image.new("L", blur.size, 0)
    hd = ImageDraw.Draw(hl)
    for yy in range(0, 200, 4): hd.line([(0, yy), (blur.width, yy)], fill=int(30 * (1 - yy / 200)))
    wh = Image.new("RGBA", blur.size, (255, 255, 255, 0)); wh.putalpha(hl); blur.alpha_composite(wh)
    blur.putalpha(A["cmask"])
    c.alpha_composite(blur, (x0, y0)); c.alpha_composite(A["border"], (x0, y0))
    cx, cy = W / 2, (y0 + y1) / 2 + 30
    cov = FLAGS["cover"]
    # isi kartu
    if cov:
        step, n, tot, frac = "LANGKAH 2 · DIBACA 7×", 7, 7, 1.0
    elif t < SEQ1[0][0] - 0.3:
        step, n, tot, frac = "", 0, 0, 0
    elif t < T_MID[0]:
        n = sum(t >= s for s, e, nm in SEQ1); step, tot = "LANGKAH 1 · BISMILLAH 3×", 3
        cur = SEQ1[max(0, n - 1)]; frac = (n - 1 + clamp((t - cur[0]) / (cur[1] - cur[0]))) / 3 if n else 0
    elif t < SEQ2[0][0] - 0.2:
        step, n, tot, frac = "LANGKAH 1 · SELESAI", 3, 3, 1.0
    else:
        n = sum(t >= s for s, e, nm in SEQ2); step, tot = "LANGKAH 2 · DIBACA 7×", 7
        cur = SEQ2[max(0, n - 1)]; frac = (n - 1 + clamp((t - cur[0]) / (cur[1] - cur[0]))) / 7 if n else 0
    if tot:
        a = 1.0 if cov else window(t, SEQ1[0][0] - 0.3, t1 + 0.2, 0.4, 0.5)
        paste(c, text_img(step, "sans", 28, WHITE, weight=700, track=5), cx, y0 + 70, a)
        ring(c, cx, cy, 190, frac, mix((255, 200, 120), (170, 240, 255), k))
        paste(c, text_img(str(n), "sans", 170, WHITE, weight=300), cx, cy - 10, a)
        paste(c, text_img(f"dari {tot}", "sans", 30, (255, 255, 255, 200), weight=500), cx, cy + 105, a)
    if not cov:
        ai = window(t, 0.6, 4.4, 0.6, 0.5)
        if ai > 0:
            paste(c, text_img("LANGKAH 1", "sans", 26, ACC, weight=700, track=5), cx, cy - 150, ai)
            paste(c, text_img("Bismillah 3×", "sans", 58, WHITE, weight=600), cx, cy - 90, ai)
            paste(c, text_img("LANGKAH 2", "sans", 26, ACC, weight=700, track=5), cx, cy + 20, ai)
            paste(c, text_img("Doa perlindungan 7×", "sans", 58, WHITE, weight=600), cx, cy + 80, ai)
    card_intro(c, t, 43, "Saat Badan Terasa Sakit", "Sunnah dari HR. Muslim", WHITE, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        if a > 0:
            paste(c, text_img("Saat merasakan sakit di badan:", "serif", 58, WHITE, weight=600), W / 2, 320, a)
            paste(c, text_img("Letakkan tangan", "sans", 54, WHITE, weight=700), cx, cy - 60, a)
            paste(c, text_img("pada bagian yang sakit", "sans", 46, WHITE, weight=500), cx, cy + 10, a)
        show_seq(c, t, SEQ1, [PH[0]] * 3, 330, WHITE, ACC, ta + 0.1, shadow=1)
        a = window(t, *T_MID, 0.5, 0.5)
        paste(c, text_img("lalu baca tujuh kali:", "serif", 60, WHITE, weight=600), W / 2, 320, a)
        show_seq(c, t, SEQ2, [PH[1]] * 7, 300, WHITE, ACC, t1 + 0.1, shadow=1)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Berlindung kepada", "serif", 64, WHITE, weight=600), W / 2, 300, a)
            paste(c, text_img("Allah Yang Mahakuasa", "serif", 72, ACC, weight=700), W / 2, 395, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 200, W - 60, 1560), (24, 20, 60), 238)
    card_text(c, t, *T_FAD, "‘Utsman bin Abil ‘Ash radhiyallahu ‘anhu mengeluhkan rasa sakit di tubuhnya. Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Letakkan tanganmu pada bagian tubuhmu yang sakit, lalu ucapkan: Bismillaah tiga kali, dan ucapkan tujuh kali: A‘uudzu billaahi wa qudratihi min syarri maa ajidu wa uhaadzir.”",
              "HR. MUSLIM NO. 2202", WHITE, ACC, y=860, size=42, label="DALIL", says="")
    card_outro(c, t, *T_OUT, WHITE, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.clip((u - SEQ1[0][0]) / (SEQ2[-1][1] - SEQ1[0][0]), 0, 1)
    x = noise_bed(DUR, 150, 1500, seed=431, lfo=0.05, depth=0.3) * 0.018
    warm = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (174.6, 0.3), (220, 0.2)))
    cool = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.35), (293.7, 0.25), (370, 0.1)))
    pad = (warm * (1 - k) + cool * k) * 0.022 * np.clip(u / 4, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for st, e, nm in SEQ:
        place(s, sfx("pop", int(st * 10)), e + 0.15, 0.12)
    place(s, sfx("sparkle", 70), T_MID[0], 0.2)
    place(s, sfx("sparkle", 71), T_MSG[0], 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Merasakan Sakit di Badan 🤲
Seri Dzikir Harian #43

✋ Letakkan tangan pada bagian tubuh yang sakit, lalu:

1️⃣ Baca 3 kali:
{PH[0][0]} — {PH[0][1]} ("{PH[0][2]}")

2️⃣ Baca 7 kali:
{PH[1][0]}
{PH[1][1]}
"{PH[1][2]}"

📖 Dalil
'Utsman bin Abil 'Ash radhiyallahu 'anhu mengeluhkan rasa sakit di tubuhnya kepada Rasulullah shallallahu 'alaihi wa sallam. Beliau bersabda: "Letakkan tanganmu pada bagian tubuhmu yang sakit, lalu ucapkan: Bismillaah tiga kali, dan ucapkan tujuh kali: A'uudzu billaahi wa qudratihi min syarri maa ajidu wa uhaadzir." (HR. Muslim no. 2202)

Doa ini melengkapi ikhtiar berobat, bukan menggantikannya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasakit #doakesembuhan #ruqyahmandiri #sunnah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 43", "sans", 32, WHITE, weight=700, track=7), W / 2, 230)
    paste(im, text_img("Saat Badan", "serif", 124, WHITE, weight=600), W / 2, 360)
    paste(im, text_img("Terasa Sakit", "serif", 124, WHITE, weight=600), W / 2, 490)
    paste(im, text_img("bismillah 3× · doa 7×", "sans", 46, ACC, weight=600), W / 2, 620)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
