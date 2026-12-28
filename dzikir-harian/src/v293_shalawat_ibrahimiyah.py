"""293 · Shalawat Ibrahimiyah — shalawat yang diajarkan Nabi shallallahu ‘alaihi wa sallam ketika para sahabat bertanya cara bershalawat kepada beliau (HR. Bukhari no. 3370).
Gaya: ubin girih geometris — bintang sepuluh sudut dan pita jalinan emas tersusun keping demi keping dari pusat ke tepi, di atas biru lapis lazuli dan pirus."""
from rich3 import *

NAME = "293_shalawat_ibrahimiyah"
INK = (244, 238, 220); ACC = (226, 190, 110); BG = (18, 34, 66)
PH = [("اللَّهُمَّ صَلِّ عَلَىٰ مُحَمَّدٍ وَعَلَىٰ آلِ مُحَمَّدٍ", "Allaahumma shalli ‘alaa Muhammadin wa ‘alaa aali Muhammad", "Ya Allah, limpahkanlah shalawat kepada Muhammad dan keluarga Muhammad", 78),
      ("كَمَا صَلَّيْتَ عَلَىٰ إِبْرَاهِيمَ وَعَلَىٰ آلِ إِبْرَاهِيمَ إِنَّكَ حَمِيدٌ مَجِيدٌ", "kamaa shallaita ‘alaa Ibraahiima wa ‘alaa aali Ibraahiim, innaka hamiidum majiid", "sebagaimana kepada Ibrahim dan keluarganya; sungguh Engkau Maha Terpuji, Maha Mulia", 52),
      ("اللَّهُمَّ بَارِكْ عَلَىٰ مُحَمَّدٍ وَعَلَىٰ آلِ مُحَمَّدٍ", "Allaahumma baarik ‘alaa Muhammadin wa ‘alaa aali Muhammad", "Ya Allah, limpahkanlah keberkahan kepada Muhammad dan keluarga Muhammad", 78),
      ("كَمَا بَارَكْتَ عَلَىٰ إِبْرَاهِيمَ وَعَلَىٰ آلِ إِبْرَاهِيمَ إِنَّكَ حَمِيدٌ مَجِيدٌ", "kamaa baarakta ‘alaa Ibraahiima wa ‘alaa aali Ibraahiim, innaka hamiidum majiid", "sebagaimana kepada Ibrahim dan keluarganya; sungguh Engkau Maha Terpuji, Maha Mulia", 52)]
REPS = 2
E = dict(no=293, title="Shalawat Ibrahimiyah", sub="Shalawat terbaik yang diajarkan Nabi",
         story=[("Para sahabat bertanya kepada Nabi shallallahu ‘alaihi wa sallam:", "“Kami telah tahu cara memberi salam kepadamu."),
                ("Lalu bagaimana cara kami bershalawat kepadamu?”", "Beliau pun mengajarkan lafaz shalawat ini."),
                ("Shalawat yang dibaca dalam tasyahhud setiap shalat,", "menyandingkan Nabi Muhammad dengan Nabi Ibrahim…")],
         words=[("صَلِّ", "limpahkanlah shalawat"), ("بَارِكْ", "limpahkanlah berkah"), ("آلِ", "keluarga"),
                ("حَمِيدٌ", "Maha Terpuji"), ("مَجِيدٌ", "Maha Mulia")],
         tips=["Baca di tasyahhud akhir setiap shalat", "Perbanyak shalawat pada hari Jumat",
               "Bershalawat saat nama Nabi disebut", "Shalawat Ibrahimiyah adalah lafaz yang paling utama",
               "Satu shalawat dibalas sepuluh shalawat dari Allah", "Ajarkan lafaznya kepada keluarga"],
         msg=("Keping demi keping tersusun indah", "begitulah shalawat menghiasi hari-hari kita"),
         dalil="Ka‘b bin ‘Ujrah berkata: Kami bertanya: “Wahai Rasulullah, bagaimana bershalawat kepada kalian ahlul bait?” Beliau bersabda: “Ucapkanlah: Allaahumma shalli ‘alaa Muhammadin wa ‘alaa aali Muhammad, kamaa shallaita ‘alaa Ibraahiima wa ‘alaa aali Ibraahiim, innaka hamiidum majiid…”",
         src="HR. BUKHARI NO. 3370", says="", dsize=38,
         virt=[("Barangsiapa bershalawat kepadaku satu kali, Allah bershalawat kepadanya sepuluh kali.", "HR. MUSLIM NO. 408"),
               ("Sesungguhnya Allah dan malaikat-malaikat-Nya bershalawat untuk Nabi. Wahai orang-orang yang beriman, bershalawatlah untuknya dan ucapkanlah salam dengan penuh penghormatan.", "QS. AL-AHZAB: 56")],
         when=[("TASYAHHUD AKHIR", "Dibaca dalam setiap shalat"),
               ("HARI JUMAT", "Memperbanyak shalawat siang dan malam"),
               ("SAAT NAMA NABI DISEBUT", "Bershalawat sebagai bentuk cinta")],
         points=["Inilah lafaz shalawat yang langsung diajarkan Nabi kepada para sahabat.",
                 "Shalawat berarti memohon pujian dan kemuliaan dari Allah untuk Nabi.",
                 "Setiap shalawat kita dibalas sepuluh kali lipat oleh Allah."],
         reflect="Berapa kali hari ini aku bershalawat kepada Nabi Muhammad shallallahu ‘alaihi wa sallam?",
         panel=(22, 40, 76, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY = W / 2, 1270
GOLD = (226, 190, 110); TURQ = (40, 150, 160); LAPIS = (30, 56, 120); TERRA = (190, 100, 70)
_c = {}


def star(cx, cy, R, n=10, k=0.52, rot=0):
    pts = []
    for i in range(n * 2):
        r = R if i % 2 == 0 else R * k
        a = rot + math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def assets():
    if _c: return _c
    tiles = []
    S = 230
    for j in range(-4, 5):
        for i in range(-4, 5):
            x = CX + i * S + (j % 2) * S / 2; y = CY + j * S * 0.866
            dd = math.hypot(x - CX, y - CY)
            if dd > 720: continue
            tiles.append((dd, x, y))
    tiles.sort()
    _c["tiles"] = tiles
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.95 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    l = layer(); d = ImageDraw.Draw(l)
    reveal = clamp(P / 0.85) * 760
    for (dd, x, y) in A["tiles"]:
        q = clamp((reveal - dd) / 120)
        if q <= 0: continue
        s = 0.6 + 0.4 * ease(q)
        a = int(255 * q)
        R = 112 * s
        # segi enam latar
        hexp = [(x + R * 1.04 * math.cos(math.pi / 6 + k * math.pi / 3), y + R * 1.04 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        d.polygon(hexp, fill=LAPIS + (a,))
        # bintang sepuluh
        d.polygon(star(x, y, R * 0.9, 10, 0.62, rot=math.pi / 20), fill=TURQ + (a,))
        d.polygon(star(x, y, R * 0.55, 10, 0.7, rot=0), fill=TERRA + (a,))
        d.polygon(star(x, y, R * 0.28, 5, 0.5, rot=-math.pi / 2), fill=GOLD + (a,))
        # pita emas
        d.line(star(x, y, R * 0.9, 10, 0.62, rot=math.pi / 20) + [star(x, y, R * 0.9, 10, 0.62, rot=math.pi / 20)[0]], fill=GOLD + (a,), width=4)
        d.line(hexp + [hexp[0]], fill=GOLD + (a,), width=3)
    c.alpha_composite(l)
    # kilau berjalan
    sx = (tt * 120) % (W + 800) - 400
    sh = layer(); ds = ImageDraw.Draw(sh)
    ds.polygon([(sx, 780), (sx + 120, 780), (sx - 300, 1780), (sx - 420, 1780)], fill=(255, 240, 200, 30))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    paste(c, radial_glow(200, (255, 220, 150, 70), 1.4), CX, CY, 0.6 + 0.4 * math.sin(tt * 0.8))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    bot = vgrad(W, 200, [(0, BG + (0,)), (1, BG + (255,))])
    c.alpha_composite(bot, (0, H - 200))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2930, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "✨", PH,
    "Ya Allah, limpahkanlah shalawat kepada Muhammad dan keluarga Muhammad, sebagaimana Engkau limpahkan shalawat kepada Ibrahim dan keluarga Ibrahim; sungguh Engkau Maha Terpuji, Maha Mulia. Ya Allah, limpahkanlah keberkahan kepada Muhammad dan keluarga Muhammad, sebagaimana Engkau limpahkan keberkahan kepada Ibrahim dan keluarga Ibrahim; sungguh Engkau Maha Terpuji, Maha Mulia.",
    "Ka'b bin 'Ujrah berkata: Kami bertanya: \"Wahai Rasulullah, bagaimana bershalawat kepada kalian?\" Beliau shallallahu 'alaihi wa sallam bersabda: \"Ucapkanlah: Allaahumma shalli 'alaa Muhammadin wa 'alaa aali Muhammad, kamaa shallaita 'alaa Ibraahiima wa 'alaa aali Ibraahiim, innaka hamiidum majiid...\" (HR. Bukhari no. 3370)",
    "#shalawat #shalawatibrahimiyah #cintanabi #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 293, "Shalawat", "Ibrahimiyah", "allaahumma shalli ‘alaa Muhammad", INK, ACC, 136, 128)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
