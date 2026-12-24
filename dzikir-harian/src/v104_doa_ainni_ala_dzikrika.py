"""104 · "Allaahumma a'innii 'alaa dzikrika wa syukrika wa husni 'ibaadatik" (HR. Abu Dawud 1522). Gaya: roda gigi kuningan steampunk — tiga roda yang saling menggerakkan."""
from common import *

NAME = "104_doa_ainni_ala_dzikrika"
BG = (34, 26, 22); INK = (248, 236, 214); ACC = (232, 178, 92); BRASS = (196, 150, 70); COPPER = (184, 110, 70); STEEL = (150, 156, 160)
PH = [("اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ", "Allaahumma a‘innii ‘alaa dzikrik", "Ya Allah, tolonglah aku untuk selalu mengingat-Mu", 86),
      ("وَشُكْرِكَ", "wa syukrik", "bersyukur kepada-Mu", 124),
      ("وَحُسْنِ عِبَادَتِكَ", "wa husni ‘ibaadatik", "dan beribadah kepada-Mu dengan sebaik-baiknya", 108)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.4) for p in PH] * 3, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
# (x, y, radius, gigi, warna, label)
GEARS = [(330, 1060, 190, 16, BRASS, "DZIKIR"), (700, 1240, 150, 12, COPPER, "SYUKUR"), (400, 1500, 170, 14, STEEL, "IBADAH")]

_c = {}
def gear_img(r, n, col):
    s = 2 * r + 40
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = cy = s / 2; ro, ri = r + 18, r - 4
    pts = []
    for k in range(n * 4):
        a = k * 2 * math.pi / (n * 4)
        rr = ro if k % 4 in (1, 2) else ri
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
    dark = mix(col, (0, 0, 0), 0.35); light = mix(col, (255, 255, 255), 0.35)
    d.ellipse((cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82), fill=dark)
    d.ellipse((cx - r * 0.74, cy - r * 0.74, cx + r * 0.74, cy + r * 0.74), fill=col)
    for k in range(5):   # jari-jari berlubang
        a = k * 2 * math.pi / 5
        x, y = cx + r * 0.45 * math.cos(a), cy + r * 0.45 * math.sin(a)
        d.ellipse((x - r * 0.17, y - r * 0.17, x + r * 0.17, y + r * 0.17), fill=dark)
    d.ellipse((cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18), fill=light)
    d.ellipse((cx - r * 0.08, cy - r * 0.08, cx + r * 0.08, cy + r * 0.08), fill=(40, 30, 24))
    return im


def assets():
    if _c: return _c
    _c["g"] = [gear_img(r, n, col) for x, y, r, n, col, _ in GEARS]
    bg = Image.new("RGBA", (W, H), BG + (255,))
    nz = (value_noise(W // 4, H // 4, 30, 3, 1041) * 30).astype(np.int16)
    arr = np.asarray(bg).astype(np.int16)
    arr[..., :3] += np.repeat(np.repeat(nz, 4, 0), 4, 1)[:H, :W, None] - 15
    bg = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(bg)
    for x, y in ((90, 820), (990, 820), (90, 1760), (990, 1760)):   # paku keling
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(120, 96, 64))
    _c["bg"] = bg
    return _c


def engaged(i, t):
    """Roda ke-i mulai berputar sejak frasanya pertama dibaca."""
    if FLAGS["cover"]: return 1.0
    s = SEQ[i][0]
    return ease(lin(t, s, s + 1.2))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c, "RGBA")
    # sudut: roda berikutnya ikut bergerak, arah berlawanan, rasio gigi
    base = 0.0 if not cov else 20.0
    if not cov:
        # integrasi kecepatan sederhana: kecepatan naik saat semua roda terhubung
        base = sum(max(0.0, min(t, e + 1.5) - s) * 28 for s, e, _ in SEQ)
    angs = [base, -base * GEARS[0][3] / GEARS[1][3], base * GEARS[0][3] / GEARS[2][3]]
    for i, (x, y, r, n, col, lab) in enumerate(GEARS):
        k = engaged(i, t)
        a = angs[i] * k + (360 / n / 2 if i == 1 else 0)
        g = A["g"][i].rotate(a, resample=Image.BICUBIC)
        sh = Image.new("RGBA", g.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (0, 0), g)
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (int(x - g.width / 2 + 14), int(y - g.height / 2 + 18)))
        gg = g if k > 0.05 else Image.blend(Image.new("RGBA", g.size, (0, 0, 0, 0)), g, 0.6)
        c.alpha_composite(gg, (int(x - g.width / 2), int(y - g.height / 2)))
        # pelat nama
        lw = 190
        d.rounded_rectangle((x - lw / 2, y + r + 26, x + lw / 2, y + r + 70), 10, fill=(60, 44, 32), outline=ACC if k > 0.5 else (100, 80, 60), width=3)
        paste(c, text_img(lab, "sans", 24, ACC if k > 0.5 else (150, 130, 110), weight=700, track=6), x, y + r + 48)
    # pipa uap & pengukur tekanan
    d.rectangle((860, 840, 900, 1060), fill=(110, 84, 56))
    px, py = 880, 900
    d.ellipse((px - 90, py - 90 + 140, px + 90, py + 90 + 140), fill=(230, 220, 196), outline=BRASS, width=10)
    nd = len(SEQ) if cov else sum(t >= e for s, e, _ in SEQ)
    ang = math.radians(-220 + 260 * nd / len(SEQ))
    d.line([(px, py + 140), (px + 70 * math.cos(ang), py + 140 + 70 * math.sin(ang))], fill=(160, 40, 30), width=6)
    d.ellipse((px - 10, py + 130, px + 10, py + 150), fill=(60, 40, 30))
    card_intro(c, t, 104, "Tolonglah Aku, ya Allah", "Wasiat Rasulullah kepada Mu‘adz", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("“Wahai Mu‘adz, aku mencintaimu…”", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("jangan tinggalkan doa ini setiap akhir shalat", "hand", 52, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 680, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dzikir, syukur, ibadah:", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("semua butuh pertolongan Allah", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (26, 20, 16), 245)
    card_text(c, t, *T_FAD, "Rasulullah memegang tanganku dan bersabda: “Wahai Mu‘adz, demi Allah, sungguh aku mencintaimu. Aku berwasiat kepadamu: jangan engkau tinggalkan di setiap akhir shalat untuk mengucapkan: Allaahumma a‘innii ‘alaa dzikrika wa syukrika wa husni ‘ibaadatik.”",
              "HR. ABU DAWUD NO. 1522", INK, ACC, y=900, size=44, label="DALIL", says="Dari Mu‘adz bin Jabal radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 500, seed=1041, lfo=0.05, depth=0.3) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.3), (196, 0.2), (246.9, 0.1))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    # detak mekanis lembut setelah roda berputar
    k = 0
    tt = SEQ[0][0]
    while tt < t1 + 2:
        place(s, sfx("tick", 1042 + k % 17), tt, 0.035, pan=(-0.3, 0.3)[k % 2]); k += 1; tt += 0.5
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1060 + i), st + 0.2, 0.12)
        n = int(1.6 * SR); uu = np.arange(n) / SR
        f = (392, 493.9, 587.3)[i % 3]
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.8) * 0.025
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa "Allaahumma A‘innii ‘alaa Dzikrika" ⚙️
Seri Dzikir Harian #104

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari Mu'adz bin Jabal radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam memegang tangannya dan bersabda: "Wahai Mu'adz, demi Allah, sungguh aku mencintaimu. Aku berwasiat kepadamu: jangan engkau tinggalkan di setiap akhir shalat untuk mengucapkan doa ini." (HR. Abu Dawud no. 1522)

Dzikir, syukur, dan ibadah yang baik — ketiganya hanya bisa kita jalani dengan pertolongan Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasetelahshalat #allahummaainni #wasiatnabi #muadzbinjabal #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 104", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tolonglah Aku", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("untuk Mengingat-Mu", "serif", 96, ACC, weight=600), W / 2, 460)
    paste(im, text_img("a‘innii ‘alaa dzikrika wa syukrika…", "hand", 56, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
