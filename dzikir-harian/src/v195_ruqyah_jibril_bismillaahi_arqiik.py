"""195 · Ruqyah Jibril untuk Rasulullah: “Bismillaahi arqiik, min kulli syai-in yu’dziik…” (HR. Muslim no. 2186). Gaya: jendela kaca patri bundar di dinding batu yang gelap — kaca-kaca berwarna menyala cincin demi cincin pada setiap bacaan, berkas cahaya jatuh ke lantai."""
from common import *
from rich import *

NAME = "195_ruqyah_jibril_bismillaahi_arqiik"
INK = (246, 242, 236); ACC = (130, 210, 230); BG = (24, 22, 28)
PH = [("بِسْمِ اللَّهِ أَرْقِيكَ", "Bismillaahi arqiik", "Dengan nama Allah aku meruqyahmu", 118),
      ("مِنْ كُلِّ شَيْءٍ يُؤْذِيكَ", "min kulli syai-in yu’dziik", "dari segala sesuatu yang menyakitimu", 112),
      ("مِنْ شَرِّ كُلِّ نَفْسٍ أَوْ عَيْنِ حَاسِدٍ", "min syarri kulli nafsin au ‘aini haasid", "dari kejahatan setiap jiwa atau mata orang yang dengki", 96),
      ("اللَّهُ يَشْفِيكَ بِسْمِ اللَّهِ أَرْقِيكَ", "Allaahu yasyfiik, bismillaahi arqiik", "Allah menyembuhkanmu, dengan nama Allah aku meruqyahmu", 100)]
REPS = 3
E = dict(no=195, title="Ruqyah dari Malaikat Jibril", sub="Doa untuk orang yang sakit",
         story=[("Rasulullah sedang sakit,", "lalu datanglah Malaikat Jibril…"),
                ("“Wahai Muhammad, apakah engkau sakit?”", "Beliau menjawab: “Ya.”"),
                ("Jibril pun meruqyah beliau dengan kalimat ini,", "yang bisa kita bacakan untuk orang tercinta")],
         words=[("أَرْقِيكَ", "aku meruqyahmu"), ("يُؤْذِيكَ", "menyakitimu"), ("نَفْسٍ", "jiwa (yang jahat)"),
                ("عَيْنِ حَاسِدٍ", "mata orang dengki"), ("يَشْفِيكَ", "menyembuhkanmu")],
         points=["Bacakan untuk anak, orang tua, atau sahabat yang sakit, sambil mengusap bagian yang sakit.",
                 "Ruqyah dengan Al-Qur’an dan doa yang sahih, tanpa jimat dan tanpa syirik.",
                 "Kesembuhan hanya dari Allah; berobat tetap dianjurkan."],
         msg=("Doa adalah cahaya,", "yang menembus setiap rasa sakit"),
         dalil="Dari Abu Sa‘id Al-Khudri radhiyallahu ‘anhu: Jibril datang kepada Nabi shallallahu ‘alaihi wa sallam lalu berkata: “Wahai Muhammad, apakah engkau sakit?” Beliau menjawab: “Ya.” Jibril berkata: “Bismillaahi arqiik, min kulli syai-in yu’dziik, min syarri kulli nafsin au ‘aini haasid, Allaahu yasyfiik, bismillaahi arqiik.”",
         src="HR. MUSLIM NO. 2186", says="", panel=(16, 14, 20), dsize=40, dot_y=700)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.3)
DUR = T["DUR"]
WX, WY, R = 540, 1150, 330
RINGS = 4

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(195)
    n = value_noise(W, H, 60, 3, 1951)
    stone = np.stack([50 * n + 30, 46 * n + 28, 50 * n + 32], -1)
    bg = Image.fromarray(stone.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    for y in range(0, H, 90):
        d.line([(0, y), (W, y)], fill=(20, 18, 22), width=3)
        off = 0 if (y // 90) % 2 else 80
        for x in range(off, W, 160): d.line([(x, y), (x, y + 90)], fill=(20, 18, 22), width=3)
    d.ellipse((WX - R - 40, WY - R - 40, WX + R + 40, WY + R + 40), fill=(64, 58, 60), outline=(30, 26, 28), width=8)
    _c["bg"] = bg
    # segmen kaca: (cincin, sektor) -> poligon & warna
    segs = []
    pal = [(70, 140, 220), (220, 70, 80), (240, 190, 60), (80, 180, 120), (150, 90, 200), (90, 200, 220)]
    for ring in range(RINGS):
        r0, r1 = R * ring / RINGS, R * (ring + 1) / RINGS
        ns = 6 * (ring + 1) if ring else 1
        for k in range(ns):
            a0 = 2 * math.pi * k / ns; a1 = 2 * math.pi * (k + 1) / ns
            if ring == 0:
                poly = [(WX + math.cos(a) * r1, WY + math.sin(a) * r1) for a in np.linspace(0, 2 * math.pi, 30)]
            else:
                poly = [(WX + math.cos(a) * r0, WY + math.sin(a) * r0) for a in np.linspace(a0, a1, 6)] + [(WX + math.cos(a) * r1, WY + math.sin(a) * r1) for a in np.linspace(a1, a0, 6)]
            segs.append((ring, poly, pal[(k + ring * 2) % len(pal)]))
    _c["segs"] = segs
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    lit = RINGS if cov else P * RINGS * 1.05
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    for ring, poly, col in A["segs"]:
        k = clamp(lit - ring)
        dim = tuple(int(v * 0.25) for v in col)
        fc = mix(dim, col, k)
        gd.polygon(poly, fill=fc + (255,), outline=(20, 18, 20, 255))
    # lead lines
    for ring in range(1, RINGS + 1):
        rr = R * ring / RINGS; gd.ellipse((WX - rr, WY - rr, WX + rr, WY + rr), outline=(20, 18, 20, 255), width=6)
    for rr, off in ((R * 0.98, 0), (R * 0.98, math.pi / 4), (R * 0.52, math.pi / 8), (R * 0.52, math.pi / 8 + math.pi / 4)):
        sq = [(WX + math.cos(off + a) * rr, WY + math.sin(off + a) * rr) for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2, 0)]
        gd.line(sq, fill=(20, 18, 20, 255), width=7)
    for k in range(16):
        a = k * math.pi / 8; gd.line([(WX + math.cos(a) * R * 0.25, WY + math.sin(a) * R * 0.25), (WX + math.cos(a) * R, WY + math.sin(a) * R)], fill=(20, 18, 20, 200), width=3)
    c.alpha_composite(G)
    glow = min(1.0, lit / RINGS)
    if glow > 0:
        gl = G.filter(ImageFilter.GaussianBlur(24)); arr = np.asarray(gl).copy(); arr[..., 3] = (arr[..., 3] * 0.6 * glow).astype(np.uint8)
        c.alpha_composite(Image.fromarray(arr))
        # berkas cahaya ke lantai
        B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(B)
        bd.polygon([(WX - R * 0.9, WY + 120), (WX + R * 0.9, WY + 120), (WX + 440, H), (WX - 300, H)], fill=(220, 210, 255, int(46 * glow)))
        c.alpha_composite(B.filter(ImageFilter.GaussianBlur(30)))
        for ring, poly, col in A["segs"][::3]:
            if lit - ring > 0.5:
                x = sum(p[0] for p in poly) / len(poly); y = sum(p[1] for p in poly) / len(poly)
                paste(c, radial_glow(60, col + (int(60 * glow),), 2), x + (x - WX) * 0.4 + 60, 1760 + (y - WY) * 0.1)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (329.6, 0.08)), 0.011, (200, 1200, 0.003), 1952)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1953 + i), st + 0.3, 0.07, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 2030)
    return finish(x, s, SEQ, (2.2, 0.32))


CAPTION = make_caption(195, "Ruqyah dari Malaikat Jibril untuk Orang Sakit", "🪟", PH,
    "Dengan nama Allah aku meruqyahmu, dari segala sesuatu yang menyakitimu, dari kejahatan setiap jiwa atau mata orang yang dengki. Allah menyembuhkanmu, dengan nama Allah aku meruqyahmu.",
    "Jibril datang kepada Nabi shallallahu 'alaihi wa sallam dan bertanya: \"Wahai Muhammad, apakah engkau sakit?\" Beliau menjawab: \"Ya.\" Lalu Jibril meruqyah beliau dengan doa ini. (HR. Muslim no. 2186)",
    E["words"], E["points"], "#ruqyah #doaorangsakit #ruqyahsyariyah #syifa #jibril")


def cover(im):
    std_cover(im, BG, 195, "Ruqyah dari", "Malaikat Jibril", "bismillaahi arqiik · doa untuk orang sakit", INK, ACC, 120, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
