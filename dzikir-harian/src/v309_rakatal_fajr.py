"""309 · Amalan Nabi: dua rakaat sebelum Subuh (qabliyah Fajar) — “Rak‘atal fajri khairun minad dunyaa wa maa fiihaa” (HR. Muslim no. 725); Nabi paling menjaganya (HR. Bukhari no. 1169).
Gaya: timbangan kuningan antik — di satu piringan bertumpuk koin, permata, dan gedung miniatur (dunia dan isinya); di piringan lain dua butir cahaya (dua rakaat). Lengan timbangan perlahan condong ke arah dua rakaat."""
from rich3 import *

NAME = "309_rakatal_fajr"
INK = (246, 238, 222); ACC = (226, 184, 96); BG = (30, 26, 24)
PH = [("رَكْعَتَا الْفَجْرِ", "Rak‘atal fajri", "Dua rakaat (sebelum) Subuh", 140),
      ("خَيْرٌ مِنَ الدُّنْيَا وَمَا فِيهَا", "khairun minad dunyaa wa maa fiihaa", "lebih baik daripada dunia dan seisinya", 110)]
REPS = 7
E = dict(no=309, title="Lebih Baik dari Dunia", sub="Dua rakaat sebelum Subuh",
         story=[("Ada dua rakaat yang tidak pernah ditinggalkan", "Nabi shallallahu ‘alaihi wa sallam, baik di rumah maupun safar."),
                ("Aisyah berkata: tidak ada shalat sunnah", "yang lebih beliau jaga daripada dua rakaat Fajar."),
                ("Beliau bersabda: dua rakaat itu", "lebih baik daripada dunia dan seisinya…")],
         words=[("رَكْعَتَا", "dua rakaat"), ("الْفَجْرِ", "fajar"), ("خَيْرٌ", "lebih baik"),
                ("الدُّنْيَا", "dunia"), ("وَمَا فِيهَا", "dan seisinya")],
         tips=["Kerjakan setelah adzan Subuh, sebelum iqamah", "Ringan: Nabi meringankan bacaannya",
               "Rakaat 1: Al-Kafirun, rakaat 2: Al-Ikhlas", "Berbaring sejenak ke kanan setelahnya (sunnah)",
               "Jaga di rumah maupun saat bepergian", "Dunia sementara, dua rakaat ini kekal"],
         msg=("Timbangan condong ke dua rakaat", "dunia dan isinya tak sebanding"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Dua rakaat (sebelum) Subuh lebih baik daripada dunia dan seisinya.”",
         src="HR. MUSLIM NO. 725", says="", dsize=46,
         virt=[("Aisyah berkata: Tidak ada shalat sunnah yang lebih dijaga Nabi daripada dua rakaat Fajar.", "HR. BUKHARI NO. 1169"),
               ("Sungguh dua rakaat itu lebih aku cintai daripada dunia seluruhnya.", "HR. MUSLIM NO. 725")],
         when=[("SETELAH ADZAN SUBUH", "Sebelum shalat Subuh berjamaah"),
               ("BACAAN SINGKAT", "Al-Kafirun dan Al-Ikhlas"),
               ("SAFAR MAUPUN MUKIM", "Tidak ditinggalkan Nabi")],
         points=["Shalat sunnah yang paling dijaga oleh Nabi.",
                 "Nilainya melebihi dunia dan seluruh isinya.",
                 "Ringan dikerjakan, besar pahalanya."],
         reflect="Apa yang lebih sering kukejar setiap pagi: dunia, atau dua rakaat yang lebih baik darinya?",
         panel=(38, 32, 30, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
PX, PY, ARM = W / 2, 1000, 310
BRASS = (196, 150, 70); BR2 = (240, 200, 120); BR3 = (120, 84, 36)
_c = {}


def world_pile():
    im = Image.new("RGBA", (300, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(3091)
    # gedung miniatur
    for k, (x, w, h) in enumerate([(30, 50, 150), (90, 40, 110), (200, 60, 170), (150, 40, 90)]):
        d.rectangle((x, 230 - h, x + w, 230), fill=(110, 110, 130))
        for yy in range(int(230 - h + 10), 225, 16):
            for xx in range(x + 6, x + w - 6, 12):
                d.rectangle((xx, yy, xx + 5, yy + 8), fill=(220, 200, 120))
    # tumpukan koin
    for k in range(26):
        x = rng.uniform(20, 260); y = 228 - rng.uniform(0, 30)
        d.ellipse((x, y - 10, x + 34, y + 4), fill=(230, 180, 60), outline=(150, 100, 30))
    for k in range(6):
        x = rng.uniform(40, 240); y = rng.uniform(190, 220)
        col = [(200, 40, 60), (40, 160, 90), (60, 90, 200)][k % 3]
        d.polygon([(x, y - 14), (x + 12, y), (x, y + 10), (x - 12, y)], fill=col, outline=(255, 255, 255))
    return im


def assets():
    if _c: return _c
    _c["w"] = world_pile()
    n = value_noise(W, H, 50, 3, 3092)
    arr = np.array((46, 38, 34))[None, None] * (0.8 + 0.3 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def pan(c, x, y, content=None, lights=0, tt=0):
    d = ImageDraw.Draw(c)
    py = y + 300
    d.line([(x, y), (x - 135, py)], fill=BR3, width=4); d.line([(x, y), (x + 135, py)], fill=BR3, width=4)
    d.line([(x, y), (x, py - 10)], fill=BR3, width=3)
    if content is not None:
        paste(c, content, x, py - 96, 1, 0.85)
    for k in range(lights):
        lx = x - 45 + k * 90; ly = py - 50 + 6 * math.sin(tt * 1.5 + k)
        paste(c, radial_glow(90, (255, 230, 160, 200), 1.3), lx, ly, 1)
        d = ImageDraw.Draw(c)
        d.ellipse((lx - 22, ly - 22, lx + 22, ly + 22), fill=(255, 248, 220))
    d = ImageDraw.Draw(c)
    d.chord((x - 150, py - 30, x + 150, py + 50), 0, 180, fill=BRASS)
    d.ellipse((x - 150, py - 16, x + 150, py + 16), fill=BR2)
    d.ellipse((x - 140, py - 10, x + 140, py + 10), fill=BRASS)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy()
    paste(c, radial_glow(520, (255, 200, 120, 50), 1.3), W / 2, 1200, 1)
    # sudut: awalnya condong ke dunia (kiri turun), lalu berbalik condong ke dua rakaat (kanan turun)
    u = ease(clamp((P - 0.1) / 0.6))
    ang = math.radians(-12 + 24 * u + 1.2 * math.sin(tt * 0.9) * (1 - 0.6 * u))
    lx, ly = PX - ARM * math.cos(ang), PY - ARM * math.sin(ang)
    rx, ry = PX + ARM * math.cos(ang), PY + ARM * math.sin(ang)
    d = ImageDraw.Draw(c)
    # tiang
    d.rectangle((PX - 16, PY, PX + 16, 1660), fill=BRASS); d.rectangle((PX - 6, PY, PX + 2, 1660), fill=BR2)
    d.chord((PX - 200, 1620, PX + 200, 1740), 180, 360, fill=BRASS)
    d.rectangle((PX - 200, 1676, PX + 200, 1700), fill=BR3)
    pan(c, lx, ly, A["w"], 0, tt)
    pan(c, rx, ry, None, 2, tt)
    d = ImageDraw.Draw(c)
    d.line([(lx, ly), (rx, ry)], fill=BRASS, width=16); d.line([(lx, ly - 4), (rx, ry - 4)], fill=BR2, width=4)
    d.ellipse((PX - 30, PY - 30, PX + 30, PY + 30), fill=BR2, outline=BR3, width=4)
    d.polygon([(PX - 12, PY - 30), (PX + 12, PY - 30), (PX, PY - 110)], fill=BRASS)
    d.text((lx, ly + 400), "dunia & isinya", font=font("serif", 32, 700), fill=(220, 210, 190), anchor="mm")
    d.text((rx, ry + 400), "2 rakaat Fajar", font=font("serif", 32, 700), fill=ACC, anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3090, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "⚖️", PH,
    "Dua rakaat (sebelum) Subuh lebih baik daripada dunia dan seisinya.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Rak'atal fajri khairun minad dunyaa wa maa fiihaa.\" (HR. Muslim no. 725)",
    "#qabliyahsubuh #shalatsunnah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 309, "Lebih Baik", "dari Dunia", "rak‘atal fajri khairun minad dunyaa", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
