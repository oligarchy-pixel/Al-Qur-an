"""181 · Doa Nabi Ya‘qub: “Fashabrun jamiil, wallaahul musta‘aan” (QS. Yusuf: 18) & “Innamaa asykuu batstsii wa huznii ilallaah” (QS. Yusuf: 86). Gaya: hujan di kaca jendela malam — butir air mengalir, lampu kota buram di baliknya; seiring bacaan hujan mereda dan langit berganti fajar."""
from common import *
from rich import *

NAME = "181_asykuu_batstsii_wa_huznii"
INK = (240, 244, 250); ACC = (250, 210, 150); BG = (22, 30, 46)
PH = [("فَصَبْرٌ جَمِيلٌ", "Fashabrun jamiil", "Maka kesabaran yang baik itulah (kesabaranku)", 120),
      ("وَاللَّهُ الْمُسْتَعَانُ", "wallaahul musta‘aan", "dan hanya Allah tempat memohon pertolongan", 116),
      ("إِنَّمَا أَشْكُو بَثِّي وَحُزْنِي إِلَى اللَّهِ", "Innamaa asykuu batstsii wa huznii ilallaah", "Hanya kepada Allah aku mengadukan kesusahan dan kesedihanku", 92)]
REPS = 3
E = dict(no=181, title="Mengadu Hanya kepada Allah", sub="Kesabaran Nabi Ya‘qub ‘alaihissalam",
         story=[("Putra tercinta hilang bertahun-tahun,", "lalu putra kedua pun tertahan jauh…"),
                ("Matanya memutih karena kesedihan,", "namun lisannya tak pernah mengeluh kepada manusia"),
                ("Ia menangis — tetapi hanya kepada Allah,", "dan ia tak pernah putus asa dari rahmat-Nya")],
         words=[("صَبْرٌ جَمِيلٌ", "sabar yang indah"), ("الْمُسْتَعَانُ", "tempat memohon pertolongan"), ("أَشْكُو", "aku mengadu"),
                ("بَثِّي", "kesusahanku yang berat"), ("حُزْنِي", "kesedihanku")],
         points=["Sabar yang indah: sabar tanpa mengeluh kepada makhluk.",
                 "Menangis dan bersedih itu manusiawi; adukan semuanya kepada Allah.",
                 "Jangan berputus asa dari rahmat Allah — akhir kisah Ya‘qub adalah pertemuan."],
         msg=("Air mata tak mengurangi sabar,", "selama keluhan hanya untuk Allah"),
         dalil="Allah Ta‘ala berfirman (tentang Ya‘qub): “Dia menjawab: ‘Hanya kepada Allah aku mengadukan kesusahan dan kesedihanku, dan aku mengetahui dari Allah apa yang tidak kamu ketahui.’ … ‘Janganlah kamu berputus asa dari rahmat Allah. Sesungguhnya tiada berputus asa dari rahmat Allah melainkan kaum yang kafir.’”",
         src="QS. YUSUF: 18, 86–87", says="", panel=(16, 22, 34), dsize=40, dot_y=700)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.5)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(181)
    night = vgrad(W, H, [(0, (14, 20, 36)), (0.6, (26, 34, 56)), (1, (18, 20, 30))])
    nd = ImageDraw.Draw(night)
    for k in range(70):
        x, y = rng.uniform(0, W), rng.uniform(900, 1800); r = rng.uniform(20, 70)
        col = [(250, 190, 110), (250, 230, 180), (180, 210, 255), (250, 140, 100)][int(rng.integers(0, 4))]
        night.alpha_composite(Image.new("RGBA", (1, 1)), (0, 0))
        paste(night, radial_glow(int(r), col + (int(rng.uniform(80, 170)),), 1.4), x, y)
    _c["night"] = night.filter(ImageFilter.GaussianBlur(10))
    dawn = vgrad(W, H, [(0, (70, 110, 170)), (0.55, (240, 180, 150)), (0.75, (255, 220, 170)), (1, (120, 110, 120))])
    _c["dawn"] = dawn.filter(ImageFilter.GaussianBlur(10))
    # tetes statis
    _c["drops"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 13)) for _ in range(260)]
    _c["runs"] = [(rng.uniform(30, W - 30), rng.uniform(0, 1), rng.uniform(60, 140), rng.uniform(7, 13)) for _ in range(26)]
    return _c


def drop_img(r):
    s = int(r * 2 + 6)
    L = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse((3, 3, s - 3, s - 3), fill=(220, 230, 250, 70), outline=(255, 255, 255, 90), width=1)
    d.ellipse((s * 0.3, s * 0.25, s * 0.48, s * 0.42), fill=(255, 255, 255, 170))
    return L


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = prog(t, SEQ)
    dawn = 0.65 if cov else clamp((P - 0.25) / 0.75)
    c = Image.blend(A["night"], A["dawn"], dawn)
    rain = 0.3 if cov else 1 - 0.85 * clamp(P / 0.95)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    nd = int(len(A["drops"]) * (0.25 + 0.75 * rain))
    for x, y, r in A["drops"][:nd]:
        L.alpha_composite(drop_img(r), (int(x), int(y)))
    d = ImageDraw.Draw(L)
    nr = int(len(A["runs"]) * rain)
    for i, (x, ph, sp, r) in enumerate(A["runs"][:nr]):
        y = ((ph * H + sp * t) % (H + 200)) - 100
        xx = x + 6 * math.sin(y * 0.02 + i)
        d.line([(xx, y - 160), (xx, y)], fill=(220, 230, 250, 50), width=int(r * 0.6))
        L.alpha_composite(drop_img(r), (int(xx - r - 3), int(y - r - 3)))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(0.6)))
    # kusen jendela
    k = Image.new("RGBA", (W, H), (0, 0, 0, 0)); kd = ImageDraw.Draw(k)
    kd.rectangle((0, 0, W, H), outline=(18, 14, 14, 255), width=40)
    kd.rectangle((0, 1180, W, 1206), fill=(18, 14, 14, 255))
    c.alpha_composite(k)
    # gelap tipis agar teks terbaca
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, 820), fill=(10, 14, 24, 120))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(60)))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    P = np.array([prog(tt, SEQ) for tt in np.linspace(0, DUR, 400)])
    pe = np.interp(u, np.linspace(0, DUR, 400), 1 - 0.85 * np.clip(P / 0.95, 0, 1))
    rain = noise_bed(DUR, 800, 8000, seed=1811, lfo=0.2, depth=0.3) * 0.018 * pe[:, None]
    x = pad_bed(DUR, ((98, 0.4), (116.5, 0.3), (146.8, 0.25), (196, 0.08)), 0.011) + rain.astype(np.float32)
    s = np.zeros_like(x); rng = np.random.default_rng(1812)
    for k in range(int(DUR * 1.5)):
        st = rng.uniform(0, DUR - 0.5)
        if rng.random() < np.interp(st, u[::SR // 10], pe[::SR // 10]): place(s, sfx("drop", 1813 + k), st, 0.025, rng.uniform(-0.8, 0.8))
    rich_sfx(s, T, E["words"], E["points"], 1890)
    return finish(x, s, SEQ, (1.8, 0.25))


CAPTION = make_caption(181, "Mengadu Hanya kepada Allah", "🌧️", PH,
    "Maka kesabaran yang baik itulah (kesabaranku), dan hanya Allah tempat memohon pertolongan. Hanya kepada Allah aku mengadukan kesusahan dan kesedihanku.",
    "Allah Ta'ala berfirman tentang Nabi Ya'qub 'alaihissalam: \"Hanya kepada Allah aku mengadukan kesusahan dan kesedihanku, dan aku mengetahui dari Allah apa yang tidak kamu ketahui… Janganlah kamu berputus asa dari rahmat Allah.\" (QS. Yusuf: 18, 86–87)",
    E["words"], E["points"], "#sabar #shabrunjamil #sedih #nabiyakub #kisahnabi")


def cover(im):
    std_cover(im, BG, 181, "Mengadu Hanya", "kepada Allah", "kesabaran Nabi Ya‘qub ‘alaihissalam", INK, ACC, 110, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
