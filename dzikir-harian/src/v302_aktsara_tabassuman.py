"""302 · Akhlak Nabi: banyak tersenyum — “Maa ra-aitu ahadan aktsara tabassuman min Rasuulillaah” (HR. Tirmidzi no. 3641); senyum di wajah saudaramu adalah sedekah (HR. Tirmidzi no. 1956).
Gaya: light painting (foto pajanan panjang) — jejak-jejak cahaya warna-warni melukis lengkung-lengkung lembut di kegelapan, terkumpul menjadi pancaran kehangatan."""
from rich3 import *

NAME = "302_aktsara_tabassuman"
INK = (244, 240, 236); ACC = (255, 184, 110); BG = (12, 12, 22)
PH = [("مَا رَأَيْتُ أَحَدًا أَكْثَرَ تَبَسُّمًا", "Maa ra-aitu ahadan aktsara tabassuman", "Aku tidak pernah melihat seorang pun yang lebih banyak tersenyum", 96),
      ("مِنْ رَسُولِ اللهِ ﷺ", "min Rasuulillaah shallallahu ‘alaihi wa sallam", "daripada Rasulullah shallallahu ‘alaihi wa sallam", 110)]
REPS = 6
E = dict(no=302, title="Yang Paling Banyak Tersenyum", sub="Akhlak Rasulullah sehari-hari",
         story=[("Abdullah bin Al-Harits mengenang Nabi shallallahu ‘alaihi wa sallam", "dengan satu kalimat sederhana:"),
                ("“Aku tidak pernah melihat seorang pun", "yang lebih banyak tersenyum daripada beliau.”"),
                ("Jarir bin Abdillah berkata: setiap kali beliau melihatku,", "beliau tersenyum kepadaku…")],
         words=[("رَأَيْتُ", "aku melihat"), ("أَحَدًا", "seorang pun"), ("أَكْثَرَ", "lebih banyak"),
                ("تَبَسُّمًا", "senyuman"), ("رَسُولِ اللهِ", "Rasulullah")],
         tips=["Sambut keluarga dengan senyum", "Senyum saat bertemu saudara adalah sedekah",
               "Jangan meremehkan kebaikan sekecil apa pun", "Senyum yang tulus, bukan tawa berlebihan",
               "Wajah cerah meringankan beban orang lain", "Senyum juga untuk diri sendiri: bersyukur"],
         msg=("Jejak cahaya kecil di wajah", "sedekah termudah yang diajarkan Nabi"),
         dalil="Abdullah bin Al-Harits bin Jaz’ berkata: “Aku tidak pernah melihat seorang pun yang lebih banyak tersenyum daripada Rasulullah shallallahu ‘alaihi wa sallam.”",
         src="HR. TIRMIDZI NO. 3641", says="", dsize=44,
         virt=[("Senyummu di hadapan wajah saudaramu adalah sedekah.", "HR. TIRMIDZI NO. 1956"),
               ("Jangan sekali-kali meremehkan kebaikan sedikit pun, walau hanya bertemu saudaramu dengan wajah yang cerah.", "HR. MUSLIM NO. 2626")],
         when=[("SAAT BERTEMU", "Sambut dengan wajah cerah dan salam"),
               ("DI RUMAH", "Senyum untuk keluarga sebelum yang lain"),
               ("SAAT SULIT", "Senyum sabar yang menenangkan")],
         points=["Senyum adalah akhlak Nabi yang paling sering terlihat.",
                 "Senyum kepada saudara bernilai sedekah.",
                 "Kebaikan kecil seperti wajah cerah tidak boleh diremehkan."],
         reflect="Siapa yang belum kusapa dengan senyum hari ini?",
         panel=(22, 22, 36, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
HC = [(255, 160, 90), (255, 110, 150), (120, 200, 255), (180, 140, 255), (255, 220, 120), (110, 240, 190)]
CX, CY = W / 2, 1260
_c = {}


def trails():
    rng = np.random.default_rng(3021)
    out = []
    centers = [(W / 2, 1150), (300, 1450), (790, 1430), (W / 2, 1620)]
    for k in range(24):
        cx, cy = centers[k % 4]
        r = (90 + (k // 4) * 50 if k % 4 else 160 + (k // 4) * 55) + rng.uniform(-10, 10)
        a0 = math.radians(rng.uniform(15, 35)); a1 = math.radians(rng.uniform(145, 165))
        pts = [(cx + r * math.cos(a), cy - 120 + r * 0.6 * math.sin(a)) for a in np.linspace(a0, a1, 70)]
        out.append((pts, HC[k % len(HC)], rng.uniform(0, 1)))
    rng.shuffle(out)
    return out


def frame(t):
    cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    if "tr" not in _c: _c["tr"] = trails()
    c = Image.new("RGBA", (W, H), BG + (255,))
    s = 2
    l = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    n = clamp(P / 0.85) * len(_c["tr"])
    for k, (pts, col, ph) in enumerate(_c["tr"]):
        q = clamp(n - k)
        if q <= 0: continue
        m = max(2, int(len(pts) * ease(q)))
        p2 = [(x / s, y / s) for x, y in pts[:m]]
        d.line(p2, fill=col + (255,), width=4, joint="curve")
        # titik kepala bergerak berkilau
        if q < 1:
            x, y = p2[-1]; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255, 255))
    g1 = l.filter(ImageFilter.GaussianBlur(8))
    g2 = l.filter(ImageFilter.GaussianBlur(2))
    big = Image.alpha_composite(Image.alpha_composite(Image.new("RGBA", l.size, (0, 0, 0, 0)), g1), g1)
    big = Image.alpha_composite(big, g2); big = Image.alpha_composite(big, l)
    big = big.resize((W, H), Image.BILINEAR)
    c.alpha_composite(big)
    # bintik bokeh lembut
    rng = np.random.default_rng(3022)
    for k in range(24):
        x = rng.uniform(80, W - 80); y = rng.uniform(860, 1700)
        r = rng.uniform(14, 40); col = HC[k % 6]
        a = 0.25 + 0.15 * math.sin(tt * 0.5 + k)
        paste(c, radial_glow(int(r), col + (int(90 * a),), 1.0), x, y, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3020, ((65.4, 0.35), (82.4, 0.3), (98, 0.2), (130.8, 0.06)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "😊", PH,
    "Aku tidak pernah melihat seorang pun yang lebih banyak tersenyum daripada Rasulullah shallallahu 'alaihi wa sallam.",
    "Abdullah bin Al-Harits berkata: \"Maa ra-aitu ahadan aktsara tabassuman min Rasuulillaah shallallahu 'alaihi wa sallam.\" (HR. Tirmidzi no. 3641)",
    "#senyumsedekah #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 302, "Yang Paling Banyak", "Tersenyum", "aktsara tabassuman", INK, ACC, 116, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
