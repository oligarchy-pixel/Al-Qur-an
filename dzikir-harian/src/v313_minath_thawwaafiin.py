"""313 · Akhlak Nabi kepada hewan: kucing tidak najis — “Innahaa laisat binajas, innahaa minath thawwaafiina ‘alaikum” (HR. Abu Dawud no. 75; Tirmidzi no. 92); pada setiap makhluk bernyawa ada pahala (HR. Bukhari no. 2363).
Gaya: cetak lino (linocut) dua warna — kucing-kucing dengan goresan pahatan kasar, wadah air, dan motif dedaunan; tinta hitam di atas kertas krem dengan aksen terakota, sedikit tekstur tinta tidak rata."""
from rich3 import *

NAME = "313_minath_thawwaafiin"
INK = (34, 30, 28); ACC = (196, 90, 56); BG = (240, 230, 210)
PH = [("إِنَّهَا لَيْسَتْ بِنَجَسٍ", "Innahaa laisat binajas", "Sesungguhnya kucing itu tidak najis", 124),
      ("إِنَّهَا مِنَ الطَّوَّافِينَ عَلَيْكُمْ", "innahaa minath thawwaafiina ‘alaikum", "ia termasuk hewan yang biasa berkeliling di sekitar kalian", 104)]
REPS = 7
E = dict(no=313, title="Kucing dan Kasih Sayang", sub="Akhlak Rasulullah kepada hewan",
         story=[("Seekor kucing datang mendekati bejana air wudhu", "milik Abu Qatadah."),
                ("Ia memiringkan bejana itu hingga kucing minum,", "lalu berwudhu dengan sisa airnya."),
                ("Ia berkata: Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "“Kucing itu tidak najis…”")],
         words=[("لَيْسَتْ", "bukanlah"), ("بِنَجَسٍ", "najis"), ("الطَّوَّافِينَ", "yang berkeliling"),
                ("عَلَيْكُمْ", "di sekitar kalian"), ("إِنَّهَا", "sesungguhnya ia")],
         tips=["Beri minum hewan yang kehausan", "Jangan menyakiti atau mengurung tanpa makan",
               "Sisihkan sisa makanan untuk hewan", "Lembut kepada hewan peliharaan",
               "Setiap makhluk bernyawa ada pahalanya", "Kasih sayang kepada hewan, rahmat dari Allah"],
         msg=("Seekor kucing minum dari bejana", "rahmat Nabi meliputi seluruh makhluk"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda tentang kucing: “Sesungguhnya ia tidak najis. Ia termasuk hewan yang biasa berkeliling di sekitar kalian.”",
         src="HR. ABU DAWUD NO. 75 · TIRMIDZI NO. 92", says="", dsize=44,
         virt=[("Seorang lelaki memberi minum anjing yang kehausan, maka Allah berterima kasih kepadanya dan mengampuninya. Pada setiap makhluk bernyawa ada pahala.", "HR. BUKHARI NO. 2363"),
               ("Seorang wanita disiksa karena seekor kucing yang ia kurung, tidak diberi makan dan tidak dilepaskan.", "HR. BUKHARI NO. 3318")],
         when=[("SETIAP HARI", "Peduli pada hewan di sekitar rumah"),
               ("SAAT MELIHAT HEWAN KEHAUSAN", "Beri minum, raih ampunan"),
               ("MEMELIHARA HEWAN", "Penuhi makan, minum, dan kebebasannya")],
         points=["Kucing tidak najis dan boleh berada di sekitar kita.",
                 "Memberi minum hewan bisa menjadi sebab ampunan.",
                 "Menyakiti hewan bisa menjadi sebab azab."],
         reflect="Hewan mana di sekitarku yang bisa kusayangi hari ini?",
         panel=(244, 236, 220, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def cat_mask(s, drink=False, seed=0):
    im = Image.new("L", (int(s * 1.4), int(s * 1.4)), 0); d = ImageDraw.Draw(im)
    c = im.width / 2; b = im.height * 0.95
    d.ellipse((c - s * 0.42, b - s * 0.62, c + s * 0.12, b), fill=255)            # pinggul
    d.polygon([(c - s * 0.25, b - s * 0.5), (c + s * 0.05, b - s * 0.9), (c + s * 0.24, b - s * 0.78), (c + s * 0.2, b)], fill=255)  # dada
    d.rectangle((c + s * 0.06, b - s * 0.4, c + s * 0.2, b), fill=255)            # kaki depan
    d.ellipse((c - s * 0.12, b - s * 0.1, c + s * 0.24, b + s * 0.02), fill=255)
    if drink:
        hx, hy = c + s * 0.36, b - s * 0.42
        d.polygon([(c + s * 0.05, b - s * 0.85), (c + s * 0.26, b - s * 0.75), (hx + s * 0.05, hy + s * 0.1), (hx - s * 0.1, hy - s * 0.12)], fill=255)
    else:
        hx, hy = c + s * 0.14, b - s * 0.98
    d.ellipse((hx - s * 0.18, hy - s * 0.16, hx + s * 0.18, hy + s * 0.16), fill=255)
    d.ellipse((hx + s * 0.06, hy - s * 0.02, hx + s * 0.24, hy + s * 0.12), fill=255)  # moncong
    ea = -0.5 if drink else 0
    for ex in (-0.12, 0.06):
        d.polygon([(hx + s * (ex - 0.04), hy - s * 0.1), (hx + s * (ex + 0.0), hy - s * 0.32), (hx + s * (ex + 0.1), hy - s * 0.12)], fill=255)
    return im, (c, b, hx, hy)


def carve(m, s, geo, seed):
    c, b, hx, hy = geo
    d = ImageDraw.Draw(m)
    rng = np.random.default_rng(seed)
    for k in range(9):
        r = s * (0.18 + k * 0.02)
        d.arc((c - s * 0.15 - r, b - s * 0.3 - r, c - s * 0.15 + r, b - s * 0.3 + r), 200 + rng.uniform(-10, 10), 250 + rng.uniform(-10, 10), fill=0, width=3)
    for k in range(5):
        y = b - s * (0.55 + k * 0.06)
        d.line([(c + s * 0.06, y), (c + s * 0.16, y + 6)], fill=0, width=3)
    d.ellipse((hx + s * 0.0, hy - s * 0.06, hx + s * 0.1, hy - s * 0.015), fill=0)
    d.ellipse((hx + s * 0.2, hy + s * 0.02, hx + s * 0.235, hy + s * 0.05), fill=0)
    for k in range(3):
        d.line([(hx + s * 0.18, hy + s * 0.06), (hx + s * 0.38, hy + s * 0.02 + k * s * 0.04)], fill=0, width=2)


def ink_tex(seed):
    n = value_noise(W, H, 6, 3, seed)
    return n


def assets():
    if _c: return _c
    n = value_noise(W, H, 10, 2, 3131)
    arr = np.array(BG)[None, None] * (0.95 + 0.06 * n[..., None])
    paper = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    # motif daun terakota di latar
    lm = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lm)
    rng = np.random.default_rng(3132)
    for k in range(20):
        x = rng.uniform(80, W - 80); y = rng.uniform(860, 1700); a = rng.uniform(0, math.pi); L = rng.uniform(50, 90)
        ux, uy = math.cos(a), math.sin(a)
        pts = [(x + ux * L * math.cos(tq) / 1 - uy * L * 0.3 * math.sin(tq), y + uy * L * math.cos(tq) + ux * L * 0.3 * math.sin(tq)) for tq in np.linspace(0, 6.28, 20)]
        d.polygon(pts, fill=255)
        d.line([(x - ux * L, y - uy * L), (x + ux * L, y + uy * L)], fill=0, width=3)
    tex = ink_tex(3133)
    la = np.array(lm).astype(np.float32) * np.clip(0.6 + 0.6 * tex, 0, 1) * 0.55
    ter = Image.new("RGBA", (W, H), ACC + (0,)); ter.putalpha(Image.fromarray(la.astype(np.uint8)))
    paper.alpha_composite(ter)
    _c["paper"] = paper
    cats = []
    for k, (s, seed) in enumerate([(420, 1), (300, 2)]):
        m, geo = cat_mask(s, k == 1, seed); carve(m, s, geo, seed)
        cats.append(m)
    _c["cats"] = cats
    _c["tex"] = ink_tex(3134)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["paper"].copy()
    d = ImageDraw.Draw(c)
    # bejana air (lino: hitam dengan goresan)
    vx, vy = 900, 1600
    tilt = 14 * ease(clamp((P - 0.2) * 3)) if not cov else 14
    vm = Image.new("L", (300, 300), 0); dv = ImageDraw.Draw(vm)
    dv.ellipse((40, 100, 260, 290), fill=255); dv.rectangle((110, 40, 190, 130), fill=255); dv.ellipse((96, 26, 204, 60), fill=255)
    dv.arc((210, 110, 290, 220), -90, 90, fill=255, width=16)
    for k in range(6): dv.arc((60 + k * 6, 130 + k * 8, 240 - k * 6, 280 - k * 4), 200, 330, fill=0, width=3)
    vm = vm.rotate(tilt, resample=Image.BICUBIC, center=(150, 290))
    blk = Image.new("RGBA", (300, 300), INK + (255,)); blk.putalpha(vm)
    c.alpha_composite(blk, (int(vx - 150), int(vy - 290)))
    # air menetes ke mangkuk kecil saat dimiringkan
    if tilt > 6:
        d = ImageDraw.Draw(c)
        for k in range(4):
            yy = vy - 230 + ((tt * 80 + k * 30) % 120)
            d.ellipse((vx - 132, yy, vx - 120, yy + 16), fill=ACC)
    d = ImageDraw.Draw(c)
    d.chord((vx - 220, vy - 60, vx - 40, vy + 10), 0, 180, fill=INK)
    d.ellipse((vx - 220, vy - 44, vx - 40, vy - 24), fill=(120, 170, 190))
    # kucing besar (kiri) dan kucing kecil yang minum
    big, small = A["cats"]
    breath = 1 + 0.008 * math.sin(tt * 1.2)
    bm = big.resize((int(big.width * breath), int(big.height * breath)))
    blk = Image.new("RGBA", bm.size, INK + (255,)); blk.putalpha(bm)
    c.alpha_composite(blk, (int(260 - bm.width / 2), int(1730 - bm.height)))
    sx = 470 + 60 * ease(clamp((P - 0.3) * 2.5)) if not cov else 530
    sm = small
    blk = Image.new("RGBA", sm.size, (60, 50, 44, 255)); blk.putalpha(sm)
    c.alpha_composite(blk, (int(sx - sm.width / 2), int(1730 - sm.height)))
    # ekor bergoyang
    d = ImageDraw.Draw(c)
    w = math.sin(tt * 1.3) * 30
    d.line([(240, 1722), (130, 1726), (70, 1700), (60 + w * 0.4, 1650 + w * 0.3)], fill=INK, width=18, joint="curve")
    # tekstur tinta tidak rata
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3130, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("drop", "paper"))


CAPTION = make_caption2(E, "🐈", PH,
    "Sesungguhnya kucing itu tidak najis; ia termasuk hewan yang biasa berkeliling di sekitar kalian.",
    "Nabi shallallahu 'alaihi wa sallam bersabda tentang kucing: \"Innahaa laisat binajas, innahaa minath thawwaafiina 'alaikum wath thawwaafaat.\" (HR. Abu Dawud no. 75; Tirmidzi no. 92)",
    "#sayanghewan #kucing #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 313, "Kucing dan", "Kasih Sayang", "innahaa minath thawwaafiina ‘alaikum", INK, ACC, 136, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
