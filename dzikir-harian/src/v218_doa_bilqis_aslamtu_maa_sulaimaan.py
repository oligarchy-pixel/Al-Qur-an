"""218 · Doa Ratu Bilqis: “Rabbi innii zhalamtu nafsii wa aslamtu ma‘a sulaimaana lillaahi rabbil ‘aalamiin” (QS. An-Naml: 44).
Gaya: lantai kaca istana dilihat dari atas — ikan-ikan berenang di bawah ubin kaca bening, pantulan pilar; riak cahaya melebar di setiap dzikir: kesadaran yang jernih."""
from common import *
from rich2 import *

NAME = "218_doa_bilqis_aslamtu_maa_sulaimaan"
INK = (232, 244, 246); ACC = (240, 206, 120); BG = (14, 60, 80)
PH = [("رَبِّ إِنِّي ظَلَمْتُ نَفْسِي", "Rabbi innii zhalamtu nafsii", "Ya Rabbku, sungguh aku telah menzalimi diriku sendiri", 104),
      ("وَأَسْلَمْتُ مَعَ سُلَيْمَانَ لِلَّهِ رَبِّ الْعَالَمِينَ", "wa aslamtu ma‘a sulaimaana lillaahi rabbil ‘aalamiin", "dan aku berserah diri bersama Sulaiman kepada Allah, Rabb seluruh alam", 76)]
REPS = 5
E = dict(no=218, title="Saat Seorang Ratu Berserah Diri", sub="Doa Bilqis di lantai kaca istana Sulaiman",
         story=[("Ratu Saba’ datang ke istana Nabi Sulaiman.", "Ia dipersilakan memasuki sebuah ruangan…"),
                ("Dikira kolam air, ia menyingkap kainnya,", "ternyata itu lantai kaca yang licin dan bening"),
                ("Ia sadar: yang tampak belum tentu hakikat.", "Ia pun mengakui kesalahannya dan berserah diri kepada Allah")],
         words=[("ظَلَمْتُ", "aku menzalimi"), ("نَفْسِي", "diriku sendiri"), ("أَسْلَمْتُ", "aku berserah diri"),
                ("مَعَ", "bersama"), ("رَبِّ الْعَالَمِينَ", "Rabb seluruh alam")],
         tips=["Mengakui salah adalah awal kemuliaan", "Kekuasaan tidak menghalangi kerendahan hati",
               "Yang tampak belum tentu hakikat", "Berserah bersama orang-orang saleh",
               "Allah Rabb seluruh alam, termasuk aku"],
         msg=("Ia tidak berkata “aku tunduk kepada Sulaiman”,", "tetapi “bersama Sulaiman, kepada Allah”"),
         dalil="Allah Ta’ala berfirman: “Dikatakan kepadanya: ‘Masuklah ke dalam istana.’ Maka tatkala dia melihat lantai istana itu, dikiranya kolam air yang besar, dan disingkapkannya kedua betisnya. Berkatalah Sulaiman: ‘Sesungguhnya ia adalah istana licin terbuat dari kaca.’ Berkatalah Bilqis: ‘Ya Rabbku, sesungguhnya aku telah berbuat zalim terhadap diriku dan aku berserah diri bersama Sulaiman kepada Allah, Rabb semesta alam.’”",
         src="QS. AN-NAML: 44", says="", dsize=34,
         virt=[("Pengakuan dosa adalah jalan taubat yang diterima.", "QS. ALI ‘IMRAN: 135"),
               ("Islam berarti berserah diri hanya kepada Allah, Rabb seluruh alam.", "QS. AL-AN‘AM: 162–163")],
         when=[("SAAT TERSADAR", "Ketika kebenaran menjadi jelas"),
               ("SETELAH BERSALAH", "Mengakui kezaliman kepada diri sendiri"),
               ("SAAT MEMPERBARUI IMAN", "Menegaskan kembali penyerahan diri kepada Allah")],
         points=["Kebesaran jiwa tampak saat mengakui kesalahan.",
                 "Hidayah bisa datang lewat perenungan yang sederhana.",
                 "Berislam berarti berserah kepada Allah, bukan kepada manusia."],
         reflect="Kesalahan apa yang selama ini sulit kuakui, padahal hatiku tahu itu salah?",
         panel=(12, 48, 64, 244), dot_y=680, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def fish_img(col, L=120):
    im = Image.new("RGBA", (L + 60, L), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((20, L * 0.3, 20 + L, L * 0.7), fill=col)
    d.polygon([(L + 10, L * 0.5), (L + 56, L * 0.28), (L + 56, L * 0.72)], fill=col)
    d.ellipse((34, L * 0.44, 44, L * 0.54), fill=(20, 30, 40))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 46, 64)), (0.5, (16, 74, 96)), (1, (10, 50, 70))])
    d = ImageDraw.Draw(bg)
    # karang & pasir di bawah kaca
    rng = np.random.default_rng(218)
    for _ in range(40):
        x, y = rng.uniform(0, W), rng.uniform(900, H); r = rng.uniform(10, 40)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(20 + int(rng.uniform(0, 20)), 90, 100))
    _c["bg"] = bg
    # kisi ubin kaca + kilau
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for x in range(0, W + 1, 180): gd.line([(x, 800), (x, H)], fill=(200, 240, 250, 70), width=3)
    for y in range(800, H + 1, 180): gd.line([(0, y), (W, y)], fill=(200, 240, 250, 70), width=3)
    for x in range(0, W, 180):
        for y in range(800, H, 180):
            gd.line([(x + 20, y + 140), (x + 60, y + 30)], fill=(255, 255, 255, 40), width=10)
    # ambang istana: lis emas + bayangan pilar
    gd.rectangle((0, 0, W, 790), fill=(10, 40, 56, 255))
    for k in range(6):
        gd.rectangle((0, 790 - k * 4, W, 794 - k * 4), fill=(10, 40, 56, 255 - k * 40))
    gd.rectangle((0, 784, W, 800), fill=(200, 166, 90, 255))
    for x in range(30, W, 110): gd.polygon([(x, 800), (x + 20, 800), (x + 10, 818)], fill=(200, 166, 90, 255))
    for x in (90, 540, W - 90):
        gd.polygon([(x - 50, 800), (x + 50, 800), (x + 120, H), (x - 120, H)], fill=(240, 220, 170, 26))
    _c["glass"] = g
    _c["fish"] = [fish_img(c) for c in ((240, 150, 80), (250, 200, 90), (236, 110, 100), (200, 220, 240))]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.7 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # kaustik cahaya
    for k in range(18):
        x = (k * 97 + 40 * math.sin(t * 0.4 + k)) % W; y = 860 + (k * 211) % 1000
        d.arc((x - 60, y - 30, x + 60, y + 30), 200, 340, fill=(120, 200, 210), width=3)
    # ikan
    for i in range(7):
        fi = A["fish"][i % 4]
        sp = 30 + 12 * (i % 3); dirn = 1 if i % 2 else -1
        x = ((t * sp * dirn + i * 230) % (W + 300)) - 150
        y = 1000 + i * 120 + 20 * math.sin(t * 0.8 + i)
        im = fi if dirn < 0 else fi.transpose(Image.FLIP_LEFT_RIGHT)
        sc = 0.7 + 0.1 * (i % 3)
        im = im.resize((int(im.width * sc), int(im.height * sc)))
        c.alpha_composite(im, (int(x), int(y)))
    c.alpha_composite(A["glass"])
    # riak cahaya per frasa
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for i, (st, en, _) in enumerate(SEQ):
        u = (t - st) / 6.0
        if 0 <= u <= 1:
            rr = 40 + 600 * ease(u)
            ld.ellipse((540 - rr, 1350 - rr * 0.55, 540 + rr, 1350 + rr * 0.55), outline=(255, 230, 160, int(200 * (1 - u))), width=5)
    c.alpha_composite(L)
    paste(c, radial_glow(200, (255, 230, 160, 120), 2), 540, 1350, 0.3 + 0.7 * P)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (500, 2500, 0.006), 2181)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 2182 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2200)
    return finish(x, s, SEQ, rv=(2.0, 0.28))


CAPTION = make_caption2(E, "🐟", PH,
    "Ya Rabbku, sungguh aku telah menzalimi diriku sendiri, dan aku berserah diri bersama Sulaiman kepada Allah, Rabb seluruh alam.",
    "Allah Ta'ala berfirman: \"Dikatakan kepadanya: 'Masuklah ke dalam istana.' Maka tatkala dia melihat lantai istana itu, dikiranya kolam air yang besar, dan disingkapkannya kedua betisnya. Berkatalah Sulaiman: 'Sesungguhnya ia adalah istana licin terbuat dari kaca.' Berkatalah Bilqis: 'Ya Rabbku, sesungguhnya aku telah berbuat zalim terhadap diriku dan aku berserah diri bersama Sulaiman kepada Allah, Rabb semesta alam.'\" (QS. An-Naml: 44)",
    "#ratubilqis #nabisulaiman #taubat #doaquran #kisahalquran")


def cover(im):
    std_cover(im, BG, 218, "Saat Seorang Ratu", "Berserah Diri", "rabbi innii zhalamtu nafsii", INK, ACC, 112, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
