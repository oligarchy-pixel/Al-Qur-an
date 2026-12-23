"""42 · Ruqyah: Allaahumma rabban naas (HR. Bukhari 5743, Muslim 2191). Gaya: layar monitor — garis detak yang tak teratur berangsur tenang."""
from common import *

NAME = "42_ruqyah_allahumma_rabban_naas"
BG0 = (6, 18, 22); GRIDC = (20, 60, 64); RED = (255, 96, 96); GRN = (96, 240, 178); LIGHT = (226, 244, 240); AMB = (255, 210, 120)
PH = [("اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَاسَ", "Allaahumma rabban naas, adzhibil ba’s", "Ya Allah, Rabb manusia, hilangkanlah penyakit ini", 78),
      ("اشْفِ أَنْتَ الشَّافِي، لَا شِفَاءَ إِلَّا شِفَاؤُكَ", "isyfi antasy syaafii, laa syifaa’a illaa syifaa’uk", "sembuhkanlah, Engkaulah Yang Maha Menyembuhkan, tiada kesembuhan selain kesembuhan dari-Mu", 74),
      ("شِفَاءً لَا يُغَادِرُ سَقَمًا", "syifaa’an laa yughaadiru saqamaa", "kesembuhan yang tidak menyisakan penyakit", 84)]
KEYS = ["ruqyah1", "ruqyah2", "ruqyah3"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(KEYS * 3, 9.8, 1.3)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BY0, BY1 = 840, 1340          # pita monitor
SPEED = 260                   # px per detik


def chaos(tau):
    if FLAGS["cover"]: return 0.0
    return 1 - ease(lin(tau, SEQ[0][0] - 0.5, SEQ[5][1] + 1.0))


def beat(tau):
    """nilai sinyal (−1..1) pada waktu tau."""
    e = chaos(tau)
    P = 0.62 + 0.5 * (1 - e)        # makin tenang, makin lambat
    # fase dengan sedikit ketidakteraturan saat kacau
    jit = e * 0.18 * math.sin(tau * 2.3) * math.sin(tau * 0.7)
    ph = ((tau + jit) / P) % 1.0
    v = 0.12 * math.exp(-((ph - 0.18) / 0.035) ** 2)                 # gelombang P
    v += -0.15 * math.exp(-((ph - 0.30) / 0.010) ** 2)                # Q
    v += 1.00 * math.exp(-((ph - 0.32) / 0.012) ** 2)                 # R
    v += -0.30 * math.exp(-((ph - 0.345) / 0.012) ** 2)               # S
    v += 0.28 * math.exp(-((ph - 0.56) / 0.06) ** 2)                  # T
    v += e * (0.35 * math.sin(tau * 37) * math.sin(tau * 5.1) + 0.25 * math.sin(tau * 61 + 1.3))
    v += e * 0.6 * math.exp(-((((tau * 1.7) % 1.3) - 0.6) / 0.02) ** 2)   # lonjakan ekstra
    return v


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(((xx - W / 2) / W) ** 2 + ((yy - H * 0.5) / H) ** 2, 0, 1)
    a = np.zeros((H, W, 3), np.float32)
    for ch in range(3): a[..., ch] = BG0[ch] * (1.3 - v * 1.2)
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg, "RGBA")
    d.rounded_rectangle((40, BY0 - 90, W - 40, BY1 + 150), 28, fill=(8, 26, 30, 255), outline=(40, 90, 96, 255), width=2)
    for x in range(60, W - 60, 30):
        d.line([(x, BY0 - 20), (x, BY1 + 20)], fill=GRIDC + ((90 if (x - 60) % 150 == 0 else 40),), width=1)
    for y in range(BY0 - 20, BY1 + 21, 30):
        d.line([(60, y), (W - 60, y)], fill=GRIDC + ((90 if (y - BY0 + 20) % 150 == 0 else 40),), width=1)
    bg.alpha_composite(text_img("MONITOR · RUQYAH SYAR‘IYYAH", "sans", 22, (120, 180, 176), weight=700, track=4), (70, BY0 - 72))
    _c["bg"] = bg
    _c["scan"] = None
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    cov = FLAGS["cover"]
    tt = 26.0 if cov else t
    e = chaos(tt)
    col = mix(GRN, RED, e)
    # jejak garis (yang terbaru di kanan)
    S = 2; band = Image.new("RGBA", (W * S, (BY1 - BY0 + 80) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
    mid = (BY1 - BY0) / 2 + 40
    xs = np.arange(60, W - 60, 3)
    head = W - 120
    pts = []
    for x in xs:
        tau = tt - (head - x) / SPEED
        if x > head: continue
        y = mid - beat(tau) * 190
        pts.append((x * S, y * S))
    # garis memudar ke kiri
    n = len(pts)
    for k in range(0, n - 1, 6):
        seg = pts[k:k + 7]
        al = int(255 * (0.15 + 0.85 * (k / n) ** 1.5))
        d.line(seg, fill=col + (al,), width=4 * S, joint="curve")
    band = band.resize((W, BY1 - BY0 + 80), Image.LANCZOS)
    glow = band.filter(ImageFilter.GaussianBlur(10))
    c.alpha_composite(glow, (0, BY0 - 40)); c.alpha_composite(glow, (0, BY0 - 40)); c.alpha_composite(band, (0, BY0 - 40))
    # titik kepala
    hy = BY0 - 40 + mid - beat(tt) * 190
    paste(c, radial_glow(46, col + (230,), 1.4), head, hy, 1)
    d = ImageDraw.Draw(c)
    d.ellipse((head - 7, hy - 7, head + 7, hy + 7), fill=(255, 255, 255))
    # panel status
    st = "TIDAK TERATUR" if e > 0.66 else "MEMBAIK" if e > 0.2 else "TENANG"
    paste(c, text_img("RITME", "sans", 24, (120, 180, 176), weight=700, track=5), 100, BY1 + 70, 1, anchor="l")
    paste(c, text_img(st, "sans", 38, col, weight=800, track=3), 100, BY1 + 112, 1, anchor="l")
    blink = 0.5 + 0.5 * math.sin(tt * (9 if e > 0.5 else 3))
    d.ellipse((W - 150, BY1 + 80, W - 122, BY1 + 108), fill=col + (int(255 * blink),) if False else col)
    paste(c, text_img("DOA", "sans", 24, (120, 180, 176), weight=700, track=5), W - 210, BY1 + 70, 1)
    # cahaya kanan saat tenang
    if e < 0.4:
        paste(c, radial_glow(600, GRN + (int(40 * (1 - e / 0.4)),), 1.5), W / 2, (BY0 + BY1) / 2, 1)
    card_intro(c, t, 42, "Ruqyah Nabi", "Allaahumma rabban naas", LIGHT, GRN, y=380)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat keluarga sakit, usaplah", "serif", 58, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("dengan tangan kanan sambil berdoa:", "serif", 58, LIGHT, weight=500), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, mix(GRN, AMB, 0.3), t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 3, 6))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 640, GRN)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Kesembuhan hanya", "serif", 66, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("dari Allah Asy-Syaafii", "serif", 72, GRN, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 200, W - 60, 1580), BG0, 246)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam biasa meruqyah sebagian keluarganya. Beliau mengusap dengan tangan kanannya sambil membaca: “Allaahumma rabban naas, adzhibil ba’s, isyfi antasy syaafii, laa syifaa’a illaa syifaa’uk, syifaa’an laa yughaadiru saqamaa.”",
              "HR. BUKHARI NO. 5743 · MUSLIM NO. 2191", LIGHT, GRN, y=880, size=44, label="DALIL", says="‘Aisyah radhiyallahu ‘anha berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GRN, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 600, seed=421, lfo=0.05, depth=0.3) * 0.02
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.3), (220, 0.2))) * 0.02 * np.clip((u - 10) / 10, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    # bunyi monitor di tiap puncak R
    n = int(0.09 * SR); w = np.arange(n) / SR
    tau = 0.3
    while tau < T_FAD[0]:
        e = chaos(tau); P = 0.62 + 0.5 * (1 - e)
        f = 1000 if e > 0.4 else 880
        bp = np.sin(2 * np.pi * f * w) * np.exp(-w / 0.03)
        place(s, np.stack([bp, bp], 1).astype(np.float32), tau, 0.05 * (0.6 + 0.4 * e))
        tau += P
    place(s, sfx("sparkle", 60), T_MSG[0], 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e2, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Ruqyah Nabi: Allaahumma Rabban Naas 🤲
Seri Dzikir Harian #42

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
'Aisyah radhiyallahu 'anha berkata: Nabi shallallahu 'alaihi wa sallam biasa meruqyah sebagian keluarganya. Beliau mengusap dengan tangan kanannya sambil membaca: "Allaahumma rabban naas, adzhibil ba's, isyfi antasy syaafii, laa syifaa'a illaa syifaa'uk, syifaa'an laa yughaadiru saqamaa." (HR. Bukhari no. 5743, Muslim no. 2191)

Ikhtiar berobat tetap dijalankan, dan doa menguatkan hati — kesembuhan hanya dari Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ruqyah #doakesembuhan #allahummarabbannas #doaorangsakit #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 42", "sans", 32, GRN, weight=700, track=7), W / 2, 230)
    paste(im, text_img("Ruqyah Nabi", "serif", 130, LIGHT, weight=600), W / 2, 370)
    paste(im, text_img("Allaahumma rabban naas…", "serif", 60, GRN, weight=600), W / 2, 500)
    paste(im, text_img("اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَاسَ", "amiri_b", 80, LIGHT), W / 2, 1650)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
