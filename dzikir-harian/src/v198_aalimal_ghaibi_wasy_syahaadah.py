"""198 · “Allaahumma ‘aalimal ghaibi wasy syahaadah” — dzikir pagi, petang & sebelum tidur yang diajarkan kepada Abu Bakar (HR. Abu Dawud no. 5067, Tirmidzi no. 3392).
Gaya: penampang gunung es — puncak kecil yang tampak di atas air (asy-syahaadah) dan bagian raksasa yang tersembunyi di bawah laut (al-ghaib); berkas cahaya menyapu sisi gaib seiring dzikir."""
from common import *
from rich2 import *

NAME = "198_aalimal_ghaibi_wasy_syahaadah"
INK = (30, 44, 66); ACC = (30, 120, 160); BG = (226, 236, 242)
PH = [("اللَّهُمَّ عَالِمَ الْغَيْبِ وَالشَّهَادَةِ، فَاطِرَ السَّمَاوَاتِ وَالْأَرْضِ", "Allaahumma ‘aalimal ghaibi wasy syahaadah, faathiras samaawaati wal ardh", "Ya Allah, Yang Maha Mengetahui yang gaib dan yang nyata, Pencipta langit dan bumi", 58),
      ("رَبَّ كُلِّ شَيْءٍ وَمَلِيكَهُ، أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا أَنْتَ", "Rabba kulli syai-in wa maliikah, asyhadu an laa ilaaha illaa anta", "Rabb dan Penguasa segala sesuatu, aku bersaksi tiada sesembahan yang benar selain Engkau", 62),
      ("أَعُوذُ بِكَ مِنْ شَرِّ نَفْسِي، وَمِنْ شَرِّ الشَّيْطَانِ وَشِرْكِهِ", "a‘uudzu bika min syarri nafsii, wa min syarrisy syaithaani wa syirkih", "aku berlindung kepada-Mu dari keburukan diriku, dan dari keburukan setan serta ajakannya kepada syirik", 62)]
REPS = 2
E = dict(no=198, title="Yang Mengetahui yang Tampak dan Tersembunyi", sub="Dzikir pagi, petang, dan sebelum tidur",
         story=[("Abu Bakar Ash-Shiddiq datang kepada Rasulullah:", "“Ajarkan aku sesuatu untuk kuucapkan pagi dan petang.”"),
                ("Beliau mengajarkan doa yang dimulai", "dengan mengenal ilmu Allah yang meliputi segalanya"),
                ("Yang kita lihat hanyalah puncak kecil,", "yang tersembunyi jauh lebih besar — dan Allah mengetahui semuanya")],
         words=[("عَالِمَ", "Yang Maha Mengetahui"), ("الْغَيْبِ", "yang gaib"), ("الشَّهَادَةِ", "yang tampak"),
                ("فَاطِرَ", "Pencipta (dari tiada)"), ("مَلِيكَهُ", "Penguasanya"), ("شِرْكِهِ", "ajakan syiriknya")],
         tips=["Allah tahu isi hatiku yang tak pernah kuceritakan", "Hanya kepada-Nya aku bersaksi dan bergantung",
               "Musuh terdekat sering kali adalah diriku sendiri"],
         msg=("Yang tampak hanya puncaknya,", "Allah mengetahui seluruhnya"),
         dalil="Abu Bakar berkata: “Wahai Rasulullah, perintahkan aku dengan sesuatu yang aku ucapkan ketika pagi dan petang.” Beliau bersabda: “Ucapkanlah: ‘Allaahumma ‘aalimal ghaibi wasy syahaadah…’ Ucapkanlah ketika pagi, ketika petang, dan ketika engkau hendak tidur.”",
         src="HR. ABU DAWUD NO. 5067 · TIRMIDZI NO. 3392", says="", dsize=40,
         virt=[("Diajarkan Nabi kepada manusia terbaik setelah para nabi: Abu Bakar Ash-Shiddiq.", "HR. ABU DAWUD NO. 5067"),
               ("Benteng dari dua sumber keburukan: hawa nafsu dan bisikan setan.", "SYARAH HADITS")],
         when=[("PAGI", "Setelah shalat Subuh hingga terbit matahari"),
               ("PETANG", "Setelah Ashar hingga terbenam matahari"),
               ("SEBELUM TIDUR", "Saat merebahkan diri di tempat tidur")],
         how="Cukup sekali setiap waktu, dengan menghadirkan makna",
         points=["Merasa diawasi Allah dalam sepi maupun ramai.",
                 "Waspada terhadap keburukan diri, bukan hanya orang lain.",
                 "Memperbarui tauhid tiga kali sehari: pagi, petang, dan malam."],
         reflect="Seandainya isi hatiku terlihat semua orang, masihkah aku nyaman?",
         panel=(236, 244, 248, 248), dot_y=720, tip_y=1730, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
WL = 1010

_c = {}
def assets():
    if _c: return _c
    sky = vgrad(W, WL, [(0, (220, 232, 240)), (1, (246, 236, 222))])
    sea = vgrad(W, H - WL, [(0, (60, 130, 170)), (0.5, (24, 70, 110)), (1, (10, 30, 60))])
    bg = Image.new("RGBA", (W, H)); bg.paste(sky, (0, 0)); bg.paste(sea, (0, WL))
    _c["bg"] = bg
    ice = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ice)
    top = [(380, WL), (430, 920), (480, 900), (520, 840), (560, 870), (610, 905), (680, WL)]
    d.polygon(top, fill=(248, 252, 255)); d.polygon([(520, 840), (560, 870), (610, 905), (680, WL), (560, WL)], fill=(206, 226, 240))
    under = [(380, WL), (250, 1150), (170, 1360), (210, 1560), (360, 1720), (560, 1760), (760, 1700), (900, 1520), (920, 1300), (830, 1110), (680, WL)]
    d.polygon(under, fill=(150, 200, 230, 150))
    d.polygon([(560, WL), (680, WL), (830, 1110), (920, 1300), (900, 1520), (760, 1700), (560, 1760)], fill=(110, 170, 210, 150))
    _c["ice"] = ice
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(under, fill=255)
    _c["umask"] = np.asarray(m, np.float32) / 255
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    bob = 0 if cov else 6 * math.sin(t * 0.7)
    d = ImageDraw.Draw(c)
    # sinar dari permukaan
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    for i in range(6):
        x = 100 + i * 180 + 40 * math.sin(t * 0.3 + i)
        ld.polygon([(x, WL), (x + 60, WL), (x + 160, H), (x + 20, H)], fill=(200, 230, 255, 22))
    c.alpha_composite(L)
    ice = A["ice"]
    c.alpha_composite(ice.transform(ice.size, Image.AFFINE, (1, 0, 0, 0, 1, -bob)))
    # sapuan cahaya ilmu: kilau di sisi gaib
    k = 1.0 if cov else P
    if k > 0:
        yy = np.arange(H)[:, None]
        band = np.clip(1 - np.abs(yy - (WL + (1780 - WL) * ((t * 0.08) % 1))) / 140, 0, 1)
        g = A["umask"] * (0.25 * k + 0.35 * band * k)
        arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (220, 245, 255); arr[..., 3] = (g * 160).astype(np.uint8)
        c.alpha_composite(Image.fromarray(arr))
    # gelembung
    rng = np.random.default_rng(198)
    for i in range(18):
        x0 = rng.uniform(80, 1000); sp = rng.uniform(30, 70); ph = rng.uniform(0, 900)
        y = H - ((t * sp + ph) % (H - WL - 40)); r = rng.uniform(3, 8)
        d.ellipse((x0 - r, y - r, x0 + r, y + r), outline=(220, 240, 255, 140), width=2)
    # garis air bergelombang
    d.line([(x, WL + 4 * math.sin(x / 50 + t * 1.5)) for x in range(0, W + 1, 12)], fill=(240, 250, 255), width=4)
    if not cov and T["SEQ0"] < t < T["T1"]:
        a = clamp((t - T["SEQ0"]) / 1)
        paste(c, text_img("YANG TAMPAK · asy-syahaadah", "sans", 24, INK, weight=700, track=3), 760, 880, a)
        paste(c, text_img("YANG GAIB · al-ghaib", "sans", 24, (220, 240, 255), weight=700, track=3), 540, 1300, a * (0.4 + 0.6 * P))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (220, 0.08)), 0.011, (150, 900, 0.010), 1981)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 1982 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2000)
    return finish(x, s, SEQ, rv=(2.0, 0.28))


CAPTION = make_caption2(E, "🧊", PH,
    "Ya Allah, Yang Maha Mengetahui yang gaib dan yang nyata, Pencipta langit dan bumi, Rabb dan Penguasa segala sesuatu. Aku bersaksi bahwa tiada sesembahan yang benar selain Engkau. Aku berlindung kepada-Mu dari keburukan diriku dan dari keburukan setan serta ajakannya kepada syirik.",
    "Abu Bakar berkata: \"Wahai Rasulullah, perintahkan aku dengan sesuatu yang aku ucapkan ketika pagi dan petang.\" Beliau bersabda: \"Ucapkanlah: Allaahumma 'aalimal ghaibi wasy syahaadah... Ucapkanlah ketika pagi, petang, dan ketika engkau hendak tidur.\" (HR. Abu Dawud no. 5067, Tirmidzi no. 3392)",
    "#dzikirpagipetang #doasebelumtidur #abubakar #tauhid #almatsurat")


def cover(im):
    std_cover(im, BG, 198, "Yang Tampak", "& Yang Tersembunyi", "allaahumma ‘aalimal ghaibi wasy syahaadah", INK, ACC, 116, 100)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
