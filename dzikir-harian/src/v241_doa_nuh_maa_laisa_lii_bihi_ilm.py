"""241 · Doa Nabi Nuh ‘alaihissalam setelah ditegur tentang putranya: “Rabbi innii a‘uudzu bika an as-alaka maa laisa lii bihi ‘ilm, wa illaa taghfir lii wa tarhamnii akun minal khaasiriin” (QS. Hud: 47).
Gaya: cetak linoleum hitam-krem dengan aksen merah bata — gelombang banjir berukir garis-garis tebal; air perlahan surut dan bahtera berlabuh di bukit Judi (QS. Hud: 44)."""
from common import *
from rich2 import *

NAME = "241_doa_nuh_maa_laisa_lii_bihi_ilm"
INK = (24, 22, 20); ACC = (180, 60, 40); BG = (238, 228, 208)
PH = [("رَبِّ إِنِّي أَعُوذُ بِكَ أَنْ أَسْأَلَكَ مَا لَيْسَ لِي بِهِ عِلْمٌ", "Rabbi innii a‘uudzu bika an as-alaka maa laisa lii bihi ‘ilm", "Ya Rabbku, aku berlindung kepada-Mu dari memohon sesuatu yang aku tidak mengetahui (hakikat)nya", 54),
      ("وَإِلَّا تَغْفِرْ لِي وَتَرْحَمْنِي أَكُنْ مِنَ الْخَاسِرِينَ", "wa illaa taghfir lii wa tarhamnii akun minal khaasiriin", "dan jika Engkau tidak mengampuniku dan tidak merahmatiku, niscaya aku termasuk orang-orang yang merugi", 54)]
REPS = 4
E = dict(no=241, title="Ketika Doa Ditegur", sub="Kerendahan hati Nabi Nuh setelah banjir besar",
         story=[("Banjir besar datang. Nuh memanggil putranya untuk naik ke bahtera,", "tetapi sang putra menolak dan tenggelam…"),
                ("Nuh berdoa: “Ya Rabbku, sesungguhnya anakku termasuk keluargaku.”", "Allah menjawab: “Ia bukan termasuk keluargamu (yang diselamatkan).”"),
                ("Nuh tidak membantah. Ia segera memohon perlindungan", "dan ampunan atas permintaan yang tidak ia ketahui hakikatnya")],
         words=[("أَعُوذُ", "aku berlindung"), ("أَسْأَلَكَ", "memohon kepada-Mu"), ("عِلْمٌ", "pengetahuan"),
                ("تَغْفِرْ", "Engkau ampuni"), ("تَرْحَمْنِي", "Engkau rahmati aku"), ("الْخَاسِرِينَ", "orang-orang yang merugi")],
         tips=["Allah lebih tahu apa yang terbaik", "Terima ketetapan-Nya tanpa membantah",
               "Segera kembali saat ditegur", "Ilmu manusia terbatas, ilmu Allah meliputi",
               "Tanpa ampunan dan rahmat-Nya, kita merugi", "Kerendahan hati seorang nabi"],
         msg=("Kadang yang kita minta bukan yang terbaik;", "serahkan kepada Yang Maha Mengetahui"),
         dalil="Allah Ta’ala berfirman: “Nuh berkata: ‘Ya Rabbku, sesungguhnya aku berlindung kepada Engkau dari memohon kepada Engkau sesuatu yang aku tidak mengetahui (hakikat)nya. Dan sekiranya Engkau tidak memberi ampun kepadaku dan (tidak) menaruh belas kasihan kepadaku, niscaya aku akan termasuk orang-orang yang merugi.’”",
         src="QS. HUD: 47", says="", dsize=38,
         virt=[("Air pun disurutkan, perkara pun diselesaikan, dan bahtera berlabuh di atas bukit Judi.", "QS. HUD: 44"),
               ("Boleh jadi kamu membenci sesuatu padahal itu baik bagimu… Allah mengetahui, sedang kamu tidak.", "QS. AL-BAQARAH: 216")],
         when=[("SAAT DOA BELUM TERKABUL", "Menyerahkan pilihan kepada Allah"),
               ("SAAT MENYADARI KELIRU", "Segera memohon ampun"),
               ("SAAT KEHILANGAN", "Ridha dengan ketetapan-Nya")],
         points=["Adab seorang hamba: tunduk saat diingatkan.",
                 "Doa terbaik adalah meminta yang Allah ridhai.",
                 "Ampunan dan rahmat adalah penyelamat dari kerugian."],
         reflect="Adakah doa yang selama ini kupaksakan, padahal Allah mungkin punya pilihan yang lebih baik?",
         panel=(244, 236, 220, 248), dot_y=740, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(bg)
    # langit berukir: garis-garis horizontal tipis
    for y in range(830, 1300, 22):
        d.line([(40, y), (W - 40, y)], fill=(214, 200, 176), width=3)
    # matahari linocut
    cx, cy = 820, 960
    d.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), fill=ACC)
    for k in range(16):
        a = 2 * math.pi * k / 16
        d.polygon([(cx + 96 * math.cos(a - 0.08), cy + 96 * math.sin(a - 0.08)), (cx + 140 * math.cos(a), cy + 140 * math.sin(a)), (cx + 96 * math.cos(a + 0.08), cy + 96 * math.sin(a + 0.08))], fill=ACC)
    # bukit Judi
    def hy(x): return min(1860, 1236 + 700 * (max(0, abs(x - 470) - 110) / 520) ** 1.5)
    hill = [(x, hy(x)) for x in range(-40, W + 41, 10)]
    d.polygon(hill + [(W + 40, 1860), (-40, 1860)], fill=INK)
    for k in range(14):
        y = 1270 + k * 42
        xs = [x for x, yy in hill if yy < y - 6]
        if xs: d.line([(min(xs) + 24, y), (max(xs) - 24, y + 6)], fill=BG, width=3)
    _c["bg"] = bg
    ark = Image.new("RGBA", (360, 220), (0, 0, 0, 0)); ad = ImageDraw.Draw(ark)
    ad.polygon([(0, 110), (360, 110), (310, 200), (50, 200)], fill=INK)
    for k in range(4): ad.line([(30 + k * 10, 130 + k * 18), (330 - k * 10, 130 + k * 18)], fill=BG, width=3)
    ad.rectangle((80, 40, 280, 110), fill=INK); ad.polygon([(60, 44), (300, 44), (180, 0)], fill=ACC)
    for k in range(5): ad.rectangle((100 + k * 36, 62, 118 + k * 36, 84), fill=BG)
    _c["ark"] = ark
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    lvl = 1260 + 420 * ease(P)          # permukaan air turun
    d = ImageDraw.Draw(c)
    # bahtera mengikuti air hingga berlabuh di puncak (sekitar y 1230)
    ay = min(lvl, 1240) if P > 0.02 else lvl
    ay = 1240 - 0 * P
    bob = (1 - P) * 8 * math.sin(t * 1.2)
    ark = A["ark"].rotate((1 - P) * 4 * math.sin(t * 0.9), resample=Image.BICUBIC, expand=True)
    c.alpha_composite(ark, (int(470 - ark.width / 2), int(1236 - ark.height + 20 + bob)))
    d = ImageDraw.Draw(c)
    # air linocut: pita-pita gelombang
    for k in range(9):
        y = lvl + k * 50
        if y > H: break
        ph = t * 0.6 + k * 0.9
        pts = [(x, y + 16 * math.sin(x / 70 + ph)) for x in range(0, W + 1, 16)]
        d.polygon(pts + [(W, H), (0, H)], fill=INK if k % 2 == 0 else (60, 56, 50))
        d.line(pts, fill=BG, width=4)
        for x in range(30, W, 120):
            xx = x + 40 * math.sin(k + t * 0.3)
            d.arc((xx - 24, y - 8 + 16 * math.sin(xx / 70 + ph), xx + 24, y + 30 + 16 * math.sin(xx / 70 + ph)), 200, 340, fill=BG, width=3)
    d.rectangle((0, 1860, W, H), fill=BG); d.rectangle((0, 800, 30, 1860), fill=BG); d.rectangle((W - 30, 800, W, 1860), fill=BG)
    d.rectangle((30, 800, W - 30, 1860), outline=INK, width=6)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), 0.011, (300, 2000, 0.008), 2411)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 2 else "thump", 2412 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2440)
    return finish(x, s, SEQ, rv=(2.2, 0.26))


CAPTION = make_caption2(E, "🚢", PH,
    "Ya Rabbku, aku berlindung kepada-Mu dari memohon sesuatu yang aku tidak mengetahui (hakikat)nya. Jika Engkau tidak mengampuniku dan tidak merahmatiku, niscaya aku termasuk orang-orang yang merugi.",
    "Allah Ta'ala berfirman: \"Nuh berkata: 'Ya Rabbku, sesungguhnya aku berlindung kepada Engkau dari memohon kepada Engkau sesuatu yang aku tidak mengetahui (hakikat)nya. Dan sekiranya Engkau tidak memberi ampun kepadaku dan (tidak) menaruh belas kasihan kepadaku, niscaya aku akan termasuk orang-orang yang merugi.'\" (QS. Hud: 47)",
    "#doanabinuh #kisahnabi #doaquran #tawakal #dzikirharian")


def cover(im):
    std_cover(im, BG, 241, "Ketika Doa", "Ditegur", "rabbi innii a‘uudzu bika an as-alaka", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
