"""209 · Doa ketika melihat/memasuki suatu negeri “Allaahumma rabbas samaawaatis sab‘i…” (HR. Nasa’i dalam As-Sunan Al-Kubra no. 8826, Ibnu Hibban no. 2709, hasan).
Gaya: poster perjalanan vintage — jalan berliku menuju kota berkubah di kaki bukit; kota makin mendekat seiring doa, angin bergaris dan tujuh lengkung langit di atasnya."""
from common import *
from rich2 import *

NAME = "209_doa_memasuki_kota"
INK = (46, 36, 34); ACC = (190, 74, 44); BG = (244, 226, 190)
PH = [("اللَّهُمَّ رَبَّ السَّمَاوَاتِ السَّبْعِ وَمَا أَظْلَلْنَ", "Allaahumma rabbas samaawaatis sab‘i wa maa azhlalna", "Ya Allah, Rabb tujuh langit dan apa yang dinaunginya", 72),
      ("وَرَبَّ الْأَرَضِينَ السَّبْعِ وَمَا أَقْلَلْنَ", "wa rabbal aradhiinas sab‘i wa maa aqlalna", "Rabb tujuh bumi dan apa yang dipikulnya", 76),
      ("وَرَبَّ الشَّيَاطِينِ وَمَا أَضْلَلْنَ", "wa rabbasy syayaathiini wa maa adhlalna", "Rabb setan-setan dan apa yang mereka sesatkan", 84),
      ("وَرَبَّ الرِّيَاحِ وَمَا ذَرَيْنَ", "wa rabbar riyaahi wa maa dzaraina", "Rabb angin-angin dan apa yang diterbangkannya", 88),
      ("أَسْأَلُكَ خَيْرَ هَٰذِهِ الْقَرْيَةِ وَخَيْرَ أَهْلِهَا وَخَيْرَ مَا فِيهَا", "as-aluka khaira haadzihil qaryati wa khaira ahlihaa wa khaira maa fiihaa", "aku memohon kebaikan negeri ini, kebaikan penduduknya, dan kebaikan apa yang ada di dalamnya", 62),
      ("وَأَعُوذُ بِكَ مِنْ شَرِّهَا وَشَرِّ أَهْلِهَا وَشَرِّ مَا فِيهَا", "wa a‘uudzu bika min syarrihaa wa syarri ahlihaa wa syarri maa fiihaa", "dan aku berlindung dari keburukannya, keburukan penduduknya, dan keburukan apa yang ada di dalamnya", 64)]
REPS = 1
E = dict(no=209, title="Doa Saat Memasuki Kota Baru", sub="Dibaca Rasulullah setiap kali melihat negeri yang akan dimasuki",
         story=[("Setiap kali Rasulullah hendak memasuki sebuah negeri,", "beliau tidak langsung masuk begitu saja…"),
                ("Saat negeri itu mulai terlihat dari kejauhan,", "beliau berhenti sejenak dan berdoa"),
                ("Memuji Rabb langit, bumi, dan angin,", "lalu memohon kebaikan negeri itu dan penduduknya")],
         words=[("السَّبْعِ", "tujuh"), ("أَظْلَلْنَ", "yang dinaungi"), ("أَقْلَلْنَ", "yang dipikul"),
                ("ذَرَيْنَ", "yang diterbangkan"), ("الْقَرْيَةِ", "negeri, kota"), ("أَهْلِهَا", "penduduknya")],
         tips=["Allah Rabb langit yang menaungi negeri ini", "Allah Rabb bumi yang kupijak", "Setan tak berkuasa kecuali dengan izin-Nya",
               "Angin pun tunduk pada perintah-Nya", "Mohon kebaikan tempat, orang, dan peluangnya", "Mohon perlindungan dari bahaya yang tak kukenal"],
         msg=("Setiap tempat baru menyimpan kebaikan dan bahaya,", "mintalah yang baik, berlindunglah dari yang buruk"),
         dalil="Shuhaib radhiyallahu ‘anhu berkata: “Bahwasanya Nabi shallallahu ‘alaihi wa sallam tidak melihat suatu negeri yang hendak beliau masuki, melainkan beliau mengucapkan ketika melihatnya: ‘Allaahumma rabbas samaawaatis sab‘i wa maa azhlalna… as-aluka khaira haadzihil qaryati…’”",
         src="HR. NASA’I (AL-KUBRA) · IBNU HIBBAN NO. 2709", says="", dsize=38,
         virt=[("Kebiasaan Rasulullah yang tidak pernah beliau tinggalkan saat safar.", "HR. IBNU HIBBAN NO. 2709"),
               ("Menggabungkan pujian, permohonan kebaikan, dan perlindungan dalam satu doa.", "SYARAH HADITS")],
         when=[("SAAT TERLIHAT", "Ketika kota tujuan mulai tampak dari kejauhan"),
               ("SEBELUM MASUK", "Sebelum menginjakkan kaki di negeri itu"),
               ("TEMPAT BARU", "Kota studi, tempat kerja, atau tempat tinggal baru")],
         points=["Setiap perjalanan dimulai dengan menyandarkan diri kepada Allah.",
                 "Memohon kebaikan penduduk: teman, tetangga, dan rekan yang baik.",
                 "Waspada terhadap fitnah dan bahaya di tempat yang asing."],
         reflect="Saat pindah ke tempat baru, apakah doa menjadi bekal pertamaku?",
         panel=(248, 236, 210, 248), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=5.6) for p in PH], 2.2, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def city_img():
    im = Image.new("RGBA", (900, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wall = (210, 120, 80); dark = (160, 80, 60)
    d.rectangle((40, 250, 860, 420), fill=wall)
    for x in range(40, 861, 40): d.rectangle((x, 232, x + 22, 252), fill=wall)
    blds = [(80, 150, 90, 0), (190, 110, 130, 1), (340, 60, 220, 2), (580, 120, 110, 1), (710, 170, 120, 0)]
    for x, top, w, kind in blds:
        d.rectangle((x, top + 60, x + w, 260), fill=(236, 210, 170))
        if kind >= 1: d.pieslice((x, top, x + w, top + 120), 180, 360, fill=(60, 120, 120) if kind == 2 else (220, 170, 70))
    d.rectangle((300, 40, 326, 260), fill=(236, 210, 170)); d.polygon([(296, 40), (330, 40), (313, 0)], fill=(60, 120, 120))
    d.rectangle((600, 70, 622, 260), fill=(236, 210, 170)); d.polygon([(596, 70), (626, 70), (611, 34)], fill=(220, 170, 70))
    d.pieslice((390, 300, 510, 420), 180, 360, fill=dark); d.rectangle((390, 360, 510, 420), fill=dark)
    for x in range(120, 800, 90):
        if abs(x - 450) > 80: d.rectangle((x, 300, x + 18, 330), fill=dark)
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (246, 222, 180)), (0.5, (250, 200, 140)), (0.62, (240, 180, 120)), (1, (210, 150, 100))])
    d = ImageDraw.Draw(bg)
    for k in range(7):     # tujuh lengkung langit
        r = 900 + k * 70
        d.arc((540 - r, 1090 - r, 540 + r, 1090 + r), 200, 340, fill=(255, 236, 200), width=3)
    d.ellipse((440, 940, 640, 1140), fill=(250, 170, 90))
    d.polygon([(0, 1150)] + [(x, 1120 - 50 * math.sin(x / 200)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(200, 130, 80))
    d.polygon([(0, 1300)] + [(x, 1280 - 40 * math.sin(x / 140 + 1)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(170, 100, 66))
    # jalan berliku
    pts_l, pts_r = [], []
    for k in range(40):
        u = k / 39; y = 1180 + (H - 1180) * u ** 1.3
        x = 540 + 160 * math.sin(u * 4) * u
        w = 8 + 230 * u
        pts_l.append((x - w, y)); pts_r.append((x + w, y))
    d.polygon(pts_l + pts_r[::-1], fill=(236, 200, 150))
    _c["bg"] = bg
    _c["city"] = city_img()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    z = 0.62 + 0.38 * (ease(P) if not cov else 0.8)
    paste(c, A["city"], 540, 1180 - 200 * z + 20, 1, z)
    d = ImageDraw.Draw(c)
    # garis angin
    for i in range(7):
        y = 860 + i * 60 + 10 * math.sin(t + i)
        x0 = ((t * (60 + i * 12) + i * 170) % (W + 400)) - 300
        d.arc((x0, y - 30, x0 + 240, y + 30), 200, 340, fill=(255, 246, 226), width=4)
    # musafir dan unta (siluet) berjalan
    bx = 300 + 40 * math.sin(t * 0.2); by = 1700
    step = math.sin(t * 3) * 6
    d.ellipse((bx - 70, by - 120, bx + 70, by - 60), fill=(80, 48, 40))
    d.ellipse((bx - 30, by - 160, bx + 20, by - 100), fill=(80, 48, 40))
    d.line([(bx + 50, by - 100), (bx + 100, by - 170)], fill=(80, 48, 40), width=26); d.ellipse((bx + 86, by - 196, bx + 134, by - 160), fill=(80, 48, 40))
    for k, dx in enumerate((-50, -20, 30, 55)):
        d.line([(bx + dx, by - 70), (bx + dx + (step if k % 2 else -step), by + 10)], fill=(80, 48, 40), width=12)
    d.ellipse((bx - 140, by - 170, bx - 104, by - 134), fill=(80, 48, 40)); d.line([(bx - 122, by - 136), (bx - 122 + step, by + 10)], fill=(80, 48, 40), width=22)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (246.9, 0.06)), 0.010, (200, 1500, 0.010), 2091)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 2092 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2120)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🏙️", PH,
    "Ya Allah, Rabb tujuh langit dan apa yang dinaunginya, Rabb tujuh bumi dan apa yang dipikulnya, Rabb setan-setan dan apa yang mereka sesatkan, Rabb angin-angin dan apa yang diterbangkannya. Aku memohon kepada-Mu kebaikan negeri ini, kebaikan penduduknya, dan kebaikan apa yang ada di dalamnya. Aku berlindung kepada-Mu dari keburukannya, keburukan penduduknya, dan keburukan apa yang ada di dalamnya.",
    "Shuhaib radhiyallahu 'anhu berkata: \"Bahwasanya Nabi shallallahu 'alaihi wa sallam tidak melihat suatu negeri yang hendak beliau masuki, melainkan beliau mengucapkan ketika melihatnya: (doa ini).\" (HR. Nasa'i dalam As-Sunan Al-Kubra no. 8826, Ibnu Hibban no. 2709, hasan)",
    "#doasafar #doamasukkota #doaperjalanan #musafir #sunnahsafar")


def cover(im):
    std_cover(im, BG, 209, "Doa Saat Memasuki", "Kota Baru", "allaahumma rabbas samaawaatis sab‘i", INK, ACC, 108, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
