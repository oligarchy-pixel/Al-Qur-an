"""265 · Doa penghilang sedih dan gelisah: “Allaahumma innii ‘abduka ibnu ‘abdika ibnu amatik, naashiyatii biyadik … an taj‘alal qur-aana rabii‘a qalbii, wa nuura shadrii, wa jalaa-a huznii, wa dzahaaba hammii” (HR. Ahmad no. 3712 — dari Ibnu Mas‘ud; dishahihkan Al-Albani · potongan).
Gaya: herbarium bunga kering (pressed flowers) di atas kertas katun krem — kelopak dan daun pipih bermunculan satu per satu membentuk karangan musim semi, selotip kertas dan label tulisan tangan; Al-Qur’an sebagai musim semi hati."""
from rich3 import *

NAME = "265_rabiia_qalbii"
INK = (60, 50, 44); ACC = (176, 84, 96); BG = (244, 238, 226)
PH = [("اللَّهُمَّ إِنِّي عَبْدُكَ ابْنُ عَبْدِكَ ابْنُ أَمَتِكَ", "Allaahumma innii ‘abduka ibnu ‘abdika ibnu amatik", "Ya Allah, aku hamba-Mu, anak hamba laki-laki-Mu, anak hamba perempuan-Mu", 86),
      ("نَاصِيَتِي بِيَدِكَ مَاضٍ فِيَّ حُكْمُكَ عَدْلٌ فِيَّ قَضَاؤُكَ", "naashiyatii biyadik, maadhin fiyya hukmuk, ‘adlun fiyya qadhaa-uk", "ubun-ubunku di tangan-Mu, hukum-Mu berlaku padaku, adil ketetapan-Mu padaku", 56),
      ("أَنْ تَجْعَلَ الْقُرْآنَ رَبِيعَ قَلْبِي وَنُورَ صَدْرِي", "an taj‘alal qur-aana rabii‘a qalbii wa nuura shadrii", "jadikanlah Al-Qur’an musim semi hatiku dan cahaya dadaku", 76),
      ("وَجِلَاءَ حُزْنِي وَذَهَابَ هَمِّي", "wa jalaa-a huznii wa dzahaaba hammii", "penghapus kesedihanku dan penghilang kegelisahanku", 96)]
REPS = 3
E = dict(no=265, title="Al-Qur’an, Musim Semi Hatiku", sub="Doa penghilang sedih dan gelisah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "“Tidaklah seseorang ditimpa kegelisahan dan kesedihan, lalu ia berdoa…"),
                ("“…dengan doa ini, melainkan Allah hilangkan kegelisahannya", "dan Allah gantikan kesedihannya dengan kegembiraan.”"),
                ("Para sahabat bertanya: “Apakah kami harus mempelajarinya?”", "Beliau menjawab: “Ya, sepatutnya bagi yang mendengarnya untuk mempelajarinya.”")],
         words=[("نَاصِيَتِي", "ubun-ubunku"), ("حُكْمُكَ", "hukum-Mu"), ("قَضَاؤُكَ", "ketetapan-Mu"),
                ("رَبِيعَ", "musim semi"), ("جِلَاءَ", "penghapus, penyingkap"), ("هَمِّي", "kegelisahanku")],
         tips=["Hafalkan doa ini, Rasulullah menganjurkannya", "Bacalah Al-Qur’an saat hati sempit",
               "Akui kelemahan diri di hadapan Allah", "Ridha dengan ketetapan-Nya",
               "Sedih boleh, putus asa jangan", "Tadabbur satu ayat setiap hari", "Ganti gelisah dengan tilawah"],
         msg=("Setelah musim dingin yang panjang,", "Al-Qur’an menumbuhkan bunga di hati"),
         dalil="Dari ‘Abdullah bin Mas‘ud radhiyallahu ‘anhu, Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Tidaklah seseorang ditimpa kegelisahan dan kesedihan lalu ia mengucapkan: Allaahumma innii ‘abduka … an taj‘alal qur-aana rabii‘a qalbii, wa nuura shadrii, wa jalaa-a huznii, wa dzahaaba hammii — melainkan Allah menghilangkan kegelisahan dan kesedihannya, dan menggantinya dengan kegembiraan.”",
         src="HR. AHMAD NO. 3712", says="", dsize=36,
         virt=[("Ingatlah, hanya dengan mengingat Allah hati menjadi tenteram.", "QS. AR-RA‘D: 28"),
               ("Dan Kami turunkan dari Al-Qur’an sesuatu yang menjadi penawar dan rahmat bagi orang-orang yang beriman.", "QS. AL-ISRA: 82")],
         when=[("SAAT SEDIH", "Kesedihan atas apa yang telah terjadi"),
               ("SAAT GELISAH", "Kecemasan akan masa depan"),
               ("SEBELUM TILAWAH", "Memohon Al-Qur’an menghidupkan hati")],
         points=["Doa ini dibuka dengan pengakuan penghambaan yang total.",
                 "Ridha terhadap takdir adalah jalan menuju ketenangan.",
                 "Al-Qur’an diminta menjadi musim semi: menghidupkan hati yang layu."],
         reflect="Kapan terakhir kali Al-Qur’an benar-benar menyentuh hatiku dan menghapus sedihku?",
         panel=(246, 240, 230, 246), dot_y=730, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.2) for p in PH] * REPS, 0.85, 2, 3, 3)
DUR = T["DUR"]
rng = np.random.default_rng(2651)
SPEC = []
for k in range(22):
    a = rng.uniform(-math.pi * 0.95, -math.pi * 0.05)
    r = rng.uniform(120, 470)
    SPEC.append((W / 2 + math.cos(a) * r * 0.95, 1640 + math.sin(a) * r * 1.5, rng.integers(0, 4), rng.uniform(0, math.tau), rng.uniform(0.8, 1.25)))
SPEC.sort(key=lambda s: -s[1])
_c = {}


def flower(kind, s):
    im = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = cy = 100
    if kind == 0:  # bunga 5 kelopak merah muda
        for k in range(5):
            a = k * math.tau / 5
            d.ellipse((cx + math.cos(a) * 34 - 26, cy + math.sin(a) * 34 - 26, cx + math.cos(a) * 34 + 26, cy + math.sin(a) * 34 + 26), fill=(222, 140, 150, 220))
        d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=(236, 190, 90, 255))
    elif kind == 1:  # daun pakis
        d.line([(cx, 190), (cx, 20)], fill=(110, 140, 90, 255), width=4)
        for j in range(8):
            y = 170 - j * 19; L = 50 - j * 4
            d.ellipse((cx - L, y - 8, cx, y + 8), fill=(126, 160, 100, 230)); d.ellipse((cx, y - 8, cx + L, y + 8), fill=(126, 160, 100, 230))
    elif kind == 2:  # lavender
        d.line([(cx, 190), (cx, 30)], fill=(110, 130, 90, 255), width=4)
        for j in range(9):
            y = 40 + j * 12
            d.ellipse((cx - 12, y - 7, cx - 1, y + 7), fill=(150, 120, 190, 230)); d.ellipse((cx + 1, y - 7, cx + 12, y + 7), fill=(150, 120, 190, 230))
    else:  # aster kuning
        for k in range(12):
            a = k * math.tau / 12
            d.polygon([(cx, cy), (cx + math.cos(a - 0.15) * 60, cy + math.sin(a - 0.15) * 60), (cx + math.cos(a + 0.15) * 60, cy + math.sin(a + 0.15) * 60)], fill=(240, 200, 90, 220))
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(170, 100, 60, 255))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 2652)
    arr = np.array(BG)[None, None] * (0.95 + 0.06 * n[..., None])
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((90, 800, W - 90, 1740), outline=(210, 196, 176), width=3)
    lab = Image.new("RGBA", (330, 90), (250, 246, 236, 255)); dl = ImageDraw.Draw(lab)
    dl.rectangle((0, 0, 329, 89), outline=(180, 160, 140), width=2)
    im = text_img("Rabii‘ul Qalb · No. 265", "hand", 34, INK + (255,)); lab.alpha_composite(im, ((330 - im.width) // 2, (90 - im.height) // 2))
    bg.alpha_composite(lab, (W - 90 - 360, 1630))
    _c["bg"] = bg
    _c["fl"] = [flower(k, 1) for k in range(4)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    sh = layer()
    N = len(SPEC)
    for k, (x, y, kind, rot, sc) in enumerate(SPEC):
        q = clamp(P * N * 1.1 - k)
        if q <= 0: continue
        im = A["fl"][kind].rotate(math.degrees(rot), resample=Image.BICUBIC)
        paste(c, im, x, y, ease(q), sc * (0.6 + 0.4 * ease(q)))
    # selotip kertas pada beberapa tangkai
    d = ImageDraw.Draw(c)
    for k in range(0, int(P * N * 1.1), 5):
        x, y = SPEC[k][0], SPEC[k][1]
        tp = layer(); dt = ImageDraw.Draw(tp)
        dt.polygon([(x - 40, y + 50), (x + 40, y + 40), (x + 42, y + 62), (x - 38, y + 72)], fill=(240, 226, 190, 170))
        c.alpha_composite(tp)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2650, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), ("paper", "sparkle"))


CAPTION = make_caption2(E, "🌸", PH,
    "Ya Allah, aku hamba-Mu, anak hamba laki-laki-Mu, anak hamba perempuan-Mu. Ubun-ubunku di tangan-Mu, hukum-Mu berlaku padaku, adil ketetapan-Mu padaku... jadikanlah Al-Qur'an musim semi hatiku, cahaya dadaku, penghapus kesedihanku, dan penghilang kegelisahanku.",
    "Dari 'Abdullah bin Mas'ud radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Tidaklah seseorang ditimpa kegelisahan dan kesedihan lalu ia mengucapkan doa ini, melainkan Allah menghilangkan kegelisahan dan kesedihannya, dan menggantinya dengan kegembiraan.\" (HR. Ahmad no. 3712; dishahihkan Al-Albani)",
    "#doasedih #alquran #ketenangan #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 265, "Musim Semi", "Hatiku", "an taj‘alal qur-aana rabii‘a qalbii", INK, ACC, 150, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
