"""227 · Doa orang yang dilanda kesusahan: “Allaahumma rahmataka arjuu, falaa takilnii ilaa nafsii tharfata ‘ain, wa ashlih lii sya’nii kullah, laa ilaaha illaa ant” (HR. Abu Dawud no. 5090, Ahmad no. 20430; hasan).
Gaya: perahu kertas kecil di genangan hujan malam — benang emas dari langit memegangnya agar tidak hanyut; setiap dzikir, air semakin tenang dan pantulan bulan semakin utuh."""
from common import *
from rich2 import *

NAME = "227_rahmataka_arjuu"
INK = (236, 238, 246); ACC = (240, 206, 130); BG = (22, 30, 52)
PH = [("اللَّهُمَّ رَحْمَتَكَ أَرْجُو", "Allaahumma rahmataka arjuu", "Ya Allah, rahmat-Mu yang aku harapkan", 108),
      ("فَلَا تَكِلْنِي إِلَىٰ نَفْسِي طَرْفَةَ عَيْنٍ", "falaa takilnii ilaa nafsii tharfata ‘ain", "maka jangan Engkau serahkan aku kepada diriku sendiri walau sekejap mata", 82),
      ("وَأَصْلِحْ لِي شَأْنِي كُلَّهُ، لَا إِلَٰهَ إِلَّا أَنْتَ", "wa ashlih lii sya’nii kullah, laa ilaaha illaa ant", "dan perbaikilah seluruh urusanku, tiada tuhan selain Engkau", 70)]
REPS = 3
E = dict(no=227, title="Jangan Serahkan Aku kepada Diriku", sub="Doa Rasulullah untuk orang yang sedang susah",
         story=[("Ada saat ketika hati terasa sempit,", "dan semua usaha seolah sia-sia…"),
                ("Rasulullah mengajarkan doa untuk orang yang dilanda kesusahan.", "Isinya bukan keluhan, melainkan pengakuan"),
                ("“Jangan serahkan aku kepada diriku walau sekejap mata.”", "Karena tanpa Allah, diri ini terlalu lemah")],
         words=[("رَحْمَتَكَ", "rahmat-Mu"), ("أَرْجُو", "aku harapkan"), ("تَكِلْنِي", "Engkau serahkan aku"),
                ("طَرْفَةَ عَيْنٍ", "sekejap mata"), ("أَصْلِحْ", "perbaikilah"), ("شَأْنِي", "urusanku")],
         tips=["Aku tidak sanggup sendiri", "Sekejap tanpa-Mu pun aku tak mampu",
               "Rahmat-Mu lebih luas dari masalahku", "Perbaikilah semua: hati, keluarga, pekerjaan",
               "Tauhid adalah penenang hati yang susah", "Engkau yang mengatur, aku yang berserah"],
         msg=("Kekuatan sejati adalah mengakui", "bahwa diri ini lemah tanpa Allah"),
         dalil="Dari Abu Bakrah radhiyallahu ‘anhu, Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Doa orang yang dilanda kesusahan: Allaahumma rahmataka arjuu, falaa takilnii ilaa nafsii tharfata ‘ain, wa ashlih lii sya’nii kullah, laa ilaaha illaa ant.”",
         src="HR. ABU DAWUD NO. 5090 · AHMAD NO. 20430", says="", dsize=42,
         virt=[("Disebut Rasulullah sebagai doa al-makruub, orang yang dilanda kesusahan.", "HR. ABU DAWUD NO. 5090"),
               ("Rasulullah juga mengajarkan “Yaa hayyu yaa qayyuum… wa laa takilnii ilaa nafsii tharfata ‘ain”.", "HR. AN-NASA’I (AL-KUBRA)")],
         when=[("SAAT SUSAH", "Ketika hati sempit dan jalan buntu"),
               ("SAAT MERASA MAMPU", "Agar tidak sombong bersandar pada diri"),
               ("PAGI & PETANG", "Menyerahkan urusan hari itu kepada Allah")],
         points=["Bersandar pada diri sendiri adalah sumber kegagalan.",
                 "Mintalah perbaikan seluruh urusan, bukan sebagian.",
                 "Kesusahan dihadapi dengan harapan pada rahmat Allah."],
         reflect="Urusan apa yang selama ini kucoba pikul sendiri tanpa menyerahkannya kepada Allah?",
         panel=(20, 26, 46, 244), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
BX, BY = 540, 1400

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (16, 22, 42)), (0.6, (26, 36, 62)), (0.62, (18, 26, 44)), (1, (12, 18, 32))])
    _c["bg"] = bg
    boat = Image.new("RGBA", (300, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(boat)
    d.polygon([(10, 110), (290, 110), (230, 170), (70, 170)], fill=(240, 240, 232))
    d.polygon([(150, 20), (150, 110), (60, 110)], fill=(226, 226, 218)); d.polygon([(150, 20), (240, 110), (150, 110)], fill=(250, 250, 244))
    d.line([(150, 20), (150, 110)], fill=(200, 200, 196), width=2)
    _c["boat"] = boat
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    calm = P
    d = ImageDraw.Draw(c)
    # bulan & pantulan
    d.ellipse((720, 820, 840, 940), fill=(244, 240, 220))
    paste(c, radial_glow(150, (240, 236, 210, 90), 2), 780, 880, 1); d = ImageDraw.Draw(c)
    for k in range(16):
        y = 1210 + k * 22
        amp = (1 - calm) * 40 * (1 + k * 0.1)
        x0 = 780 + amp * math.sin(t * 2 + k)
        w = 60 - k * 2
        d.line([(x0 - w, y), (x0 + w, y)], fill=(220, 220, 200, int(200 - k * 8)), width=6)
    # riak air
    for k in range(7):
        y = 1260 + k * 80
        amp = 6 + 22 * (1 - calm)
        pts = [(x, y + amp * math.sin(x / 70 + t * (1.6 - calm) + k)) for x in range(0, W + 1, 20)]
        d.line(pts, fill=(60, 80, 120), width=3)
    # hujan
    rain = 1 - calm
    for i in range(int(40 * rain)):
        x = (i * 97 + t * 30) % W; y = (i * 151 + t * 600) % 1200 + 700
        d.line([(x, y), (x - 4, y + 24)], fill=(140, 160, 200), width=2)
    # perahu & benang
    bob = (1 - calm) * 22 * math.sin(t * 2.2); tilt = (1 - calm) * 9 * math.sin(t * 1.7)
    b = A["boat"].resize((420, 280)).rotate(tilt, resample=Image.BICUBIC, expand=True)
    by = BY + bob
    th = clamp(P * 3)
    if th > 0:
        ty = 760 + (by - 120 - 760) * (1 - 0) 
        d.line([(BX, 800), (BX, by - 120)], fill=(240, 206, 130, int(255 * th)), width=3)
        paste(c, radial_glow(40, (255, 220, 150, 150), 2), BX, by - 120, th); d = ImageDraw.Draw(c)
    c.alpha_composite(b, (int(BX - b.width / 2), int(by - b.height / 2 - 30)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.04)), 0.010, (1500, 7000, 0.008), 2271)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 2272 + i), st + 0.3, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2300)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "⛵", PH,
    "Ya Allah, rahmat-Mu yang aku harapkan, maka jangan Engkau serahkan aku kepada diriku sendiri walau sekejap mata, dan perbaikilah seluruh urusanku. Tiada tuhan selain Engkau.",
    "Dari Abu Bakrah radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Doa orang yang dilanda kesusahan: Allaahumma rahmataka arjuu, falaa takilnii ilaa nafsii tharfata 'ain, wa ashlih lii sya'nii kullah, laa ilaaha illaa ant.\" (HR. Abu Dawud no. 5090, Ahmad no. 20430)",
    "#doakesusahan #tawakal #doanabi #ketenanganhati #dzikirharian")


def cover(im):
    std_cover(im, BG, 227, "Jangan Serahkan Aku", "kepada Diriku", "allaahumma rahmataka arjuu", INK, ACC, 106, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
