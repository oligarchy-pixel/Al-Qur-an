"""349 · Nasihat Rasulullah: jangan marah — seorang lelaki berkata “Berilah aku wasiat”, beliau bersabda “Laa taghdhab” dan mengulanginya berkali-kali (HR. Bukhari no. 6116); “Orang kuat bukanlah yang menang bergulat, tetapi yang mampu menguasai dirinya ketika marah” (HR. Bukhari no. 6114).
Gaya: cat air basah di kertas kasar — nyala api jingga-merah berkobar (amarah), lalu tiga langkah turun sebagai tetes biru: ta'awwudz, diam, duduk; api mengecil menjadi uap, dan berubah menjadi kolam biru tenang dengan riak melingkar. Tanpa sosok manusia."""
from rich3 import *

NAME = "349_laa_taghdhab"
INK = (50, 56, 70); ACC = (60, 120, 170); BG = (246, 242, 236)
PH = [("إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ", "Innamasy syadiidul ladzii yamliku nafsahu ‘indal ghadhab", "Orang kuat adalah yang mampu menguasai dirinya ketika marah", 66)]
REPS = 10
E = dict(no=349, title="Jangan Marah", sub="Kekuatan sejati adalah menahan diri",
         story=[("Seorang lelaki berkata kepada Rasulullah shallallahu ‘alaihi wa sallam:", "“Berilah aku wasiat.” Beliau bersabda: “Jangan marah.”"),
                ("Lelaki itu mengulangi permintaannya berkali-kali,", "dan setiap kali beliau menjawab: “Jangan marah.”"),
                ("Beliau mengajarkan: jika marah ucapkan ta'awwudz,", "dan jika sedang berdiri, duduklah.")],
         words=[("الشَّدِيدُ", "orang yang kuat"), ("يَمْلِكُ", "menguasai"), ("نَفْسَهُ", "dirinya"),
                ("الْغَضَبِ", "kemarahan"), ("لَا تَغْضَبْ", "jangan marah")],
         tips=["Ucapkan a‘uudzu billaahi minasy syaithaanir rajiim", "Diam, tahan lisan saat marah",
               "Jika berdiri, duduklah; jika duduk, berbaringlah", "Berwudhu untuk mendinginkan hati",
               "Tunda keputusan sampai tenang", "Maafkan, Allah mencintai pemaaf"],
         msg=("Api amarah padam", "oleh kesabaran dan dzikir"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Orang kuat bukanlah yang menang dalam bergulat, tetapi orang kuat adalah yang mampu menguasai dirinya ketika marah.”",
         src="HR. BUKHARI NO. 6114", says="", dsize=44,
         virt=[("Dan orang-orang yang menahan amarahnya dan memaafkan manusia. Dan Allah mencintai orang-orang yang berbuat kebaikan.", "QS. ALI ‘IMRAN: 134"),
               ("Jika salah seorang dari kalian marah dalam keadaan berdiri, hendaklah ia duduk. Jika marahnya belum hilang, hendaklah ia berbaring.", "HR. ABU DAWUD NO. 4782")],
         when=[("SAAT MULAI PANAS", "Ta'awwudz dan diam"),
               ("SAAT BERDIRI", "Duduk atau berbaring"),
               ("SETELAH TENANG", "Bicarakan dengan baik")],
         points=["Kekuatan sejati adalah menahan amarah.",
                 "Rasulullah mengulang nasihat ini berkali-kali.",
                 "Menahan marah dicintai Allah."],
         reflect="Kapan terakhir aku marah, dan apa yang bisa kulakukan agar lebih tenang?",
         panel=(250, 248, 244, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY = W / 2, 1400
STEPS = ["ta'awwudz", "diam", "duduk"]


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 4, 3491); n2 = value_noise(W, H, 8, 2, 3492)
    _c["bg"] = Image.fromarray(np.clip(np.array([244, 238, 228], np.float32)[None, None] * (0.94 + 0.05 * n + 0.03 * n2)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["tex"] = Image.fromarray(np.clip(180 + 75 * n, 0, 255).astype(np.uint8))
    return _c


def wash(shape_fn, col, A, blur=10):
    m = Image.new("L", (W, H), 0); shape_fn(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    m = ImageChops_mul(m, A["tex"])
    l = Image.new("RGBA", (W, H), col + (0,)); l.putalpha(m)
    return l


def ImageChops_mul(a, b):
    return Image.fromarray((np.array(a, np.float32) * np.array(b, np.float32) / 255).astype(np.uint8))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 26 if cov else t
    c = A["bg"].copy()
    cyc = 0.62 if cov else (tt / 40.0) % 1
    fire = 1 - ease(clamp((cyc - 0.25) / 0.45))
    calm = ease(clamp((cyc - 0.55) / 0.2)) * (1 - ease(clamp((cyc - 0.95) / 0.05)))
    if cyc > 0.95: fire = ease(clamp((cyc - 0.95) / 0.05)) * 0.3
    # kolam tenang (muncul saat api padam)
    if calm > 0:
        def pond(d):
            d.ellipse((CX - 380, CY + 60, CX + 380, CY + 260), fill=int(200 * calm))
        c.alpha_composite(wash(pond, (70, 140, 200), A, 14))
        d = ImageDraw.Draw(c)
        for k in range(4):
            r = ((tt * 30 + k * 90) % 360)
            a = int(150 * calm * (1 - r / 360))
            d.ellipse((CX - r, CY + 160 - r * 0.25, CX + r, CY + 160 + r * 0.25), outline=(40, 100, 160, a), width=3)
    # api cat air
    if fire > 0.02:
        for layer_i, (col, sc, sp) in enumerate((((236, 120, 60), 1.0, 1.0), ((246, 70, 50), 0.75, 1.4), ((252, 196, 80), 0.45, 1.9))):
            def flame(d, sc=sc, sp=sp, li=layer_i):
                wf = fire ** 0.5
                for k in range(5):
                    ox = (k - 2) * 95 * sc * wf
                    hgt = (420 - abs(k - 2) * 90) * fire * sc * (0.85 + 0.15 * math.sin(tt * 2.2 * sp + k * 1.9 + li))
                    sw = 6 * math.sin(tt * 1.7 * sp + k) * sc
                    bw = 95 * sc * wf
                    by = CY + 200
                    d.ellipse((CX + ox - bw, by - bw * 1.1, CX + ox + bw, by + bw * 0.5), fill=int(230 * min(1, fire * 1.4)))
                    d.polygon([(CX + ox - bw * 0.96, by - bw * 0.4), (CX + ox + bw * 0.96, by - bw * 0.4), (CX + ox + sw * 6, by - hgt)], fill=int(230 * min(1, fire * 1.4)))
            c.alpha_composite(wash(flame, col, A, 12))
    # uap
    if 0.35 < cyc < 0.8:
        d = ImageDraw.Draw(c)
        for k in range(5):
            u = ((tt * 0.25 + k * 0.2) % 1)
            x = CX - 160 + k * 80 + 20 * math.sin(tt + k)
            y = CY - u * 380
            a = int(90 * (1 - u) * clamp((0.8 - cyc) / 0.1))
            d.arc((x - 40, y - 40, x + 40, y + 40), 200, 340, fill=(160, 170, 190, a), width=6)
    # tiga tetes langkah
    d = ImageDraw.Draw(c)
    for k, lab in enumerate(STEPS):
        s = clamp((cyc - 0.22 - k * 0.12) / 0.1)
        if s <= 0: continue
        x = 250 + k * 290
        y = 940 + 60 * ease(s)
        a = int(255 * min(1, s * 2) * (1 - clamp((cyc - 0.9) / 0.08)))
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(80, 150, 210, a))
        d.polygon([(x - 22, y - 12), (x + 22, y - 12), (x, y - 60)], fill=(80, 150, 210, a))
        d.text((x, y + 60), lab, font=font("hand", 40), fill=INK + (a,), anchor="mm")
    lab = "amarah berkobar" if cyc < 0.25 else ("dipadamkan perlahan" if cyc < 0.6 else "tenang")
    d.text((W / 2, 1690), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3490, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.04)), ("drop", "whoosh"))


CAPTION = make_caption2(E, "💧", PH,
    "Orang kuat adalah yang mampu menguasai dirinya ketika marah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Orang kuat bukanlah yang menang dalam bergulat, tetapi orang kuat adalah yang mampu menguasai dirinya ketika marah.\" (HR. Bukhari no. 6114)",
    "#jangamarah #menahanamarah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 349, "Jangan", "Marah", "laa taghdhab", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
