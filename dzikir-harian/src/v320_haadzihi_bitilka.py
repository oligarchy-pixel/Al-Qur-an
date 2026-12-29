"""320 · Kegiatan Nabi bersama keluarga: berlomba lari dengan Aisyah — “Haadzihi bitilka” (HR. Abu Dawud no. 2578; Ahmad no. 24119); sebaik-baik kalian adalah yang terbaik kepada keluarganya (HR. Tirmidzi no. 3895).
Gaya: gurun pasir tampak atas saat senja — gumuk pasir bergelombang dengan bayangan panjang; dua jejak langkah tumbuh berdampingan menuju garis akhir, pada lomba pertama satu jejak di depan, pada lomba kedua jejak lainnya. Tanpa sosok manusia. Episode penutup batch."""
from rich3 import *

NAME = "320_haadzihi_bitilka"
INK = (60, 36, 26); ACC = (200, 90, 50); BG = (248, 228, 196)
PH = [("هَٰذِهِ بِتِلْكَ", "Haadzihi bitilka", "Yang ini untuk (membalas) yang dulu", 150)]
REPS = 16
E = dict(no=320, title="Berlomba Lari Bersama Aisyah", sub="Canda Rasulullah dengan keluarganya",
         story=[("Dalam sebuah perjalanan, Nabi shallallahu ‘alaihi wa sallam", "mengajak Aisyah berlomba lari. Aisyah menang."),
                ("Bertahun-tahun kemudian, saat tubuh Aisyah lebih berisi,", "beliau mengajaknya berlomba lagi. Kali ini Nabi menang."),
                ("Beliau tertawa dan berkata:", "“Haadzihi bitilka — yang ini untuk membalas yang dulu.”")],
         words=[("هَٰذِهِ", "yang ini"), ("بِتِلْكَ", "dengan yang itu"), ("سَابَقَنِي", "berlomba denganku"),
                ("فَسَبَقْتُهُ", "aku mendahuluinya"), ("خَيْرُكُمْ", "terbaik di antara kalian")],
         tips=["Luangkan waktu bermain bersama keluarga", "Bercanda yang jujur dan tidak menyakiti",
               "Olahraga bersama pasangan dan anak", "Kenang momen indah bersama",
               "Rendah hati di rumah, walau mulia di luar", "Keluarga bahagia adalah sunnah Nabi"],
         msg=("Dua jejak berdampingan di atas pasir", "kebahagiaan sederhana bersama keluarga"),
         dalil="Aisyah radhiyallahu ‘anha berkata: “Aku berlomba lari dengan Nabi shallallahu ‘alaihi wa sallam dan aku mendahuluinya. Ketika badanku sudah gemuk, aku berlomba lagi dengannya dan beliau mendahuluiku. Beliau bersabda: ‘Ini untuk (membalas) yang dulu.’”",
         src="HR. ABU DAWUD NO. 2578", says="", dsize=40,
         virt=[("Sebaik-baik kalian adalah yang terbaik kepada keluarganya, dan aku yang terbaik kepada keluargaku.", "HR. TIRMIDZI NO. 3895"),
               ("Mukmin yang paling sempurna imannya adalah yang paling baik akhlaknya dan paling lembut kepada keluarganya.", "HR. TIRMIDZI NO. 2612")],
         when=[("WAKTU LUANG", "Bermain dan berolahraga bersama"),
               ("SAAT BEPERGIAN", "Ciptakan kenangan berdua"),
               ("SETIAP HARI", "Canda yang menghangatkan rumah")],
         points=["Nabi bercanda dan bermain dengan istrinya.",
                 "Akhlak terbaik adalah kepada keluarga sendiri.",
                 "Kebahagiaan keluarga tidak butuh hal mewah."],
         reflect="Kapan terakhir kali aku tertawa lepas bersama keluargaku?",
         panel=(250, 236, 212, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H - 780, 0:W].astype(np.float32)
    n = value_noise(W, H - 780, 120, 3, 3201)
    h = np.sin(xx / 260 + yy / 170 + 2.2 * n) + 0.35 * np.sin(xx / 130 - yy / 220 + 1.5 * n)
    gx = np.gradient(h, axis=1); gy = np.gradient(h, axis=0)
    shade = np.clip(0.85 + 14 * (gx * 0.7 - gy * 0.7), 0.6, 1.12)
    base = np.array([226, 170, 110], np.float32)
    rip = 0.015 * np.sin(xx / 14 + yy / 22 + 4 * n)
    col = base[None, None] * (shade + rip)[..., None]
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    full = Image.new("RGBA", (W, H), BG + (255,)); full.alpha_composite(im, (0, 780))
    d = ImageDraw.Draw(full)
    # garis start dan finish
    for y, lab in ((1690, "START"), (900, "FINISH")):
        for x in range(160, 920, 30): d.line([(x, y), (x + 16, y)], fill=(250, 246, 236), width=5)
        d.text((W / 2, y + (32 if y > 1000 else -30)), lab, font=font("sans", 26, 800), fill=(250, 246, 236), anchor="mm")
    _c["sand"] = full
    return _c


def footprints(d, x, y0, y1, prog_, col, side_off):
    n = int((y0 - y1) / 52)
    m = int(n * prog_)
    for k in range(m):
        y = y0 - k * 52 - 26
        xo = x + (16 if k % 2 else -16)
        d.ellipse((xo - 12, y - 20, xo + 12, y + 14), fill=col)
        d.ellipse((xo - 8, y - 34, xo + 8, y - 20), fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.7 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["sand"].copy()
    l = layer(); d = ImageDraw.Draw(l)
    # dua putaran lomba bergantian (masing-masing ~30 detik)
    cyc = (tt / 30.0) % 2 if not cov else 1.7
    race = int(cyc); u = cyc % 1
    pa = ease(clamp(u * 1.0)) * 0.92; pb = ease(clamp(u * 1.0)) * 0.92
    if race == 0: pa = ease(clamp(u * 1.3))     # lomba pertama: jejak kiri (Aisyah) unggul
    else: pb = ease(clamp(u * 1.3))             # lomba kedua: jejak kanan (Nabi) unggul
    footprints(d, 400, 1690, 900, min(1, pa), (110, 60, 36, 210), -1)
    footprints(d, 680, 1690, 900, min(1, pb), (90, 48, 30, 210), 1)
    c.alpha_composite(l.filter(ImageFilter.GaussianBlur(1.0)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((W / 2 - 110, 1620, W / 2 + 110, 1666), 23, fill=(250, 240, 220, 230))
    d.text((W / 2, 1643), "lomba ke-1" if race == 0 else "lomba ke-2", font=font("serif", 30, 700), fill=INK, anchor="mm")
    if u > 0.85:
        win_x = 400 if race == 0 else 680
        a = int(255 * clamp((u - 0.85) * 8))
        d.ellipse((win_x - 26, 840, win_x + 26, 892), fill=(250, 200, 80, a))
        d.text((win_x, 866), "1", font=font("serif", 32, 700), fill=INK + (a,), anchor="mm")
    # matahari senja dan bayangan
    paste(c, radial_glow(400, (255, 160, 90, 60), 1.3), 980, 820, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3200, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("thump", "whoosh"))


CAPTION = make_caption2(E, "🏃", PH,
    "Yang ini untuk (membalas) yang dulu.",
    "Aisyah radhiyallahu 'anha berkata: aku berlomba lari dengan Nabi dan aku menang; kemudian saat badanku gemuk, beliau menang dan bersabda: \"Haadzihi bitilka.\" (HR. Abu Dawud no. 2578)",
    "#keluargasakinah #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 320, "Berlomba Lari", "Bersama Aisyah", "haadzihi bitilka", INK, ACC, 124, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
