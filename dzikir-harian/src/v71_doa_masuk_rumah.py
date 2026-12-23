"""71 · Adab masuk rumah: menyebut nama Allah & salam (HR. Muslim 2018, QS. An-Nur 61). Gaya: rumah boneka potongan (dollhouse cutaway)."""
from common import *

NAME = "71_adab_masuk_rumah"
BG = (232, 222, 206); INK = (58, 44, 38); ACC = (196, 92, 58)
PH = [("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah", 120),
      ("السَّلَامُ عَلَيْكُمْ", "Assalaamu ‘alaikum", "Semoga keselamatan tercurah atas kalian", 110)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 3, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
X0, X1, YR, YM, YB = 170, 910, 960, 1310, 1660  # tepi rumah, garis atap, lantai tengah, dasar
ROOMS = [(X0 + 20, YR + 20, 535, YM - 10, (244, 214, 160), "kamar"), (545, YR + 20, X1 - 20, YM - 10, (214, 228, 200), "baca"),
         (X0 + 20, YM + 10, 420, YB - 20, (240, 200, 170), "pintu"), (430, YM + 10, 690, YB - 20, (250, 226, 170), "makan"),
         (700, YM + 10, X1 - 20, YB - 20, (206, 222, 236), "dapur")]


def lit(i, t):
    """ruang ke-i menyala; ruang pintu (2) menyala pertama saat masuk."""
    if FLAGS["cover"]: return 1.0
    order = [2, 3, 0, 4, 1]
    k = order.index(i)
    if k == 0: return ease(lin(t, SEQ[0][0] - 0.4, SEQ[0][0] + 0.6))
    s, e, n = SEQ[min(k, 5)]
    return ease(lin(t, s, e))


def room_art(d, i, box, a):
    x0, y0, x1, y1 = box[:4]
    c = lambda col: col + (int(255 * a),)
    if i == 0:  # kamar tidur
        d.rounded_rectangle((x0 + 30, y1 - 90, x0 + 230, y1 - 20), 14, fill=c((150, 110, 140)))
        d.rounded_rectangle((x0 + 30, y1 - 120, x0 + 90, y1 - 80), 12, fill=c((250, 246, 236)))
        d.rectangle((x0 + 250, y0 + 60, x0 + 330, y0 + 160), fill=c((120, 160, 200))); d.line([(x0 + 290, y0 + 60), (x0 + 290, y0 + 160)], fill=c((250, 246, 236)), width=5)
    elif i == 1:  # rak buku & kursi
        for r in range(3):
            d.rectangle((x1 - 190, y0 + 40 + r * 70, x1 - 30, y0 + 46 + r * 70), fill=c((120, 80, 56)))
            for b in range(6):
                d.rectangle((x1 - 182 + b * 25, y0 + 46 + r * 70 - 50 + (b % 3) * 6, x1 - 162 + b * 25, y0 + 40 + r * 70), fill=c([(196, 92, 58), (60, 110, 140), (220, 170, 60), (90, 140, 90)][(b + r) % 4]))
        d.rounded_rectangle((x0 + 40, y1 - 110, x0 + 150, y1 - 20), 16, fill=c((90, 140, 120)))
        d.ellipse((x0 + 170, y0 + 30, x0 + 230, y0 + 90), fill=c((250, 230, 160)))
    elif i == 2:  # pintu depan & gantungan
        d.rectangle((x0 + 50, y0 + 60, x0 + 160, y1), fill=c((140, 84, 50))); d.ellipse((x0 + 138, y0 + 190, x0 + 150, y0 + 202), fill=c((240, 200, 90)))
        d.rounded_rectangle((x0 + 30, y1 - 14, x0 + 180, y1 + 2), 6, fill=c((196, 92, 58)))
        d.line([(x0 + 200, y0 + 70), (x0 + 200, y1)], fill=c((120, 80, 56)), width=6)
    elif i == 3:  # meja makan
        d.rectangle((x0 + 30, y1 - 120, x1 - 30, y1 - 104), fill=c((140, 90, 60)))
        d.line([(x0 + 50, y1 - 104), (x0 + 50, y1)], fill=c((140, 90, 60)), width=8); d.line([(x1 - 50, y1 - 104), (x1 - 50, y1)], fill=c((140, 90, 60)), width=8)
        d.ellipse((x0 + 70, y1 - 150, x0 + 140, y1 - 118), fill=c((250, 246, 236))); d.ellipse((x0 + 150, y1 - 160, x0 + 200, y1 - 120), fill=c((220, 120, 60)))
        d.line([((x0 + x1) // 2, y0), ((x0 + x1) // 2, y0 + 70)], fill=c((80, 60, 50)), width=3)
        d.polygon([((x0 + x1) // 2 - 40, y0 + 110), ((x0 + x1) // 2 + 40, y0 + 110), ((x0 + x1) // 2, y0 + 70)], fill=c((240, 190, 90)))
    elif i == 4:  # dapur
        d.rectangle((x0 + 20, y1 - 130, x1 - 20, y1), fill=c((250, 246, 236)))
        for k in range(3): d.rectangle((x0 + 30 + k * 52, y1 - 120, x0 + 74 + k * 52, y1 - 10), outline=c((180, 170, 160)), width=3)
        d.ellipse((x0 + 50, y1 - 170, x0 + 110, y1 - 130), fill=c((70, 70, 80))); d.rectangle((x0 + 30, y0 + 40, x1 - 30, y0 + 90), fill=c((200, 210, 220)))


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for k in range(0, H, 46): d.line([(0, k), (W, k)], fill=(226, 214, 196), width=2)
    # tanah & bayangan
    d.rectangle((0, YB + 10, W, H), fill=(196, 176, 150))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((X0 + 20, YR - 120, X1 + 30, YB + 30), fill=(60, 40, 30, 90))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(c)
    # atap
    d.polygon([(X0 - 50, YR + 10), (540, YR - 300), (X1 + 50, YR + 10)], fill=(176, 72, 52))
    d.polygon([(X0 - 10, YR), (540, YR - 260), (X1 + 10, YR)], fill=(232, 222, 206))
    for k in range(1, 6): d.line([(X0 - 50 + k * 30, YR + 10 - k * 0), (540, YR - 300 + 0)], fill=(176, 72, 52), width=0)
    # cerobong
    d.rectangle((750, YR - 250, 810, YR - 130), fill=(176, 72, 52))
    # dinding & ruang
    d.rectangle((X0, YR, X1, YB), fill=(120, 84, 62))
    for i, box in enumerate(ROOMS):
        k = lit(i, t)
        dark = (70, 62, 70)
        d.rectangle(box[:4], fill=mix(dark, box[4], k))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i, box in enumerate(ROOMS):
        room_art(od, i, box, 0.35 + 0.65 * lit(i, t))
    c.alpha_composite(ov)
    for i, box in enumerate(ROOMS):
        k = lit(i, t)
        if k > 0:
            cx, cy = (box[0] + box[2]) // 2, box[1] + 30
            paste(c, radial_glow(140, (255, 220, 150, int(90 * k)), 1.5), cx, cy, 1)
    d = ImageDraw.Draw(c)
    d.line([(X0, YM), (X1, YM)], fill=(120, 84, 62), width=20)
    # gumpalan gelap pergi lewat cerobong saat rumah terang
    allk = sum(lit(i, t) for i in range(5)) / 5
    # asap hangat
    if allk > 0.95 or cov:
        for j in range(3):
            ph = (t * 0.3 + j / 3) % 1
            paste(c, radial_glow(int(40 + 40 * ph), (255, 255, 255, int(90 * (1 - ph))), 1.3), 780 + 30 * math.sin(ph * 5), YR - 260 - ph * 260, 1)
    card_intro(c, t, 71, "Adab Masuk Rumah", "Sebut nama Allah & ucapkan salam", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Sebelum melangkah masuk rumah,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("ucapkan dua kalimat ini…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 620, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Setan berkata:", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("“Tak ada tempat bermalam bagi kalian”", "serif", 54, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 244, 234), 250)
    card_text(c, t, *T_FAD, "“Apabila seseorang masuk rumahnya lalu menyebut nama Allah ketika masuk dan ketika makan, setan berkata (kepada teman-temannya): Tidak ada tempat bermalam dan tidak ada makan malam bagi kalian.”",
              "HR. MUSLIM NO. 2018 · LIHAT JUGA QS. AN-NUR: 61", INK, ACC, y=880, size=46)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=711, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.3), (261.6, 0.3), (349.2, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("thump", 711), SEQ[0][0] - 0.5, 0.18)  # pintu
    for i, (st, e, n) in enumerate(SEQ[1:5]):
        place(s, sfx("pop", 712 + i), st, 0.12, pan=-0.4 + 0.2 * i)  # saklar lampu
    place(s, sfx("whoosh", 719), SEQ[-1][1], 0.14)
    place(s, sfx("sparkle", 718), T_MSG[0], 0.18)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Adab Masuk Rumah: Bismillah & Salam 🏡
Seri Dzikir Harian #71

{PH[0][0]} — {PH[0][1]}
"{PH[0][2]}"

{PH[1][0]} — {PH[1][1]}
"{PH[1][2]}"

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila seseorang masuk rumahnya lalu menyebut nama Allah ketika masuk dan ketika makan, setan berkata (kepada teman-temannya): Tidak ada tempat bermalam dan tidak ada makan malam bagi kalian." (HR. Muslim no. 2018)

"Apabila kalian memasuki rumah-rumah, hendaklah kalian memberi salam (kepada penghuninya, yang berarti memberi salam) kepada diri kalian sendiri, salam yang ditetapkan dari sisi Allah, penuh berkah lagi baik." (QS. An-Nur: 61)

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#adabmasukrumah #bismillah #salam #rumahberkah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 71", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Adab Masuk", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Rumah", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("bismillah & salam", "hand", 62, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
