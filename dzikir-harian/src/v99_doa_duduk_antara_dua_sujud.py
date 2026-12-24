"""99 · Doa duduk di antara dua sujud (HR. Tirmidzi 284, Abu Dawud 850). Gaya: kaleidoskop — lima permohonan, lima warna permata yang berputar simetris."""
from common import *

NAME = "99_doa_duduk_di_antara_dua_sujud"
BG = (20, 14, 30); INK = (246, 240, 250); ACC = (255, 200, 120)
PH = [("اللَّهُمَّ اغْفِرْ لِي", "Allaahummaghfir lii", "Ya Allah, ampunilah aku", 104),
      ("وَارْحَمْنِي", "warhamnii", "rahmatilah aku", 120),
      ("وَاجْبُرْنِي", "wajburnii", "cukupkanlah (tutupilah) kekuranganku", 120),
      ("وَاهْدِنِي", "wahdinii", "berilah aku petunjuk", 120),
      ("وَارْزُقْنِي", "warzuqnii", "dan berilah aku rezeki", 120)]
PAL = [(240, 90, 110), (255, 170, 80), (250, 220, 110), (90, 200, 170), (120, 140, 255)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.0) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R = 540, 1270, 440

_c = {}
def assets():
    if _c: return _c
    m = Image.new("L", (R * 2, R * 2), 0)
    # irisan 30° (dari arah atas, ke kanan)
    pts = [(R, R)] + [(R + R * math.sin(math.radians(a)), R - R * math.cos(math.radians(a))) for a in np.linspace(0, 30.5, 20)]
    ImageDraw.Draw(m).polygon(pts, fill=255)
    _c["wedge"] = m
    cm = Image.new("L", (R * 2, R * 2), 0); ImageDraw.Draw(cm).ellipse((4, 4, R * 2 - 4, R * 2 - 4), fill=255)
    _c["circle"] = cm
    return _c


def layer_k(j, t):
    """Kekuatan warna permohonan ke-j (0..1), menyala saat dibaca, tetap setengah sesudahnya."""
    if FLAGS["cover"]: return 1.0
    v = 0.0
    for i, (s, e, _) in enumerate(SEQ):
        if i % 5 == j:
            v = max(v, 0.55 * ease(lin(t, s, e)) + 0.45 * window(t, s, e + 1.2, 0.4, 0.8))
    return v


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    paste(c, radial_glow(700, (70, 40, 90, 160), 1.4), CX, CY, 1)
    # gambar satu irisan
    sl = Image.new("RGBA", (R * 2, R * 2), (34, 24, 48, 255)); d = ImageDraw.Draw(sl, "RGBA")
    rot = t * 6
    for j in range(5):
        k = layer_k(j, t)
        if k <= 0.01: continue
        col = PAL[j]
        for q in range(4):
            rr = 60 + ((q * 97 + j * 53 + t * (14 + j * 3)) % (R - 60))
            ang = math.radians(4 + ((q * 37 + j * 11 + t * (5 + j)) % 24))
            x = R + rr * math.sin(ang); y = R - rr * math.cos(ang)
            sz = (18 + 26 * k) * (0.7 + 0.3 * math.sin(t * 1.3 + q + j))
            if j % 2 == 0:
                d.ellipse((x - sz, y - sz, x + sz, y + sz), fill=col + (int(220 * k),))
            else:
                d.polygon([(x, y - sz * 1.3), (x + sz, y), (x, y + sz * 1.3), (x - sz, y)], fill=col + (int(220 * k),))
        d.line([(R, R), (R + R * math.sin(math.radians(12 + j * 3)), R - R * math.cos(math.radians(12 + j * 3)))], fill=col + (int(120 * k),), width=4)
    w1 = Image.new("RGBA", sl.size, (0, 0, 0, 0)); w1.paste(sl, (0, 0), A["wedge"])
    w2 = w1.transpose(Image.FLIP_LEFT_RIGHT)
    pair = Image.alpha_composite(w1, w2)  # 60° simetris
    kal = Image.new("RGBA", sl.size, (0, 0, 0, 0))
    for q in range(6):
        kal.alpha_composite(pair.rotate(q * 60 + rot, resample=Image.BICUBIC, center=(R, R)))
    out = Image.new("RGBA", sl.size, (0, 0, 0, 0)); out.paste(kal, (0, 0), A["circle"])
    c.alpha_composite(out, (CX - R, CY - R))
    d = ImageDraw.Draw(c, "RGBA")
    d.ellipse((CX - R, CY - R, CX + R, CY + R), outline=(200, 170, 110), width=10)
    d.ellipse((CX - R - 18, CY - R - 18, CX + R + 18, CY + R + 18), outline=(120, 96, 60), width=4)
    # pusat: lima titik permohonan
    for j in range(5):
        a = -math.pi / 2 + j * 2 * math.pi / 5
        x, y = CX + 60 * math.cos(a), CY + 60 * math.sin(a)
        k = layer_k(j, t)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=mix((60, 50, 70), PAL[j], max(0.25, k)))
    card_intro(c, t, 99, "Doa di Antara Dua Sujud", "Lima permohonan dalam satu duduk", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Duduk sebentar di antara sujud…", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lima hal terbaik yang kita minta", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 5, 5, 690, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ampunan, rahmat, kecukupan,", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("petunjuk, dan rezeki", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (16, 10, 24), 245)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam membaca di antara dua sujud: “Allaahummaghfir lii, warhamnii, wajburnii, wahdinii, warzuqnii.”",
              "HR. TIRMIDZI NO. 284 · ABU DAWUD NO. 850", INK, ACC, y=880, size=50, label="DALIL", says="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma:")
    a = window(t, *T_FAD, 0.7, 0.6)
    paste(c, text_img("Dalam riwayat Abu Dawud: “wa ‘aafinii” (berilah aku keselamatan) sebagai ganti “wajburnii”.", "sans", 28, (200, 190, 210), max_w=860), W / 2, 1330, a)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=991, lfo=0.07, depth=0.35) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.35), (261.6, 0.25), (329.6, 0.12))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    scale = (523.3, 587.3, 659.3, 784, 880)
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(2.2 * SR); uu = np.arange(n) / SR
        f = scale[i % 5]
        chime = (np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(2 * np.pi * f * 2 * uu) + 0.2 * np.sin(2 * np.pi * f * 3.9 * uu)) * np.exp(-uu * 2.0) * 0.018
        place(s, np.stack([chime, chime], 1).astype(np.float32), st + 0.4, 1.0, pan=(i % 5 - 2) * 0.25)
        place(s, sfx("sparkle", 992 + i), e, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Duduk di Antara Dua Sujud 🌸
Seri Dzikir Harian #99

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}، {PH[4][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}, {PH[4][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}, {PH[4][2]}."

📖 Dalil
Dari Ibnu 'Abbas radhiyallahu 'anhuma: Nabi shallallahu 'alaihi wa sallam membaca doa ini di antara dua sujud. (HR. Tirmidzi no. 284; Abu Dawud no. 850 dengan lafaz "wa 'aafinii" sebagai ganti "wajburnii")

Lima permohonan dalam beberapa detik duduk: ampunan, rahmat, kecukupan, petunjuk, dan rezeki 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaduduk #antaraduasujud #bacaanshalat #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 99", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa di Antara", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Dua Sujud", "serif", 116, INK, weight=600), W / 2, 460)
    paste(im, text_img("ighfir lii, warhamnii, wajburnii…", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
