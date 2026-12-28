"""248 · Doa orang-orang yang mendalam ilmunya: “Rabbanaa innaka jaami‘un naasi li yaumil laa raiba fiih, innallaaha laa yukhliful mii‘aad” (QS. Ali ‘Imran: 9).
Gaya: pointilisme — ribuan titik warna dari segala penjuru bergerak perlahan berkumpul di satu padang luas di bawah cakrawala fajar; pengingat hari ketika seluruh manusia dikumpulkan."""
from rich3 import *

NAME = "248_innaka_jaamiun_naas"
INK = (40, 34, 64); ACC = (206, 92, 84); BG = (246, 236, 226)
PH = [("رَبَّنَا إِنَّكَ جَامِعُ النَّاسِ لِيَوْمٍ لَا رَيْبَ فِيهِ", "Rabbanaa innaka jaami‘un naasi li yaumil laa raiba fiih", "Ya Rabb kami, sesungguhnya Engkau mengumpulkan manusia pada hari yang tidak ada keraguan padanya", 70),
      ("إِنَّ اللَّهَ لَا يُخْلِفُ الْمِيعَادَ", "innallaaha laa yukhliful mii‘aad", "Sesungguhnya Allah tidak menyalahi janji", 96)]
REPS = 5
E = dict(no=248, title="Hari Semua Dikumpulkan", sub="Doa orang-orang yang mendalam ilmunya",
         story=[("Ada ayat yang jelas, ada pula yang samar.", "Orang yang hatinya condong mencari-cari yang samar…"),
                ("Namun orang yang mendalam ilmunya berkata:", "“Kami beriman, semuanya dari sisi Rabb kami.”"),
                ("Lalu mereka berdoa agar hati tidak tergelincir,", "dan mengingat hari ketika semua manusia dikumpulkan.")],
         words=[("جَامِعُ", "Yang mengumpulkan"), ("النَّاسِ", "seluruh manusia"), ("لَا رَيْبَ", "tiada keraguan"),
                ("لَا يُخْلِفُ", "tidak menyalahi"), ("الْمِيعَادَ", "janji")],
         tips=["Hari itu pasti datang, siapkan bekal", "Janji Allah tak pernah meleset", "Ilmu yang dalam melahirkan iman yang teguh",
               "Jangan sibuk mencari-cari yang samar", "Setiap amal akan ditampakkan", "Ingat akhirat agar dunia terasa ringan"],
         msg=("Seperti titik-titik yang kembali ke satu padang,", "kita semua akan berkumpul di hadapan-Nya"),
         dalil="Allah Ta’ala berfirman: “(Mereka berdoa): Ya Rabb kami, janganlah Engkau jadikan hati kami condong kepada kesesatan sesudah Engkau beri petunjuk kepada kami… Ya Rabb kami, sesungguhnya Engkau mengumpulkan manusia untuk (menerima pembalasan pada) hari yang tak ada keraguan padanya. Sesungguhnya Allah tidak menyalahi janji.”",
         src="QS. ALI ‘IMRAN: 8–9", says="", dsize=38,
         virt=[("Manusia akan dikumpulkan pada hari kiamat di atas tanah putih kemerahan seperti roti yang bersih.", "HR. AL-BUKHARI NO. 6521"),
               ("Dan (ingatlah) hari Kami kumpulkan mereka semuanya, dan tidak Kami tinggalkan seorang pun dari mereka.", "QS. AL-KAHFI: 47")],
         when=[("SAAT HATI RAGU", "Meneguhkan iman kepada hari akhir"),
               ("SETELAH MEMBACA AYAT", "Menghayati janji-janji Allah"),
               ("SAAT TERLENA DUNIA", "Mengingat hari perhitungan")],
         points=["Iman kepada hari akhir menjadi penjaga dari kesesatan.",
                 "Allah menutup doa dengan menyebut sifat-Nya: tak menyalahi janji.",
                 "Doa ini menggabungkan rasa takut dan harap."],
         reflect="Jika hari itu tiba esok, bekal apa yang sudah kusiapkan?",
         panel=(248, 240, 232, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
NP = 620
rng = np.random.default_rng(2481)
SX = rng.uniform(-200, W + 200, NP); SY = rng.uniform(760, H + 200, NP)
ang = rng.uniform(0, math.tau, NP); rad = np.sqrt(rng.uniform(0, 1, NP))
TX = W / 2 + np.cos(ang) * rad * 430; TY = 1420 + np.sin(ang) * rad * 150
DEL = rng.uniform(0, 0.55, NP)
PAL = [(214, 96, 86), (238, 166, 82), (90, 132, 184), (118, 170, 140), (160, 110, 170), (60, 60, 90)]
CI = rng.integers(0, len(PAL), NP); SZ = rng.uniform(5, 9, NP)
_c = {}


def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, (246, 236, 226, 255)), (0.45, (250, 214, 190, 255)), (0.62, (246, 196, 170, 255)), (1, (232, 214, 200, 255))])
    d = ImageDraw.Draw(sky)
    # padang: elips datar
    d.ellipse((60, 1250, W - 60, 1590), fill=(240, 226, 210))
    d.ellipse((140, 1290, W - 140, 1550), fill=(246, 236, 224))
    _c["bg"] = sky
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.75 if cov else prog(t, SEQ)
    # matahari fajar di cakrawala
    paste(c, radial_glow(360, (255, 214, 160, 230), 1.4), W / 2, 1180, 0.5 + 0.5 * P)
    d0 = ImageDraw.Draw(c); d0.ellipse((W / 2 - 70, 1110, W / 2 + 70, 1250), fill=(255, 236, 200))
    d0.rectangle((0, 1180, W, 1250), fill=(242, 206, 182)); d0.ellipse((60, 1250, W - 60, 1590), fill=(240, 226, 210)); d0.ellipse((140, 1290, W - 140, 1550), fill=(246, 236, 224))
    lay = layer(); d = ImageDraw.Draw(lay)
    q = np.clip((P - DEL) / (1 - DEL) * 1.25, 0, 1)
    q = q * q * (3 - 2 * q)
    xs = SX + (TX - SX) * q + np.sin(t * 0.6 + DEL * 20) * 6 * (1 - q)
    ys = SY + (TY - SY) * q
    order = np.argsort(ys)
    for k in order:
        r = SZ[k] * (0.7 + 0.4 * (ys[k] - 760) / (H - 760))
        col = PAL[CI[k]]
        d.ellipse((xs[k] - r, ys[k] - r, xs[k] + r, ys[k] + r), fill=col + (230,))
    c.alpha_composite(lay)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2480, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.2), (185, 0.05)), ("bead", "drop"))


CAPTION = make_caption2(E, "🌅", PH,
    "Ya Rabb kami, sesungguhnya Engkau mengumpulkan manusia pada hari yang tidak ada keraguan padanya. Sesungguhnya Allah tidak menyalahi janji.",
    "Allah Ta'ala berfirman: \"(Mereka berdoa): Ya Rabb kami, janganlah Engkau jadikan hati kami condong kepada kesesatan sesudah Engkau beri petunjuk kepada kami... Ya Rabb kami, sesungguhnya Engkau mengumpulkan manusia untuk (menerima pembalasan pada) hari yang tak ada keraguan padanya. Sesungguhnya Allah tidak menyalahi janji.\" (QS. Ali 'Imran: 8-9)",
    "#hariakhir #doaquran #rabbana #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 248, "Hari Semua", "Dikumpulkan", "rabbanaa innaka jaami‘un naas", INK, ACC, 140, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
