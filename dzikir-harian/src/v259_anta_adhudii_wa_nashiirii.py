"""259 · Doa Rasulullah shallallahu ‘alaihi wa sallam ketika berperang: “Allaahumma anta ‘adhudii wa nashiirii, bika ahuulu, wa bika ashuulu, wa bika uqaatil” (HR. Abu Dawud no. 2632, At-Tirmidzi no. 3584 — hasan).
Gaya: perisai heraldik — sebuah perisai besar tersusun keping demi keping dari bidang-bidang geometri berwarna (biru tua, merah anggur, emas) dengan bintang segi delapan di tengah, berdiri di depan dinding benteng batu."""
from rich3 import *

NAME = "259_anta_adhudii_wa_nashiirii"
INK = (244, 236, 214); ACC = (232, 186, 84); BG = (28, 30, 46)
PH = [("اللَّهُمَّ أَنْتَ عَضُدِي وَنَصِيرِي", "Allaahumma anta ‘adhudii wa nashiirii", "Ya Allah, Engkaulah penopangku dan penolongku", 98),
      ("بِكَ أَحُولُ وَبِكَ أَصُولُ وَبِكَ أُقَاتِلُ", "bika ahuulu, wa bika ashuulu, wa bika uqaatil", "Dengan-Mu aku bergerak, dengan-Mu aku menyerang, dan dengan-Mu aku berjuang", 84)]
REPS = 6
E = dict(no=259, title="Engkaulah Penopangku", sub="Doa Rasulullah ketika menghadapi pertempuran",
         story=[("Setiap kali Rasulullah shallallahu ‘alaihi wa sallam berperang,", "beliau tidak bersandar pada pedang atau jumlah pasukan…"),
                ("Beliau mengangkat hati kepada Allah:", "“Engkaulah penopangku dan penolongku.”"),
                ("Setiap gerak, setiap langkah, setiap perjuangan —", "semuanya dengan pertolongan Allah.")],
         words=[("عَضُدِي", "lengan penopangku"), ("نَصِيرِي", "penolongku"), ("أَحُولُ", "aku bergerak, berupaya"),
                ("أَصُولُ", "aku menyerang, maju"), ("أُقَاتِلُ", "aku berjuang")],
         tips=["Kekuatan sejati berasal dari Allah", "Bacalah sebelum menghadapi tantangan besar",
               "Ujian kerja dan belajar juga medan juang", "Jangan bersandar pada kemampuan sendiri",
               "Pertolongan datang kepada yang bersandar", "Berjuang dengan niat yang lurus"],
         msg=("Perisai terkuat bukan dari besi,", "tetapi dari sandaran kepada Allah"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu, ia berkata: Rasulullah shallallahu ‘alaihi wa sallam apabila berperang, beliau mengucapkan: “Allaahumma anta ‘adhudii wa nashiirii, bika ahuulu, wa bika ashuulu, wa bika uqaatil.”",
         src="HR. ABU DAWUD NO. 2632 · AT-TIRMIDZI NO. 3584", says="", dsize=44,
         virt=[("Jika Allah menolong kamu, maka tidak ada yang dapat mengalahkanmu.", "QS. ALI ‘IMRAN: 160"),
               ("Dan cukuplah Allah menjadi Pelindung, dan cukuplah Allah menjadi Penolong.", "QS. AN-NISA: 45")],
         when=[("SEBELUM TANTANGAN BESAR", "Ujian, wawancara, presentasi"),
               ("SAAT MEMBELA KEBENARAN", "Menghadapi tekanan dan perlawanan"),
               ("SAAT MERASA LEMAH", "Mengembalikan kekuatan kepada Allah")],
         points=["Doa ini meniadakan ketergantungan kepada kekuatan diri.",
                 "Tiga kata kerja — bergerak, maju, berjuang — semuanya “dengan-Mu”.",
                 "Inilah makna laa haula wa laa quwwata illaa billaah dalam tindakan."],
         reflect="Pada siapa aku bersandar ketika menghadapi tantangan terbesar dalam hidupku?",
         panel=(26, 28, 44, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
SX, SY = W / 2, 1180
SW, SH = 250, 520
NAVY = (36, 52, 104); WINE = (128, 34, 48); GOLD = (220, 176, 80)
_c = {}


def shield_poly(sc=1.0):
    pts = []
    for u in np.linspace(0, 1, 30):  # sisi kanan dari atas ke bawah
        y = -SH * 0.45 + u * SH
        x = SW if u < 0.45 else SW * math.cos((u - 0.45) / 0.55 * math.pi / 2)
        pts.append((SX + x * sc, SY + y * sc))
    left = [(2 * SX - x, y) for x, y in reversed(pts)]
    return pts + left


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, BG + (255,)), (1, (44, 40, 52, 255))])
    d = ImageDraw.Draw(bg)
    rng = np.random.default_rng(2591)
    for r in range(0, 30):
        y = 760 + r * 42
        off = 0 if r % 2 else 55
        for x in range(-110 + off, W + 110, 110):
            g = int(rng.uniform(58, 78))
            d.rectangle((x + 3, y + 3, x + 107, y + 39), fill=(g, g - 4, g + 6))
    # cahaya obor kiri-kanan
    _c["bg"] = bg
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(shield_poly(), fill=255)
    _c["mask"] = m
    return _c


def star8(d, cx, cy, r, col):
    pts = []
    for k in range(16):
        a = -math.pi / 2 + k * math.pi / 8
        rr = r if k % 2 == 0 else r * 0.55
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    for x in (120, W - 120):
        paste(c, radial_glow(200, (255, 170, 80, 120), 1.6), x, 980, 0.8 + 0.1 * math.sin(tt * 3 + x))
        d = ImageDraw.Draw(c); d.rectangle((x - 8, 1000, x + 8, 1120), fill=(90, 60, 40))
        d.ellipse((x - 16, 950, x + 16, 1000), fill=(255, 200, 110))
    paste(c, radial_glow(420, ACC + (90,), 1.6), SX, SY, 0.3 + 0.7 * P)
    # keping-keping perisai muncul berurutan
    pieces = []
    top = SY - SH * 0.45
    pieces.append(([(SX - SW, top), (SX, top), (SX, SY + 20), (SX - SW, SY + 20)], NAVY))
    pieces.append(([(SX, top), (SX + SW, top), (SX + SW, SY + 20), (SX, SY + 20)], WINE))
    pieces.append(([(SX - SW, SY + 20), (SX, SY + 20), (SX, SY + SH), (SX - SW, SY + SH)], WINE))
    pieces.append(([(SX, SY + 20), (SX + SW, SY + 20), (SX + SW, SY + SH), (SX, SY + SH)], NAVY))
    lay = layer(); dl = ImageDraw.Draw(lay)
    for k, (poly, col) in enumerate(pieces):
        q = clamp(P * 6 - k)
        if q <= 0: continue
        dy = (1 - ease(q)) * 80
        dl.polygon([(x, y - dy) for x, y in poly], fill=col + (int(255 * q),))
    lay.putalpha(Image.fromarray(np.minimum(np.array(lay)[..., 3], np.array(A["mask"]))))
    c.alpha_composite(lay)
    d = ImageDraw.Draw(c)
    q5 = clamp(P * 6 - 4); q6 = clamp(P * 6 - 5)
    if q5 > 0:
        d.line([(SX, top), (SX, SY + SH * 0.55)], fill=GOLD, width=int(10 * q5) + 1)
        d.line([(SX - SW, SY + 20), (SX + SW, SY + 20)], fill=GOLD, width=int(10 * q5) + 1)
    if q6 > 0:
        r = 100 * back_out(q6)
        d.ellipse((SX - r * 1.15, SY + 20 - r * 1.15, SX + r * 1.15, SY + 20 + r * 1.15), fill=(30, 34, 60))
        star8(d, SX, SY + 20, r, GOLD)
        star8(d, SX, SY + 20, r * 0.45, (250, 230, 170))
    d.line(shield_poly() + [shield_poly()[0]], fill=GOLD, width=10)
    topg = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(topg, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2590, ((49, 0.4), (73.4, 0.3), (98, 0.2), (146.8, 0.05)), ("thump", "bead"))


CAPTION = make_caption2(E, "🛡️", PH,
    "Ya Allah, Engkaulah penopangku dan penolongku. Dengan-Mu aku bergerak, dengan-Mu aku menyerang, dan dengan-Mu aku berjuang.",
    "Dari Anas bin Malik radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam apabila berperang, beliau mengucapkan: \"Allaahumma anta 'adhudii wa nashiirii, bika ahuulu, wa bika ashuulu, wa bika uqaatil.\" (HR. Abu Dawud no. 2632, At-Tirmidzi no. 3584)",
    "#doanabi #pertolonganallah #tawakal #semangat #dzikirharian")


def cover(im):
    std_cover(im, BG, 259, "Engkaulah", "Penopangku", "allaahumma anta ‘adhudii wa nashiirii", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
