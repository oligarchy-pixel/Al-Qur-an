"""282 · Doa ketika melihat saudara tertawa: “Adhhakallaahu sinnaka” — semoga Allah membuatmu senantiasa tertawa (HR. Bukhari no. 3294).
Gaya: balon udara warna-warni di langit pagi — balon-balon bergaris naik satu per satu di antara awan, makin ramai seiring doa, ceria dan ringan."""
from rich3 import *

NAME = "282_adhhakallaahu_sinnak"
INK = (40, 50, 70); ACC = (230, 96, 80); BG = (214, 234, 246)
PH = [("أَضْحَكَ اللهُ سِنَّكَ", "Adhhakallaahu sinnaka", "Semoga Allah membuatmu senantiasa tertawa (bahagia)", 124)]
REPS = 14
E = dict(no=282, title="Semoga Allah Membuatmu Tersenyum", sub="Doa saat melihat saudara tertawa",
         story=[("Umar bin Al-Khaththab masuk menemui Nabi shallallahu ‘alaihi wa sallam,", "dan mendapati beliau sedang tertawa."),
                ("Umar tidak bertanya dengan heran,", "dan tidak pula menegur atau mengabaikan."),
                ("Ia justru mendoakan kebahagiaan untuk beliau:", "“Semoga Allah membuatmu senantiasa tertawa, wahai Rasulullah.”")],
         words=[("أَضْحَكَ", "membuat tertawa"), ("اللهُ", "Allah"), ("سِنَّكَ", "gigimu (senyummu)"),
                ("ضَحِكَ", "tertawa"), ("تَبَسُّمُ", "senyuman")],
         tips=["Doakan kebahagiaan saudaramu", "Senyum adalah sedekah",
               "Tertawalah secukupnya, jangan berlebihan", "Ikut senang dengan kebahagiaan orang lain",
               "Jauhi tawa yang merendahkan orang", "Bahagia sejati datang dari Allah"],
         msg=("Balon-balon naik ke langit", "begitulah doa kebahagiaan untuk saudaramu"),
         dalil="Umar bin Al-Khaththab radhiyallahu ‘anhu masuk menemui Rasulullah shallallahu ‘alaihi wa sallam yang sedang tertawa, lalu Umar berkata: “Semoga Allah membuat gigimu tertawa (membuatmu senantiasa bahagia), wahai Rasulullah.”",
         src="HR. BUKHARI NO. 3294", says="", dsize=44,
         virt=[("Senyummu di hadapan saudaramu adalah sedekah.", "HR. TIRMIDZI NO. 1956"),
               ("Janganlah engkau meremehkan kebaikan sedikit pun, walau hanya bertemu saudaramu dengan wajah yang ceria.", "HR. MUSLIM NO. 2626")],
         when=[("SAAT SAUDARA TERTAWA", "Mendoakan kebahagiaannya berlanjut"),
               ("SAAT MENDENGAR KABAR GEMBIRA", "Ikut berbahagia dan mendoakan"),
               ("SAAT BERCANDA DENGAN KELUARGA", "Menghadirkan doa dalam keceriaan")],
         points=["Umar mengubah momen tawa menjadi doa: begitulah adab sahabat.",
                 "Nabi juga tertawa hingga tampak gigi gerahamnya, namun tidak berlebihan.",
                 "Mendoakan kebahagiaan orang lain menumbuhkan cinta dan menghapus dengki."],
         reflect="Kapan terakhir kali aku mendoakan kebahagiaan orang lain, bukan hanya diriku?",
         panel=(232, 242, 250, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
PAL = [((230, 96, 80), (250, 210, 90)), ((70, 140, 200), (250, 250, 240)), ((120, 190, 120), (250, 220, 120)),
       ((236, 140, 60), (200, 70, 90)), ((150, 110, 200), (250, 200, 210)), ((60, 170, 170), (250, 120, 90))]
_c = {}


def balloon(k, s):
    a, b = PAL[k % len(PAL)]
    R = int(110 * s)
    im = Image.new("RGBA", (R * 2 + 4, int(R * 3.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = R + 2
    # amplop balon (bergaris)
    m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
    dm.ellipse((2, 0, R * 2 + 2, R * 2.1), fill=255)
    dm.polygon([(cx - R * 0.86, R * 1.45), (cx + R * 0.86, R * 1.45), (cx + R * 0.28, R * 2.45), (cx - R * 0.28, R * 2.45)], fill=255)
    st = Image.new("RGBA", im.size, a + (255,)); ds = ImageDraw.Draw(st)
    n = 7
    for j in range(n):
        if j % 2:
            x0 = 2 + j * (R * 2 / n); x1 = x0 + R * 2 / n
            ds.polygon([(cx, 0), (x0, R * 1.0), (cx - (cx - x0) * 0.3, R * 2.45), (cx - (cx - x1) * 0.3, R * 2.45), (x1, R * 1.0)], fill=b + (255,))
    im.paste(st, (0, 0), m)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); dsh = ImageDraw.Draw(sh)
    dsh.ellipse((R * 1.1, R * 0.2, R * 2, R * 1.9), fill=(0, 0, 0, 40))
    im.alpha_composite(sh)
    # tali & keranjang
    d.line([(cx - R * 0.28, R * 2.45), (cx - R * 0.18, R * 2.95)], fill=(90, 70, 50), width=2)
    d.line([(cx + R * 0.28, R * 2.45), (cx + R * 0.18, R * 2.95)], fill=(90, 70, 50), width=2)
    d.rectangle((cx - R * 0.2, R * 2.95, cx + R * 0.2, R * 3.3), fill=(150, 104, 60), outline=(110, 74, 40))
    return im


def assets():
    if _c: return _c
    _c["sky"] = vgrad(W, H, [(0, (150, 200, 236, 255)), (0.6, (214, 234, 246, 255)), (1, (252, 236, 214, 255))])
    rng = np.random.default_rng(2821)
    _c["B"] = []
    for k in range(12):
        s = rng.uniform(0.45, 1.1)
        _c["B"].append((balloon(k, s), rng.uniform(120, W - 120), rng.uniform(0, 1), s, rng.uniform(0, 6.28)))
    _c["B"].sort(key=lambda b: b[3])
    cl = Image.new("RGBA", (W, H), (255, 255, 255, 0)); d = ImageDraw.Draw(cl)
    for k in range(7):
        x, y = rng.uniform(0, W), rng.uniform(850, 1600)
        for j in range(5):
            r = rng.uniform(30, 60)
            d.ellipse((x + j * 40 - r, y - r * 0.6, x + j * 40 + r, y + r * 0.6), fill=(255, 255, 255, 200))
    _c["cl"] = cl.filter(ImageFilter.GaussianBlur(3))
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["sky"].copy()
    paste(c, radial_glow(260, (255, 236, 180, 160), 1.5), 860, 980, 1)
    off = (tt * 6) % W
    c.alpha_composite(A["cl"], (int(off) - W, 0)); c.alpha_composite(A["cl"], (int(off), 0))
    d = ImageDraw.Draw(c)
    d.polygon([(0, 1660), (300, 1610), (600, 1650), (W, 1600), (W, H), (0, H)], fill=(140, 180, 120))
    d.polygon([(0, 1720), (400, 1690), (W, 1710), (W, H), (0, H)], fill=(110, 156, 96))
    n_on = P * len(A["B"]) * 1.1
    for k, (im, x, ph, s, w) in enumerate(A["B"]):
        q = clamp(n_on - k)
        if q <= 0: continue
        rise = ((tt * 9 * s + ph * 1200) % 1250) * ease(q)
        y = 1760 - rise - im.height
        x2 = x + 30 * math.sin(tt * 0.3 + w)
        c.alpha_composite(im, (int(x2 - im.width / 2), int(y)))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2820, ((73.4, 0.4), (110, 0.3), (146.8, 0.15), (220, 0.05)), ("pop", "sparkle"))


CAPTION = make_caption2(E, "🎈", PH,
    "Semoga Allah membuatmu senantiasa tertawa (bahagia).",
    "Umar bin Al-Khaththab masuk menemui Rasulullah shallallahu 'alaihi wa sallam yang sedang tertawa, lalu berkata: \"Adhhakallaahu sinnaka yaa Rasuulallaah.\" (HR. Bukhari no. 3294)",
    "#adabislami #senyum #doauntuksaudara #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 282, "Semoga Allah", "Membuatmu Tersenyum", "adhhakallaahu sinnaka", INK, ACC, 120, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
