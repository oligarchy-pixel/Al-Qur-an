"""318 · Wasiat Nabi: berwudhu sebelum tidur — “Idzaa ataita madhja‘aka fa tawadhdha’ wudhuu-aka lish shalaah” (HR. Bukhari no. 247; Muslim no. 2710); tidur dalam keadaan suci, malaikat mendoakan (HR. Ibnu Hibban no. 1051).
Gaya: makro tetes air di atas kaca gelap — butir-butir air bening dengan pantulan cahaya bulan perlahan berkumpul dan menyatu; ada tetes baru jatuh, merambat turun meninggalkan jejak."""
from rich3 import *

NAME = "318_wudhu_sebelum_tidur"
INK = (228, 236, 246); ACC = (140, 190, 240); BG = (12, 16, 26)
PH = [("إِذَا أَتَيْتَ مَضْجَعَكَ", "Idzaa ataita madhja‘aka", "Apabila engkau hendak mendatangi tempat tidurmu", 124),
      ("فَتَوَضَّأْ وُضُوءَكَ لِلصَّلَاةِ", "fa tawadhdha’ wudhuu-aka lish shalaah", "maka berwudhulah seperti wudhumu untuk shalat", 110)]
REPS = 7
E = dict(no=318, title="Wudhu Sebelum Tidur", sub="Wasiat Rasulullah setiap malam",
         story=[("Nabi shallallahu ‘alaihi wa sallam mengajari Al-Bara’ bin ‘Azib", "sebuah amalan sebelum tidur."),
                ("“Apabila engkau hendak tidur, berwudhulah", "seperti wudhumu untuk shalat."),
                ("Lalu berbaringlah di atas sisi kananmu,", "dan ucapkan doa ini…”")],
         words=[("أَتَيْتَ", "engkau mendatangi"), ("مَضْجَعَكَ", "tempat tidurmu"), ("فَتَوَضَّأْ", "maka berwudhulah"),
                ("وُضُوءَكَ", "wudhumu"), ("لِلصَّلَاةِ", "untuk shalat")],
         tips=["Berwudhu sempurna sebelum berbaring", "Kebaskan tempat tidur tiga kali",
               "Berbaring di sisi kanan", "Baca doa dan dzikir sebelum tidur",
               "Jika wafat malam itu, wafat di atas fitrah", "Tidur yang suci, bangun yang ringan"],
         msg=("Butir-butir air berkilau dalam gelap", "tidur dalam keadaan suci"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda kepada Al-Bara’ bin ‘Azib: “Apabila engkau hendak mendatangi tempat tidurmu, maka berwudhulah seperti wudhumu untuk shalat, lalu berbaringlah di atas sisi kananmu…”",
         src="HR. BUKHARI NO. 247 · MUSLIM NO. 2710", says="", dsize=42,
         virt=[("…Jika engkau meninggal pada malam itu, engkau meninggal di atas fitrah.", "HR. BUKHARI NO. 247"),
               ("Allah Ta'ala berfirman: “Sesungguhnya Allah menyukai orang-orang yang bertaubat dan menyukai orang-orang yang menyucikan diri.”", "QS. AL-BAQARAH: 222")],
         when=[("SEBELUM TIDUR", "Berwudhu seperti untuk shalat"),
               ("SAAT BERBARING", "Di atas sisi kanan"),
               ("SETELAHNYA", "Doa: Allaahumma aslamtu nafsii ilaik…")],
         points=["Tidur dalam keadaan suci adalah wasiat Nabi.",
                 "Siapa wafat malam itu, wafat di atas fitrah.",
                 "Allah mencintai orang-orang yang menyucikan diri."],
         reflect="Sudahkah malam ini aku tidur dalam keadaan berwudhu?",
         panel=(20, 26, 38, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def drop_img(r):
    s = int(r * 2 + 8)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    cx = cy = s / 2
    dx, dy = (xx - cx) / r, (yy - cy) / r
    rr = dx * dx + dy * dy
    inside = rr <= 1
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    # tetes: tepi gelap, inti terang (lensa), sorotan kecil kiri-atas, kilau bawah
    edge = np.clip(1 - z, 0, 1) ** 2
    hl = np.exp(-(((dx + 0.35) ** 2 + (dy + 0.4) ** 2) / 0.03))
    low = np.exp(-(((dx - 0.1) ** 2 + (dy - 0.6) ** 2) / 0.08)) * 0.6
    rgb = np.zeros((s, s, 3), np.float32)
    rgb += np.array([30, 44, 70]) * (1 - edge)[..., None]
    rgb += np.array([10, 12, 20]) * edge[..., None]
    rgb += np.array([255, 255, 255]) * hl[..., None]
    rgb += np.array([130, 180, 240]) * low[..., None]
    a = np.where(inside, 200 + 55 * edge, 0)
    im = np.dstack([np.clip(rgb, 0, 255), a]).astype(np.uint8)
    return Image.fromarray(im, "RGBA").filter(ImageFilter.GaussianBlur(0.7))


def assets():
    if _c: return _c
    rng = np.random.default_rng(3181)
    _c["drops"] = [(rng.uniform(80, W - 80), rng.uniform(820, 1720), rng.uniform(14, 56), rng.uniform(0, 1)) for _ in range(70)]
    _c["cache"] = {}
    g = vgrad(W, H, [(0, BG + (255,)), (0.5, (20, 28, 46, 255)), (1, (8, 10, 18, 255))])
    paste(g, radial_glow(420, (90, 120, 180, 60), 1.3), 760, 1000, 1)
    _c["bg"] = g
    return _c


def get_drop(r):
    k = int(r)
    if k not in _c["cache"]: _c["cache"][k] = drop_img(k)
    return _c["cache"][k]


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy()
    n = int(len(A["drops"]) * (0.35 + 0.65 * clamp(P / 0.85)))
    for k, (x, y, r, ph) in enumerate(A["drops"][:n]):
        rr = r * (1 + 0.03 * math.sin(tt * 0.7 + ph * 6))
        paste(c, get_drop(rr), x, y, 1)
    # tiga tetes besar yang merambat turun meninggalkan jejak
    d = ImageDraw.Draw(c)
    for j, x in enumerate((230, 560, 870)):
        ph = ((tt * 0.035 + j * 0.33) % 1) if not cov else 0.5 + j * 0.1
        y = 820 + ph * 900
        tl = layer(); dt = ImageDraw.Draw(tl)
        dt.line([(x, max(820, y - 260)), (x + 3 * math.sin(y / 40), y)], fill=(120, 150, 200, 80), width=22)
        c.alpha_composite(tl.filter(ImageFilter.GaussianBlur(2)))
        paste(c, get_drop(64), x, y, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3180, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("drop", "bead"))


CAPTION = make_caption2(E, "💧", PH,
    "Apabila engkau hendak mendatangi tempat tidurmu, maka berwudhulah seperti wudhumu untuk shalat.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Idzaa ataita madhja'aka fa tawadhdha' wudhuu-aka lish shalaah, tsummadh thaji' 'alaa syiqqikal aiman…\" (HR. Bukhari no. 247; Muslim no. 2710)",
    "#wudhu #adabtidur #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 318, "Wudhu Sebelum", "Tidur", "fa tawadhdha’ wudhuu-aka lish shalaah", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
