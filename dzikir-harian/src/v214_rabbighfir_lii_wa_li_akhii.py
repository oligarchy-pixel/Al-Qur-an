"""214 · Doa Nabi Musa untuk dirinya dan saudaranya: “Rabbighfir lii wa li akhii wa adkhilnaa fii rahmatik, wa anta arhamur raahimiin” (QS. Al-A‘raf: 151).
Gaya: relief batu pahat — dua pohon kurma (lambang dua bersaudara) terpahat timbul di dinding batu; kubah cahaya rahmat tumbuh perlahan hingga menaungi keduanya."""
from common import *
from rich2 import *

NAME = "214_rabbighfir_lii_wa_li_akhii"
INK = (52, 44, 38); ACC = (150, 92, 50); BG = (214, 200, 180)
PH = [("رَبِّ اغْفِرْ لِي وَلِأَخِي", "Rabbighfir lii wa li akhii", "Ya Rabbku, ampunilah aku dan saudaraku", 104),
      ("وَأَدْخِلْنَا فِي رَحْمَتِكَ، وَأَنْتَ أَرْحَمُ الرَّاحِمِينَ", "wa adkhilnaa fii rahmatika, wa anta arhamur raahimiin", "dan masukkanlah kami ke dalam rahmat-Mu, Engkaulah Yang Maha Penyayang di antara para penyayang", 72)]
REPS = 5
E = dict(no=214, title="Doa untuk Diri dan Saudara", sub="Musa ‘alaihissalam setelah marah kepada Harun",
         story=[("Musa kembali dari Bukit Thur dan mendapati kaumnya", "menyembah patung anak sapi…"),
                ("Dalam marahnya, ia menarik kepala saudaranya, Harun.", "“Wahai putra ibuku, mereka hampir membunuhku!”"),
                ("Amarah Musa reda. Ia tidak hanya memohon ampun untuk dirinya,", "tetapi juga untuk saudaranya")],
         words=[("اغْفِرْ", "ampunilah"), ("لِأَخِي", "untuk saudaraku"), ("أَدْخِلْنَا", "masukkanlah kami"),
                ("رَحْمَتِكَ", "rahmat-Mu"), ("أَرْحَمُ", "Maha Penyayang"), ("الرَّاحِمِينَ", "para penyayang")],
         tips=["Siapa saudara yang pernah kusakiti?", "Setelah marah, segera kembali dan mendoakan",
               "Rahmat Allah cukup luas untuk kami berdua", "Doakan saudara tanpa sepengetahuannya",
               "Allah paling penyayang, melebihi siapa pun"],
         msg=("Setelah amarah reda,", "doakan orang yang pernah kau marahi"),
         dalil="Allah Ta’ala berfirman: “Dia (Musa) berdoa: ‘Ya Rabbku, ampunilah aku dan saudaraku, dan masukkanlah kami ke dalam rahmat-Mu, dan Engkau adalah Maha Penyayang di antara para penyayang.’”",
         src="QS. AL-A‘RAF: 151", says="", dsize=46,
         virt=[("Doa seorang muslim untuk saudaranya tanpa sepengetahuannya pasti dikabulkan.", "HR. MUSLIM NO. 2733"),
               ("Malaikat berkata: “Untukmu pula yang semisal itu.”", "HR. MUSLIM NO. 2732")],
         when=[("SETELAH BERSELISIH", "Ketika amarah sudah reda"),
               ("UNTUK SAUDARA", "Kakak, adik, atau saudara seiman"),
               ("DI WAKTU MUSTAJAB", "Sujud, sepertiga malam terakhir, antara adzan dan iqamah")],
         points=["Pemimpin pun bisa khilaf; yang mulia adalah segera kembali.",
                 "Mendahulukan doa untuk diri, lalu untuk saudara.",
                 "Memaafkan dan mendoakan menghapus sisa amarah."],
         reflect="Siapa saudara yang perlu kudoakan malam ini, meski kami pernah berselisih?",
         panel=(226, 216, 200, 248), dot_y=660, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def palm_mask(w, h, lean=1):
    """Relief pohon kurma (simbol dua saudara)."""
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    bx, by = w / 2, h - 10
    pts = [(bx + lean * 40 * (1 - (k / 12)) ** 2 - lean * 40, by - k * (h - 200) / 12) for k in range(13)]
    for k in range(12):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        d.polygon([(x0 - 30, y0), (x0 + 30, y0), (x1 + 22, y1), (x1 - 22, y1)], fill=255)
        d.line([(x0 - 30, y0 - 4), (x0 + 30, y0 - 10)], fill=0, width=3)
    tx, ty = pts[-1]
    for deg in (-175, -145, -115, -65, -35, -5, 25, 155):
        an = math.radians(deg)
        fr = Image.new("L", (240, 60), 0); fd = ImageDraw.Draw(fr)
        fd.ellipse((0, 10, 239, 50), fill=255)
        fr = fr.rotate(-math.degrees(an), expand=True)
        m.paste(255, (int(tx + 115 * math.cos(an) - fr.width / 2), int(ty + 60 * math.sin(an) + 20 - fr.height / 2)), fr)
    for k in range(4):
        d.ellipse((tx - 30 + k * 14, ty + 10 + (k % 2) * 10, tx - 10 + k * 14, ty + 34 + (k % 2) * 10), fill=255)
    return m


def emboss(base, mask, x, y, depth=5):
    sh = Image.new("RGBA", mask.size, (60, 46, 36, 0)); sh.putalpha(mask.point(lambda v: int(v * 0.55)))
    hl = Image.new("RGBA", mask.size, (255, 246, 230, 0)); hl.putalpha(mask.point(lambda v: int(v * 0.6)))
    fill = Image.new("RGBA", mask.size, (200, 184, 162, 0)); fill.putalpha(mask)
    base.alpha_composite(sh, (x + depth, y + depth)); base.alpha_composite(hl, (x - depth, y - depth)); base.alpha_composite(fill, (x, y))


def assets():
    if _c: return _c
    n = value_noise(W, H, 100, 3, 2141)
    arr = np.clip(np.array((210, 196, 176))[None, None] * (0.95 + 0.07 * n[..., None]), 0, 255).astype(np.uint8)
    bg = Image.fromarray(arr).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # garis susunan batu
    for y in range(840, H, 160):
        d.line([(0, y), (W, y)], fill=(170, 154, 134), width=3)
        off = 0 if (y // 160) % 2 else 160
        for x in range(off, W, 320): d.line([(x, y), (x, y + 160)], fill=(170, 154, 134), width=3)
    # bingkai relief
    d.rounded_rectangle((110, 900, 970, 1700), 30, outline=(160, 140, 116), width=10)
    emboss(bg, palm_mask(360, 640, 1), 150, 1030)
    emboss(bg, palm_mask(360, 640, -1), 570, 1030)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    # kubah rahmat
    r = 120 + 360 * ease(P)
    M = Image.new("L", (W, H), 0); md = ImageDraw.Draw(M)
    md.pieslice((540 - r, 1660 - r, 540 + r, 1660 + r), 180, 360, fill=int(70 + 60 * P))
    M = M.filter(ImageFilter.GaussianBlur(24))
    G = Image.new("RGBA", (W, H), (255, 236, 190, 255)); G.putalpha(M)
    c.alpha_composite(G)
    d = ImageDraw.Draw(c)
    d.arc((540 - r, 1660 - r, 540 + r, 1660 + r), 180, 360, fill=(240, 200, 120), width=4)
    for k in range(int(10 * P) + 1):
        a = math.radians(180 + (k * 18 + t * 8) % 180)
        x, y = 540 + r * math.cos(a), 1660 + r * math.sin(a)
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(250, 220, 150))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (200, 1600, 0.004), 2142)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("thump" if i % 2 == 0 else "sparkle", 2143 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2170)
    return finish(x, s, SEQ, rv=(1.8, 0.25))


CAPTION = make_caption2(E, "🤝", PH,
    "Ya Rabbku, ampunilah aku dan saudaraku, dan masukkanlah kami ke dalam rahmat-Mu, Engkaulah Yang Maha Penyayang di antara para penyayang.",
    "Allah Ta'ala berfirman: \"Dia (Musa) berdoa: 'Ya Rabbku, ampunilah aku dan saudaraku, dan masukkanlah kami ke dalam rahmat-Mu, dan Engkau adalah Maha Penyayang di antara para penyayang.'\" (QS. Al-A'raf: 151)",
    "#doanabimusa #doauntuksaudara #ukhuwah #doaquran #memaafkan")


def cover(im):
    std_cover(im, BG, 214, "Doa untuk Diri", "dan Saudara", "rabbighfir lii wa li akhii", INK, ACC, 116, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
