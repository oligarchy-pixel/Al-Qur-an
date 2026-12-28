"""290 · Doa Nabi untuk Abu Salamah ketika wafat: “Allaahummaghfir lahu warfa‘ darajatahu fil mahdiyyiin…” (HR. Muslim no. 920) — dibaca untuk setiap muslim yang wafat.
Gaya: tangga spiral cahaya dilihat dari atas — anak tangga menyala satu per satu dari luar ke pusat, naik menuju cahaya: derajat yang diangkat."""
from rich3 import *

NAME = "290_warfa_darajatahu"
INK = (244, 240, 230); ACC = (246, 210, 140); BG = (26, 24, 40)
PH = [("اللَّهُمَّ اغْفِرْ لَهُ وَارْفَعْ دَرَجَتَهُ فِي الْمَهْدِيِّينَ", "Allaahummaghfir lahu warfa‘ darajatahu fil mahdiyyiin", "Ya Allah, ampunilah dia dan angkatlah derajatnya di antara orang-orang yang mendapat petunjuk", 72),
      ("وَاخْلُفْهُ فِي عَقِبِهِ فِي الْغَابِرِينَ", "wakhlufhu fii ‘aqibihi fil ghaabiriin", "gantikanlah dia dalam menjaga keturunan yang ditinggalkannya", 86),
      ("وَاغْفِرْ لَنَا وَلَهُ يَا رَبَّ الْعَالَمِينَ", "waghfir lanaa wa lahu yaa rabbal ‘aalamiin", "ampunilah kami dan dia, wahai Rabb semesta alam", 86),
      ("وَافْسَحْ لَهُ فِي قَبْرِهِ وَنَوِّرْ لَهُ فِيهِ", "wafsah lahu fii qabrihi wa nawwir lahu fiih", "lapangkanlah kuburnya dan terangilah ia di dalamnya", 86)]
REPS = 2
E = dict(no=290, title="Angkatlah Derajatnya", sub="Doa Nabi untuk Abu Salamah",
         story=[("Nabi shallallahu ‘alaihi wa sallam menemui Abu Salamah yang baru wafat.", "Beliau memejamkan matanya dengan lembut."),
                ("Keluarganya menangis. Beliau bersabda: “Jangan berdoa untuk diri kalian", "kecuali kebaikan, karena malaikat mengaminkan ucapan kalian.”"),
                ("Lalu beliau berdoa untuk Abu Salamah", "dengan doa yang indah dan menyeluruh…")],
         words=[("ارْفَعْ", "angkatlah"), ("دَرَجَتَهُ", "derajatnya"), ("الْمَهْدِيِّينَ", "orang-orang yang diberi petunjuk"),
                ("اخْلُفْهُ", "gantikanlah dia"), ("افْسَحْ", "lapangkanlah")],
         tips=["Ucapkan hanya yang baik di sisi orang yang wafat", "Ganti nama Abu Salamah dengan nama yang wafat",
               "Untuk perempuan: lahaa, darajatahaa, qabrihaa", "Doakan juga keluarga yang ditinggalkan",
               "Doakan orang tua yang telah tiada", "Malaikat mengaminkan doa di saat itu"],
         msg=("Anak tangga demi anak tangga menyala", "semoga derajatnya diangkat menuju cahaya"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam berdoa: “Ya Allah, ampunilah Abu Salamah, angkatlah derajatnya di antara orang-orang yang mendapat petunjuk, gantikanlah dia dalam (menjaga) keturunannya yang ditinggalkan, ampunilah kami dan dia wahai Rabb semesta alam, lapangkanlah kuburnya dan terangilah ia di dalamnya.”",
         src="HR. MUSLIM NO. 920", says="", dsize=38,
         virt=[("Apabila kalian mendatangi orang sakit atau mayit, ucapkanlah yang baik, karena malaikat mengaminkan apa yang kalian ucapkan.", "HR. MUSLIM NO. 919"),
               ("Ya Rabb kami, ampunilah kami dan saudara-saudara kami yang telah beriman lebih dahulu dari kami.", "QS. AL-HASYR: 10")],
         when=[("SAAT MENDENGAR KABAR WAFAT", "Mendoakan dengan menyebut namanya"),
               ("DI SISI JENAZAH", "Mengucapkan yang baik, malaikat mengaminkan"),
               ("SAAT MENGINGAT YANG TELAH TIADA", "Orang tua, guru, dan sahabat")],
         points=["Doa ini mencakup ampunan, derajat, keluarga yang ditinggalkan, dan kubur.",
                 "Nabi juga mendoakan orang-orang yang hidup: “ampunilah kami dan dia”.",
                 "Ucapan baik di saat duka diaminkan oleh malaikat."],
         reflect="Kata-kata apa yang kuucapkan saat mendengar kabar duka?",
         panel=(32, 30, 48, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY = W / 2, 1290
NST = 40
_c = {}


def frame(t):
    cov = FLAGS["cover"]
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (36, 30, 50, 255))])
    on = clamp(P / 0.9) * NST
    rot = tt * 0.05
    paste(c, radial_glow(330, (255, 230, 170, 180), 1.4), CX, CY, 0.3 + 0.7 * clamp(P))
    l = layer(); d = ImageDraw.Draw(l)
    # anak tangga dari luar (k=0) ke pusat (k=NST-1)
    for k in range(NST):
        a0 = rot + k * 0.42; a1 = a0 + 0.38
        r0 = 470 - k * 10.5; r1 = r0 - 95
        r1 = max(r1, 40)
        pts = [(CX + r0 * math.cos(a0), CY + r0 * math.sin(a0) * 0.92), (CX + r0 * math.cos(a1), CY + r0 * math.sin(a1) * 0.92),
               (CX + r1 * math.cos(a1), CY + r1 * math.sin(a1) * 0.92), (CX + r1 * math.cos(a0), CY + r1 * math.sin(a0) * 0.92)]
        q = clamp(on - k)
        base = (70, 64, 90)
        lit = (250, 220, 150)
        col = tuple(int(base[i] + (lit[i] - base[i]) * q * (0.6 + 0.4 * k / NST)) for i in range(3))
        d.polygon(pts, fill=col + (255,), outline=(30, 26, 44, 255))
        # tepi anak tangga (riser) sebagai bayangan
        d.line([pts[1], pts[2]], fill=(20, 18, 30, 200), width=4)
    c.alpha_composite(l)
    # pegangan tangga
    d = ImageDraw.Draw(c)
    pts = [(CX + (480 - k * 10.5) * math.cos(rot + k * 0.42), CY + (480 - k * 10.5) * math.sin(rot + k * 0.42) * 0.92) for k in range(NST)]
    d.line(pts, fill=(200, 170, 120), width=5, joint="curve")
    # pusat cahaya
    paste(c, radial_glow(120, (255, 246, 220, 255), 1.6), CX, CY, 0.5 + 0.5 * clamp(P * 1.2))
    for k in range(8):
        a = tt * 0.2 + k * math.pi / 4
        x, y = CX + 60 * math.cos(a), CY + 60 * math.sin(a)
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 250, 230))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2900, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.12), (155.6, 0.04)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "🕯️", PH,
    "Ya Allah, ampunilah dia, angkatlah derajatnya di antara orang-orang yang mendapat petunjuk, gantikanlah dia dalam menjaga keturunan yang ditinggalkannya, ampunilah kami dan dia wahai Rabb semesta alam, lapangkanlah kuburnya dan terangilah ia di dalamnya.",
    "Rasulullah shallallahu 'alaihi wa sallam mendoakan Abu Salamah ketika wafat: \"Allaahummaghfir li-Abii Salamah, warfa' darajatahu fil mahdiyyiin, wakhlufhu fii 'aqibihi fil ghaabiriin, waghfir lanaa wa lahu yaa rabbal 'aalamiin, wafsah lahu fii qabrihi wa nawwir lahu fiih.\" (HR. Muslim no. 920)",
    "#doauntukmayit #doaabusalamah #takziah #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 290, "Angkatlah", "Derajatnya", "warfa‘ darajatahu fil mahdiyyiin", INK, ACC, 136, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
