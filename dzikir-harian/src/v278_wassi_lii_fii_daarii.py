"""278 · “Allaahummaghfir lii dzanbii, wa wassi‘ lii fii daarii, wa baarik lii fii rizqii” (HR. Tirmidzi no. 3500).
Gaya: maket rumah kayu balsa di atas alas potong hijau bergaris — rumah mungil bertambah ruang demi ruang, halaman dan pohon tumbuh, lampu jendela menyala."""
from rich3 import *

NAME = "278_wassi_lii_fii_daarii"
INK = (240, 246, 238); ACC = (240, 200, 120); BG = (36, 72, 60)
PH = [("اللَّهُمَّ اغْفِرْ لِي ذَنْبِي", "Allaahummaghfir lii dzanbii", "Ya Allah, ampunilah dosaku", 108),
      ("وَوَسِّعْ لِي فِي دَارِي", "wa wassi‘ lii fii daarii", "lapangkanlah untukku rumahku", 108),
      ("وَبَارِكْ لِي فِي رِزْقِي", "wa baarik lii fii rizqii", "dan berkahilah untukku rezekiku", 108)]
REPS = 4
E = dict(no=278, title="Ampunan, Rumah Lapang, Rezeki Berkah", sub="Tiga permintaan dalam satu doa",
         story=[("Seorang sahabat mendekati Nabi shallallahu ‘alaihi wa sallam", "ketika beliau berwudhu, dan mendengar beliau berdoa."),
                ("Beliau memohon ampunan, rumah yang lapang,", "dan keberkahan dalam rezeki."),
                ("Sahabat bertanya tentang doa itu. Beliau menjawab:", "“Apakah ada yang tertinggal dari kebaikan?”")],
         words=[("اغْفِرْ", "ampunilah"), ("ذَنْبِي", "dosaku"), ("وَسِّعْ", "lapangkanlah"),
                ("دَارِي", "rumahku"), ("بَارِكْ", "berkahilah")],
         tips=["Awali permintaan dunia dengan memohon ampunan", "Rumah lapang adalah nikmat, bukan sekadar luas",
               "Berkah lebih penting daripada banyak", "Hiasi rumah dengan dzikir dan shalat sunnah",
               "Syukuri rumah yang ada sambil berdoa", "Rezeki halal adalah pintu keberkahan"],
         msg=("Ruang demi ruang dilapangkan", "dosa diampuni, rezeki diberkahi"),
         dalil="Nabi shallallahu ‘alaihi wa sallam berdoa: “Ya Allah, ampunilah dosaku, lapangkanlah untukku rumahku, dan berkahilah untukku rezekiku.” Lalu beliau bersabda: “Apakah engkau melihat ada sesuatu yang tertinggal?”",
         src="HR. TIRMIDZI NO. 3500", says="", dsize=44,
         virt=[("Empat hal termasuk kebahagiaan: istri shalihah, tempat tinggal yang luas, tetangga yang shalih, dan kendaraan yang nyaman.", "HR. IBNU HIBBAN NO. 4032"),
               ("Mohonlah ampunan kepada Rabbmu… niscaya Dia mengirimkan hujan lebat dan membanyakkan harta dan anak-anakmu.", "QS. NUH: 10–12")],
         when=[("SETELAH BERWUDHU", "Saat Nabi membacanya dalam riwayat ini"),
               ("SAAT RUMAH TERASA SEMPIT", "Memohon kelapangan dari Allah"),
               ("SAAT MENCARI NAFKAH", "Memohon berkah, bukan sekadar banyak")],
         points=["Doa ini menghimpun kebaikan akhirat (ampunan) dan dunia (rumah & rezeki).",
                 "Kelapangan rumah bisa berupa luasnya bangunan atau lapangnya hati penghuninya.",
                 "Rezeki yang diberkahi mencukupi, menenangkan, dan membawa kepada ketaatan."],
         reflect="Apakah rumahku sudah lapang karena dzikir, meski bangunannya sederhana?",
         panel=(30, 62, 52, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
OX, OY = W / 2 + 30, 1230
U = 70
BALSA = (232, 206, 160); BALSA2 = (206, 176, 128); BALSA3 = (180, 148, 104)
# (x, y, panjang, lebar, tinggi) dalam satuan grid isometrik
BOXES = [(0, 0, 4, 3, 3), (4, 0, 3, 3, 2), (-3, 0, 3, 3, 2), (0, 3, 4, 2, 2), (0, 0, 4, 3, 5)]
_c = {}


def iso(x, y, z):
    return OX + (x - y) * U * 0.87, OY + (x + y) * U * 0.5 - z * U


def box(d, x, y, l, w, h, q, win_on):
    hh = h * q
    A = iso(x, y, 0); B = iso(x + l, y, 0); C = iso(x + l, y + w, 0); D = iso(x, y + w, 0)
    A2 = iso(x, y, hh); B2 = iso(x + l, y, hh); C2 = iso(x + l, y + w, hh); D2 = iso(x, y + w, hh)
    d.polygon([D, C, C2, D2], fill=BALSA2, outline=BALSA3)
    d.polygon([B, C, C2, B2], fill=BALSA3, outline=(150, 120, 80))
    d.polygon([A2, B2, C2, D2], fill=BALSA, outline=BALSA3)
    if q > 0.8:
        for k in range(int(l)):
            z1, z2 = hh * 0.3, hh * 0.72
            p = [iso(x + k + 0.3, y + w, z1), iso(x + k + 0.7, y + w, z1), iso(x + k + 0.7, y + w, z2), iso(x + k + 0.3, y + w, z2)]
            d.polygon(p, fill=(255, 214, 130) if win_on else (120, 96, 70), outline=BALSA3)


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    # alas potong (cutting mat) hijau bergaris
    for k in range(-14, 15):
        a = iso(k, -8, 0); b = iso(k, 10, 0)
        d.line([a, b], fill=(60, 110, 92), width=1 if k % 5 else 3)
        a = iso(-8, k, 0); b = iso(10, k, 0)
        d.line([a, b], fill=(60, 110, 92), width=1 if k % 5 else 3)
    g = ease(P)
    layout = [(0, 0, 4, 3, 3, 0.0), (4, 0, 3, 3, 2, 0.25), (-3, 0, 3, 3, 2, 0.45), (0, 3, 4, 2, 1.5, 0.65)]
    for (x, y, l, w, h, st) in sorted(layout, key=lambda b: b[0] + b[1]):
        q = clamp((P - st) / 0.18) if st > 0 else clamp(P * 8)
        if q <= 0: continue
        box(d, x, y, l, w, h, ease(q), P > 0.8)
    # atap pelana di bangunan utama
    if P > 0.05:
        q = clamp((P - 0.05) * 6)
        a = iso(0, 0, 3); b = iso(4, 0, 3); cc = iso(4, 3, 3); dd = iso(0, 3, 3)
        ra = iso(0, 1.5, 3 + 1.6 * q); rb = iso(4, 1.5, 3 + 1.6 * q)
        d.polygon([dd, cc, rb, ra], fill=(200, 110, 80), outline=(150, 80, 60))
        d.polygon([b, cc, rb], fill=(170, 90, 66))
    # pohon-pohon halaman
    trees = [(-3, 4), (7, 3.5), (6, -2), (-2, 6), (3, 6)]
    for k, (x, y) in enumerate(trees):
        q = clamp((P - 0.5 - k * 0.07) * 6)
        if q <= 0: continue
        bx, by = iso(x, y, 0)
        d.line([(bx, by), (bx, by - 50 * q)], fill=(150, 110, 70), width=6)
        r = 30 * q
        d.ellipse((bx - r, by - 50 * q - r * 1.6, bx + r, by - 50 * q + r * 0.4), fill=(110, 170, 110), outline=(80, 130, 80))
    if P > 0.8:
        paste(c, radial_glow(300, (255, 220, 150, 70), 1.5), OX, OY - 120, clamp((P - 0.8) * 5) * (0.8 + 0.2 * math.sin(tt)))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2780, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("tick", "thump"))


CAPTION = make_caption2(E, "🏡", PH,
    "Ya Allah, ampunilah dosaku, lapangkanlah untukku rumahku, dan berkahilah untukku rezekiku.",
    "Nabi shallallahu 'alaihi wa sallam berdoa: \"Allaahummaghfir lii dzanbii, wa wassi' lii fii daarii, wa baarik lii fii rizqii.\" (HR. Tirmidzi no. 3500)",
    "#doarumah #rezekiberkah #ampunan #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 278, "Rumah Lapang,", "Rezeki Berkah", "wa wassi‘ lii fii daarii", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
