"""327 · Amalan Rasulullah: hemat air dalam wudhu dan mandi — “Kaana yatawadhdha-u bil mudd” (HR. Bukhari no. 201; Muslim no. 325); larangan berlebihan walau di sungai yang mengalir (HR. Ibnu Majah no. 425).
Gaya: ilustrasi teknis alat gelas laboratorium — dua gelas ukur bergaris di atas meja kerja putih: “1 MUD” untuk wudhu dan “1 SHA'” (4 mud) untuk mandi; air biru naik perlahan sampai garis takar, tetes-tetes jatuh dari pipet. Garis tinta tipis, anotasi tangan. Tanpa sosok manusia."""
from rich3 import *

NAME = "327_yatawadhdhau_bil_mudd"
INK = (34, 52, 72); ACC = (30, 130, 200); BG = (240, 246, 250)
PH = [("كَانَ يَتَوَضَّأُ بِالْمُدِّ", "Kaana yatawadhdha-u bil mudd", "Beliau berwudhu dengan satu mud", 110)]
REPS = 14
E = dict(no=327, title="Hemat Air Seperti Nabi", sub="Wudhu satu mud, mandi satu sha'",
         story=[("Anas radhiyallahu ‘anhu menceritakan: Rasulullah", "shallallahu ‘alaihi wa sallam berwudhu dengan satu mud air."),
                ("Dan beliau mandi dengan satu sha'", "hingga lima mud — sekitar tiga liter saja."),
                ("Beliau mengajarkan: tidak berlebihan dalam air,", "walaupun berwudhu di tepi sungai yang mengalir.")],
         words=[("يَتَوَضَّأُ", "beliau berwudhu"), ("الْمُدّ", "mud: ±0,7 liter"), ("الصَّاع", "sha': 4 mud"),
                ("يَغْتَسِلُ", "beliau mandi"), ("سَرَفٌ", "berlebihan")],
         tips=["Kecilkan aliran keran saat wudhu", "Tutup keran ketika menggosok",
               "Cukup tiga kali basuhan, jangan lebih", "Gunakan gayung atau wadah takar",
               "Mandi secukupnya, tidak berlama-lama", "Air adalah nikmat yang akan ditanya"],
         msg=("Sedikit air, sempurna wudhunya", "itulah teladan Rasulullah"),
         dalil="Anas radhiyallahu ‘anhu berkata: “Nabi shallallahu ‘alaihi wa sallam mandi dengan satu sha' hingga lima mud, dan berwudhu dengan satu mud.”",
         src="HR. BUKHARI NO. 201", says="", dsize=44,
         virt=[("Nabi melewati Sa‘ad yang sedang berwudhu dan bersabda: “Mengapa berlebihan?” Sa‘ad bertanya: “Apakah dalam wudhu ada berlebihan?” Beliau menjawab: “Ya, walaupun engkau di sungai yang mengalir.”", "HR. IBNU MAJAH NO. 425"),
               ("Nabi berwudhu sekali-sekali, dua-dua kali, dan tiga-tiga kali — tidak lebih.", "HR. BUKHARI NO. 157–159")],
         when=[("SAAT WUDHU", "Cukup ±1 mud (±0,7 liter)"),
               ("SAAT MANDI", "Cukup ±1 sha' (±2,8 liter)"),
               ("SETIAP HARI", "Jaga air untuk sesama")],
         points=["Kesempurnaan wudhu bukan pada banyaknya air.",
                 "Berlebihan dalam air termasuk israf.",
                 "Hemat air adalah sunnah dan kepedulian."],
         reflect="Berapa liter air yang kuhabiskan untuk satu kali wudhu?",
         panel=(246, 250, 252, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
B1 = (300, 1600, 170, 300)   # cx, dasar, lebar, tinggi
B2 = (760, 1600, 260, 480)


def beaker(d, cx, base, w, h, lab, marks, num=True):
    x0, x1 = cx - w / 2, cx + w / 2; top = base - h
    o = INK + (255,)
    d.line([(x0, top), (x0, base - 16)], fill=o, width=4)
    d.line([(x1, top), (x1, base - 16)], fill=o, width=4)
    d.arc((x0, base - 32, x0 + 32, base), 90, 180, fill=o, width=4)
    d.arc((x1 - 32, base - 32, x1, base), 0, 90, fill=o, width=4)
    d.line([(x0 + 16, base), (x1 - 16, base)], fill=o, width=4)
    d.line([(x0 - 14, top - 6), (x0, top)], fill=o, width=4)
    d.line([(x1, top), (x1 + 6, top - 4)], fill=o, width=4)
    f = font("sans", 18, 600)
    for i in range(1, marks + 1):
        y = base - h * 0.9 * i / marks
        d.line([(x0, y), (x0 + (36 if i % 2 == 0 else 22), y)], fill=o, width=2)
        if num and i % 2 == 0: d.text((x0 + 44, y), f"{i // 2}", font=f, fill=o, anchor="lm")
    d.rounded_rectangle((cx - 80, base + 30, cx + 80, base + 76), 23, fill=(250, 252, 254), outline=o, width=3)
    d.text((cx, base + 53), lab, font=font("sans", 24, 800), fill=o, anchor="mm")


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for x in range(0, W, 40): d.line([(x, 800), (x, H)], fill=(222, 232, 240), width=1)
    for y in range(800, H, 40): d.line([(0, y), (W, y)], fill=(222, 232, 240), width=1)
    d.rectangle((0, 1600, W, H), fill=(226, 234, 240))
    d.line([(0, 1600), (W, 1600)], fill=INK, width=3)
    _c["bg"] = c
    l = layer(); dl = ImageDraw.Draw(l)
    beaker(dl, *B1, "1 MUD", 4, False)
    beaker(dl, *B2, "1 SHA'", 8)
    fh = font("hand", 34)
    dl.text((B1[0], B1[1] + 112), "wudhu ±0,7 L", font=fh, fill=ACC + (255,), anchor="mm")
    dl.text((B2[0], B2[1] + 112), "mandi ±2,8 L", font=fh, fill=ACC + (255,), anchor="mm")
    dl.text((500, 1180), "1 sha' = 4 mud", font=fh, fill=INK + (220,), anchor="mm")
    _c["glass"] = l
    return _c


def water(c, cx, base, w, h, lev, tt, ph):
    x0, x1 = cx - w / 2 + 4, cx + w / 2 - 4
    yl = base - h * 0.9 * lev
    pts = [(x0, base - 4)]
    for k in range(0, 41):
        x = x0 + (x1 - x0) * k / 40
        pts.append((x, yl + 4 * math.sin(k * 0.5 + tt * 2 + ph)))
    pts += [(x1, base - 4)]
    l = layer(); d = ImageDraw.Draw(l)
    d.polygon(pts, fill=(80, 170, 230, 150))
    d.line(pts[1:-1], fill=(30, 120, 200, 230), width=3)
    c.alpha_composite(l)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.8 if cov else (tt / 30.0) % 1
    lev = ease(clamp(cyc / 0.8))
    water(c, *B1, lev, tt, 0)
    water(c, *B2, lev, tt, 1.3)
    c.alpha_composite(A["glass"])
    d = ImageDraw.Draw(c)
    # pipet & tetes
    for (cx, base, w, h), ph in ((B1, 0), (B2, 0.5)):
        px = cx + w * 0.18; py = base - h - 30
        d.rounded_rectangle((px - 10, py - 100, px + 10, py), 8, outline=INK, width=3, fill=(250, 252, 254))
        d.ellipse((px - 22, py - 150, px + 22, py - 96), fill=(220, 120, 110), outline=INK, width=3)
        if cyc < 0.82:
            u = (tt * 0.9 + ph) % 1
            yd = py + 10 + u * (h * (1 - 0.9 * lev) + 10)
            d.ellipse((px - 7, yd - 10, px + 7, yd + 8), fill=(60, 150, 220))
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3270, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("drop", "tick"))


CAPTION = make_caption2(E, "💧", PH,
    "Beliau berwudhu dengan satu mud.",
    "Anas radhiyallahu ‘anhu berkata: \"Nabi shallallahu ‘alaihi wa sallam mandi dengan satu sha' hingga lima mud, dan berwudhu dengan satu mud.\" (HR. Bukhari no. 201)",
    "#hematair #adabwudhu #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 327, "Hemat Air", "Seperti Nabi", "wudhu dengan satu mud", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
