"""199 · “Allaahumma qinii ‘adzaabaka yauma tab‘atsu ‘ibaadak” 3× sebelum tidur (HR. Abu Dawud no. 5045, Tirmidzi no. 3398).
Gaya: gambar satu garis emas (continuous line art) di langit nila — sosok tidur miring ke kanan dengan tangan kanan di bawah pipi, tergambar perlahan; di akhir, fajar kebangkitan menyingsing di cakrawala."""
from common import *
from rich2 import *

NAME = "199_allaahumma_qinii_adzaabaka"
INK = (238, 232, 216); ACC = (232, 190, 100); BG = (22, 24, 48)
PH = [("اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ", "Allaahumma qinii ‘adzaabaka yauma tab‘atsu ‘ibaadak", "Ya Allah, lindungilah aku dari azab-Mu pada hari Engkau membangkitkan hamba-hamba-Mu", 80)]
REPS = 3
E = dict(no=199, title="Tangan di Bawah Pipi, Doa di Bibir", sub="Tiga kali sebelum tidur, sebagaimana Rasulullah",
         story=[("Hafshah, istri Rasulullah, menceritakan kebiasaan beliau", "setiap kali hendak tidur…"),
                ("Beliau meletakkan tangan kanan di bawah pipinya,", "lalu membaca doa pendek ini tiga kali"),
                ("Tidur mengingatkan pada kematian,", "dan bangun mengingatkan pada hari kebangkitan")],
         words=[("قِنِي", "lindungilah aku"), ("عَذَابَكَ", "azab-Mu"), ("يَوْمَ", "pada hari"),
                ("تَبْعَثُ", "Engkau membangkitkan"), ("عِبَادَكَ", "hamba-hamba-Mu")],
         tips=["Letakkan tangan kanan di bawah pipi kanan", "Ingat: tidur adalah saudara kematian",
               "Bayangkan hari ketika semua dibangkitkan, dan memohonlah"],
         msg=("Setiap malam berlatih untuk mati,", "setiap pagi berlatih untuk dibangkitkan"),
         dalil="Dari Hafshah radhiyallahu ‘anha, istri Nabi: “Bahwasanya Rasulullah shallallahu ‘alaihi wa sallam apabila hendak tidur, beliau meletakkan tangan kanannya di bawah pipinya, kemudian mengucapkan: ‘Allaahumma qinii ‘adzaabaka yauma tab‘atsu ‘ibaadak’ sebanyak tiga kali.”",
         src="HR. ABU DAWUD NO. 5045 · SHAHIH", says="", dsize=42,
         virt=[("Kebiasaan tetap Rasulullah setiap malam menjelang tidur.", "HR. ABU DAWUD NO. 5045"),
               ("Doa singkat yang memadukan sunnah gerakan dan sunnah ucapan.", "HR. TIRMIDZI NO. 3398")],
         when=[("HENDAK TIDUR", "Setelah merebahkan diri di atas sisi kanan"),
               ("POSISI TANGAN", "Telapak tangan kanan diletakkan di bawah pipi kanan"),
               ("JUMLAH", "Diulang tiga kali dengan tenang")],
         how="Dalam riwayat Tirmidzi: “yauma tajma‘u ‘ibaadak” (hari Engkau mengumpulkan hamba-Mu)",
         points=["Sunnah bukan hanya bacaan, tetapi juga cara dan posisi.",
                 "Mengingat akhirat setiap malam melembutkan hati.",
                 "Doa pendek yang dirutinkan lebih baik daripada doa panjang yang ditinggalkan."],
         reflect="Jika aku dibangkitkan dalam keadaan tidurku malam ini, dengan amal apa aku datang?",
         panel=(20, 22, 44, 244), dot_y=720, tip_y=1740, ph_y=360)
SEQ, T = plan2(3, 5, [rlen(PH[0][0], base=6.5)] * REPS, 2.2, 2, 3, 3)
DUR = T["DUR"]


def cr(pts, n=12):
    """Catmull-Rom → titik halus."""
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, P[i - 1:i + 3])
        for k in range(n):
            u = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(np.array(pts[-1], float))
    return [tuple(p) for p in out]


Y0 = 1360
LINE = cr([(90, Y0 + 130), (500, Y0 + 132), (1000, Y0 + 130), (1015, Y0 + 85), (970, Y0 + 40), (880, Y0 + 30),
           (830, Y0 - 25), (740, Y0 - 62), (650, Y0 - 32), (560, Y0 - 66), (470, Y0 - 62), (420, Y0 - 20),
           (405, Y0 - 95), (330, Y0 - 130), (258, Y0 - 98), (242, Y0 - 30), (280, Y0 + 18), (350, Y0 + 28), (410, Y0 + 2),
           (380, Y0 + 42), (310, Y0 + 58), (230, Y0 + 72), (180, Y0 + 70), (150, Y0 + 30), (120, Y0 + 40),
           (110, Y0 + 100), (90, Y0 + 130)], 14)
SEG = np.cumsum([0] + [math.dist(LINE[i], LINE[i + 1]) for i in range(len(LINE) - 1)])

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (18, 20, 42)), (0.7, (30, 30, 62)), (1, (40, 34, 64))])
    rng = np.random.default_rng(199); d = ImageDraw.Draw(bg)
    for _ in range(140):
        x, y = rng.uniform(0, W), rng.uniform(0, 1250); r = rng.uniform(0.8, 2.4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, int(rng.uniform(80, 220))))
    _c["bg"] = bg
    dawn = vgrad(W, 600, [(0, (30, 30, 62)), (0.6, (120, 80, 110)), (1, (240, 170, 120))])
    m = Image.new("L", (W, 600)); ImageDraw.Draw(m).rectangle((0, 0, W, 600), fill=255)
    al = np.linspace(0, 1, 600)[:, None] ** 1.5 * np.ones((1, W))
    dawn.putalpha(Image.fromarray((al * 255).astype(np.uint8)))
    _c["dawn"] = dawn
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    k = 1.0 if cov else clamp((t - T["T1"] + 3) / 4)
    if k > 0: paste(c, A["dawn"], W / 2, H - 300, k)
    d = ImageDraw.Draw(c)
    # bulan sabit
    d.ellipse((780, 760, 880, 860), fill=(246, 236, 200)); d.ellipse((805, 745, 905, 845), fill=(22, 24, 48))
    # garis tergambar
    rev = 1.0 if cov else clamp((t - 1.0) / 14.0)
    Ltot = SEG[-1] * ease(rev)
    n = int(np.searchsorted(SEG, Ltot)) + 1
    pts = LINE[:max(2, n)]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.line(pts, fill=ACC + (255,), width=7, joint="curve")
    glow = L.filter(ImageFilter.GaussianBlur(9))
    c.alpha_composite(glow); c.alpha_composite(L)
    if rev < 1:
        x, y = pts[-1]
        paste(c, radial_glow(26, (255, 236, 180, 255), 1.5), x, y)
    # tiga butir penanda bacaan
    if not cov and SEQ[0][0] - 0.3 < t:
        for i, (s, e, _) in enumerate(SEQ):
            on = clamp((t - s) / 0.6)
            x = 540 + (i - 1) * 120; y = 1610
            paste(c, sphere(22, (230, 190, 110)), x, y, 0.25 + 0.75 * on, 0.8 + 0.2 * on)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (185, 0.06)), 0.011, (200, 1500, 0.005), 1991)
    s = np.zeros_like(x)
    place(s, sfx("pen", 1992), 1.0, 0.05)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 1993 + i), st + 0.2, 0.08)
    rich_sfx2(s, T, E, 2010)
    return finish(x, s, SEQ, rv=(2.0, 0.26))


CAPTION = make_caption2(E, "🌙", PH,
    "Ya Allah, lindungilah aku dari azab-Mu pada hari Engkau membangkitkan hamba-hamba-Mu.",
    "Dari Hafshah radhiyallahu 'anha: \"Bahwasanya Rasulullah shallallahu 'alaihi wa sallam apabila hendak tidur, beliau meletakkan tangan kanannya di bawah pipinya, kemudian mengucapkan: Allaahumma qinii 'adzaabaka yauma tab'atsu 'ibaadak, sebanyak tiga kali.\" (HR. Abu Dawud no. 5045)",
    "#doatidur #sunnahtidur #harikebangkitan #doapendek #dzikirmalam")


def cover(im):
    std_cover(im, BG, 199, "Tangan di Bawah Pipi,", "Doa di Bibir", "allaahumma qinii ‘adzaabaka", INK, ACC, 98, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
