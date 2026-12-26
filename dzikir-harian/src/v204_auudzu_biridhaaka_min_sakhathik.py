"""204 · “Allaahumma innii a‘uudzu biridhaaka min sakhathik…” — doa Rasulullah dalam sujud malam (HR. Muslim no. 486).
Gaya: op-art lingkaran konsentris bernuansa malam — dua kutub (murka/ridha, hukuman/maaf) dan setitik cahaya yang berlari dari tepi menuju pusat: lari dari-Nya kepada-Nya."""
from common import *
from rich2 import *

NAME = "204_auudzu_biridhaaka_min_sakhathik"
INK = (236, 232, 244); ACC = (170, 196, 255); BG = (16, 18, 34)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِرِضَاكَ مِنْ سَخَطِكَ", "Allaahumma innii a‘uudzu biridhaaka min sakhathik", "Ya Allah, aku berlindung dengan ridha-Mu dari murka-Mu", 80),
      ("وَبِمُعَافَاتِكَ مِنْ عُقُوبَتِكَ، وَأَعُوذُ بِكَ مِنْكَ", "wa bimu‘aafaatika min ‘uquubatik, wa a‘uudzu bika minka", "dengan maaf-Mu dari hukuman-Mu, dan aku berlindung kepada-Mu dari-Mu", 72),
      ("لَا أُحْصِي ثَنَاءً عَلَيْكَ، أَنْتَ كَمَا أَثْنَيْتَ عَلَىٰ نَفْسِكَ", "laa uhshii tsanaa-an ‘alaik, anta kamaa atsnaita ‘alaa nafsik", "aku tak mampu menghitung pujian untuk-Mu, Engkau sebagaimana Engkau memuji diri-Mu", 70)]
REPS = 3
E = dict(no=204, title="Lari dari-Nya, Menuju-Nya", sub="Bisikan Rasulullah dalam sujud di tengah malam",
         story=[("Suatu malam, ‘Aisyah terbangun dan tidak mendapati Rasulullah", "di sampingnya. Ia mencari dalam gelap…"),
                ("Tangannya menyentuh telapak kaki beliau yang tegak,", "beliau sedang sujud di masjid"),
                ("Dalam sujud itu terdengar bisikan doa:", "berlindung kepada Allah dari Allah")],
         words=[("رِضَاكَ", "ridha-Mu"), ("سَخَطِكَ", "murka-Mu"), ("مُعَافَاتِكَ", "maaf-Mu"),
                ("عُقُوبَتِكَ", "hukuman-Mu"), ("أُحْصِي", "aku menghitung"), ("ثَنَاءً", "pujian")],
         tips=["Tak ada tempat lari dari Allah, kecuali kepada-Nya", "Takut kepada-Nya sekaligus berharap kepada-Nya",
               "Akui: pujianku tak akan pernah cukup untuk-Nya"],
         msg=("Tidak ada tempat lari dari Allah,", "kecuali lari kepada Allah"),
         dalil="‘Aisyah radhiyallahu ‘anha berkata: “Suatu malam aku kehilangan Rasulullah dari tempat tidur. Aku mencarinya, lalu tanganku menyentuh telapak kedua kakinya yang tegak, beliau sedang di masjid (sujud) seraya berdoa: ‘Allaahumma innii a‘uudzu biridhaaka min sakhathik, wa bimu‘aafaatika min ‘uquubatik, wa a‘uudzu bika minka, laa uhshii tsanaa-an ‘alaik, anta kamaa atsnaita ‘alaa nafsik.’”",
         src="HR. MUSLIM NO. 486", says="", dsize=36,
         virt=[("Doa pilihan Rasulullah di saat paling dekat dengan Allah: sujud.", "HR. MUSLIM NO. 486"),
               ("“Saat paling dekat seorang hamba dengan Rabbnya adalah ketika ia sujud.”", "HR. MUSLIM NO. 482")],
         when=[("DALAM SUJUD", "Setelah bacaan tasbih sujud"),
               ("SHALAT MALAM", "Waktu Rasulullah membacanya"),
               ("SAAT TAKUT", "Ketika khawatir akan murka atau ujian dari Allah")],
         how="Juga dibaca dalam witir: “Allaahumma innii a‘uudzu biridhaaka…” (HR. Abu Dawud no. 1427)",
         points=["Rasa takut kepada Allah justru membuat kita mendekat kepada-Nya.",
                 "Mengakui kelemahan diri adalah inti ibadah.",
                 "Sujud malam adalah waktu emas untuk bermunajat."],
         reflect="Saat takut akan sesuatu, ke mana aku lari terlebih dahulu?",
         panel=(14, 16, 30, 244), dot_y=700, tip_y=1760, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY = 540, 1290

_c = {}
def assets():
    if _c: return _c
    _c["bg"] = vgrad(W, H, [(0, (14, 16, 32)), (1, (24, 22, 44))])
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # cincin konsentris berdenyut ke dalam
    ph = (t * 0.25) % 1
    for k in range(14):
        r = 40 + (k + 1 - ph) * 34
        al = int(150 * (1 - k / 14) ** 0.7)
        col = mix((120, 140, 220), (255, 224, 170), clamp(1 - r / 500))
        d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=col + (al,), width=3)
    c.alpha_composite(L)
    # pusat
    paste(c, radial_glow(150, (255, 230, 180, 210), 1.8), CX, CY, 0.5 + 0.5 * P)
    # titik cahaya berlari spiral ke pusat
    if not cov:
        for j in range(3):
            u = clamp((P * 1.05 - j * 0.02))
            rr = 470 * (1 - ease(u)) + 10
            an = u * math.pi * 6 + j * 0.25 + t * 0.2
            x, y = CX + rr * math.cos(an), CY + rr * math.sin(an) * 0.98
            paste(c, radial_glow(26 - j * 6, (255, 246, 220, 255 - j * 70), 1.5), x, y)
    # label dua kutub
    if not cov and T["SEQ0"] < t < T["T1"]:
        nq = sum(t >= s for s, e, _ in SEQ); cur = (nq - 1) % 3
        pairs = [("DARI MURKA-MU", "RIDHA"), ("DARI HUKUMAN-MU", "MAAF"), ("PUJIANKU KEPADA-MU", "TAK TERHITUNG")]
        o, i = pairs[cur]
        paste(c, text_img(o, "sans", 26, (150, 160, 200), weight=700, track=6), CX, CY - 520, 0.8)
        paste(c, text_img(i, "sans", 30, ACC, weight=700, track=6), CX, CY + 0, 1.0)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.06)), 0.011, (150, 1200, 0.004), 2041)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 2042 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2060)
    return finish(x, s, SEQ, rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🌌", PH,
    "Ya Allah, aku berlindung dengan ridha-Mu dari murka-Mu, dengan maaf-Mu dari hukuman-Mu, dan aku berlindung kepada-Mu dari-Mu. Aku tidak mampu menghitung pujian untuk-Mu, Engkau sebagaimana Engkau memuji diri-Mu sendiri.",
    "'Aisyah radhiyallahu 'anha berkata: \"Suatu malam aku kehilangan Rasulullah dari tempat tidur. Aku mencarinya, lalu tanganku menyentuh telapak kedua kakinya yang tegak, beliau sedang sujud seraya berdoa: (doa ini).\" (HR. Muslim no. 486)",
    "#doasujud #shalatmalam #tahajud #doarasulullah #munajat")


def cover(im):
    std_cover(im, BG, 204, "Lari dari-Nya,", "Menuju-Nya", "a‘uudzu biridhaaka min sakhathik", INK, ACC, 120, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
