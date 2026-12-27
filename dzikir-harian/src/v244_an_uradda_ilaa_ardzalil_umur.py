"""244 · Lima perlindungan yang diajarkan Sa‘d bin Abi Waqqash kepada anak-anaknya: “Allaahumma innii a‘uudzu bika minal bukhli, wa a‘uudzu bika minal jubni, wa a‘uudzu bika an uradda ilaa ardzalil ‘umur, wa a‘uudzu bika min fitnatid dunyaa, wa a‘uudzu bika min ‘adzaabil qabr” (HR. Al-Bukhari no. 6365).
Gaya: satu pohon dalam empat musim (ilustrasi datar lembut) — semi, panas, gugur, salju berganti perlahan mengikuti perjalanan usia; daun berguguran dan salju tipis."""
from common import *
from rich2 import *

NAME = "244_an_uradda_ilaa_ardzalil_umur"
INK = (44, 46, 52); ACC = (190, 100, 60); BG = (240, 236, 228)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبُخْلِ، وَأَعُوذُ بِكَ مِنَ الْجُبْنِ", "Allaahumma innii a‘uudzu bika minal bukhli, wa a‘uudzu bika minal jubni", "Ya Allah, aku berlindung kepada-Mu dari sifat kikir, dan aku berlindung kepada-Mu dari sifat pengecut", 50),
      ("وَأَعُوذُ بِكَ أَنْ أُرَدَّ إِلَى أَرْذَلِ الْعُمُرِ", "wa a‘uudzu bika an uradda ilaa ardzalil ‘umur", "aku berlindung kepada-Mu dari dikembalikan ke usia yang paling lemah (pikun)", 82),
      ("وَأَعُوذُ بِكَ مِنْ فِتْنَةِ الدُّنْيَا وَعَذَابِ الْقَبْرِ", "wa a‘uudzu bika min fitnatid dunyaa wa ‘adzaabil qabr", "dan aku berlindung kepada-Mu dari fitnah dunia dan azab kubur", 70)]
REPS = 3
E = dict(no=244, title="Doa untuk Semua Musim Usia", sub="Lima perlindungan yang diajarkan Sa‘d kepada anak-anaknya",
         story=[("Sa‘d bin Abi Waqqash mengajari anak-anaknya kalimat-kalimat ini", "seperti guru mengajari menulis…"),
                ("Ia berkata: “Rasulullah biasa berlindung dengannya", "setiap selesai shalat.”"),
                ("Dari masa muda hingga masa senja,", "lima perlindungan untuk seluruh musim kehidupan")],
         words=[("الْبُخْلِ", "kikir"), ("الْجُبْنِ", "pengecut"), ("أُرَدَّ", "dikembalikan"),
                ("أَرْذَلِ الْعُمُرِ", "usia paling lemah, pikun"), ("فِتْنَةِ الدُّنْيَا", "fitnah dunia"), ("الْقَبْرِ", "kubur")],
         tips=["Dermawan di masa lapang", "Berani membela kebenaran",
               "Masa tua yang tetap jernih dan bermanfaat", "Dunia jangan sampai menipu",
               "Persiapkan kubur sejak muda", "Ajarkan kepada anak seperti Sa‘d mengajarkan"],
         msg=("Setiap musim usia punya ujiannya;", "mohonlah perlindungan di semuanya"),
         dalil="Dari Mush‘ab bin Sa‘d: Sa‘d mengajarkan lima kalimat ini dan menyebutkannya dari Nabi shallallahu ‘alaihi wa sallam: “Allaahumma innii a‘uudzu bika minal bukhli, wa a‘uudzu bika minal jubni, wa a‘uudzu bika an uradda ilaa ardzalil ‘umur, wa a‘uudzu bika min fitnatid dunyaa, wa a‘uudzu bika min ‘adzaabil qabr.”",
         src="HR. AL-BUKHARI NO. 6365", says="", dsize=36,
         virt=[("Di antara kamu ada yang dikembalikan kepada usia yang paling lemah, sehingga dia tidak mengetahui lagi sesuatu yang pernah diketahuinya.", "QS. AN-NAHL: 70"),
               ("Rasulullah biasa berlindung dengan kalimat-kalimat ini setiap selesai shalat.", "HR. AL-BUKHARI NO. 2822")],
         when=[("SETELAH SHALAT", "Sebelum salam atau sesudahnya"),
               ("MENGAJAR ANAK", "Seperti Sa‘d mengajari anak-anaknya"),
               ("SAAT MERENUNGI USIA", "Bertambah umur, bertambah persiapan")],
         points=["Kikir dan pengecut adalah dua penyakit hati yang dilindungi bersama.",
                 "Masa tua yang baik dimohon sejak muda.",
                 "Doa ini warisan keluarga: diajarkan dari ayah kepada anak."],
         reflect="Di musim usia manakah aku sekarang, dan bekal apa yang sudah kusiapkan?",
         panel=(246, 242, 236, 248), dot_y=760, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
TX, TY = 540, 1560
SEAS = [((214, 232, 220), (150, 200, 120), (240, 180, 200)),   # semi: langit, daun, bunga
        ((210, 230, 244), (80, 150, 80), (250, 220, 90)),
        ((244, 222, 196), (220, 130, 60), (190, 80, 40)),
        ((222, 228, 236), (236, 240, 246), (255, 255, 255))]

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(244)
    tree = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tree)
    blobs = []
    def br(x, y, a, L, w, dep):
        ex, ey = x + L * math.cos(a), y + L * math.sin(a)
        d.line([(x, y), (ex, ey)], fill=(96, 70, 56), width=max(3, int(w)))
        if dep == 0:
            blobs.append((ex, ey)); return
        for da in (-0.5, 0.45):
            br(ex, ey, a + da + rng.uniform(-0.12, 0.12), L * 0.74, w * 0.66, dep - 1)
    br(TX, TY, -math.pi / 2, 230, 40, 5)
    _c.update(tree=tree, blobs=blobs, rng_off=rng.uniform(0, 6.28, len(blobs)))
    return _c


def season(P):
    f = P * 3.0
    i = min(2, int(f)); u = ease(clamp((f - i - 0.6) / 0.4))
    return i, u


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.75 if cov else prog(t, SEQ)
    i, u = season(P)
    sky = mix(SEAS[i][0], SEAS[i + 1][0], u); leaf = mix(SEAS[i][1], SEAS[i + 1][1], u); acc = mix(SEAS[i][2], SEAS[i + 1][2], u)
    c = vgrad(W, H, [(0, mix(sky, (255, 255, 255), 0.3)), (0.7, sky), (1, sky)]).convert("RGBA")
    d = ImageDraw.Draw(c)
    ground = mix((150, 190, 120), (240, 244, 248), clamp((P - 0.66) / 0.3))
    d.ellipse((-200, TY - 40, W + 200, TY + 700), fill=ground)
    c.alpha_composite(A["tree"]); d = ImageDraw.Draw(c)
    dens = 1.0 if P < 0.66 else 1 - 0.75 * clamp((P - 0.66) / 0.25)
    for k, (x, y) in enumerate(A["blobs"]):
        if (k * 37 % 100) / 100 > dens: continue
        r = 34 + 8 * math.sin(A["rng_off"][k])
        d.ellipse((x - r, y - r, x + r, y + r), fill=leaf)
        if k % 4 == 0: d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=acc)
    # partikel: kelopak (semi), daun gugur (gugur), salju (dingin)
    kind = "petal" if P < 0.3 else ("none" if P < 0.42 else ("leaf" if P < 0.7 else "snow"))
    for k in range(22 if kind != "none" else 0):
        ph = (t * (0.05 if kind == "snow" else 0.07) + k * 0.047) % 1
        x = (k * 97 % W) + 40 * math.sin(t * 0.8 + k); y = 800 + ph * 1080
        if kind == "snow":
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255))
        else:
            col = (240, 180, 200) if kind == "petal" else (210, 120, 50)
            a = t * 2 + k
            d.ellipse((x - 10, y - 5 * abs(math.sin(a)) - 2, x + 10, y + 5 * abs(math.sin(a)) + 2), fill=col)
    # label musim
    tf = font("sans", 24, 700)
    labs = ["MUDA", "DEWASA", "MATANG", "SENJA"]
    for k in range(4):
        x = 180 + k * 240; y = 1700
        on = (k == i and u < 0.5) or (k == i + 1 and u >= 0.5)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=ACC if on else (190, 186, 180))
        tw = d.textlength(labs[k], font=tf); d.text((x - tw / 2, y - 50), labs[k], font=tf, fill=INK if on else (150, 146, 140))
    d.line([(189, 1700), (411, 1700)], fill=(190, 186, 180), width=3); d.line([(429, 1700), (651, 1700)], fill=(190, 186, 180), width=3); d.line([(669, 1700), (891, 1700)], fill=(190, 186, 180), width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.010, (1500, 5000, 0.003), 2441)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("paper" if i % 3 == 2 else "bead", 2442 + i), st + 0.3, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2470)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🍂", PH,
    "Ya Allah, aku berlindung kepada-Mu dari sifat kikir, dari sifat pengecut, dari dikembalikan ke usia yang paling lemah, dari fitnah dunia, dan dari azab kubur.",
    "Dari Mush'ab bin Sa'd: Sa'd mengajarkan lima kalimat ini dari Nabi shallallahu 'alaihi wa sallam: \"Allaahumma innii a'uudzu bika minal bukhli, wa a'uudzu bika minal jubni, wa a'uudzu bika an uradda ilaa ardzalil 'umur, wa a'uudzu bika min fitnatid dunyaa, wa a'uudzu bika min 'adzaabil qabr.\" (HR. Al-Bukhari no. 6365)",
    "#doaperlindungan #usia #doanabi #doasetelahshalat #dzikirharian")


def cover(im):
    std_cover(im, BG, 244, "Doa untuk Semua", "Musim Usia", "an uradda ilaa ardzalil ‘umur", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
