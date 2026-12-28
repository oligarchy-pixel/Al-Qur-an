"""266 · Doa shalat jenazah: “Allaahummaghfir lihayyinaa wa mayyitinaa, wa syaahidinaa wa ghaa-ibinaa, wa shaghiirinaa wa kabiirinaa, wa dzakarinaa wa untsaanaa …” (HR. Abu Dawud no. 3201, At-Tirmidzi no. 1024, Ibnu Majah no. 1498).
Gaya: mobil gantung (hanging mobile) bergaya seni kinetik — empat lengan kawat seimbang bertingkat, masing-masing menggantung sepasang bentuk (hidup–wafat, hadir–ghaib, kecil–besar, laki-laki–perempuan) yang berayun pelan dan saling menyeimbangkan di depan dinding senja."""
from rich3 import *

NAME = "266_ighfir_lihayyinaa_wa_mayyitinaa"
INK = (50, 44, 56); ACC = (196, 96, 72); BG = (240, 226, 214)
PH = [("اللَّهُمَّ اغْفِرْ لِحَيِّنَا وَمَيِّتِنَا", "Allaahummaghfir lihayyinaa wa mayyitinaa", "Ya Allah, ampunilah yang hidup di antara kami dan yang telah wafat", 96),
      ("وَشَاهِدِنَا وَغَائِبِنَا", "wa syaahidinaa wa ghaa-ibinaa", "yang hadir dan yang tidak hadir", 104),
      ("وَصَغِيرِنَا وَكَبِيرِنَا وَذَكَرِنَا وَأُنْثَانَا", "wa shaghiirinaa wa kabiirinaa, wa dzakarinaa wa untsaanaa", "yang kecil dan yang besar, laki-laki dan perempuan", 80),
      ("اللَّهُمَّ مَنْ أَحْيَيْتَهُ مِنَّا فَأَحْيِهِ عَلَى الْإِسْلَامِ", "allaahumma man ahyaitahu minnaa fa ahyihi ‘alal islaam", "Ya Allah, siapa yang Engkau hidupkan di antara kami, hidupkanlah di atas Islam", 74),
      ("وَمَنْ تَوَفَّيْتَهُ مِنَّا فَتَوَفَّهُ عَلَى الْإِيمَانِ", "wa man tawaffaitahu minnaa fatawaffahu ‘alal iimaan", "dan siapa yang Engkau wafatkan, wafatkanlah di atas iman", 74)]
REPS = 2
E = dict(no=266, title="Ampuni Kami Semua", sub="Doa shalat jenazah yang mencakup seluruh umat",
         story=[("Di setiap shalat jenazah, kita berdiri", "mendoakan seseorang yang telah mendahului kita…"),
                ("Rasulullah shallallahu ‘alaihi wa sallam mengajarkan doa", "yang tak hanya untuk si mayit — tetapi untuk kita semua."),
                ("Yang hidup dan yang wafat, yang hadir dan yang jauh,", "anak-anak dan orang tua, laki-laki dan perempuan.")],
         words=[("حَيِّنَا", "yang hidup di antara kami"), ("مَيِّتِنَا", "yang wafat di antara kami"), ("شَاهِدِنَا", "yang hadir"),
                ("غَائِبِنَا", "yang tidak hadir"), ("الْإِسْلَامِ", "Islam (amal lahir)"), ("الْإِيمَانِ", "iman (keyakinan batin)")],
         tips=["Doakan juga yang masih hidup", "Hidup di atas Islam, wafat di atas iman",
               "Ingat kematian agar hidup lebih bermakna", "Hadiri shalat jenazah saudaramu",
               "Doa ini menyatukan seluruh umat", "Mohon husnul khatimah setiap hari"],
         msg=("Kita semua tergantung pada rahmat-Nya;", "yang hidup dan yang wafat, saling mendoakan"),
         dalil="Dari Abu Hurairah radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam apabila menshalati jenazah, beliau berdoa: “Allaahummaghfir lihayyinaa wa mayyitinaa, wa syaahidinaa wa ghaa-ibinaa, wa shaghiirinaa wa kabiirinaa, wa dzakarinaa wa untsaanaa. Allaahumma man ahyaitahu minnaa fa ahyihi ‘alal islaam, wa man tawaffaitahu minnaa fatawaffahu ‘alal iimaan.”",
         src="HR. ABU DAWUD NO. 3201 · AT-TIRMIDZI NO. 1024", says="", dsize=36,
         virt=[("Barang siapa menyaksikan jenazah hingga dishalatkan, baginya satu qirath; dan siapa yang menyaksikannya hingga dimakamkan, baginya dua qirath.", "HR. AL-BUKHARI NO. 1325 · MUSLIM NO. 945"),
               ("Dan orang-orang yang datang sesudah mereka berdoa: Ya Rabb kami, ampunilah kami dan saudara-saudara kami yang telah mendahului kami dengan iman.", "QS. AL-HASYR: 10")],
         when=[("DALAM SHALAT JENAZAH", "Setelah takbir ketiga"),
               ("SAAT ZIARAH KUBUR", "Mendoakan yang wafat dan yang hidup"),
               ("SAAT MENDENGAR KABAR DUKA", "Mendoakan seluruh kaum muslimin")],
         points=["Doa ini mencakup seluruh golongan kaum muslimin.",
                 "“Hidup di atas Islam”: amal lahir; “wafat di atas iman”: keyakinan batin.",
                 "Mendoakan orang lain kembali kebaikannya kepada kita."],
         reflect="Siapa yang telah mendahuluiku dan lama tak kudoakan?",
         panel=(244, 234, 224, 246), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.7) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
PAIRS = [((214, 110, 80), (70, 90, 130)), ((236, 186, 80), (130, 150, 170)), ((110, 160, 120), (60, 110, 90)), ((90, 130, 190), (200, 120, 150))]
_c = {}


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, BG + (255,)), (0.6, (244, 214, 196, 255)), (1, (226, 196, 186, 255))])
    d = ImageDraw.Draw(bg)
    d.line([(W / 2, 760), (W / 2, 860)], fill=(80, 70, 70), width=3)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    # rangka bertingkat: tiap tingkat memiliki pasangan bentuk & satu titik gantung untuk tingkat berikutnya
    px, py = W / 2, 860
    sh = layer(); ds = ImageDraw.Draw(sh)
    for lv in range(4):
        q = clamp(P * 4.4 - lv)
        if q <= 0: break
        L = 560 - lv * 70
        ang = 0.10 * math.sin(tt * (0.5 + lv * 0.13) + lv) * (0.4 + 0.6 * q)
        dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
        ax, ay = px - dx, py - dy; bx, by = px + dx, py + dy
        d.line([(ax, ay), (bx, by)], fill=(70, 60, 60), width=5)
        d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=(70, 60, 60))
        ca, cb = PAIRS[lv]
        hang = 70 + 30 * (1 - ease(q))
        for k, (xx, yy, col) in enumerate(((ax, ay, ca), (bx, by, cb))):
            d.line([(xx, yy), (xx, yy + hang)], fill=(90, 80, 80), width=2)
            r = 62 - lv * 4
            cx, cy = xx, yy + hang + r
            if lv == 0 and k == 1:  # yang wafat: lingkaran berongga
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=10)
            elif lv == 1 and k == 1:  # yang ghaib: setengah transparan
                ds.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (120,))
            elif lv == 2:  # kecil & besar
                rr = r * (0.6 if k == 0 else 1.25)
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
            elif lv == 3:  # dua bentuk berbeda
                if k == 0: d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), 10, fill=col)
                else: d.polygon([(cx, cy - r * 1.1), (cx + r, cy + r * 0.8), (cx - r, cy + r * 0.8)], fill=col)
            else:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        # titik gantung tingkat berikutnya: di tengah, turun
        npx, npy = px, py + 215
        if lv < 3 and clamp(P * 4.4 - lv - 1) > 0:
            d.line([(px, py), (npx, npy)], fill=(90, 80, 80), width=2)
        px, py = npx, npy
    c.alpha_composite(sh)
    # bayangan di dinding
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2660, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("bead", "tick"), rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🤲", PH,
    "Ya Allah, ampunilah yang hidup di antara kami dan yang telah wafat, yang hadir dan yang tidak hadir, yang kecil dan yang besar, laki-laki dan perempuan. Ya Allah, siapa yang Engkau hidupkan di antara kami, hidupkanlah di atas Islam; dan siapa yang Engkau wafatkan, wafatkanlah di atas iman.",
    "Dari Abu Hurairah radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam apabila menshalati jenazah, beliau berdoa: \"Allaahummaghfir lihayyinaa wa mayyitinaa, wa syaahidinaa wa ghaa-ibinaa, wa shaghiirinaa wa kabiirinaa, wa dzakarinaa wa untsaanaa. Allaahumma man ahyaitahu minnaa fa ahyihi 'alal islaam, wa man tawaffaitahu minnaa fatawaffahu 'alal iimaan.\" (HR. Abu Dawud no. 3201, At-Tirmidzi no. 1024)",
    "#doajenazah #husnulkhatimah #ukhuwah #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 266, "Ampuni", "Kami Semua", "allaahummaghfir lihayyinaa wa mayyitinaa", INK, ACC, 150, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
