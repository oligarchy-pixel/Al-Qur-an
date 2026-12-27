"""225 · “Alizzuu bi yaa dzal jalaali wal ikraam” — perbanyaklah menyeru “Yaa Dzal Jalaali wal Ikraam” (HR. At-Tirmidzi no. 3525, Ahmad no. 17596; shahih).
Gaya: lapisan pegunungan kertas berwarna senja — satu lapis gunung naik di setiap seruan, puncak tertinggi diterpa cahaya; keagungan yang bertingkat-tingkat."""
from common import *
from rich2 import *

NAME = "225_yaa_dzal_jalaali_wal_ikraam"
INK = (250, 240, 228); ACC = (255, 206, 140); BG = (60, 40, 70)
PH = [("يَا ذَا الْجَلَالِ وَالْإِكْرَامِ", "Yaa Dzal Jalaali wal Ikraam", "Wahai Pemilik keagungan dan kemuliaan", 110)]
REPS = 12
E = dict(no=225, title="Seruan untuk Dibiasakan", sub="“Alizzuu”: perbanyaklah menyeru-Nya",
         story=[("Rasulullah tidak hanya mengajarkan doa panjang.", "Kadang beliau mengajarkan satu seruan saja…"),
                ("“Alizzuu bi yaa Dzal Jalaali wal Ikraam.”", "Tetapilah, perbanyaklah, jangan lepaskan seruan ini"),
                ("Seruan yang menghimpun dua sifat:", "keagungan yang membuat tunduk, kemuliaan yang membuat berharap")],
         words=[("يَا", "wahai"), ("ذَا", "Pemilik"), ("الْجَلَالِ", "keagungan"), ("الْإِكْرَامِ", "kemuliaan, memuliakan")],
         tips=["Agung: aku tunduk", "Mulia: aku berharap", "Ulangi dengan hati yang hadir",
               "Semua akan binasa, hanya wajah-Nya yang kekal", "Jadikan seruan ini pembuka setiap doa", "Ia memuliakan yang datang kepada-Nya"],
         msg=("Dia Mahaagung untuk ditakuti,", "dan Mahamulia untuk diharapi"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Alizzuu bi yaa Dzal Jalaali wal Ikraam — tetaplah (perbanyaklah) kalian menyeru: Wahai Pemilik keagungan dan kemuliaan.”\n\nAllah Ta’ala berfirman: “Semua yang ada di bumi akan binasa, dan tetap kekal wajah Rabbmu yang memiliki keagungan dan kemuliaan.”",
         src="HR. AT-TIRMIDZI NO. 3525 · QS. AR-RAHMAN: 26–27", says="", dsize=40,
         virt=[("Nama ini disebut dua kali dalam Surat Ar-Rahman.", "QS. AR-RAHMAN: 27 & 78"),
               ("Rasulullah menutup dzikir setelah shalat dengan: “Tabaarakta yaa Dzal Jalaali wal Ikraam.”", "HR. MUSLIM NO. 591")],
         when=[("SETELAH SALAM", "Bersama dzikir “Allaahumma antas salaam…”"),
               ("PEMBUKA DOA", "Menyeru-Nya sebelum meminta"),
               ("KAPAN SAJA", "Dzikir ringan yang bisa diulang-ulang")],
         points=["Kenali dua sifat ini: takut sekaligus berharap.",
                 "Dzikir pendek yang dirutinkan lebih dicintai.",
                 "Semua yang fana mengingatkan pada Yang Kekal."],
         reflect="Saat berdoa, apakah aku lebih banyak takut atau lebih banyak berharap?",
         panel=(54, 36, 64, 244), dot_y=640, tip_y=1770, ph_y=350)
SEQ, T = plan2(3, 4, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.5, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    _c["sky"] = vgrad(W, H, [(0, (40, 30, 64)), (0.42, (120, 70, 110)), (0.58, (240, 150, 120)), (0.7, (255, 200, 150)), (1, (60, 40, 70))])
    layers = []
    for k in range(12):
        u = k / 11
        col = mix((250, 190, 150), (46, 30, 56), u)
        base = 1150 + k * 62
        amp = 150 - 70 * u
        rng = np.random.default_rng(2250 + k)
        pk = [rng.uniform(0, W) for _ in range(3)]
        pts = []
        for x in range(-20, W + 21, 12):
            y = base - amp * max(math.exp(-((x - p) / (160 + 40 * j)) ** 2) for j, p in enumerate(pk)) - 18 * math.sin(x / 50 + k)
            pts.append((x, y))
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.polygon(pts + [(W + 20, H), (-20, H)], fill=col + (255,))
        d.line(pts, fill=tuple(min(255, v + 25) for v in col) + (255,), width=3)
        layers.append(im)
    _c["layers"] = layers
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    paste(c, radial_glow(260, (255, 230, 170, 200), 2), 540, 1000, 0.5 + 0.5 * P)
    d = ImageDraw.Draw(c); d.ellipse((470, 930, 610, 1070), fill=(255, 236, 200))
    n = len(A["layers"])
    for k in range(n):
        q = 1.0 if (cov or k >= n - 3) else clamp(P * (n - 3) * 1.02 - (n - 4 - k))
        if q <= 0: continue
        dy = int((1 - ease(q)) * 420)
        c.alpha_composite(A["layers"][k], (0, dy))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.45), (98, 0.3), (130.8, 0.2), (196, 0.05)), 0.011, (200, 1400, 0.004), 2251)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("thump" if i % 2 else "bead", 2252 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2280)
    return finish(x, s, SEQ, rv=(2.4, 0.3))


CAPTION = make_caption2(E, "⛰️", PH,
    "Wahai Pemilik keagungan dan kemuliaan.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Alizzuu bi yaa Dzal Jalaali wal Ikraam — tetaplah (perbanyaklah) kalian menyeru: Wahai Pemilik keagungan dan kemuliaan.\" (HR. At-Tirmidzi no. 3525, Ahmad no. 17596). Allah Ta'ala berfirman: \"Semua yang ada di bumi akan binasa, dan tetap kekal wajah Rabbmu yang memiliki keagungan dan kemuliaan.\" (QS. Ar-Rahman: 26-27)",
    "#dzaljalaaliwalikraam #asmaulhusna #dzikirpendek #arrahman #dzikirharian")


def cover(im):
    std_cover(im, BG, 225, "Yaa Dzal Jalaali", "wal Ikraam", "seruan yang diperintahkan untuk dibiasakan", INK, ACC, 120, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
