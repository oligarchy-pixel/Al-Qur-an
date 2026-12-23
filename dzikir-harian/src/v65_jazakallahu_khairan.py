"""65 · Ucapan Jazaakallahu khairan (HR. Tirmidzi 2035). Gaya: papan gabus & catatan tempel — tiap kebaikan dibalas doa."""
from common import *

NAME = "65_jazakallahu_khairan"
INK = (52, 44, 38); ACC = (40, 120, 110); CORK = (176, 132, 88)
PH = [("جَزَاكَ اللهُ خَيْرًا", "Jazaakallaahu khairan", "Semoga Allah membalasmu dengan kebaikan", 110)]
NOTES = [("Teman membantu\nangkat barang", (250, 228, 120), (295, 975), -5),
         ("Ibu memasak\nmakan malam", (246, 176, 170), (785, 985), 4),
         ("Rekan meminjamkan\npulpen", (170, 214, 236), (290, 1330), 3),
         ("Tetangga mengirim\nmakanan", (190, 226, 170), (790, 1340), -4),
         ("Guru mengajariku\nmengaji", (236, 200, 240), (540, 1615), -2)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["jazak"] * 5, 10.4, 2.9)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def note_img(txt, col, stamp_k):
    w, h = 380, 300
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((26, 30, w + 26, h + 30), fill=(40, 24, 10, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    d.polygon([(16, 16), (w + 16, 16), (w + 16, h + 2), (w + 2, h + 16), (16, h + 16)], fill=col + (255,))
    d.polygon([(w + 16, h + 2), (w + 2, h + 2), (w + 2, h + 16)], fill=tuple(int(v * 0.85) for v in col) + (255,))
    ti = text_img(txt, "hand", 46, INK, max_w=w - 40, gap=1.05)
    im.alpha_composite(ti, (16 + (w - ti.width) // 2, 50))
    if stamp_k > 0:
        lab = text_img("جَزَاكَ اللهُ خَيْرًا", "amiri_b", 40, ACC)
        lab2 = text_img("Jazaakallaahu khairan", "hand", 28, ACC)
        st = Image.new("RGBA", (max(lab.width, lab2.width) + 40, lab.height + lab2.height + 30), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((2, 2, st.width - 3, st.height - 3), 18, outline=ACC + (255,), width=4)
        st.alpha_composite(lab, ((st.width - lab.width) // 2, 8)); st.alpha_composite(lab2, ((st.width - lab2.width) // 2, lab.height + 10))
        sc = 1.4 - 0.5 * ease(stamp_k)
        st = st.resize((int(st.width * sc), int(st.height * sc)), Image.LANCZOS).rotate(-8, Image.BICUBIC, expand=True)
        a = np.asarray(st).copy(); a[..., 3] = (a[..., 3] * min(1, stamp_k * 1.5)).astype(np.uint8); st = Image.fromarray(a)
        im.alpha_composite(st, (int(16 + w / 2 - st.width / 2), int(16 + h - 24 - st.height / 2 - 40)))
    return im


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(651)
    n = value_noise(W // 2, H // 2, 60, 3, 652)
    base = np.array(CORK, np.float32)[None, None] * (0.9 + 0.18 * n[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(9000):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(1, 3.5)
        cc = (120, 82, 48, 120) if rng.random() < 0.6 else (210, 170, 120, 110)
        d.ellipse((x - r, y - r, x + r, y + r), fill=cc)
    # bingkai kayu
    for k, cc in enumerate(((104, 70, 40), (130, 90, 54))):
        d.rectangle((k * 14, 700 + k * 14, W - k * 14, H - k * 14), outline=cc + (255,), width=18 - k * 6)
    _c["bg"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    top = np.zeros((760, W, 4), np.uint8); top[..., :3] = (252, 246, 236); top[..., 3] = 255
    top[700:, :, 3] = np.linspace(255, 0, 60).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(top))
    for i, (txt, col, (x, y), rot) in enumerate(NOTES):
        if cov:
            ap, sk = 1.0, 1.0 if i < 4 else 0.0
        else:
            s, e, n = SEQ[i]
            ap = ease(lin(t, s - 1.4, s - 0.6)); sk = lin(t, s + 0.15, s + 0.55)
        if ap <= 0: continue
        img = note_img(txt, col, clamp(sk)).rotate(rot + (1 - ap) * 14, Image.BICUBIC, expand=True)
        yy = y - (1 - ap) * 120
        paste(c, img, x, yy, ap, 1.08 + 0.08 * ap)
        d = ImageDraw.Draw(c)
        px, py = x + 6 * math.sin(math.radians(rot)), yy - 150
        d.ellipse((px - 16, py - 16 + 6, px + 16, py + 16 + 6), fill=(60, 30, 10, 90))
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=(206, 54, 50, int(255 * ap)))
        d.ellipse((px - 7, py - 9, px + 1, py - 1), fill=(255, 190, 180, int(255 * ap)))
    card_intro(c, t, 65, "Jazaakallaahu Khairan", "Ucapan terima kasih terbaik", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat seseorang berbuat baik padamu,", "serif", 54, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("balaslah dengan doa terbaik…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 5, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= s for s, e, n in SEQ), 5, 600, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Kalimat singkat,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("pujian yang paling sempurna", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 246, 236), 250)
    card_text(c, t, *T_FAD, "“Barang siapa diperlakukan dengan baik lalu ia berkata kepada pelakunya: Jazaakallaahu khairan (semoga Allah membalasmu dengan kebaikan), sungguh ia telah sangat sempurna dalam memuji.”",
              "HR. TIRMIDZI NO. 2035 · SHAHIH", INK, ACC, y=880, size=48)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2600, seed=651, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((220, 0.45), (277.2, 0.3), (329.6, 0.25), (440, 0.08))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("paper", 650 + i), st - 1.3, 0.16, pan=-0.4 if NOTES[i][2][0] < 540 else 0.4)
        place(s, sfx("pop", 655 + i), st - 0.65, 0.14)
        place(s, sfx("thump", 660 + i), st + 0.4, 0.2)
    place(s, sfx("sparkle", 669), T_MSG[0], 0.2)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.3, 0.16), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Jazaakallaahu Khairan — Ucapan Terima Kasih Terbaik 🤝
Seri Dzikir Harian #65

{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

(untuk perempuan: Jazaakillaahu khairan · untuk banyak orang: Jazaakumullaahu khairan)

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa diperlakukan dengan baik lalu ia berkata kepada pelakunya: Jazaakallaahu khairan, sungguh ia telah sangat sempurna dalam memuji." (HR. Tirmidzi no. 2035, shahih)

Biasakan mengganti "makasih" dengan doa ini — ringan di lisan, besar nilainya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#jazakallahukhairan #terimakasih #adabislam #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 65", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Jazaakallaahu", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("Khairan", "serif", 120, INK, weight=600), W / 2, 460)
    paste(im, text_img("ucapan terima kasih terbaik", "hand", 58, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
