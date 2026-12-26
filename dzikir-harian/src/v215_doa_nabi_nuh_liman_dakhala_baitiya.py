"""215 · Doa Nabi Nuh ‘alaihissalam: “Rabbighfir lii wa liwaalidayya wa liman dakhala baitiya mu-minan wa lil mu-miniina wal mu-minaat” (QS. Nuh: 28).
Gaya: lembah malam berhujan rintik — lingkaran doa yang melebar dari satu rumah: aku → orang tua → penghuni rumah → seluruh kaum beriman; ribuan jendela di perbukitan menyala bergelombang."""
from common import *
from rich2 import *

NAME = "215_doa_nabi_nuh_liman_dakhala_baitiya"
INK = (236, 236, 228); ACC = (246, 200, 110); BG = (16, 22, 36)
PH = [("رَبِّ اغْفِرْ لِي وَلِوَالِدَيَّ", "Rabbighfir lii wa liwaalidayya", "Ya Rabbku, ampunilah aku dan kedua orang tuaku", 100),
      ("وَلِمَنْ دَخَلَ بَيْتِيَ مُؤْمِنًا وَلِلْمُؤْمِنِينَ وَالْمُؤْمِنَاتِ", "wa liman dakhala baitiya mu-minan wa lil mu-miniina wal mu-minaat", "dan orang yang masuk ke rumahku dengan beriman, serta semua mukmin laki-laki dan perempuan", 64)]
REPS = 5
E = dict(no=215, title="Lingkaran Doa yang Terus Melebar", sub="Doa Nabi Nuh setelah 950 tahun berdakwah",
         story=[("Nabi Nuh berdakwah 950 tahun, siang dan malam,", "namun hanya sedikit yang beriman…"),
                ("Di penghujung perjuangannya, ia berdoa", "bukan hanya untuk dirinya sendiri"),
                ("Ia mendoakan orang tuanya, penghuni rumahnya,", "dan seluruh orang beriman hingga akhir zaman")],
         words=[("اغْفِرْ", "ampunilah"), ("لِوَالِدَيَّ", "kedua orang tuaku"), ("دَخَلَ", "masuk"),
                ("بَيْتِيَ", "rumahku"), ("مُؤْمِنًا", "dalam keadaan beriman"), ("الْمُؤْمِنَاتِ", "mukmin perempuan")],
         tips=["Mulai dari diri sendiri", "Lalu ayah dan ibu, hidup atau telah tiada",
               "Lalu keluarga dan tamu yang beriman", "Lalu seluruh kaum beriman di bumi",
               "Setiap mukmin yang kudoakan menjadi kebaikan untukku"],
         msg=("Doa yang luas", "mencerminkan hati yang luas"),
         dalil="Allah Ta’ala berfirman: “Ya Rabbku, ampunilah aku, ibu bapakku, dan siapa pun yang memasuki rumahku dengan beriman, dan semua orang yang beriman laki-laki dan perempuan.”\n\n“Barangsiapa memohonkan ampun untuk kaum mukminin dan mukminat, Allah tuliskan baginya satu kebaikan untuk setiap mukmin dan mukminat.”",
         src="QS. NUH: 28 · HR. THABRANI (HASAN)", says="", dsize=40,
         virt=[("Satu kebaikan untuk setiap mukmin dan mukminat yang dimohonkan ampun.", "HR. THABRANI · HASAN"),
               ("Doa para nabi selalu mencakup orang tua dan kaum beriman.", "QS. IBRAHIM: 41")],
         when=[("SETELAH SHALAT", "Dalam doa penutup shalat"),
               ("SAAT SUJUD", "Waktu terdekat dengan Allah"),
               ("SETIAP HARI", "Agar orang tua mendapat aliran doa yang tak putus")],
         points=["Doa untuk orang tua adalah bakti yang tak pernah berhenti.",
                 "Rumah yang beriman menjadi tempat turunnya rahmat.",
                 "Mendoakan seluruh mukmin memperluas hati dan pahala."],
         reflect="Kapan terakhir kali aku mendoakan seluruh kaum mukminin, bukan hanya diriku?",
         panel=(14, 20, 34, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
HX, HY = 540, 1330

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (14, 18, 32)), (0.5, (22, 30, 50)), (1, (12, 16, 26))])
    d = ImageDraw.Draw(bg)
    rng = np.random.default_rng(215)
    hills = [(1050, (24, 32, 46)), (1180, (20, 28, 40)), (1350, (18, 24, 36)), (1520, (14, 20, 30))]
    for k, (y, col) in enumerate(hills):
        d.polygon([(0, H)] + [(x, y + 50 * math.sin(x / (150 + 30 * k) + k * 1.7)) for x in range(0, W + 1, 20)] + [(W, H)], fill=col)
    lights = []
    for _ in range(420):
        x = rng.uniform(20, W - 20); y = rng.uniform(1080, 1820)
        dist = math.hypot((x - HX) / 1.0, (y - HY) * 1.8)
        lights.append((dist, x, y, rng.uniform(2, 4.5)))
    lights.sort()
    _c["lights"] = lights
    # rumah utama
    d.polygon([(HX - 90, HY - 30), (HX, HY - 110), (HX + 90, HY - 30)], fill=(60, 44, 40))
    d.rectangle((HX - 74, HY - 30, HX + 74, HY + 70), fill=(80, 60, 52))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # jendela rumah utama: aku (1) + orang tua (2)
    stage = 4 * P
    wins = [(HX - 50, HY), (HX, HY), (HX + 50, HY)]
    for i, (x, y) in enumerate(wins):
        on = clamp(stage * 3 - i)
        d.rectangle((x - 14, y - 16, x + 14, y + 16), fill=mix((40, 36, 40), (255, 214, 130), on))
        if on > 0: paste(c, radial_glow(40, (255, 214, 130, 120), 2), x, y, on)
    # cahaya-cahaya rumah lain menyala berdasarkan jarak
    lights = A["lights"]; maxd = lights[-1][0]
    reach = maxd * clamp((P - 0.15) / 0.8)
    for dist, x, y, r in lights:
        if dist > reach: break
        q = clamp((reach - dist) / 80)
        al = int(255 * q)
        d.rectangle((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=(255, 210, 130, al))
    # gelombang cincin doa
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for k in range(3):
        ph = ((t * 0.25 + k / 3) % 1)
        rr = 60 + ph * 700
        ld.ellipse((HX - rr, HY - rr / 1.8, HX + rr, HY + rr / 1.8), outline=(255, 220, 150, int(110 * (1 - ph) * (0.3 + 0.7 * P))), width=3)
    c.alpha_composite(L)
    # hujan rintik
    for i in range(26):
        x = (i * 83 + t * 20) % W; y = (i * 131 + t * 260) % (H - 900) + 900
        d.line([(x, y), (x - 3, y + 26)], fill=(150, 170, 200), width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.010, (1500, 7000, 0.010), 2151)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 2152 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2170)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🏡", PH,
    "Ya Rabbku, ampunilah aku, kedua orang tuaku, dan orang yang masuk ke rumahku dengan beriman, serta semua orang beriman laki-laki dan perempuan.",
    "Allah Ta'ala berfirman: \"Ya Rabbku, ampunilah aku, ibu bapakku, dan siapa pun yang memasuki rumahku dengan beriman, dan semua orang yang beriman laki-laki dan perempuan.\" (QS. Nuh: 28)",
    "#doanabinuh #doaorangtua #doauntukmukmin #doaquran #birrulwalidain")


def cover(im):
    std_cover(im, BG, 215, "Lingkaran Doa", "yang Terus Melebar", "rabbighfir lii wa liwaalidayya", INK, ACC, 120, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
