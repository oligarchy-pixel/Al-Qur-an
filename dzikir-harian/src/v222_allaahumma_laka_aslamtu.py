"""222 · “Allaahumma laka aslamtu, wa bika aamantu, wa ‘alaika tawakkaltu, wa ilaika anabtu, wa bika khaashamtu…” (HR. Muslim no. 2717; Bukhari no. 7383).
Gaya: mawar kompas kuningan di atas peta laut biru tua — lima jarum arah menyala satu per satu (aslamtu, aamantu, tawakkaltu, anabtu, khaashamtu); pusatnya bersinar saat berlindung kepada Al-‘Aziz Al-Hayy."""
from common import *
from rich2 import *

NAME = "222_allaahumma_laka_aslamtu"
INK = (236, 230, 214); ACC = (220, 176, 96); BG = (16, 32, 50)
PH = [("اللَّهُمَّ لَكَ أَسْلَمْتُ، وَبِكَ آمَنْتُ، وَعَلَيْكَ تَوَكَّلْتُ", "Allaahumma laka aslamtu, wa bika aamantu, wa ‘alaika tawakkaltu", "Ya Allah, kepada-Mu aku berserah diri, kepada-Mu aku beriman, kepada-Mu aku bertawakal", 66),
      ("وَإِلَيْكَ أَنَبْتُ، وَبِكَ خَاصَمْتُ", "wa ilaika anabtu, wa bika khaashamtu", "kepada-Mu aku kembali, dan karena-Mu aku berhujah", 88),
      ("اللَّهُمَّ إِنِّي أَعُوذُ بِعِزَّتِكَ، لَا إِلَٰهَ إِلَّا أَنْتَ، أَنْ تُضِلَّنِي", "Allaahumma innii a‘uudzu bi‘izzatika, laa ilaaha illaa anta, an tudhillanii", "Ya Allah, aku berlindung dengan keperkasaan-Mu, tiada tuhan selain Engkau, dari Engkau menyesatkanku", 58),
      ("أَنْتَ الْحَيُّ الَّذِي لَا يَمُوتُ، وَالْجِنُّ وَالْإِنْسُ يَمُوتُونَ", "antal hayyul ladzii laa yamuut, wal jinnu wal insu yamuutuun", "Engkaulah Yang Mahahidup yang tidak mati, sedangkan jin dan manusia semuanya mati", 64)]
REPS = 2
E = dict(no=222, title="Lima Arah Hati", sub="Doa Rasulullah tentang penyerahan diri yang utuh",
         story=[("Kompas menunjukkan arah ketika laut gelap.", "Hati pun butuh arah yang pasti…"),
                ("Rasulullah merangkum seluruh arah hidup", "dalam lima kalimat pendek:"),
                ("Berserah, beriman, bertawakal, kembali, dan berhujah,", "semuanya hanya kepada Allah")],
         words=[("أَسْلَمْتُ", "aku berserah diri"), ("آمَنْتُ", "aku beriman"), ("تَوَكَّلْتُ", "aku bertawakal"),
                ("أَنَبْتُ", "aku kembali"), ("خَاصَمْتُ", "aku berhujah"), ("تُضِلَّنِي", "Engkau sesatkan aku")],
         tips=["Berserah: aku milik-Mu", "Beriman: aku yakin kepada-Mu", "Bertawakal: aku bersandar kepada-Mu",
               "Kembali: aku pulang kepada-Mu", "Semua makhluk akan mati, hanya Engkau yang kekal",
               "Lindungi aku dari tersesat setelah petunjuk", "Arahkan seluruh hidupku kepada-Mu", "Engkaulah Al-Hayy, sandaran abadi"],
         msg=("Bersandarlah kepada Yang Mahahidup,", "bukan kepada yang pasti mati"),
         dalil="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma, bahwa Rasulullah shallallahu ‘alaihi wa sallam berdoa: “Allaahumma laka aslamtu, wa bika aamantu, wa ‘alaika tawakkaltu, wa ilaika anabtu, wa bika khaashamtu. Allaahumma innii a‘uudzu bi‘izzatika, laa ilaaha illaa anta, an tudhillanii, antal hayyul ladzii laa yamuut, wal jinnu wal insu yamuutuun.”",
         src="HR. MUSLIM NO. 2717 · BUKHARI NO. 7383", says="", dsize=38,
         virt=[("Bertawakallah kepada Yang Mahahidup, yang tidak mati.", "QS. AL-FURQAN: 58"),
               ("Siapa yang bertawakal kepada Allah, Dia akan mencukupinya.", "QS. ATH-THALAQ: 3")],
         when=[("KAPAN SAJA", "Doa umum yang biasa diucapkan Rasulullah"),
               ("SHALAT MALAM", "Bagian serupa dibaca dalam doa tahajjud (HR. Bukhari 1120)"),
               ("SAAT RAGU", "Ketika takut tersesat atau goyah")],
         points=["Iman yang utuh meliputi hati, ucapan, dan perbuatan.",
                 "Hanya Allah tempat bersandar yang tidak akan pernah hilang.",
                 "Petunjuk perlu dijaga dengan doa, bukan dianggap pasti."],
         reflect="Kepada siapa selama ini hatiku paling bersandar, kepada Allah atau kepada makhluk?",
         panel=(14, 28, 44, 244), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
CX, CY = 540, 1300
LAB = ["BERSERAH", "BERIMAN", "BERTAWAKAL", "KEMBALI", "BERHUJAH"]

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (14, 28, 46)), (1, (20, 44, 66))])
    d = ImageDraw.Draw(bg)
    for k in range(0, W, 90): d.line([(k, 760), (k, H)], fill=(30, 56, 80), width=1)
    for k in range(760, H, 90): d.line([(0, k), (W, k)], fill=(30, 56, 80), width=1)
    for r in (400, 365, 280):
        d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=(150, 120, 70), width=3 if r != 365 else 1)
    for k in range(72):
        a = math.radians(k * 5); r0 = 365 if k % 2 else 352
        d.line([(CX + r0 * math.cos(a), CY + r0 * math.sin(a)), (CX + 400 * math.cos(a), CY + 400 * math.sin(a))], fill=(150, 120, 70), width=2)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # 5 jarum menyala: dari frasa 1–2 tiap ulangan
    on = [0.0] * 5
    for i, (s, e, _) in enumerate(SEQ):
        u = clamp((t - s) / (e - s)); k = i % 4
        if k == 0:
            for j in range(3): on[j] = max(on[j], clamp(u * 3 - j))
        elif k == 1:
            for j in range(2): on[3 + j] = max(on[3 + j], clamp(u * 2 - j))
    core = 1.0 if cov else max(clamp((t - SEQ[2][0]) / 4), 0)
    if cov: on = [1] * 5
    rot = 0 if cov else 3 * math.sin(t * 0.3)
    tf = font("sans", 24, 700)
    for j in range(5):
        a = math.radians(-90 + j * 72 + rot)
        tip = (CX + 340 * math.cos(a), CY + 340 * math.sin(a))
        l = (CX + 60 * math.cos(a - 1.57), CY + 60 * math.sin(a - 1.57)); r = (CX + 60 * math.cos(a + 1.57), CY + 60 * math.sin(a + 1.57))
        col = mix((60, 80, 100), (240, 196, 110), on[j])
        d.polygon([l, tip, r], fill=col)
        d.polygon([l, tip, (CX, CY)], fill=mix((40, 60, 80), (200, 150, 70), on[j]))
        if on[j] > 0: paste(c, radial_glow(70, (255, 210, 130, 160), 2), *tip, on[j]); d = ImageDraw.Draw(c)
        lx, ly = CX + 440 * math.cos(a), CY + 440 * math.sin(a) - 12
        tw = d.textlength(LAB[j], font=tf)
        d.text((lx - tw / 2, ly), LAB[j], font=tf, fill=mix((90, 110, 130), (246, 220, 160), on[j]))
    # inti
    paste(c, radial_glow(200, (255, 230, 160, 200), 2), CX, CY, 0.3 + 0.7 * core); d = ImageDraw.Draw(c)
    d.ellipse((CX - 56, CY - 56, CX + 56, CY + 56), fill=(150, 116, 60), outline=(240, 200, 120), width=5)
    d.ellipse((CX - 18, CY - 18, CX + 18, CY + 18), fill=mix((200, 160, 90), (255, 244, 210), core))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (300, 1600, 0.004), 2221)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        n = 3 if i % 4 == 0 else 2 if i % 4 == 1 else 1
        for k in range(n): place(s, sfx("tick", 2222 + i * 3 + k), st + 0.4 + k * 1.1, 0.06, (-1) ** k * 0.3)
    rich_sfx2(s, T, E, 2250)
    return finish(x, s, SEQ, rv=(2.0, 0.26))


CAPTION = make_caption2(E, "🧭", PH,
    "Ya Allah, kepada-Mu aku berserah diri, kepada-Mu aku beriman, kepada-Mu aku bertawakal, kepada-Mu aku kembali, dan karena-Mu aku berhujah. Ya Allah, aku berlindung dengan keperkasaan-Mu, tiada tuhan selain Engkau, dari Engkau menyesatkanku. Engkaulah Yang Mahahidup yang tidak mati, sedangkan jin dan manusia semuanya mati.",
    "Dari Ibnu 'Abbas radhiyallahu 'anhuma, bahwa Rasulullah shallallahu 'alaihi wa sallam berdoa: \"Allaahumma laka aslamtu, wa bika aamantu, wa 'alaika tawakkaltu, wa ilaika anabtu, wa bika khaashamtu. Allaahumma innii a'uudzu bi'izzatika, laa ilaaha illaa anta, an tudhillanii, antal hayyul ladzii laa yamuut, wal jinnu wal insu yamuutuun.\" (HR. Muslim no. 2717, Bukhari no. 7383)",
    "#tawakal #istiqamah #doanabi #dzikirharian #imanislam")


def cover(im):
    std_cover(im, BG, 222, "Lima Arah", "Hati", "allaahumma laka aslamtu, wa bika aamantu", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
