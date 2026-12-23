"""94 · Doa perbaikan agama, dunia & akhirat (HR. Muslim no. 2720). Gaya: diorama triptych — tiga panel berengsel yang menyala bergiliran."""
from common import *

NAME = "94_doa_perbaikan_agama_dunia_akhirat"
BG = (34, 30, 46); INK = (250, 240, 220); ACC = (240, 196, 110)
PH = [("اللَّهُمَّ أَصْلِحْ لِي دِينِيَ الَّذِي هُوَ عِصْمَةُ أَمْرِي", "Allaahumma ashlih lii diiniyal ladzii huwa ‘ishmatu amrii", "Ya Allah, perbaikilah agamaku yang menjadi penjaga urusanku", 64),
      ("وَأَصْلِحْ لِي دُنْيَايَ الَّتِي فِيهَا مَعَاشِي", "wa ashlih lii dun-yaayal latii fiihaa ma‘aasyii", "perbaikilah duniaku yang menjadi tempat hidupku", 76),
      ("وَأَصْلِحْ لِي آخِرَتِي الَّتِي فِيهَا مَعَادِي", "wa ashlih lii aakhiratil latii fiihaa ma‘aadii", "perbaikilah akhiratku yang menjadi tempat kembaliku", 76)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.4) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PY0, PY1 = 860, 1640
PANELS = [(70, 370), (390, 690), (710, 1010)]
LABELS = ["AGAMA", "DUNIA", "AKHIRAT"]


def scene(i):
    w, h = PANELS[i][1] - PANELS[i][0], PY1 - PY0
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if i == 0:  # agama: masjid kecil + bulan sabit, langit malam
        g = np.linspace(0, 1, h)[:, None, None]
        sky = np.array((30, 40, 90)) * (1 - g) + np.array((80, 70, 140)) * g
        im = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
        d.ellipse((190, 80, 250, 140), fill=(250, 240, 200)); d.ellipse((206, 72, 266, 132), fill=(36, 46, 96))
        d.rectangle((0, h - 160, w, h), fill=(50, 50, 80))
        d.rectangle((70, h - 360, 230, h - 160), fill=(230, 220, 200))
        d.ellipse((80, h - 470, 220, h - 300), fill=(230, 220, 200))
        d.rectangle((30, h - 520, 54, h - 160), fill=(220, 210, 190)); d.polygon([(30, h - 520), (54, h - 520), (42, h - 570)], fill=(220, 210, 190))
        d.rounded_rectangle((128, h - 260, 172, h - 160), 22, fill=(60, 50, 40))
        for x in (95, 195): d.rounded_rectangle((x - 12, h - 320, x + 12, h - 270), 12, fill=(250, 210, 120))
    elif i == 1:  # dunia: sawah & rumah, siang
        g = np.linspace(0, 1, h)[:, None, None]
        sky = np.array((140, 200, 240)) * (1 - g) + np.array((230, 240, 220)) * g
        im = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
        d.ellipse((30, 60, 110, 140), fill=(255, 220, 110))
        d.polygon([(0, h - 330), (150, h - 420), (w, h - 340), (w, h), (0, h)], fill=(120, 170, 90))
        for k in range(6):
            y = h - 300 + k * 50
            d.line([(0, y), (w, y - 20)], fill=(90, 140, 70), width=6)
        d.rectangle((150, h - 470, 260, h - 380), fill=(240, 220, 190)); d.polygon([(140, h - 470), (270, h - 470), (205, h - 530)], fill=(190, 80, 60))
        d.rectangle((192, h - 430, 218, h - 380), fill=(110, 70, 40))
        d.line([(60, h - 380), (60, h - 470)], fill=(110, 80, 50), width=10); d.ellipse((20, h - 540, 100, h - 440), fill=(90, 150, 80))
    else:  # akhirat: taman bercahaya, sungai, sinar
        g = np.linspace(0, 1, h)[:, None, None]
        sky = np.array((255, 236, 190)) * (1 - g) + np.array((250, 210, 170)) * g
        im = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
        for j in range(9):
            a = math.pi + j * math.pi / 8
            d.line([(w / 2, 200), (w / 2 + 400 * math.cos(a), 200 + 400 * math.sin(a))], fill=(255, 250, 220), width=10)
        d.polygon([(0, h - 300), (w, h - 360), (w, h), (0, h)], fill=(130, 190, 110))
        d.polygon([(w / 2 - 20, h - 330), (w / 2 + 20, h - 330), (w / 2 + 110, h), (w / 2 - 110, h)], fill=(140, 200, 230))
        for x, y, r in ((50, h - 420, 60), (250, h - 450, 54), (90, h - 230, 40), (230, h - 220, 44)):
            d.line([(x, y + r), (x, y + r + 70)], fill=(110, 80, 50), width=8)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(100, 170, 90))
            for q in range(4):
                fx, fy = x + r * 0.6 * math.cos(q * 1.7), y + r * 0.6 * math.sin(q * 1.7)
                d.ellipse((fx - 7, fy - 7, fx + 7, fy + 7), fill=(240, 120, 110))
    return im


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array(BG) * (1 - g) + np.array((20, 16, 28)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1700, W, H), fill=(60, 40, 30))
    _c["bg"] = im
    _c["scenes"] = [scene(i) for i in range(3)]
    return _c


def lit(i, t):
    if FLAGS["cover"]: return 1.0
    v = 0.0
    for j, (s, e, _) in enumerate(SEQ):
        if j % 3 == i:
            v = max(v, ease(lin(t, s - 0.2, s + 0.8)) * (0.55 if j < 3 else 1.0))
    # setelah semua, ketiganya menyala penuh
    return max(v, ease(lin(t, SEQ[-1][1], SEQ[-1][1] + 1.5)))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c, "RGBA")
    active = None
    for j, (s, e, _) in enumerate(SEQ):
        if s <= t < e + 0.8: active = j % 3
    for i, (x0, x1) in enumerate(PANELS):
        L = lit(i, t)
        sc = A["scenes"][i]
        # gelapkan panel yang belum menyala
        arr = np.asarray(sc).astype(np.float32)
        arr[..., :3] *= 0.25 + 0.75 * L
        img = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
        pop = 1.0 + (0.03 if active == i else 0) * math.sin(min(1, (t % 100)) * 3.14)
        dy = -14 if active == i and not cov else 0
        # bingkai kayu berengsel dengan atap lengkung
        fx0, fx1 = x0 - 14, x1 + 14
        d.rounded_rectangle((fx0 + 8, PY0 - 70 + dy + 10, fx1 + 8, PY1 + 24 + dy + 10), 20, fill=(0, 0, 0, 90))
        d.rounded_rectangle((fx0, PY0 - 70 + dy, fx1, PY1 + 24 + dy), 20, fill=(150, 100, 60, 255))
        m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), 12, fill=255)
        ImageDraw.Draw(m).pieslice((0, -img.width * 0.5, img.width, img.width * 0.5), 0, 180, fill=255)
        c.paste(img, (x0, PY0 + dy), m)
        d.ellipse((fx0 + (fx1 - fx0) / 2 - 10, PY0 - 56 + dy, fx0 + (fx1 - fx0) / 2 + 10, PY0 - 36 + dy), fill=ACC + (255,))
        paste(c, text_img(LABELS[i], "sans", 30, ACC if L > 0.5 else (140, 120, 90), weight=700, track=5), (x0 + x1) / 2, PY1 + 70 + dy)
        if L > 0.05:
            paste(c, radial_glow(220, ACC + (int(60 * L),), 1.4), (x0 + x1) / 2, PY0 + 200, 1)
    # engsel
    for xg in (380, 700):
        for yg in (PY0 + 60, PY1 - 60):
            d.rounded_rectangle((xg - 8, yg - 26, xg + 8, yg + 26), 6, fill=(200, 170, 110, 255))
    card_intro(c, t, 94, "Doa Perbaikan Hidup", "Agama, dunia & akhirat", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Satu doa untuk tiga urusan", "serif", 66, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("yang paling penting dalam hidup", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 3 + 1, 3, 730, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Agama yang benar menata", "serif", 66, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("dunia dan akhiratmu", "serif", 74, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (28, 24, 40), 246)
    card_text(c, t, *T_FAD, "“Allaahumma ashlih lii diiniyal ladzii huwa ‘ishmatu amrii, wa ashlih lii dun-yaayal latii fiihaa ma‘aasyii, wa ashlih lii aakhiratil latii fiihaa ma‘aadii, waj‘alil hayaata ziyaadatan lii fii kulli khair, waj‘alil mauta raahatan lii min kulli syarr.”",
              "HR. MUSLIM NO. 2720", INK, ACC, y=880, size=42, label="DALIL", says="Di antara doa Rasulullah shallallahu ‘alaihi wa sallam:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=941, lfo=0.06, depth=0.4) * 0.01
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.35), (261.6, 0.25), (329.6, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("tick", 940 + i), st - 0.1, 0.1, pan=(-0.6, 0.0, 0.6)[i % 3])  # engsel/saklar lampu panel
        place(s, sfx("sparkle", 946 + i), st + 0.3, 0.06, pan=(-0.6, 0.0, 0.6)[i % 3])
    place(s, sfx("sparkle", 949), SEQ[-1][1] + 0.6, 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Perbaikan Agama, Dunia & Akhirat 🕌🏡🌿
Seri Dzikir Harian #94

{PH[0][0]}،
{PH[1][0]}،
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

Lanjutan doanya: "...waj'alil hayaata ziyaadatan lii fii kulli khair, waj'alil mauta raahatan lii min kulli syarr" (jadikanlah hidup ini tambahan bagiku dalam setiap kebaikan, dan jadikanlah kematian sebagai istirahat bagiku dari setiap keburukan).

📖 Dalil
Diriwayatkan dari Abu Hurairah radhiyallahu 'anhu, ini termasuk doa yang dibaca Rasulullah shallallahu 'alaihi wa sallam. (HR. Muslim no. 2720)

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#allahummaashlihlidini #doaperbaikandiri #doaduniaakhirat #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 94", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Perbaikan", "serif", 120, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Hidup", "serif", 124, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("agama · dunia · akhirat", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
