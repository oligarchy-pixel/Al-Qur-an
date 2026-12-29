"""316 · Kebiasaan Nabi: senang mendengar Al-Qur’an dibacakan orang lain — “Innii uhibbu an asma‘ahu min ghairii” (HR. Bukhari no. 5050; Muslim no. 800); Ibnu Mas‘ud membaca An-Nisa hingga ayat 41, dan mata beliau berlinang.
Gaya: tampak atas permukaan air tenang di malam hari — riak-riak konsentris lembut menyebar dari satu titik (bacaan) dan sampai ke titik lain (pendengar), berinterferensi menjadi pola cahaya; tetes-tetes air jatuh di akhir."""
from rich3 import *

NAME = "316_asmauhu_min_ghairii"
INK = (230, 240, 246); ACC = (130, 200, 220); BG = (10, 22, 34)
PH = [("إِنِّي أُحِبُّ أَنْ أَسْمَعَهُ مِنْ غَيْرِي", "Innii uhibbu an asma‘ahu min ghairii", "Sesungguhnya aku senang mendengarnya dari orang lain", 96)]
REPS = 11
E = dict(no=316, title="Senang Mendengar Al-Qur’an", sub="Kebiasaan Rasulullah dengan Kalamullah",
         story=[("Nabi shallallahu ‘alaihi wa sallam berkata kepada Ibnu Mas‘ud:", "“Bacakanlah Al-Qur’an untukku.”"),
                ("“Bagaimana aku membacakannya kepadamu, padahal kepadamu diturunkan?”", "“Aku senang mendengarnya dari orang lain.”"),
                ("Ibnu Mas‘ud membaca surat An-Nisa hingga ayat 41.", "Beliau berkata, “Cukup,” dan kedua matanya berlinang.")],
         words=[("أُحِبُّ", "aku senang"), ("أَسْمَعَهُ", "mendengarnya"), ("غَيْرِي", "orang lain"),
                ("اقْرَأْ", "bacakanlah"), ("حَسْبُكَ", "cukup")],
         tips=["Dengarkan murattal dengan tenang", "Minta saudara membacakan Al-Qur’an untukmu",
               "Simak tilawah imam dengan khusyuk", "Hadirkan hati, biarkan ayat menyentuh",
               "Diam dan perhatikan saat Al-Qur’an dibaca", "Menangis karena ayat adalah tanda hati hidup"],
         msg=("Riak bacaan sampai ke hati pendengar", "mendengar pun adalah ibadah"),
         dalil="Nabi shallallahu ‘alaihi wa sallam berkata kepada Ibnu Mas‘ud: “Bacakanlah Al-Qur’an untukku.” Ia berkata: “Bagaimana aku membacakannya kepadamu, padahal kepadamu diturunkan?” Beliau bersabda: “Sesungguhnya aku senang mendengarnya dari orang lain.”",
         src="HR. BUKHARI NO. 5050 · MUSLIM NO. 800", says="", dsize=40,
         virt=[("Allah Ta'ala berfirman: “Apabila dibacakan Al-Qur’an, dengarkanlah dan diamlah, agar kalian mendapat rahmat.”", "QS. AL-A‘RAF: 204"),
               ("Nabi berkata kepada Abu Musa: Andai engkau melihatku tadi malam mendengarkan bacaanmu… engkau diberi seruling dari seruling-seruling keluarga Dawud.", "HR. MUSLIM NO. 793")],
         when=[("SAAT TILAWAH DIBACA", "Diam dan simak"),
               ("DI MAJELIS AL-QUR’AN", "Bergantian membaca dan mendengar"),
               ("DI PERJALANAN", "Dengarkan murattal yang menenangkan")],
         points=["Nabi yang menerima wahyu pun senang mendengarnya dari orang lain.",
                 "Mendengarkan Al-Qur’an dengan diam mendatangkan rahmat.",
                 "Air mata saat mendengar ayat adalah tanda hati yang lembut."],
         reflect="Kapan terakhir kali aku benar-benar diam mendengarkan Al-Qur’an?",
         panel=(16, 30, 44, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
S1, S2 = (320, 1120), (760, 1480)
_c = {}


def frame(t):
    cov = FLAGS["cover"]
    P = 0.7 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    if "grid" not in _c:
        sc = 3
        yy, xx = np.mgrid[780:1740:sc, 0:W:sc].astype(np.float32)
        _c["grid"] = (xx, yy, sc)
        _c["d1"] = np.hypot(xx - S1[0], yy - S1[1]); _c["d2"] = np.hypot(xx - S2[0], yy - S2[1])
    xx, yy, sc = _c["grid"]
    d1, d2 = _c["d1"], _c["d2"]
    k = 0.045; w = 1.6
    a1 = np.sin(d1 * k - tt * w) * np.exp(-d1 / 520)
    reach = clamp(P / 0.5) * 900  # riak kedua mulai setelah riak pertama "sampai"
    a2 = np.sin(d2 * k - tt * w * 0.9) * np.exp(-d2 / 420) * np.clip((reach - 500) / 300, 0, 1)
    h = a1 + 0.8 * a2
    base = np.array(BG, np.float32)
    lum = np.clip(h, -1, 1)
    gy = np.gradient(h, axis=0)
    spec = np.clip(gy * 6, 0, 1) ** 2
    col = (base + np.array([14, 26, 34], np.float32))[None, None] + lum[..., None] * np.array([12, 26, 34], np.float32) + spec[..., None] * np.array([150, 190, 210], np.float32)
    img = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((W, int(1740 - 780)), Image.BILINEAR).convert("RGBA")
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(img, (0, 780))
    # pantulan bulan
    paste(c, radial_glow(200, (200, 230, 255, 40), 1.3), 820, 950, 1)
    d = ImageDraw.Draw(c)
    # dua titik: sumber bacaan dan pendengar
    for (x, y), lab in ((S1, "bacaan"), (S2, "pendengar")):
        paste(c, radial_glow(40, (220, 240, 255, 180), 1.2), x, y, 1)
        d = ImageDraw.Draw(c)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(240, 250, 255))
        d.text((x, y + 62), lab, font=font("serif", 30, 700), fill=(200, 226, 236), anchor="mm")
    # tetes air (air mata) jatuh di dekat pendengar pada akhir
    dq = clamp((P - 0.75) * 4) if not cov else 1
    if dq > 0:
        for j in range(2):
            ph = (tt * 0.5 + j * 0.5) % 1
            yy0 = S2[1] - 160 + 140 * ph
            d.polygon([(S2[0] + 40 + j * 30, yy0 - 14), (S2[0] + 48 + j * 30, yy0 + 2), (S2[0] + 32 + j * 30, yy0 + 2)], fill=(200, 230, 250, int(200 * dq)))
            d.ellipse((S2[0] + 32 + j * 30, yy0 - 4, S2[0] + 48 + j * 30, yy0 + 12), fill=(200, 230, 250, int(200 * dq)))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3160, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("drop", "bead"))


CAPTION = make_caption2(E, "💧", PH,
    "Sesungguhnya aku senang mendengarnya (Al-Qur'an) dari orang lain.",
    "Nabi shallallahu 'alaihi wa sallam berkata kepada Ibnu Mas'ud: \"Iqra' 'alayya.\" … \"Innii uhibbu an asma'ahu min ghairii.\" (HR. Bukhari no. 5050; Muslim no. 800)",
    "#tilawah #mendengarquran #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 316, "Senang Mendengar", "Al-Qur’an", "innii uhibbu an asma‘ahu min ghairii", INK, ACC, 116, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
