"""287 · Membaca surat Al-Mulk (30 ayat) sebelum tidur — surat yang memberi syafaat hingga pembacanya diampuni (HR. Tirmidzi no. 2891, 2892).
Gaya: kubah planetarium — langit bintang berputar pelan di dalam kubah, tiga puluh bintang menyala satu per satu dan tersambung menjadi garis rasi, deretan kursi penonton di bawah."""
from rich3 import *

NAME = "287_almulk_sebelum_tidur"
INK = (236, 240, 252); ACC = (170, 190, 255); BG = (12, 14, 34)
PH = [("تَبَارَكَ الَّذِي بِيَدِهِ الْمُلْكُ", "Tabaarakal ladzii biyadihil mulk", "Maha Suci Allah yang di tangan-Nya segala kerajaan", 100),
      ("وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "wa huwa ‘alaa kulli syai-in qadiir", "dan Dia Maha Kuasa atas segala sesuatu", 100)]
REPS = 6
E = dict(no=287, title="Al-Mulk Sebelum Tidur", sub="Tiga puluh ayat yang memberi syafaat",
         story=[("Setiap malam sebelum tidur,", "Nabi shallallahu ‘alaihi wa sallam membaca dua surat."),
                ("Beliau tidak tidur hingga membaca As-Sajdah", "dan Tabaarakal ladzii biyadihil mulk."),
                ("Surat Al-Mulk mengajak menatap langit:", "“Lihatlah berulang-ulang, adakah kau lihat retak?”")],
         words=[("تَبَارَكَ", "Maha Suci, Maha Berkah"), ("بِيَدِهِ", "di tangan-Nya"), ("الْمُلْكُ", "kerajaan"),
                ("كُلِّ شَيْءٍ", "segala sesuatu"), ("قَدِيرٌ", "Maha Kuasa")],
         tips=["Jadikan Al-Mulk bacaan rutin sebelum tidur", "Hafalkan sedikit demi sedikit, 30 ayat",
               "Renungkan langit saat membacanya", "Baca juga As-Sajdah sesuai sunnah",
               "Ajak keluarga membacanya bersama", "Mohon syafaat Al-Qur’an di hari kiamat"],
         msg=("Tiga puluh bintang menyala", "tiga puluh ayat yang membela pembacanya"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Sesungguhnya ada satu surat dari Al-Qur’an yang terdiri dari tiga puluh ayat, ia memberi syafaat bagi seseorang hingga ia diampuni, yaitu: Tabaarakal ladzii biyadihil mulk.”",
         src="HR. TIRMIDZI NO. 2891", says="", dsize=44,
         virt=[("Nabi tidak tidur hingga membaca Alif Laam Miim Tanziil (As-Sajdah) dan Tabaarakal ladzii biyadihil mulk.", "HR. TIRMIDZI NO. 2892"),
               ("Kamu sekali-kali tidak melihat pada ciptaan Yang Maha Pengasih sesuatu yang tidak seimbang. Lihatlah berulang-ulang, adakah kamu lihat sesuatu yang retak?", "QS. AL-MULK: 3")],
         when=[("SEBELUM TIDUR", "Setiap malam, mengikuti kebiasaan Nabi"),
               ("SETELAH ISYA", "Sebagai wirid malam bersama keluarga"),
               ("SAAT MENATAP LANGIT", "Merenungkan kekuasaan Allah")],
         points=["Al-Mulk akan membela pembacanya hingga ia diampuni.",
                 "Surat ini mengajak merenungi kesempurnaan ciptaan Allah di langit.",
                 "Membacanya setiap malam menutup hari dengan tauhid dan rasa takut kepada Allah."],
         reflect="Sudahkah aku menutup malamku dengan tiga puluh ayat pembela ini?",
         panel=(18, 20, 44, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
DCX, DCY, DR = W / 2, 1580, 560
_c = {}


def assets():
    if _c: return _c
    rng = np.random.default_rng(2871)
    pts = []
    while len(pts) < 500:
        a = rng.uniform(math.pi, 2 * math.pi); r = math.sqrt(rng.uniform(0, 1)) * (DR - 20)
        pts.append((a, r, rng.uniform(0.8, 2.6)))
    _c["bg"] = pts
    # 30 bintang utama tersusun membentuk lengkung rasi
    main_ = []
    for k in range(30):
        a = math.pi + math.pi * (k + 0.5) / 30
        r = DR * (0.45 + 0.35 * (0.5 + 0.5 * math.sin(k * 1.3)))
        main_.append((a, r))
    _c["main"] = main_
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).pieslice((DCX - DR, DCY - DR, DCX + DR, DCY + DR), 180, 360, fill=255)
    _c["mask"] = m
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    sky = vgrad(W, H, [(0, (8, 10, 30, 255)), (0.6, (20, 24, 70, 255)), (0.85, (40, 40, 100, 255)), (1, (40, 40, 100, 255))])
    paste(sky, radial_glow(400, (120, 90, 200, 50), 1.3), DCX - 200, DCY - 350, 1)
    paste(sky, radial_glow(300, (60, 140, 200, 40), 1.3), DCX + 220, DCY - 250, 1)
    rot = tt * 0.012
    d = ImageDraw.Draw(sky)
    for (a, r, s) in A["bg"]:
        x = DCX + r * math.cos(a + rot); y = DCY + r * math.sin(a + rot)
        if y > DCY: continue
        tw = 0.6 + 0.4 * math.sin(tt * 2 + a * 40)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(200 * tw)))
    n_on = clamp(P / 0.85) * 30
    prev = None
    for k, (a, r) in enumerate(A["main"]):
        q = clamp(n_on - k)
        x = DCX + r * math.cos(a + rot); y = DCY + r * math.sin(a + rot)
        if q > 0:
            if prev is not None:
                px, py = prev
                d.line([(px, py), (px + (x - px) * q, py + (y - py) * q)], fill=(170, 190, 255, 140), width=2)
            paste(sky, radial_glow(26, (200, 210, 255, 180), 1.5), x, y, q)
            d = ImageDraw.Draw(sky)
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255))
        prev = (x, y)
    c.paste(sky, (0, 0), A["mask"])
    d = ImageDraw.Draw(c)
    # rangka kubah
    d.arc((DCX - DR, DCY - DR, DCX + DR, DCY + DR), 180, 360, fill=(80, 90, 140), width=6)
    for k in range(1, 6):
        rr = DR * k / 6
        d.arc((DCX - rr, DCY - rr, DCX + rr, DCY + rr), 180, 360, fill=(60, 70, 120, 60), width=1)
    # penghitung ayat
    d.text((DCX, DCY - 40), f"{int(n_on):02d} / 30", font=font("mono", 34, 700), fill=ACC, anchor="mm")
    # kursi penonton
    d.rectangle((0, DCY, W, H), fill=(14, 14, 26))
    for row in range(3):
        y = DCY + 40 + row * 46
        for k in range(12):
            x = 30 + k * 90 + (row % 2) * 45
            d.rounded_rectangle((x, y, x + 70, y + 40), 14, fill=(50, 30, 50) if row else (60, 36, 60))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2870, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "🌌", PH,
    "Maha Suci Allah yang di tangan-Nya segala kerajaan, dan Dia Maha Kuasa atas segala sesuatu. (QS. Al-Mulk: 1)",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Sesungguhnya ada satu surat dari Al-Qur'an yang terdiri dari tiga puluh ayat, ia memberi syafaat bagi seseorang hingga ia diampuni, yaitu: Tabaarakal ladzii biyadihil mulk.\" (HR. Tirmidzi no. 2891)",
    "#almulk #amalansebelumtidur #syafaatquran #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 287, "Al-Mulk", "Sebelum Tidur", "tabaarakal ladzii biyadihil mulk", INK, ACC, 140, 128)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
