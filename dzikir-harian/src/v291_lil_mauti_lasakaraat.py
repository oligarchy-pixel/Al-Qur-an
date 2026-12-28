"""291 · “Laa ilaaha illallaah, inna lil mauti lasakaraat” — sesungguhnya kematian itu memiliki sakaratul maut (HR. Bukhari no. 4449); akhir ucapan yang dirindukan.
Gaya: senja bergaris horizontal minimalis — pita-pita warna langit dan laut, matahari tenggelam perlahan ke cakrawala, garis pantulan berkilau di air."""
from rich3 import *

NAME = "291_lil_mauti_lasakaraat"
INK = (252, 240, 228); ACC = (255, 196, 140); BG = (44, 30, 52)
PH = [("لَا إِلَٰهَ إِلَّا اللهُ", "Laa ilaaha illallaah", "Tidak ada ilah yang berhak disembah selain Allah", 120),
      ("إِنَّ لِلْمَوْتِ لَسَكَرَاتٍ", "inna lil mauti lasakaraat", "sesungguhnya kematian itu memiliki sakarat (rasa sakit)", 112)]
REPS = 7
E = dict(no=291, title="Akhir Ucapan yang Dirindukan", sub="Laa ilaaha illallaah di penghujung hidup",
         story=[("Di hari-hari terakhirnya, Nabi shallallahu ‘alaihi wa sallam", "mencelupkan tangan ke bejana air di dekatnya."),
                ("Beliau mengusap wajahnya dengan air itu,", "lalu mengucapkan kalimat tauhid."),
                ("“Laa ilaaha illallaah, sesungguhnya kematian", "itu memiliki sakarat.” Kalimat yang menjadi pelajaran bagi umatnya…")],
         words=[("لَا إِلَٰهَ", "tidak ada ilah"), ("إِلَّا اللهُ", "selain Allah"), ("الْمَوْتِ", "kematian"),
                ("سَكَرَاتٍ", "sakarat, rasa sakit"), ("إِنَّ", "sesungguhnya")],
         tips=["Biasakan lisan dengan laa ilaaha illallaah", "Talqinkan orang yang menjelang wafat dengan lembut",
               "Jangan memaksa, cukup ucapkan di dekatnya", "Persiapkan diri dengan amal sebelum ajal",
               "Mohon husnul khatimah dalam setiap doa", "Hidup di atas tauhid, wafat di atas tauhid"],
         msg=("Matahari tenggelam perlahan", "semoga kalimat terakhir kita adalah tauhid"),
         dalil="Aisyah radhiyallahu ‘anha berkata: Di hadapan Rasulullah shallallahu ‘alaihi wa sallam ada bejana berisi air. Beliau memasukkan kedua tangannya ke dalam air lalu mengusap wajahnya, seraya bersabda: “Laa ilaaha illallaah, sesungguhnya kematian itu memiliki sakarat.”",
         src="HR. BUKHARI NO. 4449", says="", dsize=40,
         virt=[("Barangsiapa yang akhir ucapannya adalah laa ilaaha illallaah, ia masuk surga.", "HR. ABU DAWUD NO. 3116"),
               ("Talqinkanlah orang-orang yang akan meninggal di antara kalian dengan laa ilaaha illallaah.", "HR. MUSLIM NO. 916")],
         when=[("SETIAP HARI", "Membasahi lisan dengan kalimat tauhid"),
               ("SAAT MENJENGUK YANG SAKARAT", "Mentalqin dengan lembut"),
               ("SAAT MENGINGAT KEMATIAN", "Memperbarui iman dan taubat")],
         points=["Sakaratul maut dirasakan oleh setiap jiwa, bahkan manusia termulia.",
                 "Kalimat tauhid adalah bekal dan penutup terbaik bagi kehidupan.",
                 "Siapa yang terbiasa mengucapkannya dalam hidup, dimudahkan saat wafat."],
         reflect="Jika hari ini adalah hari terakhirku, apakah lisanku terbiasa dengan laa ilaaha illallaah?",
         panel=(48, 34, 58, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
HZ = 1360
SKY0 = [(250, 214, 150), (246, 176, 120), (232, 132, 104), (196, 96, 106), (140, 72, 110), (90, 56, 104), (56, 40, 84)]
SKY1 = [(214, 120, 96), (176, 84, 92), (130, 64, 96), (90, 50, 92), (62, 40, 80), (44, 32, 66), (30, 24, 52)]
_c = {}


def lerp(a, b, q): return tuple(int(a[i] + (b[i] - a[i]) * q) for i in range(3))


def frame(t):
    cov = FLAGS["cover"]
    P = 0.55 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    q = ease(P)
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # pita langit (dari cakrawala ke atas)
    n = len(SKY0)
    bh = (HZ - 760) / n
    for k in range(n):
        y1 = HZ - k * bh; y0 = y1 - bh
        d.rectangle((0, y0, W, y1), fill=lerp(SKY0[k], SKY1[k], q))
    # matahari tenggelam
    sy = 1080 + 330 * q
    sr = 120
    sun = layer(); ds = ImageDraw.Draw(sun)
    ds.ellipse((W / 2 - sr, sy - sr, W / 2 + sr, sy + sr), fill=lerp((255, 236, 180), (255, 150, 100), q) + (255,))
    # garis-garis potong pada matahari (gaya retro)
    for k in range(5):
        yy = sy + 20 + k * 22
        hgt = 3 + k * 2
        ds.rectangle((W / 2 - sr, yy, W / 2 + sr, yy + hgt), fill=(0, 0, 0, 0))
    sun = sun.crop((0, 0, W, HZ)); c.alpha_composite(sun, (0, 0))
    paste(c, radial_glow(260, (255, 200, 140, 80), 1.4), W / 2, min(sy, HZ), 1 - 0.6 * q)
    d = ImageDraw.Draw(c)
    # pita laut
    m = 6
    sh = (1760 - HZ) / m
    for k in range(m):
        y0 = HZ + k * sh
        base = lerp(lerp(SKY0[min(k, n - 1)], SKY1[min(k, n - 1)], q), (20, 20, 40), 0.35 + 0.08 * k)
        d.rectangle((0, y0, W, y0 + sh), fill=base)
    # pantulan matahari
    vis = clamp((HZ - (sy - sr)) / (2 * sr))
    for k in range(12):
        y = HZ + 14 + k * 26
        w = (sr * 1.4 - k * 8) * (1 - 0.6 * q) * (0.75 + 0.25 * math.sin(tt * 1.4 + k))
        if w <= 4: continue
        a = int(200 * (1 - k / 12) * (1 - 0.5 * q))
        l = layer(); dl = ImageDraw.Draw(l)
        dl.rounded_rectangle((W / 2 - w, y, W / 2 + w, y + 6), 3, fill=(255, 210, 150, a))
        c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    d.line([(0, HZ), (W, HZ)], fill=(255, 220, 170, 120), width=2)
    # bintang muncul di akhir
    rng = np.random.default_rng(2911)
    for k in range(30):
        x, y = rng.uniform(0, W), rng.uniform(800, 1100)
        a = int(220 * clamp((q - 0.6) * 3) * (0.6 + 0.4 * math.sin(tt * 2 + k)))
        if a > 0: d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 250, 230, a))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2910, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("drop", "bead"))


CAPTION = make_caption2(E, "🌅", PH,
    "Tidak ada ilah yang berhak disembah selain Allah; sesungguhnya kematian itu memiliki sakarat.",
    "Aisyah berkata: Rasulullah shallallahu 'alaihi wa sallam memasukkan kedua tangannya ke dalam air lalu mengusap wajahnya, seraya bersabda: \"Laa ilaaha illallaah, inna lil mauti lasakaraat.\" (HR. Bukhari no. 4449)",
    "#husnulkhatimah #mengingatkematian #tauhid #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 291, "Akhir Ucapan", "yang Dirindukan", "laa ilaaha illallaah", INK, ACC, 124, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
