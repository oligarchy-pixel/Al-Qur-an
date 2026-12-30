"""344 · Ajaran Rasulullah: menanam pohon sebagai sedekah jariyah — “Maa min muslimin yaghrisu gharsan... illaa kaana lahu bihi shadaqah” (HR. Bukhari no. 2320; Muslim no. 1553); “Jika kiamat datang dan di tangan salah seorang kalian ada bibit, tanamlah” (Al-Adab Al-Mufrad no. 479; Ahmad no. 12902).
Gaya: pohon fraktal generatif di atas kertas milimeter blok — goresan pensil grafit dan tinta hijau; batang bercabang tumbuh tingkat demi tingkat, daun dan buah muncul, lalu burung-burung kecil datang memakan buah dan setiap gigitan diberi tanda “+ sedekah”. Tanpa sosok manusia."""
from rich3 import *

NAME = "344_yaghrisu_gharsan"
INK = (50, 56, 50); ACC = (60, 140, 80); BG = (246, 248, 240)
PH = [("إِلَّا كَانَ لَهُ بِهِ صَدَقَةٌ", "Illaa kaana lahu bihi shadaqah", "Melainkan itu menjadi sedekah baginya", 104)]
REPS = 12
E = dict(no=344, title="Menanam Pohon", sub="Sedekah yang terus tumbuh",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "tidaklah seorang muslim menanam pohon atau tanaman,"),
                ("lalu buahnya dimakan burung, manusia, atau binatang,", "melainkan itu menjadi sedekah baginya."),
                ("Bahkan jika kiamat tiba dan di tanganmu ada bibit,", "tanamlah — jika engkau mampu.")],
         words=[("يَغْرِسُ", "menanam pohon"), ("غَرْسًا", "tanaman"), ("طَيْرٌ", "burung"),
                ("بَهِيمَةٌ", "binatang"), ("فَسِيلَةٌ", "bibit kurma")],
         tips=["Tanam satu pohon di sekitar rumah", "Rawat tanaman dan siram rutin",
               "Ajak anak menanam bersama", "Wakafkan pohon di tempat umum",
               "Jangan merusak tanaman orang lain", "Niatkan sebagai sedekah jariyah"],
         msg=("Selama pohon itu memberi", "pahalamu terus mengalir"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Tidaklah seorang muslim menanam pohon atau menanam tanaman, lalu dimakan oleh burung, manusia, atau binatang, melainkan itu menjadi sedekah baginya.”",
         src="HR. BUKHARI NO. 2320", says="", dsize=42,
         virt=[("Jika kiamat terjadi dan di tangan salah seorang dari kalian ada bibit kurma, jika ia mampu menanamnya sebelum kiamat terjadi, hendaklah ia menanamnya.", "AL-ADAB AL-MUFRAD NO. 479"),
               ("Apa yang dicuri dari tanaman itu pun menjadi sedekah baginya.", "HR. MUSLIM NO. 1552")],
         when=[("HARI INI", "Tanam satu bibit"),
               ("SETIAP PEKAN", "Rawat dan siram"),
               ("SEUMUR HIDUP", "Pahala yang terus mengalir")],
         points=["Menanam pohon adalah sedekah jariyah.",
                 "Setiap yang memakan buahnya menjadi pahala.",
                 "Islam peduli kepada alam dan makhluk."],
         reflect="Pohon apa yang akan kutinggalkan untuk generasi setelahku?",
         panel=(250, 252, 246, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
RX, RY = W / 2, 1720
DEPTH = 8


def branches():
    out = []
    rng = np.random.default_rng(3441)

    def rec(x, y, ang, L, dep):
        x2 = x + L * math.cos(ang); y2 = y - L * math.sin(ang)
        out.append((dep, x, y, x2, y2))
        if dep >= DEPTH: return
        for s in (-1, 1):
            rec(x2, y2, ang + s * (0.38 + rng.uniform(-0.08, 0.1)), L * (0.74 + rng.uniform(-0.05, 0.04)), dep + 1)
    rec(RX, RY, math.pi / 2, 190, 1)
    tips = [(b[3], b[4]) for b in out if b[0] == DEPTH]
    return out, tips


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), (248, 250, 242, 255))
    d = ImageDraw.Draw(c)
    for k, x in enumerate(range(0, W, 12)):
        d.line([(x, 800), (x, H)], fill=(196, 222, 200) if k % 10 == 0 else (222, 236, 222), width=2 if k % 10 == 0 else 1)
    for k, y in enumerate(range(800, H, 12)):
        d.line([(0, y), (W, y)], fill=(196, 222, 200) if k % 10 == 0 else (222, 236, 222), width=2 if k % 10 == 0 else 1)
    d.line([(80, RY), (W - 80, RY)], fill=INK, width=3)
    for x in range(100, W - 80, 30): d.line([(x, RY), (x - 14, RY + 16)], fill=INK, width=2)
    _c["bg"] = c
    _c["br"], _c["tips"] = branches()
    rng = np.random.default_rng(3442)
    _c["fruit"] = [p for p in _c["tips"] if rng.uniform() < 0.22]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 140 if cov else t
    c = A["bg"].copy()
    grow = clamp((tt - 4) / 90.0) * DEPTH
    l = layer(); d = ImageDraw.Draw(l)
    for dep, x, y, x2, y2 in A["br"]:
        u = clamp(grow - (dep - 1))
        if u <= 0: continue
        ex, ey = x + (x2 - x) * u, y + (y2 - y) * u
        w = max(2, int(16 - dep * 1.8))
        d.line([(x, y), (ex, ey)], fill=(70, 66, 60, 235), width=w)
    leaf = clamp(grow - DEPTH + 0.6)
    if leaf > 0:
        for i, (x, y) in enumerate(A["tips"]):
            r = 14 * ease(clamp(leaf * 1.5 - (i % 7) * 0.05))
            d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(80, 160, 90, 200))
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    fr = clamp((tt - 96) / 10)
    eaten = 0
    if fr > 0:
        for i, (x, y) in enumerate(A["fruit"]):
            d.ellipse((x - 11 * fr, y - 11 * fr, x + 11 * fr, y + 11 * fr), fill=(220, 80, 60), outline=(150, 40, 30), width=2)
        # burung datang bergiliran
        if tt > 108:
            n = len(A["fruit"])
            k = int((tt - 108) / 5) % n
            u = ((tt - 108) / 5) % 1
            fx, fy = A["fruit"][k]
            bx = W + 60 - (W + 60 - fx - 30) * ease(clamp(u / 0.5)) + max(0, u - 0.75) * 900
            by = 900 + (fy - 30 - 900) * ease(clamp(u / 0.5)) - max(0, u - 0.75) * 400
            wing = 14 * math.sin(tt * 14) if (u < 0.5 or u > 0.75) else 2
            d.line([(bx - 26, by - wing), (bx, by), (bx + 26, by - wing)], fill=INK, width=5)
            d.ellipse((bx - 6, by - 4, bx + 6, by + 6), fill=INK)
            if 0.5 < u < 0.9:
                a = int(255 * clamp((u - 0.5) * 5))
                d.text((fx + 30, fy - 60), "+ sedekah", font=font("hand", 36), fill=ACC + (a,), anchor="lm")
    if 4 < tt < 30:
        d.text((RX + 30, RY - 60), "satu bibit…", font=font("hand", 40), fill=INK, anchor="lm")
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3440, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("pen", "pop"))


CAPTION = make_caption2(E, "🌳", PH,
    "Melainkan itu menjadi sedekah baginya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidaklah seorang muslim menanam pohon atau tanaman, lalu dimakan oleh burung, manusia, atau binatang, melainkan itu menjadi sedekah baginya.\" (HR. Bukhari no. 2320)",
    "#menanampohon #sedekahjariyah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 344, "Menanam", "Pohon", "sedekah yang terus tumbuh", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
