"""260 · Doa Rasulullah shallallahu ‘alaihi wa sallam di malam perang Badar: “Allaahumma anjiz lii maa wa‘adtanii, allaahumma aati maa wa‘adtanii” (HR. Muslim no. 1763 — dari ‘Umar bin Al-Khaththab).
Gaya: tangram kayu — tujuh keping geometri berwarna tersebar acak di atas meja kain, lalu bergeser dan berputar perlahan hingga menyatu menjadi satu persegi sempurna: janji Allah yang pasti tergenapi."""
from rich3 import *

NAME = "260_anjiz_lii_maa_waadtanii"
INK = (44, 40, 36); ACC = (196, 82, 46); BG = (232, 222, 204)
PH = [("اللَّهُمَّ أَنْجِزْ لِي مَا وَعَدْتَنِي", "Allaahumma anjiz lii maa wa‘adtanii", "Ya Allah, tunaikanlah untukku apa yang telah Engkau janjikan kepadaku", 104),
      ("اللَّهُمَّ آتِ مَا وَعَدْتَنِي", "Allaahumma aati maa wa‘adtanii", "Ya Allah, berikanlah apa yang telah Engkau janjikan kepadaku", 104)]
REPS = 6
E = dict(no=260, title="Tunaikan Janji-Mu", sub="Doa Rasulullah di malam perang Badar",
         story=[("Tiga ratus lebih kaum muslimin berhadapan", "dengan seribu pasukan bersenjata lengkap…"),
                ("Rasulullah shallallahu ‘alaihi wa sallam menghadap kiblat, mengangkat tangan,", "terus berdoa hingga selendangnya jatuh dari bahu."),
                ("Abu Bakar memeluknya: “Cukuplah, wahai Rasulullah,", "sungguh Allah akan menunaikan janji-Nya kepadamu.”")],
         words=[("أَنْجِزْ", "tunaikanlah, wujudkanlah"), ("مَا وَعَدْتَنِي", "apa yang Engkau janjikan kepadaku"),
                ("آتِ", "berikanlah"), ("اللَّهُمَّ", "Ya Allah"), ("الْوَعْدُ", "janji (Allah tak pernah mengingkarinya)")],
         tips=["Berdoalah dengan sungguh-sungguh", "Yakin: janji Allah pasti benar",
               "Ikhtiar penuh, lalu angkat tangan setinggi-tingginya", "Kepingan yang berserak akan disatukan-Nya",
               "Jumlah sedikit tak menghalangi pertolongan", "Teman yang baik menguatkan keyakinan",
               "Ulangi doa, jangan bosan"],
         msg=("Kepingan yang berserakan pun", "akan menyatu ketika Allah berkehendak"),
         dalil="Dari ‘Umar bin Al-Khaththab radhiyallahu ‘anhu: Pada hari Badar … Nabi shallallahu ‘alaihi wa sallam menghadap kiblat lalu mengangkat kedua tangannya dan mulai berseru kepada Rabbnya: “Allaahumma anjiz lii maa wa‘adtanii, allaahumma aati maa wa‘adtanii …” Beliau terus berseru hingga selendangnya jatuh dari kedua bahunya.",
         src="HR. MUSLIM NO. 1763", says="", dsize=40,
         virt=[("(Ingatlah) ketika kamu memohon pertolongan kepada Rabbmu, lalu diperkenankan-Nya bagimu: Aku akan mendatangkan bala bantuan kepadamu dengan seribu malaikat yang datang berturut-turut.", "QS. AL-ANFAL: 9"),
               ("Sungguh Allah telah menolong kamu dalam peperangan Badar, padahal kamu (ketika itu) orang-orang yang lemah.", "QS. ALI ‘IMRAN: 123")],
         when=[("SAAT MENANTI JANJI ALLAH", "Pertolongan, rezeki, kemudahan"),
               ("DI MALAM-MALAM GENTING", "Saat ikhtiar sudah maksimal"),
               ("SAAT MERASA SEDIKIT", "Mengingat kemenangan di Badar")],
         points=["Kesungguhan doa Rasulullah adalah teladan dalam memohon.",
                 "Doa dan ikhtiar berjalan bersama: pasukan disiapkan, tangan diangkat.",
                 "Janji Allah tidak pernah diingkari — Badar menjadi bukti."],
         reflect="Janji Allah apa yang sedang kunantikan — dan seberapa sungguh aku memintanya?",
         panel=(238, 230, 214, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
S = 420  # sisi persegi
CX, CY = W / 2, 1240
# tujuh keping tangram dalam koordinat unit (0..1)
PIECES = [([(0, 0), (1, 0), (0.5, 0.5)], (196, 82, 46)),
          ([(0, 0), (0.5, 0.5), (0, 1)], (52, 98, 150)),
          ([(1, 0), (1, 0.5), (0.75, 0.75), (0.75, 0.25)], (226, 176, 72)),
          ([(0.75, 0.25), (0.75, 0.75), (0.5, 0.5)], (110, 150, 92)),
          ([(0.5, 0.5), (0.75, 0.75), (0.5, 1), (0.25, 0.75)], (150, 90, 140)),
          ([(0.25, 0.75), (0.5, 1), (0, 1)], (230, 120, 92)),
          ([(1, 0.5), (1, 1), (0.5, 1)], (70, 140, 140))]
rng = np.random.default_rng(2601)
SCAT = [(rng.uniform(-330, 330), rng.uniform(-420, 380), rng.uniform(-2.5, 2.5)) for _ in PIECES]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 20, 3, 2602)
    yy, xx = np.mgrid[0:H, 0:W]
    weave = 0.97 + 0.03 * np.sin(xx * 0.9) * np.sin(yy * 0.9)
    arr = np.array(BG)[None, None] * (0.92 + 0.1 * n[..., None]) * weave[..., None]
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.55 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    # bayangan target samar
    d.rectangle((CX - S / 2, CY - S / 2, CX + S / 2, CY + S / 2), outline=(200, 186, 160), width=3)
    lay = layer(); dl = ImageDraw.Draw(lay)
    sh = layer(); dsh = ImageDraw.Draw(sh)
    for k, (poly, col) in enumerate(PIECES):
        q = ease(clamp(P * 8.0 - k))
        sx, sy, sr = SCAT[k]
        bob = (1 - q) * 6 * math.sin(tt * 0.7 + k)
        cxp = sum(p[0] for p in poly) / len(poly); cyp = sum(p[1] for p in poly) / len(poly)
        ox = CX + (cxp - 0.5) * S + sx * (1 - q)
        oy = CY + (cyp - 0.5) * S + sy * (1 - q) + bob
        a = sr * (1 - q)
        pts = []
        for (px, py) in poly:
            dx, dy = (px - cxp) * S, (py - cyp) * S
            pts.append((ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)))
        dsh.polygon([(x + 10, y + 12) for x, y in pts], fill=(0, 0, 0, 70))
        dl.polygon(pts, fill=col + (255,), outline=(60, 44, 30, 255))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    c.alpha_composite(lay)
    if P > 0.95:
        paste(c, radial_glow(360, (255, 230, 160, 140), 1.6), CX, CY, (P - 0.95) / 0.05)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2600, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("tick", "pop"))


CAPTION = make_caption2(E, "🧩", PH,
    "Ya Allah, tunaikanlah untukku apa yang telah Engkau janjikan kepadaku. Ya Allah, berikanlah apa yang telah Engkau janjikan kepadaku.",
    "Dari 'Umar bin Al-Khaththab radhiyallahu 'anhu: Pada hari Badar, Nabi shallallahu 'alaihi wa sallam menghadap kiblat lalu mengangkat kedua tangannya dan berseru kepada Rabbnya: \"Allaahumma anjiz lii maa wa'adtanii, allaahumma aati maa wa'adtanii...\" Beliau terus berseru hingga selendangnya jatuh dari kedua bahunya. (HR. Muslim no. 1763)",
    "#perangbadar #sirahnabi #doanabi #yakin #dzikirharian")


def cover(im):
    std_cover(im, BG, 260, "Tunaikan", "Janji-Mu", "allaahumma anjiz lii maa wa‘adtanii", INK, ACC, 116, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
