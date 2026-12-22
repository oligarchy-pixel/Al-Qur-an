"""33 · Adab bersin: Alhamdulillah, Yarhamukallah, Yahdiikumullah (HR. Bukhari 6224). Gaya: antarmuka percakapan (chat) yang bergulir."""
from common import *
from common import _fft_filter

NAME = "33_doa_bersin"
BG = (236, 240, 236); INK = (24, 40, 44); TEAL = (18, 120, 110); MINT = (214, 242, 230); WHITE = (255, 255, 255); MUTED = (120, 136, 140)
M = [  # (pengirim, arab, latin, arti, klip, waktu tampil)
    ("A", None, "*bersin* 🤧", None, None, 6.2),
    ("A", "الْحَمْدُ لِلَّهِ", "Alhamdulillaah", "Segala puji bagi Allah", "alhamdulillah", 8.0),
    ("B", "يَرْحَمُكَ اللهُ", "Yarhamukallaah", "Semoga Allah merahmatimu", "yarham", 11.4),
    ("A", "يَهْدِيكُمُ اللهُ وَيُصْلِحُ بَالَكُمْ", "Yahdiikumullaahu wa yushlihu baalakum", "Semoga Allah memberimu petunjuk dan memperbaiki keadaanmu", "yahdi", 15.2),
]
REP, t_rep = seq(["alhamdulillah", "yarham", "yahdi"], 21.0, 2.0)
T_SUM = (t_rep + 0.3, t_rep + 7.5)
T_FAD = (T_SUM[1] + 0.2, T_SUM[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
TOP, BOT = 300, 1660


def bubble(i):
    snd, ar, la, me, clip, t0 = M[i]
    parts = []
    if ar: parts.append(text_img(ar, "amiri_b", 84, INK, max_w=780, gap=1.3))
    parts.append(text_img(la.replace(" 🤧", ""), "serif" if ar else "sans", 44 if ar else 40, TEAL if ar else MUTED, max_w=780, weight=700 if ar else 500))
    if me: parts.append(text_img(me, "sans", 31, MUTED, max_w=760, weight=400))
    w = max(p.width for p in parts) + 70
    h = sum(p.height for p in parts) + 56 + 8 * (len(parts) - 1)
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill = WHITE if snd == "A" else MINT
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 34 * S, fill=fill + (255,))
    im = im.resize((w, h), Image.LANCZOS)
    y = 28
    for p in parts:
        im.alpha_composite(p, ((w - p.width) // 2 if ar else 35, y)); y += p.height + 8
    sh = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    al = Image.new("L", sh.size, 0); al.paste(im.getchannel("A"), (20, 26))
    sh.putalpha(al.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.18)))
    sh.alpha_composite(im, (20, 20))
    return sh


_c = {}
def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(bg)
    for y in range(0, H, 90):          # motif titik halus
        for x in range((y // 90) % 2 * 45, W, 90):
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(222, 228, 222))
    # header
    d.rectangle((0, 0, W, 190), fill=TEAL)
    for i, (cx, lab, col) in enumerate(((90, "A", (250, 196, 110)), (138, "B", (150, 210, 240)))):
        d.ellipse((cx - 36, 95 - 36, cx + 36, 95 + 36), fill=col, outline=TEAL, width=4)
    bg.alpha_composite(text_img("A", "sans", 30, INK, weight=700), (90 - 12, 95 - 22))
    bg.alpha_composite(text_img("B", "sans", 30, INK, weight=700), (138 - 12, 95 - 22))
    bg.alpha_composite(text_img("Adab Bersin", "sans", 38, WHITE, weight=700), (196, 52))
    bg.alpha_composite(text_img("kamu, teman", "sans", 26, (200, 236, 228), weight=400), (198, 106))
    # kolom ketik
    d.rectangle((0, H - 190, W, H), fill=(246, 248, 246))
    d.rounded_rectangle((40, H - 160, W - 150, H - 80), 40, fill=WHITE, outline=(214, 222, 216), width=2)
    d.ellipse((W - 130, H - 162, W - 46, H - 78), fill=TEAL)
    d.polygon([(W - 104, H - 140), (W - 64, H - 120), (W - 104, H - 100)], fill=WHITE)
    bg.alpha_composite(text_img("Tulis pesan…", "sans", 28, (170, 180, 180), weight=400), (80, H - 140))
    _c["bg"] = bg
    _c["b"] = [bubble(i) for i in range(len(M))]
    return _c


def layout(t):
    """posisi y tiap gelembung (sudah termasuk guliran)."""
    A = assets()
    ys = []; y = TOP
    for i, b in enumerate(A["b"]):
        ys.append(y); y += b.height + 24
    shown = [i for i in range(len(M)) if FLAGS["cover"] or t >= M[i][5]]
    bottom = (ys[shown[-1]] + A["b"][shown[-1]].height) if shown else TOP
    # guliran halus
    target = max(0, bottom - BOT)
    return ys, target


def frame(t):
    A = assets()
    c = A["bg"].copy()
    ys, scroll = layout(t)
    # animasikan scroll: interpolasi dari scroll sebelumnya
    prev = layout(t - 0.45)[1]
    sc = prev + (scroll - prev) * 0.6
    body = Image.new("RGBA", (W, BOT - 196), (0, 0, 0, 0))
    for i, b in enumerate(A["b"]):
        t0 = M[i][5]
        u = 1.0 if FLAGS["cover"] else lin(t, t0, t0 + 0.45)
        if u <= 0: continue
        snd = M[i][0]
        x = 40 if snd == "A" else W - 40 - b.width + 20
        y = ys[i] - sc + (1 - back_out(u)) * 60 - 196
        bb = b
        # sorot saat diulang
        for s, e, nm in REP:
            if nm == M[i][4]:
                hl = window(t, s - 0.2, e + 0.6, 0.25, 0.4)
                if hl > 0:
                    paste(body, radial_glow(int(b.width * 0.6), (18, 120, 110, 90), 1.4), x + b.width / 2, y + b.height / 2, hl)
        paste(body, bb, x + bb.width / 2 - 20, y + bb.height / 2, u, 0.9 + 0.1 * u)
    c.alpha_composite(body, (0, 196))
    # indikator mengetik
    if not FLAGS["cover"]:
        for i, (snd, ar, la, me, clip, t0) in enumerate(M):
            a = window(t, t0 - 1.4, t0, 0.2, 0.15)
            if a > 0:
                d = ImageDraw.Draw(c, "RGBA")
                bx = 60 if snd == "A" else W - 200
                by = BOT - 40
                d.rounded_rectangle((bx, by - 36, bx + 140, by + 36), 36, fill=(WHITE if snd == "A" else MINT) + (int(255 * a),))
                for j in range(3):
                    ph = math.sin(t * 8 - j * 0.8) * 0.5 + 0.5
                    d.ellipse((bx + 34 + j * 34 - 9, by - 9 - 6 * ph, bx + 34 + j * 34 + 9, by + 9 - 6 * ph), fill=MUTED + (int(255 * a),))
        a = window(t, REP[0][0] - 1.0, t_rep + 0.2, 0.4, 0.4)
        if a > 0:
            d = ImageDraw.Draw(c, "RGBA")
            d.rounded_rectangle((W / 2 - 200, 214, W / 2 + 200, 284), 35, fill=(24, 40, 44, int(225 * a)))
            paste(c, text_img("Ulangi bersama", "hand", 44, (250, 220, 150)), W / 2, 249, a)
    # intro & ringkasan sebagai lembar di atas chat
    for T_, kind in (((0.0, 4.6), "intro"), (T_SUM, "sum")):
        if FLAGS["cover"]: break
        a = window(t, *T_, 0.5, 0.5)
        if a <= 0: continue
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(10, 30, 32, int(215 * a)))
        c.alpha_composite(sh)
        if kind == "intro":
            card_intro(c, t, 33, "Adab Bersin", "Tiga kalimat, saling mendoakan", WHITE, (250, 210, 130), y=900)
        else:
            paste(c, text_img("RINGKASNYA", "sans", 30, (250, 210, 130), weight=700, track=8), W / 2, 420, a)
            rows = [("Yang bersin", "Alhamdulillaah", "الْحَمْدُ لِلَّهِ"), ("Yang mendengar", "Yarhamukallaah", "يَرْحَمُكَ اللهُ"), ("Yang bersin membalas", "Yahdiikumullaahu wa yushlihu baalakum", "يَهْدِيكُمُ اللهُ وَيُصْلِحُ بَالَكُمْ")]
            for j, (who, la, ar) in enumerate(rows):
                aj = a * ease(lin(t, T_[0] + 0.3 + j * 0.5, T_[0] + 0.9 + j * 0.5))
                y = 600 + j * 300
                paste(c, text_img(f"{j + 1}", "sans", 44, (250, 210, 130), weight=800), 130, y, aj)
                paste(c, text_img(who.upper(), "sans", 26, (200, 236, 228), weight=600, track=4), 190, y - 70, aj, anchor="l")
                paste(c, text_img(ar, "amiri_b", 60, WHITE), 190, y, aj, anchor="l")
                paste(c, text_img(la, "serif", 34, (250, 210, 130), weight=700, max_w=820), 190, y + 72, aj, anchor="l")
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (40, 240, W - 40, 1500), (10, 30, 32), 240)
    card_text(c, t, *T_FAD, "“Apabila salah seorang dari kalian bersin, hendaklah ia mengucapkan: Alhamdulillaah. Dan hendaklah saudaranya atau temannya mengucapkan kepadanya: Yarhamukallaah. Apabila ia telah mengucapkan Yarhamukallaah, hendaklah (yang bersin) mengucapkan: Yahdiikumullaahu wa yushlihu baalakum.”",
              "HR. BUKHARI NO. 6224", WHITE, (250, 210, 130), y=880, size=42)
    if window(t, *T_OUT, 0.6, 0.7) > 0:
        sh = Image.new("RGBA", (W, H), (10, 30, 32, int(235 * window(t, *T_OUT, 0.6, 0.7))))
        c.alpha_composite(sh)
    card_outro(c, t, *T_OUT, WHITE, (250, 210, 130), dy=60)
    watermark(c, col=MUTED if t < T_SUM[0] - 0.5 and t > 4.6 else (255, 255, 255), y=H - 230)
    return c


def audio():
    x = noise_bed(DUR, 200, 2000, seed=331, lfo=0.06, depth=0.3) * 0.015
    s = np.zeros_like(x)
    rng = np.random.default_rng(33)
    for i, (snd, ar, la, me, clip, t0) in enumerate(M):
        for j in range(4):
            place(s, sfx("tick", i * 10 + j), t0 - 1.3 + j * 0.25 + rng.uniform(0, 0.08), 0.05)
        place(s, sfx("pop", i), t0, 0.35)
    # suara bersin halus (desah)
    m = int(0.6 * SR); u = np.arange(m) / SR
    sn = _fft_filter(rng.standard_normal(m), 800, 6000) * np.exp(-((u - 0.15) / 0.08) ** 2) * 0.9
    sn /= np.abs(sn).max()
    place(s, np.stack([sn, sn], 1).astype(np.float32), M[0][5] - 0.3, 0.25)
    place(s, sfx("whoosh"), T_SUM[0] - 0.2, 0.1)
    place(s, sfx("whoosh", 2), T_FAD[0] - 0.3, 0.1)
    ev = [(m[5] + 0.35, m[4]) for m in M if m[4]] + [(st, nm) for st, e, nm in REP]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.9)))


CAPTION = f"""
Adab Bersin dalam Islam: Saling Mendoakan 🤧
Seri Dzikir Harian #33

1️⃣ Yang bersin:
الْحَمْدُ لِلَّهِ — Alhamdulillaah ("Segala puji bagi Allah")

2️⃣ Yang mendengar:
يَرْحَمُكَ اللهُ — Yarhamukallaah ("Semoga Allah merahmatimu")

3️⃣ Yang bersin membalas:
يَهْدِيكُمُ اللهُ وَيُصْلِحُ بَالَكُمْ — Yahdiikumullaahu wa yushlihu baalakum ("Semoga Allah memberimu petunjuk dan memperbaiki keadaanmu")

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila salah seorang dari kalian bersin, hendaklah ia mengucapkan: Alhamdulillaah. Dan hendaklah saudaranya atau temannya mengucapkan kepadanya: Yarhamukallaah. Apabila ia telah mengucapkan Yarhamukallaah, hendaklah (yang bersin) mengucapkan: Yahdiikumullaahu wa yushlihu baalakum." (HR. Bukhari no. 6224)

Satu bersin, tiga doa, dua hati saling mendoakan 🤍 Tag temanmu yang suka lupa jawab!

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#adabbersin #doabersin #yarhamukallah #alhamdulillah #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, 1180, W, H), fill=(10, 30, 32, 225))
    im.alpha_composite(sh)
    paste(im, text_img("DZIKIR HARIAN · 33", "sans", 32, (250, 210, 130), weight=700, track=7), W / 2, 1290)
    paste(im, text_img("Adab Bersin", "serif", 120, WHITE, weight=600), W / 2, 1420)
    paste(im, text_img("sudah benar menjawabnya?", "sans", 42, (250, 210, 130), weight=600), W / 2, 1540)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 20.0, cover, DUR)
