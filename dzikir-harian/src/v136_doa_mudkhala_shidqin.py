"""136 · "Rabbi adkhilnii mudkhala shidqiw wa akhrijnii mukhraja shidqiw waj'al lii mil ladunka sulthaanan nashiiraa" (QS. Al-Isra': 80). Gaya: lorong lengkung perspektif satu titik — melangkah melewati gerbang demi gerbang menuju cahaya di ujung."""
from common import *

NAME = "136_doa_mudkhala_shidqin_mukhraja_shidqin"
INK = (250, 246, 236); ACC = (255, 214, 140)
PH = [("رَبِّ أَدْخِلْنِي مُدْخَلَ صِدْقٍ", "Rabbi adkhilnii mudkhala shidqin", "Ya Rabbku, masukkanlah aku dengan cara masuk yang benar", 104),
      ("وَأَخْرِجْنِي مُخْرَجَ صِدْقٍ", "wa akhrijnii mukhraja shidqin", "dan keluarkanlah aku dengan cara keluar yang benar", 104),
      ("وَاجْعَلْ لِي مِنْ لَدُنْكَ سُلْطَانًا نَصِيرًا", "waj‘al lii mil ladunka sulthaanan nashiiraa", "dan berikanlah kepadaku dari sisi-Mu kekuasaan yang menolong", 76)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
VX, VY = 540, 1220
NA = 14


def cam(t):
    if FLAGS["cover"]: return 6.0
    return 0.2 + 0.11 * t + 0.6 * sum(ease(clamp((t - s) / 2.2)) for s, e, _ in SEQ)


def arch_shape(d, s, fill, fs=None):
    hw, hh = 300 * s, 760 * s
    y_floor = VY + 560 * (fs or s)
    top = y_floor - hh
    d.rectangle((VX - hw, top + hw, VX + hw, y_floor), fill=fill)
    d.ellipse((VX - hw, top, VX + hw, top + 2 * hw), fill=fill)


def frame(t):
    cov = FLAGS["cover"]
    cz = cam(t)
    light = 0.35 + 0.65 * (1.0 if cov else clamp((t - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0] + 3)))
    c = vgrad(W, H, [(0, (255, 236, 200)), (1, (255, 246, 226))])
    paste(c, radial_glow(700, (255, 255, 240, int(255 * light)), 1.4), VX, VY + 200)
    paste(c, radial_glow(300, (255, 255, 255, int(255 * light)), 1.2), VX, VY + 300)
    first = math.floor(cz) + 1
    for i in range(first + NA - 1, first - 1, -1):
        z = i - cz
        if z <= 0.18: continue
        s = 1.0 / z
        fog = clamp(1 - 1.0 / (z * 0.55 + 0.6))
        wall = mix((96, 70, 50), (255, 236, 200), fog ** 0.8 * (0.6 + 0.4 * light))
        L = Image.new("RGBA", (W, H), wall + (255,))
        d = ImageDraw.Draw(L)
        # lantai & langit-langit tersirat lewat bayangan tepi
        arch_shape(d, s, (0, 0, 0, 0))
        hw = 300 * s
        inner = mix(wall, (90, 64, 44), 0.35 * (1 - fog))
        d2 = ImageDraw.Draw(L)
        # bingkai tebal di sekeliling bukaan
        ring = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(ring)
        arch_shape(dr, s * 1.12, 255, s); arch_shape(dr, s, 0)
        L.paste(inner + (255,), (0, 0), ring)
        # ornamen kunci lengkung
        if s > 0.25:
            ky = VY + 560 * s - 760 * s * 1.12
            d2.polygon([(VX - 26 * s, ky), (VX + 26 * s, ky), (VX + 16 * s, ky + 60 * s), (VX - 16 * s, ky + 60 * s)], fill=mix(wall, (255, 220, 160), 0.5) + (255,))
        c.alpha_composite(L)
    # lantai ubin di depan (bayangan garis menuju titik hilang)
    F = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(F)
    for k in range(-6, 7):
        d.line([(VX + k * 30, VY + 560 * 0.08), (VX + k * 420, H + 400)], fill=(150, 116, 84, 60), width=2)
    c.alpha_composite(F)
    card_intro(c, t, 136, "Masuk & Keluar\ndengan Benar", "QS. Al-Isra’: 80", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap pintu yang kita masuki,", "serif", 62, INK, weight=600, shadow=3), W / 2, 280, a)
        paste(c, text_img("semoga dalam kebenaran…", "hand", 64, ACC, shadow=3), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1, shadow=3)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Awal yang jujur,", "serif", 76, INK, weight=600, shadow=3), W / 2, 300, a)
            paste(c, text_img("akhir yang diberkahi", "serif", 70, ACC, weight=700, shadow=3), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (60, 42, 28), 240)
    card_text(c, t, *T_FAD, "“Dan katakanlah (Muhammad): ‘Ya Rabbku, masukkanlah aku dengan cara masuk yang benar, dan keluarkanlah aku dengan cara keluar yang benar, dan berikanlah kepadaku dari sisi-Mu kekuasaan yang dapat menolong.’”",
              "QS. AL-ISRA’: 80", INK, ACC, y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 400, seed=1361, lfo=0.05, depth=0.4) * 0.01
    steps = np.zeros((m, 2), np.float32)
    rng = np.random.default_rng(1362)
    s = np.zeros_like(x)
    for k in range(int(9 / 0.7), int((T_MSG[1]) / 0.7)):
        st = k * 0.7
        place(s, sfx("thump", 1363 + (k % 4)), st, 0.05, 0.2 if k % 2 else -0.2)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (164.8, 0.3), (220, 0.25), (329.6, 0.08))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 1370 + i), st, 0.08)
    place(s, sfx("sparkle", 1380), SEQ[-1][1] + 1.0, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Masuk & Keluar dengan Cara yang Benar 🚪✨
Seri Dzikir Harian #136

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan katakanlah (Muhammad): 'Ya Rabbku, masukkanlah aku dengan cara masuk yang benar, dan keluarkanlah aku dengan cara keluar yang benar, dan berikanlah kepadaku dari sisi-Mu kekuasaan yang dapat menolong.'" (QS. Al-Isra': 80)

Cocok dibaca saat memulai pekerjaan baru, pindah tempat, atau mengakhiri suatu urusan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaquran #alisra80 #doamemulai #kejujuran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (70, 50, 34), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 136", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Masuk & Keluar", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("dengan Benar", "serif", 106, ACC, weight=600), W / 2, 460)
    paste(im, text_img("mudkhala shidqin · mukhraja shidqin", "hand", 54, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
