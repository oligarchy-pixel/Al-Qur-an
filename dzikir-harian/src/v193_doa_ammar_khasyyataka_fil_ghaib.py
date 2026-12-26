"""193 · Doa ‘Ammar bin Yasir: “Allaahumma innii as-aluka khasy-yataka fil ghaibi wasy syahaadah…” (HR. An-Nasa’i no. 1305; sahih). Gaya: neraca kuningan di atas latar terbelah malam|siang — tiap kalimat menimbang dua keadaan berlawanan (sepi–ramai, ridha–marah, miskin–kaya) hingga neraca seimbang."""
from common import *
from rich import *

NAME = "193_doa_ammar_khasyyataka_fil_ghaib"
INK = (250, 244, 232); ACC = (236, 196, 110); BG = (26, 28, 44)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ خَشْيَتَكَ فِي الْغَيْبِ وَالشَّهَادَةِ", "Allaahumma innii as-aluka khasy-yataka fil ghaibi wasy syahaadah", "Ya Allah, aku memohon rasa takut kepada-Mu saat sendiri maupun di hadapan orang", 64),
      ("وَأَسْأَلُكَ كَلِمَةَ الْحَقِّ فِي الرِّضَا وَالْغَضَبِ", "wa as-aluka kalimatal haqqi fir ridhaa wal ghadhab", "aku memohon (mampu) berkata benar saat ridha maupun marah", 74),
      ("وَأَسْأَلُكَ الْقَصْدَ فِي الْفَقْرِ وَالْغِنَىٰ", "wa as-alukal qashda fil faqri wal ghinaa", "aku memohon kesederhanaan saat miskin maupun kaya", 82),
      ("وَأَسْأَلُكَ نَعِيمًا لَا يَنْفَدُ وَقُرَّةَ عَيْنٍ لَا تَنْقَطِعُ", "wa as-aluka na‘iiman laa yanfad, wa qurrata ‘ainin laa tanqathi‘", "aku memohon nikmat yang tak habis dan penyejuk mata yang tak terputus", 66),
      ("وَأَسْأَلُكَ الرِّضَا بَعْدَ الْقَضَاءِ وَبَرْدَ الْعَيْشِ بَعْدَ الْمَوْتِ", "wa as-alukar ridhaa ba‘dal qadhaa’, wa bardal ‘aisyi ba‘dal maut", "aku memohon ridha setelah takdir, dan kesejukan hidup setelah mati", 62),
      ("وَأَسْأَلُكَ لَذَّةَ النَّظَرِ إِلَىٰ وَجْهِكَ وَالشَّوْقَ إِلَىٰ لِقَائِكَ", "wa as-aluka ladzdzatan nazhari ilaa wajhika wasy syauqa ilaa liqaa-ik", "aku memohon nikmatnya memandang wajah-Mu dan rindu berjumpa dengan-Mu", 62),
      ("اللَّهُمَّ زَيِّنَّا بِزِينَةِ الْإِيمَانِ وَاجْعَلْنَا هُدَاةً مُهْتَدِينَ", "Allaahumma zayyinnaa biziinatil iimaan, waj‘alnaa hudaatan muhtadiin", "Ya Allah, hiasilah kami dengan perhiasan iman, jadikan kami pemberi petunjuk yang mendapat petunjuk", 62)]
REPS = 1
PANS = [("sendiri", "di depan orang"), ("ridha", "marah"), ("miskin", "kaya"), ("nikmat abadi", "penyejuk mata"), ("setelah takdir", "setelah wafat"), ("memandang-Mu", "rindu bertemu"), ("berhias iman", "memberi petunjuk")]
E = dict(no=193, title="Seimbang dalam Segala Keadaan", sub="Doa yang dibaca ‘Ammar bin Yasir dalam shalat",
         story=[("‘Ammar bin Yasir memimpin shalat dengan ringkas,", "sebagian orang heran dengan singkatnya…"),
                ("Ia berkata: “Aku telah berdoa di dalamnya", "dengan doa yang kudengar dari Rasulullah.”"),
                ("Doa tentang menjaga diri di dua keadaan berlawanan:", "sepi–ramai, ridha–marah, miskin–kaya")],
         words=[("خَشْيَتَكَ", "takut kepada-Mu"), ("الْغَيْبِ", "saat tak terlihat"), ("الشَّهَادَةِ", "saat terlihat"),
                ("الْقَصْدَ", "sikap pertengahan"), ("قُرَّةَ عَيْنٍ", "penyejuk mata"), ("الشَّوْقَ", "kerinduan")],
         points=["Takwa sejati: sama saja saat sendirian maupun dilihat orang.",
                 "Adil dalam ucapan, bahkan ketika sedang marah.",
                 "Sederhana saat miskin maupun kaya; ridha atas setiap takdir."],
         msg=("Iman diuji di dua sisi:", "saat lapang dan saat sempit"),
         dalil="Dari ‘Atha’ bin As-Sa’ib dari ayahnya: ‘Ammar bin Yasir shalat mengimami kami dengan ringkas. Ia berkata: “Aku telah berdoa di dalamnya dengan doa-doa yang aku dengar dari Rasulullah shallallahu ‘alaihi wa sallam: ‘Allaahumma bi‘ilmikal ghaiba wa qudratika ‘alal khalqi… wa as-aluka khasy-yataka fil ghaibi wasy syahaadah…’”",
         src="HR. AN-NASA’I NO. 1305 · AHMAD · SAHIH", says="", panel=(18, 20, 32), dsize=38, dot_y=770)
SEQ, T = plan(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.6)
DUR = T["DUR"]
PX, PY = 540, 1120

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(193)
    night = vgrad(W, H, [(0, (16, 18, 40)), (1, (36, 40, 70))]); day = vgrad(W, H, [(0, (120, 170, 220)), (1, (250, 220, 180))])
    d = ImageDraw.Draw(night)
    for k in range(90):
        x, y = rng.uniform(0, W / 2), rng.uniform(0, H); r = rng.uniform(0.8, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, int(rng.uniform(100, 230))))
    d.ellipse((140, 900, 220, 980), fill=(240, 240, 255)); d.ellipse((160, 890, 240, 970), fill=(26, 30, 56))
    dd = ImageDraw.Draw(day); dd.ellipse((840, 880, 940, 980), fill=(255, 236, 170))
    xx = np.linspace(0, 1, W)[None, :, None]
    al = np.clip((xx - 0.47) / 0.06, 0, 1)
    night = Image.fromarray((np.asarray(night).astype(np.float32) * (1 - al) + np.asarray(day).astype(np.float32) * al).astype(np.uint8), "RGBA")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, 840), fill=(10, 12, 24, 160))
    night.alpha_composite(sh.filter(ImageFilter.GaussianBlur(70)))
    _c["bg"] = night
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # sudut neraca: berayun saat kalimat baru, meredam menjadi seimbang
    k = len(SEQ) - 1 if cov else max(0, sum(t >= s for s, e, _ in SEQ) - 1)
    st = SEQ[k][0]
    age = 0 if cov else max(0, t - st)
    ang = 0.0 if cov else 0.22 * math.exp(-age * 0.7) * math.sin(age * 3.2) * (1 if k % 2 == 0 else -1)
    if not cov and t < SEQ[0][0]: ang = 0.12 * math.sin(t * 0.8)
    d = ImageDraw.Draw(c)
    gold = (210, 168, 80); dk = (120, 90, 40)
    d.polygon([(PX - 120, 1720), (PX + 120, 1720), (PX + 40, 1680), (PX - 40, 1680)], fill=dk)
    d.rectangle((PX - 12, PY, PX + 12, 1690), fill=gold)
    d.ellipse((PX - 28, PY - 28, PX + 28, PY + 28), fill=gold, outline=dk, width=4)
    L = 380
    ax, ay = PX - math.cos(ang) * L, PY - math.sin(ang) * L
    bx, by = PX + math.cos(ang) * L, PY + math.sin(ang) * L
    d.line([(ax, ay), (bx, by)], fill=gold, width=14)
    d.polygon([(PX - 10, PY - 30), (PX + 10, PY - 30), (PX, PY - 110 - 0)], fill=gold)
    for j, ((x, y), lab) in enumerate(zip(((ax, ay), (bx, by)), PANS[k] if (cov or t >= SEQ[0][0]) else ("", ""))):
        py = y + 230
        d.line([(x, y), (x - 110, py)], fill=dk, width=3); d.line([(x, y), (x + 110, py)], fill=dk, width=3)
        d.chord((x - 140, py - 60, x + 140, py + 50), 0, 180, fill=gold, outline=dk, width=4)
        if lab:
            paste(c, text_img(lab, "sans", 30, (255, 250, 236) if j == 0 else (70, 50, 34), weight=700, max_w=260), x, py + 90, window(t, st - 0.2, st + 60, 0.4, 0.1) if not cov else 1)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.45), (130.8, 0.3), (174.6, 0.2), (261.6, 0.06)), 0.011, (300, 2500, 0.003), 1931)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("tick", 1932 + i), st, 0.1, -0.4); place(s, sfx("tick", 1950 + i), st + 0.6, 0.08, 0.4); place(s, sfx("bead", 1970 + i), st + 2.4, 0.06)
    rich_sfx(s, T, E["words"], E["points"], 2010)
    return finish(x, s, SEQ)


CAPTION = make_caption(193, "Seimbang dalam Segala Keadaan: Doa 'Ammar bin Yasir", "⚖️", PH,
    "Ya Allah, aku memohon rasa takut kepada-Mu saat sendiri maupun di hadapan orang, berkata benar saat ridha maupun marah, kesederhanaan saat miskin maupun kaya, nikmat yang tak habis, penyejuk mata yang tak terputus, ridha setelah takdir, kesejukan hidup setelah mati, nikmatnya memandang wajah-Mu dan rindu berjumpa dengan-Mu. Ya Allah, hiasilah kami dengan perhiasan iman, dan jadikan kami pemberi petunjuk yang mendapat petunjuk.",
    "'Ammar bin Yasir radhiyallahu 'anhu berdoa dengan doa ini dalam shalatnya dan berkata bahwa ia mendengarnya dari Rasulullah shallallahu 'alaihi wa sallam. (HR. An-Nasa'i no. 1305, Ahmad; dinilai sahih)",
    E["words"], E["points"], "#doaammar #takwa #seimbang #ridha #doadalamshalat")


def cover(im):
    std_cover(im, BG, 193, "Seimbang dalam", "Segala Keadaan", "doa ‘Ammar bin Yasir radhiyallahu ‘anhu", INK, ACC, 110, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
