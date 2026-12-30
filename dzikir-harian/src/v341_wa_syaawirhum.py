"""341 · Kebiasaan Rasulullah bermusyawarah dengan para sahabat — Allah Ta'ala berfirman “Wa syaawirhum fil amr, fa idzaa ‘azamta fa tawakkal ‘alallaah” (QS. Ali ‘Imran: 159); beliau bermusyawarah sebelum Badar, Uhud, dan Khandaq (usulan parit dari Salman al-Farisi).
Gaya: grafik jaringan (network graph) di layar gelap — delapan simpul bercahaya melingkar, garis-garis penghubung tumbuh satu per satu sampai semua saling terhubung; pendapat mengalir sebagai titik cahaya di sepanjang garis, lalu simpul pusat “keputusan” menyala dan diikuti cincin “tawakkal”. Tanpa sosok manusia."""
from rich3 import *

NAME = "341_wa_syaawirhum"
INK = (226, 236, 246); ACC = (90, 200, 220); BG = (14, 22, 34)
PH = [("وَشَاوِرْهُمْ فِي الْأَمْرِ", "Wa syaawirhum fil amr", "Dan bermusyawarahlah dengan mereka dalam urusan itu", 104)]
REPS = 14
E = dict(no=341, title="Bermusyawarah", sub="Cara Rasulullah mengambil keputusan",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam menerima wahyu,", "namun beliau tetap meminta pendapat para sahabat."),
                ("Sebelum perang Khandaq, Salman al-Farisi mengusulkan parit.", "Beliau menerima usul itu dan ikut menggali bersama."),
                ("Allah memerintahkan: bermusyawarahlah,", "lalu jika sudah bertekad, bertawakkallah kepada Allah.")],
         words=[("شَاوِرْهُمْ", "bermusyawarahlah"), ("الْأَمْرِ", "urusan"), ("عَزَمْتَ", "engkau bertekad"),
                ("فَتَوَكَّلْ", "maka bertawakkallah"), ("شُورَى", "musyawarah")],
         tips=["Dengarkan semua pendapat", "Hargai usul walau dari yang muda",
               "Bahas urusan, bukan pribadi", "Musyawarah di rumah bersama keluarga",
               "Putuskan dengan bijak", "Setelah memutuskan, bertawakkal"],
         msg=("Banyak pikiran yang bersatu", "lalu hati bersandar kepada Allah"),
         dalil="Allah Ta'ala berfirman: “Maka disebabkan rahmat dari Allah engkau berlaku lemah lembut terhadap mereka... Maafkanlah mereka, mohonkan ampunan bagi mereka, dan bermusyawarahlah dengan mereka dalam urusan itu. Kemudian apabila engkau telah bertekad, bertawakkallah kepada Allah.”",
         src="QS. ALI ‘IMRAN: 159", says="", dsize=38,
         virt=[("Dan urusan mereka diputuskan dengan musyawarah di antara mereka.", "QS. ASY-SYURA: 38"),
               ("Orang yang dimintai pendapat adalah orang yang dipercaya.", "HR. ABU DAWUD NO. 5128")],
         when=[("SEBELUM MEMUTUSKAN", "Minta pendapat yang ahli"),
               ("DI KELUARGA", "Libatkan pasangan dan anak"),
               ("SETELAH SEPAKAT", "Bertekad dan bertawakkal")],
         points=["Nabi bermusyawarah walau menerima wahyu.",
                 "Musyawarah menyatukan hati.",
                 "Usaha bersama, hasilnya diserahkan kepada Allah."],
         reflect="Pernahkah aku memutuskan sendiri sesuatu yang seharusnya kumusyawarahkan?",
         panel=(22, 32, 48, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, RR = W / 2, 1320, 330
NODES = [(CX + RR * math.cos(a), CY + RR * math.sin(a)) for a in [-math.pi / 2 + k * math.pi / 4 for k in range(8)]]
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8)]
EDGES.sort(key=lambda e: (min((e[1] - e[0]) % 8, (e[0] - e[1]) % 8), e[0]))


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for x in range(0, W, 48):
        for y in range(820, H, 48):
            d.point((x, y), fill=(50, 70, 90))
    d.ellipse((CX - RR - 60, CY - RR - 60, CX + RR + 60, CY + RR + 60), outline=(40, 60, 80), width=2)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.9 if cov else (tt / 40.0) % 1
    ne = int(len(EDGES) * ease(clamp(cyc / 0.55)))
    fade = clamp((0.995 - cyc) / 0.05) if not cov else 1
    l = layer(); d = ImageDraw.Draw(l)
    for k in range(ne):
        i, j = EDGES[k]
        (x0, y0), (x1, y1) = NODES[i], NODES[j]
        d.line([(x0, y0), (x1, y1)], fill=(90, 200, 220, int(110 * fade)), width=2)
        u = (tt * 0.25 + k * 0.137) % 1
        px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(200, 250, 255, int(220 * fade)))
    # garis ke pusat (keputusan)
    dec = clamp((cyc - 0.6) / 0.15) * fade
    for (x, y) in NODES:
        if dec > 0:
            d.line([(x, y), (x + (CX - x) * dec, y + (CY - y) * dec)], fill=(250, 210, 120, int(180 * fade)), width=3)
    c.alpha_composite(l.filter(ImageFilter.GaussianBlur(3))); c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    for k, (x, y) in enumerate(NODES):
        p = 0.5 + 0.5 * math.sin(tt * 1.4 + k)
        paste(c, radial_glow(48, (90, 200, 220, int(70 + 60 * p)), 1.6), x, y, 1)
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(20, 40, 56), outline=ACC, width=4)
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(200, 250, 255))
    if dec > 0:
        r = 46 * ease(dec)
        paste(c, radial_glow(140, (250, 210, 120, int(120 * dec)), 1.5), CX, CY, 1)
        d.ellipse((CX - r, CY - r, CX + r, CY + r), fill=(250, 210, 120), outline=(255, 240, 200), width=3)
        d.text((CX, CY + 80), "‘AZAM · KEPUTUSAN", font=font("sans", 22, 800), fill=(250, 220, 150, int(255 * dec)), anchor="mm")
    tw = clamp((cyc - 0.78) / 0.1) * fade
    if tw > 0:
        rr = RR + 90 + 20 * math.sin(tt)
        d.ellipse((CX - rr, CY - rr, CX + rr, CY + rr), outline=(250, 210, 120, int(200 * tw)), width=4)
        d.text((CX, CY - rr - 30), "TAWAKKAL ‘ALALLAAH", font=font("sans", 24, 800), fill=(250, 220, 150, int(255 * tw)), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3410, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("tick", "sparkle"))


CAPTION = make_caption2(E, "🤝", PH,
    "Dan bermusyawarahlah dengan mereka dalam urusan itu.",
    "Allah Ta'ala berfirman: \"Wa syaawirhum fil amr, fa idzaa ‘azamta fa tawakkal ‘alallaah.\" (QS. Ali ‘Imran: 159)",
    "#musyawarah #kepemimpinan #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 341, "Ber-", "musyawarah", "wa syaawirhum fil amr", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
