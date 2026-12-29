"""305 · Amalan Nabi: makan sahur — “Tasahharuu fa inna fis sahuuri barakah” (HR. Bukhari no. 1923; Muslim no. 1095); jarak sahur Nabi dengan shalat Subuh sekitar 50 ayat (HR. Bukhari no. 1921).
Gaya: jendela kaca patri (stained glass) menjelang fajar — panel-panel kaca berbingkai timah menyala perlahan dari biru tua malam ke jingga fajar; bintang-bintang padam satu demi satu."""
from rich3 import *

NAME = "305_tasahharuu_barakah"
INK = (240, 236, 226); ACC = (240, 176, 90); BG = (20, 24, 48)
PH = [("تَسَحَّرُوا", "Tasahharuu", "Makan sahurlah kalian", 150),
      ("فَإِنَّ فِي السَّحُورِ بَرَكَةً", "fa inna fis sahuuri barakah", "karena sesungguhnya pada sahur itu ada keberkahan", 112)]
REPS = 8
E = dict(no=305, title="Sahur, Hidangan Berkah", sub="Amalan Rasulullah sebelum fajar",
         story=[("Sebelum fajar menyingsing, Nabi shallallahu ‘alaihi wa sallam", "bangun untuk makan sahur."),
                ("Zaid bin Tsabit pernah sahur bersama beliau,", "lalu mereka berdiri untuk shalat."),
                ("“Berapa jarak keduanya?” Zaid menjawab:", "“Sekitar bacaan lima puluh ayat.”")],
         words=[("تَسَحَّرُوا", "makan sahurlah"), ("فَإِنَّ", "karena sesungguhnya"), ("السَّحُورِ", "makan sahur"),
                ("بَرَكَةً", "keberkahan"), ("فِي", "di dalam")],
         tips=["Jangan tinggalkan sahur walau seteguk air", "Akhirkan sahur mendekati Subuh",
               "Sahur dengan kurma adalah sebaik-baik sahur", "Gunakan waktu sahur untuk istighfar",
               "Bangunkan keluarga dengan lembut", "Niat puasa sebelum fajar"],
         msg=("Kaca menyala menjelang fajar", "sahur sederhana, penuh berkah"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Makan sahurlah kalian, karena sesungguhnya pada sahur itu ada keberkahan.”",
         src="HR. BUKHARI NO. 1923 · MUSLIM NO. 1095", says="", dsize=46,
         virt=[("Perbedaan antara puasa kami dan puasa Ahli Kitab adalah makan sahur.", "HR. MUSLIM NO. 1096"),
               ("Zaid bin Tsabit: Kami sahur bersama Nabi, lalu beliau berdiri shalat. Jaraknya sekitar lima puluh ayat.", "HR. BUKHARI NO. 1921")],
         when=[("AKHIR MALAM", "Sebelum terbit fajar shadiq"),
               ("MENDEKATI SUBUH", "Sunnah mengakhirkan sahur"),
               ("WAKTU SAHUR", "Juga waktu istighfar yang utama")],
         points=["Sahur adalah sunnah yang membawa keberkahan.",
                 "Sahur membedakan puasa umat Nabi Muhammad shallallahu ‘alaihi wa sallam.",
                 "Mengakhirkan sahur adalah teladan beliau."],
         reflect="Sudahkah aku menjadikan waktu sahur sebagai waktu berkah, bukan sekadar makan?",
         panel=(26, 30, 56, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
X0, X1, Y0, Y1 = 150, W - 150, 860, 1720
_c = {}


def cells():
    rng = np.random.default_rng(3051)
    pts = [(rng.uniform(X0, X1), rng.uniform(Y0 + 120, Y1)) for _ in range(70)]
    # Voronoi kasar via grid label
    s = 2
    gx = np.arange(X0, X1, s); gy = np.arange(Y0, Y1, s)
    XX, YY = np.meshgrid(gx, gy)
    P = np.array(pts)
    dist = (XX[..., None] - P[:, 0]) ** 2 + (YY[..., None] - P[:, 1]) ** 2
    lab = dist.argmin(-1)
    return pts, lab, s


def assets():
    if _c: return _c
    pts, lab, s = cells()
    h, w = lab.shape
    # bentuk jendela lengkung: mask
    mask = Image.new("L", (X1 - X0, Y1 - Y0), 0); dm = ImageDraw.Draw(mask)
    r = (X1 - X0) / 2
    dm.rectangle((0, r, X1 - X0, Y1 - Y0), fill=255); dm.ellipse((0, 0, X1 - X0, 2 * r), fill=255)
    _c["mask"] = mask
    _c["lab"] = lab; _c["s"] = s; _c["pts"] = pts
    # garis timah (batas sel)
    edge = np.zeros_like(lab, bool)
    edge[1:, :] |= lab[1:, :] != lab[:-1, :]; edge[:, 1:] |= lab[:, 1:] != lab[:, :-1]
    eimg = Image.fromarray((edge * 255).astype(np.uint8)).resize((X1 - X0, Y1 - Y0), Image.BILINEAR).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 90 else int(v * 2.8))
    lead = Image.new("RGBA", eimg.size, (30, 26, 24, 255)); lead.putalpha(Image.fromarray(np.minimum(np.array(eimg), np.array(mask))))
    _c["lead"] = lead
    # tekstur kaca
    n = value_noise(X1 - X0, Y1 - Y0, 30, 2, 3052)
    _c["tex"] = (0.85 + 0.25 * n)[..., None]
    return _c


NIGHT = np.array([(30, 40, 110), (50, 40, 120), (20, 70, 120), (60, 30, 100)], float)
DAWN = np.array([(250, 170, 80), (240, 120, 90), (250, 210, 120), (200, 110, 140)], float)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.6 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (14, 16, 30, 255))])
    pts = A["pts"]; lab = A["lab"]
    u = clamp(P / 0.9)
    cols = np.zeros((len(pts), 3))
    for i, (x, y) in enumerate(pts):
        # cahaya fajar naik dari bawah: sel bawah lebih dulu
        h = 1 - (y - Y0) / (Y1 - Y0)
        q = ease(clamp((u * 1.4 - h)))
        cols[i] = NIGHT[i % 4] * (1 - q) + DAWN[i % 4] * q
    img = cols[lab].astype(np.float32)
    big = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((X1 - X0, Y1 - Y0), Image.NEAREST)
    arr = np.array(big).astype(np.float32) * A["tex"]
    glass = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA"); glass.putalpha(A["mask"])
    paste(c, radial_glow(560, (255, 180, 100, int(90 * u)), 1.3), W / 2, Y1, 1)
    c.alpha_composite(glass, (X0, Y0)); c.alpha_composite(A["lead"], (X0, Y0))
    d = ImageDraw.Draw(c)
    r = (X1 - X0) / 2
    d.arc((X0 - 8, Y0 - 8, X1 + 8, Y0 + 2 * r + 8), 180, 360, fill=(110, 80, 50), width=16)
    d.line([(X0 - 8, Y0 + r), (X0 - 8, Y1 + 8)], fill=(110, 80, 50), width=16)
    d.line([(X1 + 8, Y0 + r), (X1 + 8, Y1 + 8)], fill=(110, 80, 50), width=16)
    d.rectangle((X0 - 40, Y1, X1 + 40, Y1 + 30), fill=(110, 80, 50))
    # bintang padam satu per satu di sel atas
    rng = np.random.default_rng(3053)
    for k in range(14):
        x = rng.uniform(X0 + 80, X1 - 80); y = rng.uniform(Y0 + 80, Y0 + 420)
        a = clamp(1 - u * 1.6 + k * 0.03)
        if a > 0:
            tw = 0.7 + 0.3 * math.sin(tt * 1.3 + k)
            paste(c, radial_glow(16, (255, 255, 230, int(230 * a * tw)), 1.0), x, y, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3050, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("sparkle", "drop"))


CAPTION = make_caption2(E, "🌌", PH,
    "Makan sahurlah kalian, karena sesungguhnya pada sahur itu ada keberkahan.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Tasahharuu fa inna fis sahuuri barakah.\" (HR. Bukhari no. 1923; Muslim no. 1095)",
    "#sahur #puasa #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 305, "Sahur,", "Hidangan Berkah", "tasahharuu fa inna fis sahuuri barakah", INK, ACC, 140, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
