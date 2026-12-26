"""176 · Talbiyah "Labbaikallaahumma labbaik…" (HR. Al-Bukhari no. 1549, Muslim no. 1184). Gaya: peta kontur topografi — arus jamaah berihram (titik-titik putih) mengalir dari segala penjuru di jalur-jalur lembah menuju satu titik cahaya; makin banyak bacaan, makin padat arusnya."""
from common import *
from rich import *

NAME = "176_talbiyah"
INK = (56, 44, 30); ACC = (150, 92, 30); BG = (236, 222, 196)
PH = [("لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ", "Labbaikallaahumma labbaik", "Aku penuhi panggilan-Mu, ya Allah, aku penuhi panggilan-Mu", 108),
      ("لَبَّيْكَ لَا شَرِيكَ لَكَ لَبَّيْكَ", "labbaika laa syariika laka labbaik", "Aku penuhi panggilan-Mu, tiada sekutu bagi-Mu, aku penuhi panggilan-Mu", 98),
      ("إِنَّ الْحَمْدَ وَالنِّعْمَةَ لَكَ وَالْمُلْكَ", "innal hamda wan ni‘mata laka wal mulk", "Sesungguhnya segala puji, nikmat, dan kerajaan adalah milik-Mu", 92),
      ("لَا شَرِيكَ لَكَ", "laa syariika lak", "tiada sekutu bagi-Mu", 116)]
REPS = 3
E = dict(no=176, title="Talbiyah", sub="Jawaban atas panggilan Allah",
         story=[("Dari segala penjuru bumi,", "jutaan orang berpakaian putih yang sama…"),
                ("Tak ada pangkat, tak ada warna kulit,", "semua datang menjawab satu panggilan"),
                ("Seruan Nabi Ibrahim ribuan tahun lalu,", "dijawab dengan satu kalimat: Labbaik")],
         words=[("لَبَّيْكَ", "aku penuhi panggilan-Mu"), ("لَا شَرِيكَ لَكَ", "tiada sekutu bagi-Mu"), ("الْحَمْدَ", "segala puji"),
                ("النِّعْمَةَ", "segala nikmat"), ("الْمُلْكَ", "kerajaan")],
         points=["Dibaca sejak berihram untuk haji atau umrah hingga tiba waktunya berhenti.",
                 "Laki-laki mengeraskan suara; perempuan merendahkannya.",
                 "Maknanya untuk kita semua: siap taat setiap kali Allah memanggil."],
         msg=("Setiap adzan adalah panggilan,", "sudahkah kita menjawab “Labbaik”?"),
         dalil="Dari Ibnu ‘Umar radhiyallahu ‘anhuma: Talbiyah Rasulullah shallallahu ‘alaihi wa sallam adalah: “Labbaikallaahumma labbaik, labbaika laa syariika laka labbaik, innal hamda wan ni‘mata laka wal mulk, laa syariika lak.”\n\nAllah Ta‘ala berfirman: “Dan serulah manusia untuk berhaji, niscaya mereka datang kepadamu dengan berjalan kaki dan mengendarai unta yang kurus, dari segenap penjuru yang jauh.” (QS. Al-Hajj: 27)",
         src="HR. AL-BUKHARI 1549 · MUSLIM 1184 · QS. AL-HAJJ: 27", says="", panel=(244, 234, 214, 246), dsize=37, dot_y=700)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.3)
DUR = T["DUR"]
CX, CY = 540, 1200

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(176)
    h = value_noise(W // 4, H // 4, 70, 3, 1761)
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    dist = np.hypot(xx - CX / 4, yy - CY / 4) / 200
    h = h * 0.8 + np.clip(dist, 0, 1.2) * 0.6  # lembah di tengah
    hb = np.asarray(Image.fromarray((np.clip(h, 0, 1.5) / 1.5 * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    col = np.stack([214 - 30 * hb + 30 * hb, 196 - 30 * hb + 26 * hb, 160 - 20 * hb + 36 * hb], -1) * (0.86 + 0.14 * hb[..., None])
    lv = (hb * 16) % 1
    line = (lv < 0.035) | (lv > 0.965)
    major = ((hb * 16 / 4) % 1 < 0.01)
    col[line] = col[line] * 0.78
    col[major] = col[major] * 0.62
    bg = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # jalur-jalur lembah
    paths = []
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.62 + rng.uniform(-0.1, 0.1) + (math.pi if k in (0, 6) else 0) * 0
        ang = [math.radians(a) for a in (200, 240, 270, 300, 340, 30, 150)][k]
        r0 = 900
        pts = []
        for s in range(40):
            f = 1 - s / 39
            r = r0 * f
            a = ang + 0.35 * math.sin(f * 4 + k) * f
            pts.append((CX + math.cos(a) * r, CY + math.sin(a) * r * (0.68 if math.sin(a) < 0 else 0.9)))
        paths.append(np.array(pts))
        d.line([tuple(p) for p in pts], fill=(168, 136, 98), width=12, joint="curve")
        d.line([tuple(p) for p in pts], fill=(150, 120, 86), width=5, joint="curve")
    _c["bg"] = bg; _c["paths"] = paths
    # titik jamaah: (path, phase, offset)
    _c["pil"] = [(int(rng.integers(0, 7)), rng.uniform(0, 1), rng.normal(0, 5), rng.uniform(0.012, 0.02), rng.uniform(0, 1)) for _ in range(900)]
    return _c


def at(path, u):
    i = u * (len(path) - 1); k = int(i); f = i - k
    if k >= len(path) - 1: return path[-1]
    return path[k] * (1 - f) + path[k + 1] * f


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    dens = 1.0 if cov else 0.12 + 0.88 * clamp(P * 1.2 + clamp((t - 5) / 25) * 0.1)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    n = int(len(A["pil"]) * dens)
    for j in range(n):
        pi_, ph, off, sp, th = A["pil"][j]
        u = (ph + sp * t) % 1
        p = at(A["paths"][pi_], u)
        nx, ny = at(A["paths"][pi_], min(u + 0.01, 1)) - p
        nl = math.hypot(nx, ny) + 1e-6
        x = p[0] - ny / nl * off * (1 - u * 0.7); y = p[1] + nx / nl * off * (1 - u * 0.7)
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 235))
    sh = L.copy(); arr = np.asarray(sh).copy(); arr[..., :3] = (80, 60, 40); arr[..., 3] = (arr[..., 3] * 0.35).astype(np.uint8)
    c.alpha_composite(Image.fromarray(arr).filter(ImageFilter.GaussianBlur(2)), (2, 3))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(0.7)))
    g = 0.5 + 0.5 * P
    paste(c, radial_glow(150, (255, 246, 214, int(240 * g)), 1.8), CX, CY)
    paste(c, radial_glow(60, (255, 255, 240, 255), 2.0), CX, CY)
    # kompas & skala peta
    dd = ImageDraw.Draw(c)
    dd.polygon([(960, 1640), (972, 1690), (960, 1680), (948, 1690)], fill=INK); dd.text((960, 1620), "U", font=font("sans", 24, 700), fill=INK, anchor="mm")
    dd.line([(90, 1700), (290, 1700)], fill=INK, width=4)
    for x in (90, 190, 290): dd.line([(x, 1690), (x, 1710)], fill=INK, width=3)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (147, 0.3), (196, 0.2), (246.9, 0.08)), 0.011, (150, 1200, 0.008), 1762)
    s = np.zeros_like(x)
    # gemuruh kerumunan jauh tumbuh bersama bacaan
    m = len(x); u = np.arange(m) / SR
    crowd = noise_bed(DUR, 250, 1400, seed=1763, lfo=0.3, depth=0.5) * 0.009
    env = np.clip((u - T["SEQ0"]) / (T["T1"] - T["SEQ0"]), 0, 1) * np.clip((T["FAD"][0] + 2 - u) / 2, 0, 1)
    x = x + crowd * env[:, None]
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh", 1764 + i), st, 0.04, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1790)
    return finish(x.astype(np.float32), s, SEQ, (1.8, 0.26))


CAPTION = make_caption(176, "Talbiyah: Jawaban Atas Panggilan Allah", "🤍", PH,
    "Aku penuhi panggilan-Mu ya Allah, aku penuhi panggilan-Mu. Aku penuhi panggilan-Mu, tiada sekutu bagi-Mu, aku penuhi panggilan-Mu. Sesungguhnya segala puji, nikmat, dan kerajaan adalah milik-Mu, tiada sekutu bagi-Mu.",
    "Dari Ibnu 'Umar radhiyallahu 'anhuma, inilah talbiyah Rasulullah shallallahu 'alaihi wa sallam. (HR. Al-Bukhari no. 1549, Muslim no. 1184)\nAllah Ta'ala berfirman: \"Dan serulah manusia untuk berhaji, niscaya mereka datang kepadamu…\" (QS. Al-Hajj: 27)",
    E["words"], E["points"], "#talbiyah #labbaik #haji #umrah #ihram")


def cover(im):
    std_cover(im, BG, 176, "Labbaik", "Talbiyah", "jawaban atas panggilan Allah", INK, ACC, 120, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
