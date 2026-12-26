"""174 · Doa bercermin "Allaahumma kamaa hassanta khalqii fahassin khuluqii" (HR. Ahmad no. 3823, 24392; sahih). Gaya: cermin oval art-deco — pantulan wajah (siluet) memudar dan berganti taman akhlak: tiap bacaan menumbuhkan satu bunga akhlak di dalam cermin."""
from common import *
from rich import *

NAME = "174_doa_bercermin"
INK = (250, 240, 226); ACC = (226, 186, 120); BG = (34, 28, 40)
PH = [("اللَّهُمَّ كَمَا حَسَّنْتَ خَلْقِي", "Allaahumma kamaa hassanta khalqii", "Ya Allah, sebagaimana Engkau telah memperindah penciptaanku", 104),
      ("فَحَسِّنْ خُلُقِي", "fa hassin khuluqii", "maka perindahlah pula akhlakku", 120)]
REPS = 5
VIRT = ["Jujur", "Sabar", "Pemaaf", "Rendah hati", "Dermawan", "Lembut", "Amanah", "Malu", "Syukur", "Santun"]
E = dict(no=174, title="Doa Bercermin", sub="Wajah diperindah, akhlak dimohonkan",
         story=[("Setiap hari kita menatap cermin,", "merapikan rambut, pakaian, dan wajah…"),
                ("Rasulullah pun bercermin,", "namun yang beliau minta adalah akhlak"),
                ("Wajah hanya dilihat manusia,", "akhlak ditimbang di sisi Allah")],
         words=[("كَمَا", "sebagaimana"), ("حَسَّنْتَ", "Engkau perindah"), ("خَلْقِي", "rupa / ciptaanku"),
                ("فَحَسِّنْ", "maka perindahlah"), ("خُلُقِي", "akhlakku")],
         points=["Baca setiap kali melihat cermin.",
                 "Khalq (rupa) adalah pemberian; khuluq (akhlak) adalah perjuangan.",
                 "Tidak ada yang lebih berat di timbangan daripada akhlak yang baik."],
         msg=("Rupa adalah titipan,", "akhlak adalah pilihan"),
         dalil="Dari Ibnu Mas‘ud radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma kamaa hassanta khalqii fa hassin khuluqii.” (Ya Allah, sebagaimana Engkau memperindah penciptaanku, perindahlah pula akhlakku.)",
         src="HR. AHMAD NO. 3823 & 24392 · SAHIH", says="", panel=(26, 22, 32), dsize=44, dot_y=598)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
MX, MY, MA, MB = 540, 1150, 290, 400

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (40, 30, 46)), (0.6, (58, 40, 52)), (1, (30, 22, 30))])
    d = ImageDraw.Draw(bg)
    # wallpaper art deco: kipas
    for row in range(14):
        for col in range(8):
            x = col * 150 + (75 if row % 2 else 0); y = row * 110 + 40
            for r in (70, 52, 34):
                d.arc((x - r, y - r, x + r, y + r), 180, 360, fill=(72, 54, 70), width=2)
    # meja rias
    d.rectangle((90, 1620, 990, 1660), fill=(120, 74, 52)); d.rectangle((120, 1660, 960, 1900), fill=(92, 56, 40))
    for k in range(3): d.rectangle((150 + k * 270, 1700, 380 + k * 270, 1820), outline=(150, 100, 64), width=4); d.ellipse((255 + k * 270, 1752, 275 + k * 270, 1772), fill=(220, 180, 110))
    # botol parfum
    for x, h, col in ((220, 120, (180, 140, 200)), (300, 90, (140, 190, 200)), (820, 100, (230, 170, 140))):
        d.rounded_rectangle((x - 28, 1620 - h, x + 28, 1620), 12, fill=col + (255,))
        d.rectangle((x - 8, 1620 - h - 26, x + 8, 1620 - h), fill=(220, 190, 120))
    _c["bg"] = bg
    # bingkai cermin
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    for k, (w_, col) in enumerate(((50, (170, 124, 60)), (34, (220, 176, 100)), (14, (250, 220, 150)))):
        fd.ellipse((MX - MA - w_, MY - MB - w_, MX + MA + w_, MY + MB + w_), outline=col, width=16 - k * 4)
    for a in range(0, 360, 30):
        r = math.radians(a); x = MX + math.cos(r) * (MA + 40); y = MY + math.sin(r) * (MB + 40)
        fd.polygon([(x, y - 14), (x + 10, y), (x, y + 14), (x - 10, y)], fill=(250, 220, 150))
    fd.polygon([(MX, MY - MB - 110), (MX + 60, MY - MB - 40), (MX - 60, MY - MB - 40)], fill=(220, 176, 100))
    fd.ellipse((MX - 22, MY - MB - 96, MX + 22, MY - MB - 52), fill=(250, 220, 150))
    fd.rectangle((MX - 20, MY + MB + 40, MX + 20, 1620), fill=(170, 124, 60))
    _c["frame"] = fr
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    _c["mask"] = Image.fromarray(((((xx - MX) / MA) ** 2 + ((yy - MY) / MB) ** 2 <= 1) * 255).astype(np.uint8))
    # isi cermin: pantulan ruangan + siluet
    g = vgrad(W, H, [(0, (110, 120, 140)), (0.5, (160, 160, 170)), (1, (90, 84, 96))])
    gd = ImageDraw.Draw(g)
    gd.ellipse((MX - 120, MY - 230, MX + 120, MY + 40), fill=(70, 60, 74))
    gd.rounded_rectangle((MX - 230, MY + 40, MX + 230, MY + 520), 160, fill=(70, 60, 74))
    _c["refl"] = g
    rng = np.random.default_rng(174)
    fl = []
    for i in range(len(VIRT)):
        row, side = divmod(i, 2)
        fl.append((MX + (-1 if side == 0 else 1) * (120 if row % 2 == 0 else 80) * (0.7 if row == 4 else 1) + rng.uniform(-10, 10), MY - 320 + row * 140, rng.uniform(26, 40), [(240, 140, 160), (250, 210, 120), (170, 200, 250), (250, 250, 240), (200, 160, 240)][i % 5]))
    _c["fl"] = fl
    return _c


def flower(c, x, y, r, col, a, sc, rot):
    L = Image.new("RGBA", (int(r * 4), int(r * 4)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = r * 2
    for k in range(6):
        an = rot + k * math.pi / 3
        px, py = o + math.cos(an) * r * 0.8, o + math.sin(an) * r * 0.8
        d.ellipse((px - r * 0.6, py - r * 0.6, px + r * 0.6, py + r * 0.6), fill=col + (235,))
    d.ellipse((o - r * 0.4, o - r * 0.4, o + r * 0.4, o + r * 0.4), fill=(250, 200, 80, 255))
    paste(c, L, x, y, a, sc)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    inner = A["refl"].copy()
    garden = clamp(P * 1.4) if not cov else 1.0
    if garden > 0:
        gl = vgrad(W, H, [(0, (40, 70, 90)), (0.5, (60, 110, 100)), (1, (40, 80, 60))])
        inner = Image.blend(inner, gl, garden)
        d = ImageDraw.Draw(inner)
        for i, (x, y, r, col) in enumerate(A["fl"]):
            k = clamp(P * len(A["fl"]) * 1.05 - i) if not cov else 1.0
            if k <= 0: continue
            d.line([(x, y + 6), (x + 6 * math.sin(i), y + 90)], fill=(60, 120, 70), width=5)
            flower(inner, x, y, r, col, 1.0, 0.3 + 0.7 * back_out(k), t * 0.3 + i)
            if k > 0.6:
                paste(inner, text_img(VIRT[i], "hand", 34, (255, 250, 236)), x, y + 62, clamp((k - 0.6) / 0.4))
    # kilau melintas
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sx = MX - 500 + ((t * 120) % 1400)
    sd.polygon([(sx, MY - MB), (sx + 90, MY - MB), (sx - 210, MY + MB), (sx - 300, MY + MB)], fill=(255, 255, 255, 40))
    inner.alpha_composite(sh)
    c.paste(inner, (0, 0), A["mask"])
    c.alpha_composite(A["frame"])
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((146.8, 0.4), (220, 0.3), (293.7, 0.2), (370, 0.08)), 0.011, (300, 4000, 0.003), 1741)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pop" if i % 2 else "sparkle", 1742 + i), st + 0.3, 0.07, (-1) ** i * 0.25)
    rich_sfx(s, T, E["words"], E["points"], 1770)
    return finish(x, s, SEQ)


CAPTION = make_caption(174, "Doa Ketika Bercermin", "🪞", PH,
    "Ya Allah, sebagaimana Engkau telah memperindah penciptaanku, maka perindahlah pula akhlakku.",
    "Dari Ibnu Mas'ud radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam biasa berdoa dengan doa ini. (HR. Ahmad no. 3823 & 24392; dinilai sahih)",
    E["words"], E["points"], "#doabercermin #akhlakmulia #akhlak #muhasabah")


def cover(im):
    std_cover(im, BG, 174, "Doa Ketika", "Bercermin", "rupa diperindah, akhlak dimohonkan", INK, ACC)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
