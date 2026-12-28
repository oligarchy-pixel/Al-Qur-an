"""285 · Al-Mu‘awwidzat pagi dan petang, masing-masing tiga kali: Al-Ikhlash, Al-Falaq, An-Nas (HR. Abu Dawud no. 5082, Tirmidzi no. 3575) — “mencukupimu dari segala sesuatu”.
Gaya: bola kaca salju (snow globe) — di dalamnya rumah kecil bercahaya; badai salju berputar lalu mereda perlahan, menyisakan kubah kaca yang melindungi."""
from rich3 import *

NAME = "285_muawwidzat_pagi_petang"
INK = (236, 242, 250); ACC = (150, 210, 250); BG = (22, 32, 58)
PH = [("قُلْ هُوَ اللهُ أَحَدٌ", "Qul huwallaahu ahad", "Katakanlah: Dialah Allah Yang Maha Esa (Al-Ikhlash)", 112),
      ("قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ", "Qul a‘uudzu birabbil falaq", "Katakanlah: Aku berlindung kepada Rabb yang menguasai subuh (Al-Falaq)", 104),
      ("قُلْ أَعُوذُ بِرَبِّ النَّاسِ", "Qul a‘uudzu birabbin naas", "Katakanlah: Aku berlindung kepada Rabb manusia (An-Nas)", 104)]
REPS = 4
E = dict(no=285, title="Tiga Surat Pelindung Pagi & Petang", sub="Al-Ikhlash, Al-Falaq, An-Nas — tiga kali",
         story=[("Pada malam yang gelap dan hujan,", "Abdullah bin Khubaib mencari Nabi shallallahu ‘alaihi wa sallam."),
                ("Ketika bertemu, beliau bersabda: “Katakanlah.”", "Ia bertanya: “Apa yang harus aku katakan?”"),
                ("Beliau menjawab: “Qul huwallaahu ahad dan Al-Mu‘awwidzatain,", "pagi dan petang tiga kali, niscaya mencukupimu dari segala sesuatu.”")],
         words=[("قُلْ", "katakanlah"), ("أَحَدٌ", "Maha Esa"), ("أَعُوذُ", "aku berlindung"),
                ("الْفَلَقِ", "waktu subuh"), ("النَّاسِ", "manusia")],
         tips=["Baca masing-masing tiga kali pagi dan petang", "Hafalkan bersama anak-anak di rumah",
               "Tiupkan ke telapak tangan dan usap tubuh sebelum tidur", "Hayati makna tauhid dan perlindungan",
               "Jadikan rutinitas setelah Subuh dan Maghrib", "Perlindungan Allah lebih kuat dari kubah apa pun"],
         msg=("Badai di luar berputar", "kubah perlindungan Allah tetap menjaga"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda kepada Abdullah bin Khubaib: “Bacalah Qul huwallaahu ahad dan Al-Mu‘awwidzatain (Al-Falaq dan An-Nas) ketika petang dan pagi tiga kali, niscaya itu mencukupimu dari segala sesuatu.”",
         src="HR. ABU DAWUD NO. 5082 · TIRMIDZI NO. 3575", says="", dsize=42,
         virt=[("Tidak ada yang berlindung dengan sesuatu yang semisal keduanya (Al-Falaq dan An-Nas).", "HR. ABU DAWUD NO. 1463"),
               ("Nabi setiap malam ketika hendak tidur mengumpulkan kedua telapak tangannya, meniupnya, membaca tiga surat ini, lalu mengusap tubuhnya.", "HR. BUKHARI NO. 5017")],
         when=[("PAGI HARI", "Setelah Subuh hingga terbit matahari — tiga kali"),
               ("PETANG HARI", "Setelah Ashar atau Maghrib — tiga kali"),
               ("SEBELUM TIDUR", "Ditiupkan ke telapak tangan lalu diusapkan ke tubuh")],
         points=["Tiga surat pendek ini menghimpun tauhid dan permohonan perlindungan.",
                 "“Mencukupimu dari segala sesuatu”: dari keburukan yang tampak maupun tersembunyi.",
                 "Dibaca tiga kali di pagi dan petang sebagai benteng harian."],
         reflect="Sudahkah tiga surat ini menjadi bentengku setiap pagi dan petang?",
         panel=(26, 38, 66, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
GX, GY, GR = W / 2, 1250, 360
NS = 420
_c = {}


def assets():
    if _c: return _c
    rng = np.random.default_rng(2851)
    _c["a"] = rng.uniform(0, 6.28, NS); _c["r"] = np.sqrt(rng.uniform(0, 1, NS)) * GR * 0.92
    _c["sp"] = rng.uniform(0.4, 1.2, NS); _c["sz"] = rng.uniform(2, 5, NS)
    _c["fx"] = rng.uniform(-GR * 0.85, GR * 0.85, NS)
    # isi bola: langit malam, bukit salju, rumah, pohon cemara
    inner = Image.new("RGBA", (GR * 2, GR * 2), (0, 0, 0, 0))
    bgc = vgrad(GR * 2, GR * 2, [(0, (40, 60, 110, 255)), (1, (90, 120, 170, 255))])
    m = Image.new("L", (GR * 2, GR * 2), 0); ImageDraw.Draw(m).ellipse((0, 0, GR * 2, GR * 2), fill=255)
    inner.paste(bgc, (0, 0), m)
    d = ImageDraw.Draw(inner)
    d.ellipse((-80, GR * 1.25, GR * 2 + 80, GR * 2.6), fill=(236, 242, 250))
    hx, hy = GR, GR * 1.18
    d.rectangle((hx - 80, hy - 70, hx + 80, hy + 30), fill=(170, 90, 70))
    d.polygon([(hx - 100, hy - 70), (hx, hy - 150), (hx + 100, hy - 70)], fill=(250, 250, 255))
    d.rectangle((hx - 20, hy - 20, hx + 20, hy + 30), fill=(90, 50, 40))
    d.rectangle((hx - 64, hy - 50, hx - 34, hy - 20), fill=(255, 214, 130))
    d.rectangle((hx + 34, hy - 50, hx + 64, hy - 20), fill=(255, 214, 130))
    for tx, s in ((GR * 0.45, 1.0), (GR * 1.55, 0.85), (GR * 0.7, 0.6)):
        for k in range(3):
            w = (60 - k * 15) * s
            y0 = hy + 30 - k * 45 * s
            d.polygon([(tx - w, y0), (tx, y0 - 70 * s), (tx + w, y0)], fill=(50, 110, 90))
    _c["inner"] = inner; _c["mask"] = m
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (40, 54, 90, 255))])
    d = ImageDraw.Draw(c)
    # meja kayu
    d.rectangle((0, 1610, W, H), fill=(70, 50, 44))
    d.ellipse((GX - 330, 1590, GX + 330, 1660), fill=(40, 28, 26))
    inner = A["inner"].copy()
    paste(inner, radial_glow(140, (255, 220, 150, 90), 1.4), GR, GR * 1.1, 1)
    # salju: badai berputar (awal) → turun perlahan & mengendap (akhir)
    storm = (1 - ease(P)) ** 1.2
    if cov: storm = 0.08
    a = A["a"] + tt * A["sp"] * 1.4 * storm
    r = A["r"]
    sx_s = GR + np.cos(a) * r; sy_s = GR + np.sin(a) * r * 0.9
    fall = ((tt * 22 * A["sp"] + A["a"] * 100) % (GR * 1.5))
    sx_f = GR + A["fx"] + 8 * np.sin(tt + A["a"]); sy_f = GR * 0.25 + fall
    x = sx_s * storm + sx_f * (1 - storm); y = sy_s * storm + sy_f * (1 - storm)
    di = ImageDraw.Draw(inner)
    for i in range(NS):
        if y[i] > GR * 1.62: continue
        s = A["sz"][i]
        di.ellipse((x[i] - s, y[i] - s, x[i] + s, y[i] + s), fill=(255, 255, 255, 230))
    cl = Image.new("RGBA", inner.size, (0, 0, 0, 0)); cl.paste(inner, (0, 0), A["mask"])
    c.alpha_composite(cl, (int(GX - GR), int(GY - GR)))
    # kaca: kilau & tepi
    gl = layer(); dg = ImageDraw.Draw(gl)
    dg.ellipse((GX - GR, GY - GR, GX + GR, GY + GR), outline=(220, 236, 255, 150), width=6)
    dg.arc((GX - GR + 40, GY - GR + 40, GX + GR - 40, GY + GR - 40), 200, 260, fill=(255, 255, 255, 140), width=18)
    dg.ellipse((GX + 150, GY - 250, GX + 190, GY - 210), fill=(255, 255, 255, 110))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(2)))
    # alas
    d = ImageDraw.Draw(c)
    d.polygon([(GX - 300, GY + GR - 60), (GX + 300, GY + GR - 60), (GX + 340, 1630), (GX - 340, 1630)], fill=(110, 70, 50))
    d.rectangle((GX - 340, 1600, GX + 340, 1630), fill=(90, 56, 40))
    d.line([(GX - 290, GY + GR - 30), (GX + 290, GY + GR - 30)], fill=(220, 180, 100), width=4)
    paste(c, radial_glow(GR + 80, (150, 210, 250, 40), 1.4), GX, GY, 0.5 + 0.5 * ease(P))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2850, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "❄️", PH,
    "Al-Ikhlash, Al-Falaq, dan An-Nas — masing-masing tiga kali, pagi dan petang.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Bacalah Qul huwallaahu ahad dan Al-Mu'awwidzatain ketika petang dan pagi tiga kali, niscaya itu mencukupimu dari segala sesuatu.\" (HR. Abu Dawud no. 5082, Tirmidzi no. 3575)",
    "#almuawwidzat #dzikirpagipetang #perlindungan #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 285, "Tiga Surat", "Pelindung", "al-ikhlash · al-falaq · an-nas", INK, ACC, 132, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
