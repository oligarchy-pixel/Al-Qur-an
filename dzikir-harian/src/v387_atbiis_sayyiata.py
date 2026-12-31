"""387 · Iringi keburukan dengan kebaikan — “Ittaqillaaha haitsumaa kunta, wa atbi‘is sayyi'atal hasanata tamhuhaa, wa khaaliqin naasa bi khuluqin hasan” (HR. Tirmidzi no. 1987).
Gaya: cetak blok musim dingin bergaya Skandinavia — hutan pinus dengan warna terbatas (biru tua, putih, merah); jejak-jejak gelap terlihat di salju, lalu salju turun perlahan dan menutupi jejak itu sampai putih bersih, sementara sebuah pondok kecil menyalakan lampu hangat (akhlak yang baik). Tanpa sosok manusia."""
from rich3 import *

NAME = "387_atbiis_sayyiata"
INK = (236, 240, 246); ACC = (220, 80, 70); BG = (24, 40, 70)
PH = [("وَأَتْبِعِ السَّيِّئَةَ الْحَسَنَةَ تَمْحُهَا", "Wa atbi‘is sayyi'atal hasanata tamhuhaa", "Iringilah keburukan dengan kebaikan, niscaya kebaikan itu menghapusnya", 96)]
REPS = 13
E = dict(no=387, title="Iringi Keburukan dengan Kebaikan", sub="Salju kebaikan menutup jejak gelap",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam berpesan kepada Abu Dzar dan Mu‘adz:", "bertakwalah kepada Allah di mana pun engkau berada."),
                ("Iringilah keburukan dengan kebaikan,", "niscaya kebaikan itu menghapusnya."),
                ("Dan pergaulilah manusia dengan akhlak yang baik.", "")],
         words=[("اتَّقِ", "bertakwalah"), ("حَيْثُمَا", "di mana pun"), ("أَتْبِعِ", "iringilah"),
                ("تَمْحُهَا", "menghapusnya"), ("خَالِقِ", "pergaulilah")],
         tips=["Segera beristighfar setelah salah", "Bersedekah setelah berbuat dosa",
               "Shalat dua rakaat taubat", "Minta maaf kepada yang dizalimi",
               "Ganti kebiasaan buruk dengan kebaikan", "Bergaul dengan akhlak yang baik"],
         msg=("Kebaikan turun seperti salju", "menutup jejak yang gelap"),
         dalil="Allah Ta'ala berfirman: “Dan laksanakanlah shalat pada kedua ujung siang dan pada bagian permulaan malam. Sesungguhnya perbuatan-perbuatan baik itu menghapus kesalahan-kesalahan.”",
         src="QS. HUD: 114", says="", dsize=40,
         virt=[("Shalat lima waktu, Jumat ke Jumat, dan Ramadhan ke Ramadhan menghapus dosa di antaranya selama dosa besar dijauhi.", "HR. MUSLIM NO. 233"),
               ("Sedekah memadamkan kesalahan sebagaimana air memadamkan api.", "HR. TIRMIDZI NO. 614")],
         when=[("SETELAH KHILAF", "Istighfar segera"),
               ("SETELAH DOSA", "Sedekah dan shalat"),
               ("SETIAP SAAT", "Akhlak yang baik")],
         points=["Kebaikan menghapus keburukan.",
                 "Takwa di mana pun berada.",
                 "Akhlak baik menyempurnakan takwa."],
         reflect="Kebaikan apa yang akan kuiringkan setelah kesalahanku hari ini?",
         panel=(32, 50, 84, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TRACK = [(180 + k * 70, 1610 - k * 26 + (18 if k % 2 else -18)) for k in range(10)]


def pine(d, x, y, s, col):
    for k in range(4):
        w = (90 - k * 18) * s; yy = y - k * 46 * s
        d.polygon([(x - w, yy), (x + w, yy), (x, yy - 80 * s)], fill=col)
    d.rectangle((x - 8 * s, y, x + 8 * s, y + 24 * s), fill=(40, 30, 40))


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.ellipse((780, 990, 880, 1090), fill=(236, 240, 246))
    d.ellipse((800, 984, 900, 1084), fill=BG)
    for x in range(0, W + 60, 120):
        pine(d, x, 1360, 0.8, (40, 70, 100))
    d.polygon([(0, 1380), (W, 1330), (W, H), (0, H)], fill=(230, 236, 244))
    for x, s in ((80, 1.3), (960, 1.4), (240, 1.0)):
        pine(d, x, 1450, s, (20, 54, 70))
        # salju di dahan
        d.line([(x - 70 * s, 1452), (x + 70 * s, 1452)], fill=(240, 244, 250), width=6)
    # pondok
    d.rectangle((640, 1330, 840, 1450), fill=(170, 50, 50))
    d.polygon([(620, 1340), (740, 1250), (860, 1340)], fill=(30, 40, 60))
    d.polygon([(620, 1340), (740, 1250), (860, 1340), (850, 1346), (740, 1262), (630, 1346)], fill=(240, 244, 250))
    d.rectangle((690, 1380, 720, 1450), fill=(70, 30, 30))
    _c["bg"] = c
    rng = np.random.default_rng(3871)
    _c["flakes"] = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(0.04, 0.09), rng.uniform(2, 5)) for _ in range(70)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.75 if cov else (tt / 38.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    appear = ease(clamp(cyc / 0.15))
    snow = ease(clamp((cyc - 0.25) / 0.45))
    lamp = ease(clamp((cyc - 0.55) / 0.15)) * (1 - ease(clamp((cyc - 0.95) / 0.05)))
    # jejak gelap muncul, lalu tertutup salju
    for k, (x, y) in enumerate(TRACK):
        on = clamp(appear * 10 - k)
        a = int(220 * on * (1 - snow))
        if a > 0:
            d.ellipse((x - 16, y - 9, x + 16, y + 9), fill=(40, 46, 60, a))
            d.ellipse((x - 22, y - 20, x - 12, y - 10), fill=(40, 46, 60, a))
    if lamp > 0:
        paste(c, radial_glow(120, (255, 200, 110, int(170 * lamp)), 1.4), 790, 1390, 1)
    d = ImageDraw.Draw(c)
    d.rectangle((760, 1370, 810, 1410), fill=(int(60 + 195 * lamp), int(50 + 160 * lamp), int(50 + 60 * lamp)))
    d.line([(785, 1370), (785, 1410)], fill=(70, 30, 30), width=3); d.line([(760, 1390), (810, 1390)], fill=(70, 30, 30), width=3)
    dens = 0.3 + 0.7 * snow * (1 - clamp((cyc - 0.8) / 0.2))
    for i, (x, y0, sp, r) in enumerate(A["flakes"]):
        if i > len(A["flakes"]) * dens: break
        y = 940 + ((y0 + tt * sp) % 1) * 760
        xx = x + 20 * math.sin(tt * 0.6 + i)
        d.ellipse((xx - r, y - r, xx + r, y + r), fill=(246, 248, 252, 230))
    lab = "jejak keburukan…" if snow < 0.2 else ("ditutup kebaikan" if snow < 0.95 else "bersih kembali")
    d.text((W / 2, 1700), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3870, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "❄️", PH,
    "Iringilah keburukan dengan kebaikan, niscaya kebaikan itu menghapusnya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Bertakwalah kepada Allah di mana pun engkau berada, iringilah keburukan dengan kebaikan niscaya kebaikan itu menghapusnya, dan pergaulilah manusia dengan akhlak yang baik.\" (HR. Tirmidzi no. 1987)",
    "#taubat #kebaikan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 387, "Iringi Keburukan", "dengan Kebaikan", "wa atbi‘is sayyi'atal hasanah", INK, ACC, 104, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
