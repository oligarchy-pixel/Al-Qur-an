"""184 · “Wa ufawwidhu amrii ilallaah, innallaaha bashiirun bil ‘ibaad” (QS. Ghafir: 44–45). Gaya: sungai senja berperspektif — setiap bacaan melepaskan satu perahu kertas bertuliskan sebuah urusan, hanyut tenang menuju cahaya di ufuk."""
from common import *
from rich import *

NAME = "184_wa_ufawwidhu_amrii_ilallaah"
INK = (255, 246, 236); ACC = (255, 200, 140); BG = (50, 36, 60)
PH = [("وَأُفَوِّضُ أَمْرِي إِلَى اللَّهِ", "Wa ufawwidhu amrii ilallaah", "Dan aku menyerahkan urusanku kepada Allah", 104),
      ("إِنَّ اللَّهَ بَصِيرٌ بِالْعِبَادِ", "innallaaha bashiirun bil ‘ibaad", "Sesungguhnya Allah Maha Melihat hamba-hamba-Nya", 104)]
REPS = 5
TAGS = ["rezeki", "kesehatan", "keluarga", "pekerjaan", "jodoh", "utang", "masa depan", "anak-anak", "ujian", "hati"]
E = dict(no=184, title="Kuserahkan Urusanku kepada Allah", sub="Ucapan seorang mukmin dari keluarga Fir‘aun",
         story=[("Di istana Fir‘aun, seorang lelaki beriman", "menyembunyikan imannya bertahun-tahun…"),
                ("Ia berani menasihati kaumnya,", "padahal nyawanya menjadi taruhan"),
                ("Ketika makar mengancam, ia tak gentar:", "“Kuserahkan urusanku kepada Allah.”")],
         words=[("أُفَوِّضُ", "aku serahkan sepenuhnya"), ("أَمْرِي", "urusanku"), ("إِلَى اللَّهِ", "kepada Allah"),
                ("بَصِيرٌ", "Maha Melihat"), ("بِالْعِبَادِ", "terhadap hamba-hamba")],
         points=["Tafwidh: menyerahkan hasil kepada Allah setelah berusaha.",
                 "Ucapkan saat menghadapi tekanan, ancaman, atau urusan di luar kendali.",
                 "Allah melihat setiap hamba-Nya — tidak ada yang luput dari penjagaan-Nya."],
         msg=("Lepaskan beban dari pundakmu,", "titipkan kepada Yang Maha Melihat"),
         dalil="Allah Ta‘ala berfirman: “Kelak kamu akan ingat kepada apa yang kukatakan kepadamu. Dan aku menyerahkan urusanku kepada Allah. Sesungguhnya Allah Maha Melihat hamba-hamba-Nya.” Maka Allah memeliharanya dari kejahatan tipu daya mereka, dan Fir‘aun beserta kaumnya dikepung oleh azab yang sangat buruk.",
         src="QS. GHAFIR: 44–45", says="", panel=(36, 26, 44), dsize=40, dot_y=690)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
HZ = 1000

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(184)
    bg = vgrad(W, H, [(0, (40, 30, 70)), (0.38, (200, 110, 120)), (0.52, (255, 190, 130)), (0.53, (240, 170, 130)), (1, (40, 30, 60))])
    d = ImageDraw.Draw(bg)
    # tepian sungai
    d.ellipse((470, HZ - 70, 610, HZ + 70), fill=(255, 220, 160))
    hills = [(0, HZ)] + [(x, HZ - 40 - 30 * math.sin(x * 0.01) - 20 * math.sin(x * 0.027)) for x in range(0, W + 10, 10)] + [(W, HZ)]
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(hl).polygon([(x, y) for x, y in hills if x < 420 or x > 660] + [(W, HZ), (0, HZ)], fill=(120, 70, 90, 255))
    hd = ImageDraw.Draw(hl); hd.polygon([(0, HZ)] + [(x, y) for x, y in hills if x < 430] + [(430, HZ)], fill=(120, 70, 90)); hd.polygon([(650, HZ)] + [(x, y) for x, y in hills if x > 650] + [(W, HZ)], fill=(120, 70, 90))
    bg.alpha_composite(hl)
    bank = vgrad(W, H, [(0, (90, 56, 74)), (0.55, (90, 56, 74)), (1, (34, 24, 36))])
    bm = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(bm)
    bd.polygon([(0, HZ), (400, HZ), (-160, H), (0, H)], fill=255); bd.polygon([(W, HZ), (680, HZ), (W + 160, H), (W, H)], fill=255)
    bg.paste(bank, (0, 0), bm)
    for k in range(40):
        side = k % 2; y = rng.uniform(HZ, H); f = (y - HZ) / (H - HZ)
        x = (400 - 560 * f) - rng.uniform(0, 160) * f if side == 0 else (680 + 560 * f) + rng.uniform(0, 160) * f
        h = 30 + 160 * f
        d.line([(x, y), (x + rng.uniform(-10, 10), y - h)], fill=(40, 26, 40), width=max(2, int(5 * f)))
        d.ellipse((x - 6 * f - 3, y - h - 16 * f - 6, x + 6 * f + 3, y - h + 6), fill=(40, 26, 40))
    d.rectangle((0, HZ, W, HZ + 2), fill=(255, 220, 170))
    _c["bg"] = bg
    _c["sparks"] = [(rng.uniform(0, 1), rng.uniform(0, 1)) for _ in range(90)]
    return _c


def boat(label):
    L = Image.new("RGBA", (260, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 110), (240, 110), (200, 160), (60, 160)], fill=(250, 246, 236), outline=(200, 190, 180))
    d.polygon([(70, 110), (130, 20), (190, 110)], fill=(240, 234, 222), outline=(200, 190, 180))
    d.line([(130, 20), (130, 110)], fill=(210, 200, 190), width=2)
    d.text((130, 136), label, font=font("hand", 40), fill=(80, 60, 70), anchor="mm")
    return L


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # kilau air
    for i, (u, v) in enumerate(A["sparks"]):
        f = ((v + t * 0.03) % 1) ** 1.6
        y = HZ + 8 + f * (H - HZ); half = 140 + 560 * f
        x = 540 + (u - 0.5) * 2 * half * 0.8
        w = 6 + 50 * f
        d.line([(x - w, y), (x + w, y)], fill=(255, 210, 160, 140), width=max(1, int(3 * f)))
    # perahu: dilepas pada awal tiap bacaan, berlayar ~16 detik
    items = [(i, s) for i, (s, e, _) in enumerate(SEQ)]
    if cov: items = [(i, t - 3 - i * 2.2) for i in range(6)]
    for i, s in sorted(items, key=lambda q: -(t - q[1])):
        age = t - s
        if age < 0 or age > 18: continue
        f = 1 - clamp(age / 18)  # 1 = dekat
        f = f ** 1.5
        y = HZ + 10 + f * (H - HZ - 260)
        x = 540 + (50 if i % 2 else -50) * f + 20 * math.sin(age * 0.8 + i)
        sc = 0.14 + 1.25 * f
        a = clamp(age / 0.8) * clamp((18 - age) / 3)
        rot = 3 * math.sin(age * 1.4 + i)
        im = boat(TAGS[i % len(TAGS)]).rotate(rot, resample=Image.BICUBIC, expand=True)
        paste(c, im, x, y, a, sc)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    m = int(DUR * SR)
    river = noise_bed(DUR, 300, 3000, seed=1841, lfo=0.3, depth=0.4) * 0.008
    x = pad_bed(DUR, ((92.5, 0.4), (138.6, 0.3), (185, 0.2), (277.2, 0.06)), 0.011) + river.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("paper", 1842 + i), st, 0.07, (-1) ** i * 0.3); place(s, sfx("drop", 1860 + i), st + 0.6, 0.06)
    rich_sfx(s, T, E["words"], E["points"], 1920)
    return finish(x, s, SEQ)


CAPTION = make_caption(184, "Kuserahkan Urusanku kepada Allah", "⛵", PH,
    "Dan aku menyerahkan urusanku kepada Allah. Sesungguhnya Allah Maha Melihat hamba-hamba-Nya.",
    "Allah Ta'ala berfirman: \"Kelak kamu akan ingat kepada apa yang kukatakan kepadamu. Dan aku menyerahkan urusanku kepada Allah. Sesungguhnya Allah Maha Melihat hamba-hamba-Nya.\" Maka Allah memeliharanya dari kejahatan tipu daya mereka. (QS. Ghafir: 44–45)",
    E["words"], E["points"], "#tawakal #pasrah #tafwidh #ghafir44 #tenang")


def cover(im):
    std_cover(im, BG, 184, "Kuserahkan Urusanku", "kepada Allah", "wa ufawwidhu amrii ilallaah", INK, ACC, 92, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
