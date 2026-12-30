"""343 · Pakaian kesukaan Rasulullah: putih yang bersih — “Ilbasuu min tsiyaabikumul bayaadh, fa innahaa min khairi tsiyaabikum” (HR. Tirmidzi no. 994; Abu Dawud no. 3878); “karena ia lebih suci dan lebih baik” (HR. Nasa'i no. 5323).
Gaya: cetak cyanotype — kertas biru prusia bertekstur dengan siluet putih kain-kain gamis dan sorban yang tergantung di tali jemuran; siluet muncul perlahan seperti cetakan yang terpapar cahaya matahari, angin menggoyangkan kain dengan lembut. Tanpa sosok manusia."""
from rich3 import *

NAME = "343_ilbasuul_bayaadh"
INK = (236, 242, 250); ACC = (250, 250, 255); BG = (20, 50, 100)
PH = [("الْبَسُوا مِنْ ثِيَابِكُمُ الْبَيَاضَ", "Ilbasuu min tsiyaabikumul bayaadh", "Pakailah pakaian kalian yang berwarna putih", 90)]
REPS = 13
E = dict(no=343, title="Pakaian Putih yang Bersih", sub="Warna kesukaan Rasulullah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam menganjurkan", "pakaian putih, karena ia termasuk pakaian terbaik."),
                ("Putih paling cepat terlihat kotor,", "sehingga pemakainya terdorong selalu menjaga kebersihan."),
                ("Beliau juga berpesan: kafanilah jenazah kalian", "dengan kain putih.")],
         words=[("الْبَسُوا", "pakailah"), ("ثِيَابِكُمُ", "pakaian kalian"), ("الْبَيَاضَ", "yang putih"),
                ("أَطْهَرُ", "lebih suci"), ("أَطْيَبُ", "lebih baik")],
         tips=["Pakai pakaian bersih saat shalat", "Utamakan putih untuk Jumat dan hari raya",
               "Cuci dan setrika dengan rapi", "Sederhana, tidak berlebihan",
               "Mulai memakai dari sisi kanan", "Berdoa saat memakai pakaian baru"],
         msg=("Putih yang bersih", "cermin hati yang ingin suci"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Pakailah pakaian kalian yang berwarna putih, karena ia termasuk pakaian terbaik kalian, dan kafanilah jenazah kalian dengannya.”",
         src="HR. TIRMIDZI NO. 994", says="", dsize=42,
         virt=[("Pakailah pakaian putih, karena ia lebih suci dan lebih baik.", "HR. NASA'I NO. 5323"),
               ("Dan pakaianmu, bersihkanlah.", "QS. AL-MUDDATSTSIR: 4")],
         when=[("HARI JUMAT", "Pakaian putih dan wangi"),
               ("SAAT SHALAT", "Pakaian bersih dan rapi"),
               ("SETIAP HARI", "Jaga kebersihan pakaian")],
         points=["Putih adalah pakaian kesukaan Nabi.",
                 "Putih mendorong menjaga kebersihan.",
                 "Pakaian bersih adalah adab kepada Allah."],
         reflect="Apakah pakaian yang kupakai untuk shalat adalah pakaian terbaikku?",
         panel=(26, 60, 116, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GARM = [(190, 0), (450, 1), (720, 0), (950, 2)]


def robe(d, x, y, kind, sway):
    # kain digantung di tali (kind 0: gamis, 1: sorban terlipat, 2: kain kecil)
    s = sway
    if kind == 0:
        d.polygon([(x - 60, y), (x + 60, y), (x + 150, y + 90), (x + 120, y + 130), (x + 75, y + 100),
                   (x + 90 + s, y + 520), (x - 90 + s, y + 520), (x - 75, y + 100), (x - 120, y + 130), (x - 150, y + 90)], fill=255)
        d.polygon([(x - 26, y), (x + 26, y), (x, y + 60)], fill=0)
    elif kind == 1:
        d.polygon([(x - 110, y), (x + 110, y), (x + 120 + s, y + 300), (x - 100 + s, y + 300)], fill=255)
        for k in range(1, 6):
            d.line([(x - 110 + k * 4, y + k * 50), (x + 110 + s * k / 6 + k * 2, y + k * 50)], fill=170, width=4)
    else:
        d.polygon([(x - 70, y), (x + 70, y), (x + 76 + s, y + 220), (x - 64 + s, y + 220)], fill=255)
        d.line([(x - 70, y + 200), (x + 74 + s, y + 200)], fill=170, width=4)


def assets():
    if _c: return _c
    n = value_noise(W, H, 30, 4, 3431); n2 = value_noise(W, H, 3, 1, 3432)
    base = np.array([24, 60, 120], np.float32)
    col = base[None, None] * (0.75 + 0.35 * n + 0.1 * n2)[..., None]
    _c["paper"] = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["grain"] = n
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["paper"].copy()
    cyc = 0.8 if cov else (tt / 36.0) % 1
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    # tali jemuran
    d.line([(0, 1060), (W, 1020)], fill=200, width=5)
    for k, (x, kind) in enumerate(GARM):
        y = 1060 - (x / W) * 40
        sway = 18 * math.sin(tt * 0.6 + k * 1.3)
        robe(d, x, y, kind, sway)
        d.rectangle((x - 70, y - 14, x - 56, y + 18), fill=230); d.rectangle((x + 56, y - 14, x + 70, y + 18), fill=230)
    # paparan cahaya: siluet muncul perlahan (gradien waktu)
    expo = ease(clamp(cyc / 0.5)) * (1 - ease(clamp((cyc - 0.94) / 0.06)))
    mm = m.filter(ImageFilter.GaussianBlur(3))
    arr = np.array(mm).astype(np.float32) / 255.0
    arr *= expo * (0.8 + 0.25 * A["grain"])
    white = Image.new("RGBA", (W, H), (240, 246, 252, 0)); white.putalpha(Image.fromarray(np.clip(arr * 255, 0, 255).astype(np.uint8)))
    c.alpha_composite(white)
    dd = ImageDraw.Draw(c)
    # matahari cyanotype
    sa = 0.5 + 0.5 * math.sin(tt * 0.3)
    paste(c, radial_glow(200, (220, 236, 255, int(60 + 40 * sa)), 1.4), 920, 900, 1)
    dd.text((W / 2, 1700), "CYANOTYPE · SINAR MATAHARI · " + f"{int(expo * 100):02d}%", font=font("sans", 22, 700), fill=(220, 236, 255, 200), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3430, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("whoosh", "paper"))


CAPTION = make_caption2(E, "🤍", PH,
    "Pakailah pakaian kalian yang berwarna putih.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Pakailah pakaian kalian yang berwarna putih, karena ia termasuk pakaian terbaik kalian.\" (HR. Tirmidzi no. 994)",
    "#pakaianputih #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 343, "Pakaian Putih", "yang Bersih", "ilbasuul bayaadh", INK, ACC, 120, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
