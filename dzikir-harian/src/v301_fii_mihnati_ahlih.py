"""301 · Kegiatan Nabi di rumah: membantu pekerjaan keluarga — “Kaana yakuunu fii mihnati ahlih” (HR. Bukhari no. 676); menjahit pakaian, menambal sandal, memerah susu kambing (HR. Ahmad no. 24903).
Gaya: kertas potong berlapis (paper-cut) — benda-benda rumah tangga sederhana (jarum & benang, sandal, ember susu, sapu, periuk) muncul satu per satu sebagai potongan kertas berbayang di atas latar hangat."""
from rich3 import *

NAME = "301_fii_mihnati_ahlih"
INK = (70, 44, 34); ACC = (196, 92, 60); BG = (246, 226, 196)
PH = [("كَانَ يَكُونُ فِي مِهْنَةِ أَهْلِهِ", "Kaana yakuunu fii mihnati ahlih", "Beliau biasa membantu pekerjaan keluarganya", 104),
      ("فَإِذَا حَضَرَتِ الصَّلَاةُ خَرَجَ إِلَى الصَّلَاةِ", "fa idzaa hadharatish shalaatu kharaja ilash shalaah", "bila waktu shalat tiba, beliau keluar untuk shalat", 62)]
REPS = 6
E = dict(no=301, title="Di Rumah, Membantu Keluarga", sub="Kegiatan Rasulullah di rumahnya",
         story=[("Aisyah radhiyallahu ‘anha ditanya:", "“Apa yang dilakukan Nabi di rumahnya?”"),
                ("Ia menjawab: “Beliau biasa membantu pekerjaan keluarganya.", "Menjahit bajunya, menambal sandalnya, memerah susu kambingnya.”"),
                ("“Dan bila waktu shalat tiba,", "beliau keluar untuk shalat.”")],
         words=[("كَانَ", "biasa"), ("مِهْنَةِ", "pekerjaan, layanan"), ("أَهْلِهِ", "keluarganya"),
                ("حَضَرَتِ", "tiba (waktunya)"), ("خَرَجَ", "beliau keluar")],
         tips=["Bantu pekerjaan rumah tanpa diminta", "Perbaiki barang sendiri bila mampu",
               "Rendah hati di hadapan keluarga", "Jangan biarkan kesibukan melalaikan shalat",
               "Ucapkan terima kasih kepada yang melayani", "Kemuliaan tidak hilang karena menyapu rumah"],
         msg=("Jarum, sandal, ember, dan sapu", "pekerjaan sederhana dari manusia paling mulia"),
         dalil="Al-Aswad bertanya kepada Aisyah: “Apa yang dilakukan Nabi shallallahu ‘alaihi wa sallam di rumahnya?” Ia menjawab: “Beliau biasa membantu pekerjaan keluarganya, dan apabila waktu shalat tiba, beliau keluar untuk shalat.”",
         src="HR. BUKHARI NO. 676", says="", dsize=42,
         virt=[("Beliau menjahit pakaiannya, menambal sandalnya, dan memerah susu kambingnya.", "HR. AHMAD NO. 24903"),
               ("Orang terbaik di antara kalian adalah yang terbaik kepada keluarganya, dan aku yang terbaik kepada keluargaku.", "HR. TIRMIDZI NO. 3895")],
         when=[("SETIAP HARI DI RUMAH", "Ringan tangan membantu pekerjaan keluarga"),
               ("SAAT ADA YANG RUSAK", "Memperbaiki sendiri dengan sabar"),
               ("SAAT ADZAN BERKUMANDANG", "Meninggalkan pekerjaan untuk shalat")],
         points=["Manusia termulia tidak segan mengerjakan pekerjaan rumah.",
                 "Membantu keluarga adalah bagian dari akhlak terbaik.",
                 "Pekerjaan dunia tetap tunduk pada panggilan shalat."],
         reflect="Pekerjaan rumah apa yang bisa kubantu hari ini tanpa diminta?",
         panel=(248, 234, 210, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
COLS = [(196, 92, 60), (90, 130, 110), (220, 160, 80), (120, 90, 140), (60, 100, 140)]
_c = {}


def obj(kind, s=1.0):
    im = Image.new("L", (300, 300), 0); d = ImageDraw.Draw(im)
    if kind == "needle":
        d.polygon([(60, 250), (240, 50), (250, 60), (70, 260)], fill=255)
        d.ellipse((228, 40, 256, 68), fill=0); d.ellipse((236, 48, 248, 60), fill=0)
        pts = [(242, 54)] + [(200 - k * 12, 120 + 40 * math.sin(k * 0.8)) for k in range(14)]
        d.line(pts, fill=255, width=6, joint="curve")
    elif kind == "sandal":
        d.rounded_rectangle((90, 30, 210, 280), 60, fill=255)
        d.rounded_rectangle((105, 50, 195, 265), 50, fill=0)
        d.rounded_rectangle((112, 58, 188, 258), 44, fill=255)
        d.arc((80, 80, 220, 200), 200, 340, fill=0, width=14)
    elif kind == "pail":
        d.polygon([(80, 110), (220, 110), (200, 270), (100, 270)], fill=255)
        d.arc((70, 30, 230, 190), 190, 350, fill=255, width=10)
        d.ellipse((80, 95, 220, 125), fill=0); d.ellipse((90, 100, 210, 120), fill=255)
        d.line([(90, 160), (210, 160)], fill=0, width=6)
    elif kind == "broom":
        d.line([(230, 30), (130, 190)], fill=255, width=14)
        d.polygon([(120, 170), (150, 190), (130, 280), (50, 250)], fill=255)
        for k in range(6): d.line([(130 - k * 4, 195), (60 + k * 12, 265)], fill=0, width=3)
    elif kind == "pot":
        d.ellipse((60, 110, 240, 270), fill=255)
        d.rectangle((50, 110, 250, 130), fill=255)
        d.rounded_rectangle((130, 80, 170, 110), 8, fill=255)
        d.line([(30, 140), (60, 160)], fill=255, width=12); d.line([(270, 140), (240, 160)], fill=255, width=12)
    if s != 1: im = im.resize((int(300 * s), int(300 * s)))
    return im


KINDS = [("needle", "menjahit"), ("sandal", "menambal sandal"), ("pail", "memerah susu"), ("broom", "menyapu"), ("pot", "memasak")]
POS = [(260, 1010), (810, 1000), (540, 1250), (250, 1490), (820, 1480)]


def assets():
    if _c: return _c
    _c["m"] = [obj(k, 1.3) for k, _ in KINDS]
    n = value_noise(W, H, 20, 2, 3011)
    arr = np.array(BG)[None, None] * (0.95 + 0.06 * n[..., None])
    _c["paper"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["paper"].copy()
    # lapisan bingkai kertas bergelombang
    for k, col in enumerate([(236, 200, 160), (226, 180, 140)]):
        l = layer(); d = ImageDraw.Draw(l)
        y0 = 1700 + k * 30
        d.polygon([(x, y0 + 20 * math.sin(x / 70 + k)) for x in range(0, W + 20, 20)] + [(W, H), (0, H)], fill=col + (255,))
        sh = l.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v * 0.5)
        c.alpha_composite(l)
    n_on = clamp(P / 0.85) * 5
    for k, ((kind, lab), (x, y)) in enumerate(zip(KINDS, POS)):
        q = clamp(n_on - k)
        if q <= 0: continue
        m = A["m"][k]
        sway = math.sin(tt * 0.6 + k) * 3
        mm = m.rotate(sway, resample=Image.BICUBIC)
        sh = Image.new("RGBA", mm.size, (60, 30, 20, 0)); sh.putalpha(mm.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.45 * q)))
        c.alpha_composite(sh, (int(x - 195 + 12), int(y - 195 + 14 + 30 * (1 - ease(q)))))
        fg = Image.new("RGBA", mm.size, COLS[k] + (0,)); fg.putalpha(mm.point(lambda v: int(v * q)))
        c.alpha_composite(fg, (int(x - 195), int(y - 195 + 30 * (1 - ease(q)))))
        d = ImageDraw.Draw(c)
        d.text((x, y + 200), lab, font=font("hand", 34, 400), fill=INK + (int(255 * q),), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3010, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("paper", "tick"))


CAPTION = make_caption2(E, "🧵", PH,
    "Beliau biasa membantu pekerjaan keluarganya, dan bila waktu shalat tiba, beliau keluar untuk shalat.",
    "Aisyah radhiyallahu 'anha berkata: \"Kaana yakuunu fii mihnati ahlih, fa idzaa hadharatish shalaatu kharaja ilash shalaah.\" (HR. Bukhari no. 676)",
    "#akhlaknabi #sunnahnabi #amalanrasulullah #keluargasakinah #dzikirharian")


def cover(im):
    std_cover(im, BG, 301, "Di Rumah,", "Membantu Keluarga", "kaana yakuunu fii mihnati ahlih", INK, ACC, 136, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
