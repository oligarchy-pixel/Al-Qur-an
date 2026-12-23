"""50 · Doa untuk kedua orang tua (QS. Al-Isra' 24, QS. Ibrahim 41). Gaya: album scrapbook — polaroid kenangan masa kecil (benda, tanpa wajah)."""
from common import *

NAME = "50_doa_untuk_kedua_orang_tua"
INK = (72, 50, 40); ROSE = (178, 86, 78); PAPER = (240, 230, 210)
PH = [("رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا", "Rabbirhamhumaa kamaa rabbayaanii shaghiiraa",
       "Wahai Rabbku, sayangilah keduanya sebagaimana mereka mendidikku di waktu kecil", 80),
      ("رَبَّنَا اغْفِرْ لِي وَلِوَالِدَيَّ وَلِلْمُؤْمِنِينَ يَوْمَ يَقُومُ الْحِسَابُ", "Rabbanaghfir lii wa liwaalidayya wa lil mu’miniina yauma yaquumul hisaab",
       "Ya Rabb kami, ampunilah aku, kedua orang tuaku, dan orang-orang beriman pada hari hisab", 52)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["walid1", "walid2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PHOTOS = [((300, 930, -6), "shoes", "langkah pertamaku", (236, 214, 200)),
          ((785, 980, 5), "bowl", "suapan pertamaku", (226, 222, 196)),
          ((290, 1290, 4), "books", "diajari membaca", (206, 216, 222)),
          ((790, 1340, -5), "umbrella", "selalu melindungiku", (214, 210, 228)),
          ((330, 1665, 3), "glasses", "kini mereka menua", (232, 220, 196))]


def appear(i, t):
    if FLAGS["cover"]: return 1.0
    return back_out(lin(t, SEQ[i][0] + 0.2, SEQ[i][0] + 1.0))


def draw_obj(kind, d, s):
    """menggambar ilustrasi sederhana di area foto s x s."""
    c = s / 2
    if kind == "shoes":
        for dx, col in ((-52, (232, 150, 160)), (52, (150, 186, 226))):
            d.rounded_rectangle((c + dx - 38, c - 30, c + dx + 38, c + 70), 34, fill=col, outline=(110, 80, 80), width=4)
            d.rounded_rectangle((c + dx - 42, c + 54, c + dx + 42, c + 76), 10, fill=(250, 246, 240), outline=(110, 80, 80), width=3)
            for k in range(3):
                d.line([(c + dx - 16, c - 10 + k * 16), (c + dx + 16, c - 2 + k * 16)], fill=(250, 250, 250), width=4)
    elif kind == "bowl":
        d.chord((c - 100, c - 60, c + 100, c + 100), 0, 180, fill=(240, 236, 226), outline=(110, 80, 70), width=4)
        d.line([(c - 100, c + 20), (c + 100, c + 20)], fill=(110, 80, 70), width=4)
        d.rectangle((c - 96, c + 6, c + 96, c + 18), fill=(250, 240, 210))
        for k in range(3):
            x = c - 40 + k * 40
            d.arc((x - 14, c - 80, x + 14, c - 40), 90, 270, fill=(160, 150, 150), width=4)
            d.arc((x - 14, c - 115, x + 14, c - 75), 270, 90, fill=(160, 150, 150), width=4)
        d.ellipse((c + 60, c - 40, c + 100, c - 10), fill=(200, 200, 206), outline=(110, 100, 100), width=3)
        d.line([(c + 95, c - 20), (c + 140, c - 70)], fill=(110, 100, 100), width=6)
    elif kind == "books":
        cols = [(200, 110, 96), (110, 150, 170), (226, 190, 110)]
        for k, col in enumerate(cols):
            y = c + 60 - k * 40; w = 170 - k * 18
            d.rounded_rectangle((c - w / 2, y - 18, c + w / 2, y + 18), 5, fill=col, outline=(90, 70, 60), width=3)
            d.line([(c - w / 2 + 12, y - 18), (c - w / 2 + 12, y + 18)], fill=(250, 240, 220), width=3)
        d.polygon([(c - 70, c - 66), (c + 50, c - 96), (c + 56, c - 82), (c - 64, c - 52)], fill=(240, 196, 90), outline=(90, 70, 60))
        d.polygon([(c - 70, c - 66), (c - 64, c - 52), (c - 92, c - 54)], fill=(80, 60, 50))
    elif kind == "umbrella":
        d.pieslice((c - 110, c - 90, c + 110, c + 50), 180, 360, fill=(200, 100, 100), outline=(100, 60, 60), width=4)
        for k in (-55, 0, 55):
            d.line([(c, c - 90), (c + k, c - 20)], fill=(160, 70, 70), width=3)
        d.line([(c, c - 20), (c, c + 70)], fill=(100, 70, 60), width=6)
        d.arc((c - 30, c + 50, c, c + 90), 0, 180, fill=(100, 70, 60), width=6)
        for k in range(14):
            x = (k * 53) % s; y = (k * 37) % (s // 2)
            if abs(x - c) < 120 and y > 30: continue
            d.line([(x, y + 20), (x - 6, y + 40)], fill=(130, 150, 190), width=3)
    elif kind == "glasses":
        for dx in (-50, 50):
            d.ellipse((c + dx - 40, c - 50, c + dx + 40, c + 20), outline=(90, 70, 60), width=6)
        d.arc((c - 14, c - 30, c + 14, c - 6), 200, 340, fill=(90, 70, 60), width=5)
        for k in range(24):
            a = k / 24 * 2 * math.pi
            x = c + 80 * math.cos(a); y = c + 70 + 30 * math.sin(a)
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(150, 110, 80), outline=(100, 70, 50))


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 18, 4, 501)
    bg = np.array(PAPER, np.float32)[None, None] * (0.94 + 0.1 * n[..., None])
    _c["bg"] = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    # titik-titik kertas kraft
    d = ImageDraw.Draw(_c["bg"], "RGBA"); rng = np.random.default_rng(50)
    for _ in range(900):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        d.point((x, y), fill=(140, 110, 80, int(rng.uniform(20, 70))))
    _c["pol"] = []
    for (pos, kind, cap, tint) in PHOTOS:
        S = 2; pw, ph, s = 300, 360, 260
        im = Image.new("RGBA", (pw * S, ph * S), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.rectangle((0, 0, pw * S - 1, ph * S - 1), fill=(252, 250, 244, 255))
        photo = Image.new("RGBA", (s * S, s * S), tint + (255,))
        pv = np.linspace(0, 1, s * S)[:, None]
        vig = (1 - 0.25 * (pv - 0.5) ** 2 * 4)
        pa = np.asarray(photo).astype(np.float32); pa[..., :3] *= vig[..., None]
        photo = Image.fromarray(pa.astype(np.uint8))
        od = Image.new("RGBA", (s, s), (0, 0, 0, 0)); draw_obj(kind, ImageDraw.Draw(od), s)
        photo.alpha_composite(od.resize((s * S, s * S), Image.LANCZOS))
        im.alpha_composite(photo, (20 * S, 20 * S))
        im = im.resize((pw, ph), Image.LANCZOS)
        capim = text_img(cap, "hand", 34, INK)
        im.alpha_composite(capim, (int(pw / 2 - capim.width / 2), int(ph - 52 - capim.height / 2 + 4)))
        # selotip washi
        tape = Image.new("RGBA", (130, 38), (230, 200, 150, 170)); td = ImageDraw.Draw(tape)
        for k in range(0, 130, 16): td.line([(k, 0), (k + 10, 38)], fill=(255, 255, 255, 60), width=5)
        full = Image.new("RGBA", (pw + 60, ph + 60), (0, 0, 0, 0))
        sh = Image.new("RGBA", (pw, ph), (60, 40, 20, 90)).filter(ImageFilter.GaussianBlur(0))
        shl = Image.new("RGBA", (pw + 60, ph + 60), (0, 0, 0, 0)); shl.alpha_composite(sh, (36, 40))
        full.alpha_composite(shl.filter(ImageFilter.GaussianBlur(10)))
        full.alpha_composite(im, (30, 30))
        full.alpha_composite(tape.rotate(-8, expand=True), (int(30 + pw / 2 - 70), 8))
        _c["pol"].append(full)
    # kartu catatan tulisan tangan
    note = Image.new("RGBA", (420, 150), (0, 0, 0, 0)); nd = ImageDraw.Draw(note)
    nd.rounded_rectangle((0, 0, 419, 149), 10, fill=(255, 248, 226, 255), outline=(200, 170, 140, 255), width=2)
    for k in range(4): nd.line([(20, 40 + k * 28), (400, 40 + k * 28)], fill=(200, 170, 170, 120), width=1)
    note.alpha_composite(text_img("untuk Ayah & Ibu", "hand", 44, ROSE), (40, 26))
    note.alpha_composite(text_img("semoga Allah merahmati…", "hand", 32, INK), (40, 88))
    _c["note"] = note
    return _c


def heart(d, x, y, r, col):
    d.ellipse((x - r, y - r * 0.6, x, y + r * 0.4), fill=col); d.ellipse((x, y - r * 0.6, x + r, y + r * 0.4), fill=col)
    d.polygon([(x - r * 0.98, y), (x + r * 0.98, y), (x, y + r * 1.1)], fill=col)


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    for i, (pos, kind, cap, tint) in enumerate(PHOTOS):
        k = appear(i, t)
        if k <= 0: continue
        x, y, rot = pos
        a = clamp(k * 1.5)
        im = A["pol"][i].rotate(rot + (1 - k) * 12, Image.BICUBIC, expand=True)
        paste(c, im, x, y - (1 - k) * 40, a, (1.12 - 0.12 * k) * 0.9)
    # kartu catatan dan hati pada bacaan terakhir
    kn = 1.0 if cov else back_out(lin(t, SEQ[5][0] + 0.2, SEQ[5][0] + 1.1))
    if kn > 0:
        paste(c, A["note"].rotate(-4, Image.BICUBIC, expand=True), 790, 1700, clamp(kn * 1.5), 1.1 - 0.1 * kn)
        d = ImageDraw.Draw(c, "RGBA")
        heart(d, 900, 1565, 34 * kn, ROSE + (230,))
        heart(d, 905, 790, 24 * kn, (226, 150, 140, 230))
    card_intro(c, t, 50, "Doa untuk Orang Tua", "Dari Al-Qur’an", INK, ROSE, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Mereka merawat kita saat kecil…", "serif", 58, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("kini giliran kita mendoakan", "hand", 66, ROSE), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ROSE, t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 650, ROSE)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Doakan mereka,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("selagi ada maupun telah tiada", "serif", 62, ROSE, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 160, W - 50, 1760), (250, 244, 230), 248)
    card_text(c, t, *T_FAD, "“…dan ucapkanlah: Wahai Rabbku, sayangilah keduanya sebagaimana mereka berdua telah mendidikku di waktu kecil.” (QS. Al-Isra’: 24)\n\n“Ya Rabb kami, ampunilah aku, kedua orang tuaku, dan orang-orang beriman pada hari terjadinya hisab.” (QS. Ibrahim: 41 · doa Nabi Ibrahim ‘alaihissalam)",
              "AL-QUR’AN · AL-ISRA’: 24 · IBRAHIM: 41", INK, ROSE, y=900, size=42, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ROSE, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 2500, seed=501, lfo=0.05, depth=0.3) * 0.01
    # kotak musik lembut
    notes = [523.3, 659.3, 784.0, 659.3, 587.3, 698.5, 880.0, 698.5]
    mb = np.zeros(m, np.float32)
    tt = 1.0; j = 0
    while tt < DUR - 3:
        f = notes[j % len(notes)] / 2; st = int(tt * SR); n = int(1.6 * SR)
        if st + n < m:
            v = np.arange(n) / SR
            mb[st:st + n] += (np.sin(2 * np.pi * f * v) + 0.3 * np.sin(4 * np.pi * f * v)) * np.exp(-v * 3) * 0.02
        tt += 0.9; j += 1
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (164.8, 0.3), (196, 0.3))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([mb + pad, mb * 0.9 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(5):
        place(s, sfx("paper", 500 + i), SEQ[i][0] + 0.25, 0.16, pan=-0.4 if PHOTOS[i][0][0] < 540 else 0.4)
    place(s, sfx("pen", 506), SEQ[5][0] + 0.3, 0.12)
    place(s, sfx("sparkle", 507), T_MSG[0], 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Kedua Orang Tua 🤍
Seri Dzikir Harian #50

1️⃣ {PH[0][0]}
{PH[0][1]}
"{PH[0][2]}" (QS. Al-Isra': 24)

2️⃣ {PH[1][0]}
{PH[1][1]}
"{PH[1][2]}" (QS. Ibrahim: 41)

📖 Dalil
Allah Ta'ala berfirman: "Dan rendahkanlah dirimu terhadap keduanya dengan penuh kasih sayang, dan ucapkanlah: Wahai Rabbku, sayangilah keduanya sebagaimana mereka berdua telah mendidikku di waktu kecil." (QS. Al-Isra': 24)
Dan doa Nabi Ibrahim 'alaihissalam: "Ya Rabb kami, ampunilah aku, kedua orang tuaku, dan orang-orang beriman pada hari terjadinya hisab." (QS. Ibrahim: 41)

Langkah pertama, suapan pertama, huruf pertama… semuanya dari mereka. Jangan lupa doakan setiap hari, selagi mereka ada maupun setelah tiada 🤲

💾 Simpan · 📤 Bagikan (tag yang ingin mendoakan orang tuanya)
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaorangtua #birrulwalidain #doauntukibu #doauntukayah #dzikir #dzikirharian #amalanharian #alquran #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 50", "sans", 32, ROSE, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa untuk", "serif", 128, INK, weight=600), W / 2, 350)
    paste(im, text_img("Orang Tua", "serif", 128, INK, weight=600), W / 2, 478)
    paste(im, text_img("rabbirhamhumaa…", "hand", 64, ROSE), W / 2, 610)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
