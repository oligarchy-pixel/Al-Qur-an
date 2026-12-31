"""377 · Iri yang dibolehkan (ghibthah) — “Laa hasada illaa fitsnatain: rajulun aataahullaahu maalan fasullitha ‘alaa halakatihi fil haqq, wa rajulun aataahullaahul hikmata fahuwa yaqdhii bihaa wa yu‘allimuhaa” (HR. Bukhari no. 73; Muslim no. 816).
Gaya: poster Art Deco keemasan — simetri garis-garis tegas; dua air mancur bertingkat di kiri dan kanan: yang satu memancarkan koin-koin yang mengalir ke saluran kebaikan, yang lain memancarkan cahaya dan halaman-halaman ilmu; di tengah, pancaran sinar matahari bergaya Deco. Tanpa sosok manusia."""
from rich3 import *

NAME = "377_laa_hasada_illaa_fitsnatain"
INK = (240, 226, 190); ACC = (214, 170, 80); BG = (16, 28, 30)
PH = [("لَا حَسَدَ إِلَّا فِي اثْنَتَيْنِ", "Laa hasada illaa fitsnatain", "Tidak ada iri (yang dibolehkan) kecuali pada dua hal", 108)]
REPS = 12
E = dict(no=377, title="Iri pada Dua Kebaikan", sub="Berlomba dalam infak dan ilmu",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: tidak ada iri kecuali pada dua orang.", ""),
                ("Seseorang yang Allah beri harta,", "lalu ia habiskan di jalan kebenaran."),
                ("Dan seseorang yang Allah beri hikmah (ilmu),", "lalu ia memutuskan dengannya dan mengajarkannya.")],
         words=[("حَسَدَ", "iri (ghibthah)"), ("اثْنَتَيْنِ", "dua hal"), ("مَالًا", "harta"),
                ("الْحِكْمَةَ", "hikmah, ilmu"), ("يُعَلِّمُهَا", "mengajarkannya")],
         tips=["Ubah iri menjadi doa dan semangat", "Berlomba dalam sedekah, bukan kemewahan",
               "Pelajari ilmu dari orang yang kamu kagumi", "Doakan keberkahan untuk yang diberi nikmat",
               "Ajarkan ilmu yang kamu miliki", "Jauhi berharap nikmat orang lain hilang"],
         msg=("Dua mata air kebaikan", "layak dijadikan perlombaan"),
         dalil="Allah Ta'ala berfirman: “... Dan untuk yang demikian itu hendaknya orang berlomba-lomba.”",
         src="QS. AL-MUTHAFFIFIN: 26", says="", dsize=46,
         virt=[("Maka berlomba-lombalah kamu dalam kebaikan.", "QS. AL-BAQARAH: 148"),
               ("Jauhilah hasad, karena hasad memakan kebaikan sebagaimana api memakan kayu bakar.", "HR. ABU DAWUD NO. 4903")],
         when=[("MELIHAT DERMAWAN", "Ikut bersedekah"),
               ("MELIHAT ALIM", "Ikut belajar"),
               ("MELIHAT NIKMAT ORANG", "Doakan berkah")],
         points=["Hasad tercela; ghibthah dalam kebaikan dibolehkan.",
                 "Iri yang benar mendorong berinfak dan menuntut ilmu.",
                 "Berlombalah dalam kebaikan."],
         reflect="Siapa yang kebaikannya membuatku ingin meniru, dan apa langkah pertamaku?",
         panel=(24, 40, 42, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
FL, FR = 280, 800


def fountain(d, x, base):
    d.rectangle((x - 16, base - 240, x + 16, base + 40), fill=(30, 50, 52), outline=ACC, width=2)
    for k, (w, h) in enumerate(((220, 40), (160, 36), (100, 30))):
        y = base - k * 120
        d.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 20, y + h), (x - w / 2 + 20, y + h)], fill=(30, 50, 52), outline=ACC)
        for j in range(5):
            xx = x - w / 2 + 24 + j * (w - 48) / 4
            d.line([(xx, y + 6), (xx, y + h - 6)], fill=ACC, width=1)
    d.rectangle((x - 140, base + 40, x + 140, base + 80), fill=(30, 50, 52), outline=ACC, width=2)


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # sinar matahari Deco
    for k in range(19):
        th = math.pi + k * math.pi / 18
        d.polygon([(W / 2, 1640), (W / 2 + 1200 * math.cos(th - 0.04), 1640 + 1200 * math.sin(th - 0.04)), (W / 2 + 1200 * math.cos(th + 0.04), 1640 + 1200 * math.sin(th + 0.04))], fill=(26, 44, 46))
    for r in (140, 180, 220):
        d.arc((W / 2 - r, 1640 - r, W / 2 + r, 1640 + r), 180, 360, fill=ACC, width=2)
    d.rectangle((40, 940, W - 40, 1700), outline=ACC, width=3)
    d.rectangle((56, 956, W - 56, 1684), outline=ACC, width=1)
    fountain(d, FL, 1520); fountain(d, FR, 1520)
    d.text((FL, 1620), "HARTA DI JALAN HAQ", font=font("sans", 22, 800), fill=ACC, anchor="mm")
    d.text((FR, 1620), "ILMU YANG DIAJARKAN", font=font("sans", 22, 800), fill=ACC, anchor="mm")
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 30 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    paste(c, radial_glow(200, (240, 200, 110, int(70 + 30 * math.sin(tt))), 1.3), W / 2, 1640, 1)
    # air mancur kiri: koin
    for k in range(16):
        u = ((tt * 0.4 + k / 16) % 1)
        side = 1 if k % 2 else -1
        x = FL + side * (40 + 140 * u)
        y = 1270 - 260 * math.sin(math.pi * min(1, u * 1.2)) + 260 * u
        d.ellipse((x - 12, y - 7, x + 12, y + 7), fill=(240, 200, 90), outline=(150, 110, 40))
    # aliran koin ke saluran di bawah
    for k in range(10):
        u = ((tt * 0.25 + k / 10) % 1)
        x = 60 + u * (W - 120); y = 1580
        if x < W / 2 - 60:
            d.ellipse((x - 8, y - 5, x + 8, y + 5), fill=(240, 200, 90))
    # air mancur kanan: cahaya dan halaman
    for k in range(14):
        u = ((tt * 0.35 + k / 14) % 1)
        side = 1 if k % 2 else -1
        x = FR + side * (30 + 130 * u)
        y = 1270 - 280 * math.sin(math.pi * min(1, u * 1.2)) + 240 * u
        if k % 3 == 0:
            d.polygon([(x - 14, y - 10), (x + 14, y - 14), (x + 14, y + 8), (x - 14, y + 12)], fill=(246, 236, 210), outline=(180, 160, 110))
        else:
            paste(c, radial_glow(14, (255, 240, 190, 220), 1.6), x, y, 1)
    d = ImageDraw.Draw(c)
    d.text((W / 2, 1000), "BERLOMBALAH DALAM KEBAIKAN", font=font("sans", 26, 800), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3770, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "⛲", PH,
    "Tidak ada iri yang dibolehkan kecuali pada dua kebaikan.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidak ada iri kecuali pada dua orang: seseorang yang Allah beri harta lalu ia habiskan di jalan kebenaran, dan seseorang yang Allah beri hikmah lalu ia memutuskan dengannya dan mengajarkannya.\" (HR. Bukhari no. 73; Muslim no. 816)",
    "#ghibthah #ilmu #sedekah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 377, "Iri pada", "Dua Kebaikan", "laa hasada illaa fitsnatain", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
