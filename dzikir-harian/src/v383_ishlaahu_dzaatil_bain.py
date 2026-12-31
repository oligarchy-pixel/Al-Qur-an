"""383 · Mendamaikan sesama — Rasulullah bersabda: “Maukah aku kabarkan kepada kalian sesuatu yang lebih utama daripada derajat puasa, shalat, dan sedekah? Ishlaahu dzaatil bain (mendamaikan yang berselisih), karena rusaknya hubungan adalah pencukur (agama)” (HR. Abu Dawud no. 4919; Tirmidzi no. 2509).
Gaya: jahitan sashiko pada kain indigo — sehelai kain biru tua yang robek di tengah; jarum dengan benang putih perlahan menjahit robekan dengan pola geometris tradisional (gelombang dan bintang), hingga bagian yang diperbaiki justru menjadi bagian terindah dari kain. Tanpa sosok manusia."""
from rich3 import *

NAME = "383_ishlaahu_dzaatil_bain"
INK = (236, 236, 240); ACC = (240, 200, 120); BG = (20, 30, 56)
PH = [("إِصْلَاحُ ذَاتِ الْبَيْنِ", "Ishlaahu dzaatil bain", "Mendamaikan hubungan di antara sesama", 116)]
REPS = 14
E = dict(no=383, title="Mendamaikan Sesama", sub="Jahitan yang mempersatukan",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bertanya: maukah aku kabarkan amal yang lebih utama", "daripada derajat puasa, shalat, dan sedekah?"),
                ("Para sahabat menjawab: tentu. Beliau bersabda:", "mendamaikan hubungan di antara sesama."),
                ("Karena rusaknya hubungan adalah pencukur,", "bukan mencukur rambut, tetapi mencukur agama.")],
         words=[("إِصْلَاحُ", "memperbaiki, mendamaikan"), ("ذَاتِ", "keadaan"), ("الْبَيْنِ", "hubungan antara"),
                ("فَسَادَ", "rusaknya"), ("الْحَالِقَةُ", "pencukur")],
         tips=["Jadilah penengah yang adil", "Sampaikan kebaikan dari satu pihak ke pihak lain",
               "Ajak bertemu dalam suasana tenang", "Jangan menyebarkan kata yang memperkeruh",
               "Mulailah dengan salam", "Doakan agar hati mereka bersatu"],
         msg=("Robekan yang dijahit dengan ikhlas", "menjadi bagian terindah"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya orang-orang mukmin itu bersaudara, karena itu damaikanlah antara kedua saudaramu dan bertakwalah kepada Allah agar kamu mendapat rahmat.”",
         src="QS. AL-HUJURAT: 10", says="", dsize=40,
         virt=[("Bukanlah pendusta orang yang mendamaikan manusia, lalu ia menyampaikan kebaikan atau mengatakan kebaikan.", "HR. BUKHARI NO. 2692"),
               ("Tidak halal bagi seorang muslim mendiamkan saudaranya lebih dari tiga hari; yang terbaik adalah yang memulai salam.", "HR. BUKHARI NO. 6077")],
         when=[("SAAT ADA PERSELISIHAN", "Jadi penengah"),
               ("SAAT MARAH REDA", "Ajak berdamai"),
               ("SETELAH DAMAI", "Jaga hubungan")],
         points=["Mendamaikan sesama lebih utama dari derajat ibadah sunnah.",
                 "Rusaknya hubungan mencukur agama.",
                 "Yang terbaik adalah yang memulai salam."],
         reflect="Hubungan siapa yang retak di sekitarku dan bisa kubantu satukan?",
         panel=(28, 40, 70, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX0, CY0, CX1, CY1 = 80, 950, 1000, 1640


def tear_x(y):
    return 540 + 50 * math.sin((y - CY0) / 70) + 24 * math.sin((y - CY0) / 23)


def stitches():
    """segmen jahitan berurutan dari atas ke bawah: jembatan melintang + jahitan jelujur sejajar robekan"""
    segs = []
    for y in range(CY0 + 24, CY1 - 20, 36):
        x = tear_x(y)
        row = [((x - 44, y), (x + 44, y))]
        for off in (-80, 80, -120, 120):
            x2 = tear_x(y + 18)
            row.append(((x + off, y), (x2 + off, y + 18)))
        segs.extend(row)
    return segs


def assets():
    if _c: return _c
    n = value_noise(CX1 - CX0, CY1 - CY0, 12, 3, 3831)
    cloth = np.stack([24 + 16 * n, 40 + 20 * n, 86 + 30 * n], -1)
    im = Image.fromarray(np.clip(cloth, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    # pola sashiko lama di tepi (kotak asanoha sederhana)
    for x in range(0, CX1 - CX0, 60):
        for y in range(0, CY1 - CY0, 60):
            if abs((x + CX0) - tear_x(y + CY0)) > 160:
                d.line([(x + 10, y + 30), (x + 50, y + 30)], fill=(200, 210, 230, 90), width=2)
                d.line([(x + 30, y + 10), (x + 30, y + 50)], fill=(200, 210, 230, 90), width=2)
    _c["cloth"] = im
    # celah robekan
    gap = Image.new("L", im.size, 0); gd = ImageDraw.Draw(gap)
    left = [(tear_x(y) - CX0 - 10 - 6 * math.sin(y / 9), y - CY0) for y in range(CY0, CY1 + 1, 6)]
    right = [(tear_x(y) - CX0 + 10 + 6 * math.cos(y / 11), y - CY0) for y in range(CY1, CY0 - 1, -6)]
    gd.polygon(left + right, fill=255)
    _c["gap"] = gap
    _c["segs"] = stitches()
    c = Image.new("RGBA", (W, H), BG + (255,))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.82 if cov else (tt / 44.0) % 1
    c = A["bg"].copy()
    cloth = A["cloth"].copy()
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    mend = ease(clamp((cyc - 0.05) / 0.8)) * fade
    close = ease(clamp(mend * 1.3))
    # robekan menutup seiring jahitan
    gap = A["gap"].point(lambda v: int(v * (1 - close)))
    dark = Image.new("RGBA", cloth.size, (8, 10, 20, 255))
    cloth = Image.composite(dark, cloth, gap)
    c.alpha_composite(cloth, (CX0, CY0))
    d = ImageDraw.Draw(c)
    segs = A["segs"]
    nshow = int(len(segs) * mend)
    for i in range(nshow):
        (a, b) = segs[i]
        d.line([a, b], fill=(246, 244, 236), width=4)
    # jarum di segmen berikutnya
    if 0 < nshow < len(segs):
        (a, b) = segs[nshow]
        u = (len(segs) * mend) % 1
        x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u
        d.line([a, (x, y)], fill=(246, 244, 236), width=4)
        d.line([(x, y), (x + 70, y - 70)], fill=(210, 214, 220), width=5)
        d.ellipse((x + 62, y - 78, x + 74, y - 66), outline=(120, 124, 130), width=2)
        d.line([(x + 68, y - 72), (x + 140, y - 120 + 10 * math.sin(tt * 2))], fill=(246, 244, 236), width=2)
    if mend > 0.9:
        paste(c, radial_glow(200, (240, 200, 120, 60), 1.4), 540, 1300, 1)
    d = ImageDraw.Draw(c)
    lab = "retak…" if mend < 0.1 else ("dijahit perlahan" if mend < 0.9 else "bersatu, lebih indah")
    d.text((W / 2, 1700), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3830, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("tick", "sparkle"))


CAPTION = make_caption2(E, "🧵", PH,
    "Mendamaikan sesama lebih utama dari derajat puasa, shalat, dan sedekah sunnah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Maukah aku kabarkan kepada kalian sesuatu yang lebih utama daripada derajat puasa, shalat, dan sedekah? Mendamaikan hubungan di antara sesama, karena rusaknya hubungan adalah pencukur.\" (HR. Abu Dawud no. 4919; Tirmidzi no. 2509)",
    "#ishlah #ukhuwah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 383, "Mendamaikan", "Sesama", "ishlaahu dzaatil bain", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
