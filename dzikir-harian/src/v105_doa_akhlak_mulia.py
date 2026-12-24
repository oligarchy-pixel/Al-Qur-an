"""105 · "Allaahumma ahsanta khalqii fa ahsin khuluqii" (HR. Ahmad 3823). Gaya: roda tembikar — gumpalan tanah liat dibentuk perlahan menjadi bejana indah."""
from common import *
from common import _fft_filter

NAME = "105_doa_memohon_akhlak_mulia"
BG = (236, 222, 204); INK = (64, 40, 28); ACC = (176, 84, 48); CLAY = (190, 120, 84); GLAZE = (40, 120, 130)
PH = [("اللَّهُمَّ أَحْسَنْتَ خَلْقِي", "Allaahumma ahsanta khalqii", "Ya Allah, Engkau telah membaguskan penciptaanku (rupaku)", 98),
      ("فَأَحْسِنْ خُلُقِي", "fa ahsin khuluqii", "maka baguskanlah pula akhlakku", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 4, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, BASEY = 540, 1500


def shape_k(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / len(SEQ)


def profile(k):
    """Jari-jari bejana terhadap tinggi (0 bawah..1 atas), dari gumpalan -> vas."""
    hgt = 230 + 330 * k
    ys = np.linspace(0, 1, 60)
    lump = 210 * np.sqrt(np.clip(1 - (ys - 0.05) ** 2 / 0.95 ** 2, 0, 1)) * (1 - 0.3 * ys)
    vase = 120 + 110 * np.sin(np.pi * np.clip(ys / 0.75, 0, 1)) ** 1.3
    vase = np.where(ys > 0.72, 70 + 30 * ((ys - 0.72) / 0.28) ** 2 * 3, vase)
    vase = np.minimum(vase, 260)
    r = lump * (1 - k) + vase * k
    return ys, r, hgt


def frame(t):
    cov = FLAGS["cover"]
    c = vgrad(W, H, [(0, BG), (0.7, (226, 206, 184)), (1, (200, 176, 150))]); d = ImageDraw.Draw(c, "RGBA")
    # jendela studio & rak
    d.rectangle((0, 1640, W, H), fill=(150, 110, 80))
    d.rectangle((60, 820, 340, 1060), fill=(250, 244, 230)); d.rectangle((60, 820, 340, 1060), outline=(170, 130, 96), width=10)
    d.line([(200, 820), (200, 1060)], fill=(170, 130, 96), width=8); d.line([(60, 940), (340, 940)], fill=(170, 130, 96), width=8)
    d.rectangle((760, 900, 1020, 916), fill=(150, 110, 80))
    for q, (col, h) in enumerate((((120, 150, 160), 90), ((200, 160, 110), 70), ((150, 90, 70), 100))):
        x = 800 + q * 80
        d.rounded_rectangle((x - 26, 900 - h, x + 26, 900), 14, fill=col)
    # roda
    d.ellipse((CX - 320, BASEY - 50, CX + 320, BASEY + 70), fill=(110, 80, 60))
    d.ellipse((CX - 300, BASEY - 56, CX + 300, BASEY + 44), fill=(150, 116, 90))
    for q in range(10):   # garis roda berputar
        a = q * 2 * math.pi / 10 + t * 4
        d.line([(CX + 280 * math.cos(a), BASEY - 6 + 46 * math.sin(a)), (CX + 200 * math.cos(a), BASEY - 6 + 33 * math.sin(a))], fill=(130, 100, 78), width=4)
    d.polygon([(CX - 120, BASEY + 60), (CX + 120, BASEY + 60), (CX + 80, 1660), (CX - 80, 1660)], fill=(90, 64, 48))
    k = shape_k(t)
    gl = 1.0 if cov else ease(lin(t, t1 - 2, t1 + 2))   # glasir di akhir
    ys, rr, hgt = profile(k)
    # bejana: shading silinder halus per piksel (numpy)
    top = int(BASEY - 20 - hgt); bot = BASEY - 20
    yy = np.arange(top, bot)
    ry = np.interp((bot - yy) / hgt, ys, rr)
    xs = np.arange(CX - 270, CX + 270)
    U = (xs[None, :] - CX) / np.maximum(ry[:, None], 1)
    inside = np.abs(U) <= 1
    shade = 0.62 + 0.5 * np.cos(np.clip(U + 0.35, -1.6, 1.6) * 1.1)
    shade += 0.05 * np.sin((bot - yy)[:, None] * 0.35) * (1 - gl)
    base_col = np.array(mix(CLAY, GLAZE, gl), np.float32)
    img = np.zeros((len(yy), len(xs), 4), np.uint8)
    img[..., :3] = np.clip(base_col[None, None, :] * shade[..., None], 0, 255).astype(np.uint8)
    img[..., 3] = (np.clip(1.5 - np.abs(U) * 1.5 + (1 - np.abs(U)) * 40, 0, 1) * 255 * inside).astype(np.uint8)
    c.alpha_composite(Image.fromarray(img), (CX - 270, top))
    # alur spiral (bekas jari) bergerak menandakan berputar
    if gl < 0.9:
        for q in range(12):
            yq = (q / 12 + t * 0.0) % 1
            j = int(yq * (len(ys) - 1))
            y = BASEY - 20 - ys[j] * hgt
            ph = (t * 3 + q * 0.7) % (2 * math.pi)
            x = CX + rr[j] * math.sin(ph) * 0.9
            if math.cos(ph) > 0:
                d.line([(x - 18, y), (x + 18, y)], fill=mix(CLAY, (110, 60, 40), 0.5) + (int(160 * (1 - gl)),), width=3)
    # kilau glasir
    if gl > 0:
        top = BASEY - 20 - hgt
        d.line([(CX - rr[30] * 0.45, BASEY - 20 - 0.5 * hgt - 120), (CX - rr[30] * 0.45, BASEY - 20 - 0.5 * hgt + 120)], fill=(255, 255, 255, int(60 * gl)), width=10)
        d.ellipse((CX - rr[-1], top - 14, CX + rr[-1], top + 14), fill=mix(GLAZE, (0, 0, 0), 0.4))
    # tangan pembentuk: dua siluet lembut di sisi
    if not cov and 0 < k < 0.999 and gl < 0.5:
        j = int(len(ys) * (0.3 + 0.4 * (0.5 + 0.5 * math.sin(t * 0.8))))
        y = BASEY - 20 - ys[j] * hgt
        for sgn in (-1, 1):
            x = CX + sgn * (rr[j] + 30)
            d.ellipse((x - 34, y - 60, x + 34, y + 60), fill=(220, 170, 130, 160))
    card_intro(c, t, 105, "Memohon Akhlak Mulia", "Rupa telah dibaguskan, mohon akhlak pun begitu", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Allah membentuk rupa kita…", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mohonlah agar akhlak pun dibentuk indah", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 4, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 4, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Khalq yang baik,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("semoga khuluq pun baik", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 242, 230), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma ahsanta khalqii fa ahsin khuluqii — Ya Allah, Engkau telah membaguskan penciptaanku, maka baguskanlah akhlakku.”",
              "HR. AHMAD NO. 3823 (SHAHIH)", INK, ACC, y=900, size=48, label="DALIL", says="Dari ‘Abdullah bin Mas‘ud radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    hum = (np.sin(2 * np.pi * 55 * u) * 0.5 + np.sin(2 * np.pi * 110 * u) * 0.2) * 0.006 * np.clip(u / 4, 0, 1)   # dengung roda
    x = noise_bed(DUR, 300, 2500, seed=1051, lfo=0.3, depth=0.3) * 0.006 + np.stack([hum, hum], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.35), (261.6, 0.25))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int((e - st) * SR); uu = np.arange(n) / SR
        wet = _fft_filter(np.random.default_rng(1052 + i).standard_normal(n), 200, 1500) * np.sin(np.pi * uu / uu[-1]) * 0.004
        place(s, np.stack([wet, wet], 1).astype(np.float32), st, 1.0)
        n = int(1.6 * SR); uu = np.arange(n) / SR
        f = (329.6, 392)[i % 2] * (1 + 0.06 * (i // 2))
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.6) * 0.024
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("sparkle", 1059), t1 - 0.5, 0.18)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Akhlak Mulia 🏺
Seri Dzikir Harian #105

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari 'Abdullah bin Mas'ud radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam biasa berdoa: "Allaahumma ahsanta khalqii fa ahsin khuluqii." (HR. Ahmad no. 3823, dinilai shahih oleh al-Albani)

Rupa adalah pemberian, akhlak adalah perjuangan. Mohonlah kepada Allah agar keduanya dibaguskan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaakhlak #akhlakmulia #ahsintakhuluqi #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 105", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Akhlak Mulia", "serif", 116, ACC, weight=600), W / 2, 460)
    paste(im, text_img("ahsanta khalqii fa ahsin khuluqii", "hand", 58, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
