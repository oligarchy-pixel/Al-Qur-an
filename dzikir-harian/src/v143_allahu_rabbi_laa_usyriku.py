"""143 · Doa ketika ditimpa kesulitan "Allaahu Allaahu rabbii laa usyriku bihi syai-aa" (HR. Abu Dawud 1525, Ibnu Majah 3882). Gaya: op-art hitam-putih — garis-garis kacau berdenyut lalu semuanya menyatu menuju satu titik pusat (tauhid)."""
from common import *

NAME = "143_allahu_rabbii_laa_usyriku_bihi_syaia"
INK = (250, 250, 250); ACC = (240, 200, 90); BG = (10, 10, 12)
PH = [("اللَّهُ اللَّهُ رَبِّي لَا أُشْرِكُ بِهِ شَيْئًا", "Allaahu Allaahu rabbii, laa usyriku bihi syai-aa", "Allah, Allah adalah Rabbku, aku tidak menyekutukan-Nya dengan sesuatu pun", 92)]
REPS = 6
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=3.4)] * REPS, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1290
SW, SH = W, H - 790


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    yy += 790
    dx, dy = xx - CX, yy - CY
    _c["r"] = np.sqrt(dx * dx + dy * dy); _c["th"] = np.arctan2(dy, dx)
    n = value_noise(SW // 4, SH // 4, 6, 2, 143)
    _c["n"] = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((SW, SH), Image.BICUBIC).filter(ImageFilter.GaussianBlur(24))).astype(np.float32) / 255
    _c["xx"] = xx; _c["yy"] = yy
    return _c


def unity(t):
    if FLAGS["cover"]: return 1.0
    return ease(clamp((t - SEQ[0][0] + 0.5) / (SEQ[-1][1] - SEQ[0][0] + 1)))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    U = unity(t)
    r, th, n = A["r"], A["th"], A["n"]
    # kacau: garis bergelombang acak; tauhid: cincin konsentris & jari menuju pusat
    chaos = np.sin(A["xx"] / 40 + n * 8 + t * 0.9) + np.sin(A["yy"] / 48 - n * 7 - t * 0.7)
    order = np.sin(r / 26 - t * 1.6) + 0.5 * np.sin(th * 12)
    f = chaos * (1 - U) + order * U
    beat = 0.0 if cov else max([window(t, s - 0.1, s + 1.2, 0.1, 1.0) for s, e, _ in SEQ] + [0])
    v = np.clip(f * 2.5 + 0.5, 0, 1).astype(np.float32)
    img = np.empty((H, W, 3), np.float32); img[:] = BG
    col = np.array(BG, np.float32) + v[..., None] * (np.array((236, 236, 232), np.float32) - np.array(BG, np.float32))
    # pusat cahaya emas
    core = np.exp(-(r / (60 + 140 * U + 30 * beat)) ** 2) * U
    col = col * (1 - core[..., None]) + np.array((250, 206, 110), np.float32) * core[..., None]
    # fade tepi atas
    edge = np.clip((A["yy"] - 790) / 120, 0, 1)
    img[790:] = img[790:] * (1 - edge[..., None]) + col * edge[..., None]
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    if U > 0.2:
        paste(c, radial_glow(int(240 + 100 * beat), (255, 210, 120, int(140 * U)), 1.8), CX, CY)
    card_intro(c, t, 143, "Doa Saat Kesulitan", "Allaahu rabbii laa usyriku bihi syai-aa", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ketika pikiran kacau,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kembalikan semuanya kepada Yang Satu…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, REPS, 680, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tauhid menenangkan", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("hati yang tercerai-berai", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (12, 12, 14), 246)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam bersabda kepadaku: “Maukah aku ajarkan kepadamu kalimat-kalimat yang engkau ucapkan ketika ditimpa kesusahan? (Yaitu): Allaahu Allaahu rabbii laa usyriku bihi syai-aa.”",
              "HR. ABU DAWUD 1525 · IBNU MAJAH 3882 (SHAHIH)", INK, ACC, y=920, size=46, label="DALIL", says="Asma’ binti ‘Umais radhiyallahu ‘anha berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    Uv = np.array([unity(tt) for tt in np.arange(0, DUR, 0.1)]); Uv = np.interp(u, np.arange(len(Uv)) * 0.1, Uv)
    rng = np.random.default_rng(1431)
    chaos = noise_bed(DUR, 200, 3000, seed=1432, lfo=0.3, depth=0.7) * (0.012 * (1 - Uv))[:, None]
    det = sum(np.sin(2 * np.pi * f * u) for f in (220, 233.1, 246.9, 261.6)) * 0.004 * (1 - Uv)
    uni = (np.sin(2 * np.pi * 110 * u) * 0.5 + np.sin(2 * np.pi * 220 * u) * 0.3 + np.sin(2 * np.pi * 330 * u) * 0.15) * 0.012 * Uv
    x = chaos + np.stack([det + uni, det * 0.9 + uni], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1433 + i), st, 0.25)
        place(s, sfx("sparkle", 1440 + i), st + 0.3, 0.05 + 0.02 * i)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Ditimpa Kesulitan: Allaahu Rabbii 🌀✨
Seri Dzikir Harian #143

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Asma' binti 'Umais radhiyallahu 'anha berkata, Rasulullah shallallahu 'alaihi wa sallam bersabda kepadaku: "Maukah aku ajarkan kepadamu kalimat-kalimat yang engkau ucapkan ketika ditimpa kesusahan (atau saat dalam kesusahan)? (Yaitu): Allaahu Allaahu rabbii laa usyriku bihi syai-aa." (HR. Abu Dawud no. 1525, Ibnu Majah no. 3882, dishahihkan Al-Albani)

Kalimat tauhid yang menenangkan hati saat ujian datang. Dalam video diulang 6 kali 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doakesulitan #tauhid #doakarb #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 143", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Saat", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Ditimpa Kesulitan", "serif", 100, ACC, weight=600), W / 2, 460)
    paste(im, text_img("اللَّهُ اللَّهُ رَبِّي لَا أُشْرِكُ بِهِ شَيْئًا", "amiri", 70, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
