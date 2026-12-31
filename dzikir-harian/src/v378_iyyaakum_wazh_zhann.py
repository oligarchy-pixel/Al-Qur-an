"""378 · Jauhi prasangka — “Iyyaakum wazh zhanna, fa innazh zhanna akdzabul hadiits” (HR. Bukhari no. 6066; Muslim no. 2563). Allah berfirman: “Jauhilah kebanyakan prasangka, sesungguhnya sebagian prasangka itu dosa” (QS. Al-Hujurat: 12).
Gaya: jendela berembun di malam hujan — di balik kaca terlihat bentuk-bentuk kabur yang tampak menakutkan (bayangan bergerigi); sebuah lap perlahan menyeka embun dalam lengkungan, dan di balik bagian yang bersih ternyata hanya pohon, tiang lampu, dan kucing di bawah payung daun; titik-titik hujan meluncur di kaca. Tanpa sosok manusia."""
from rich3 import *

NAME = "378_iyyaakum_wazh_zhann"
INK = (226, 232, 240); ACC = (250, 200, 110); BG = (20, 26, 38)
PH = [("إِيَّاكُمْ وَالظَّنَّ فَإِنَّ الظَّنَّ أَكْذَبُ الْحَدِيثِ", "Iyyaakum wazh zhanna, fa innazh zhanna akdzabul hadiits", "Jauhilah prasangka, karena prasangka adalah ucapan yang paling dusta", 76)]
REPS = 11
E = dict(no=378, title="Jauhi Prasangka", sub="Seka embunnya, lihat dengan jernih",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: jauhilah prasangka,", "karena prasangka adalah ucapan yang paling dusta."),
                ("Suatu malam beliau mengantar Shafiyyah, dan dua sahabat lewat lalu bergegas.", "Beliau berkata: “Pelan-pelan, ini Shafiyyah binti Huyay.”"),
                ("Beliau menjelaskan: setan mengalir dalam diri manusia seperti aliran darah,", "aku khawatir ia membisikkan sesuatu ke hati kalian.")],
         words=[("إِيَّاكُمْ", "jauhilah"), ("الظَّنَّ", "prasangka"), ("أَكْذَبُ", "paling dusta"),
                ("الْحَدِيثِ", "ucapan"), ("تَجَسَّسُوا", "memata-matai")],
         tips=["Cari tahu sebelum menilai", "Berikan uzur kepada saudara",
               "Jangan memata-matai urusan orang", "Tanyakan langsung dengan baik",
               "Jelaskan dirimu agar tidak menimbulkan prasangka", "Doakan kebaikan untuk yang kamu curigai"],
         msg=("Kaca yang berembun menipu mata", "seka dengan tabayyun"),
         dalil="Allah Ta'ala berfirman: “Wahai orang-orang yang beriman! Jauhilah banyak dari prasangka, sesungguhnya sebagian prasangka itu dosa, dan janganlah kamu mencari-cari kesalahan orang lain.”",
         src="QS. AL-HUJURAT: 12", says="", dsize=40,
         virt=[("Wahai orang-orang yang beriman! Jika datang kepadamu orang fasik membawa berita, telitilah kebenarannya.", "QS. AL-HUJURAT: 6"),
               ("Setan mengalir dalam diri manusia seperti aliran darah, dan aku khawatir ia membisikkan keburukan ke dalam hati kalian.", "HR. BUKHARI NO. 2035")],
         when=[("MENDENGAR KABAR", "Tabayyun dulu"),
               ("MELIHAT HAL GANJIL", "Cari uzur"),
               ("SAAT RAGU", "Tanya langsung")],
         points=["Prasangka buruk adalah ucapan paling dusta.",
                 "Tabayyun sebelum menilai.",
                 "Rasulullah menjelaskan agar tidak menimbulkan prasangka."],
         reflect="Prasangka apa yang belum kuperiksa kebenarannya?",
         panel=(28, 36, 52, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GX0, GY0, GX1, GY1 = 90, 950, 990, 1600


def scene():
    im = Image.new("RGBA", (GX1 - GX0, GY1 - GY0), (24, 34, 54, 255))
    d = ImageDraw.Draw(im)
    w, h = im.size
    d.rectangle((0, h - 130, w, h), fill=(30, 40, 56))
    # tiang lampu
    d.rectangle((640, 160, 652, h - 130), fill=(60, 66, 80))
    d.arc((560, 120, 660, 220), 270, 360, fill=(60, 66, 80), width=10)
    glow = radial_glow(140, (255, 200, 110, 160), 1.4)
    im.alpha_composite(glow, (int(570 - glow.width / 2), int(200 - glow.height / 2)))
    d = ImageDraw.Draw(im)
    d.ellipse((556, 186, 584, 214), fill=(255, 220, 140))
    # pohon
    d.rectangle((210, 330, 236, h - 130), fill=(50, 40, 36))
    for (x, y, r) in ((222, 300, 110), (160, 360, 80), (290, 360, 84), (222, 220, 80)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 70, 56))
    # kucing di bawah daun
    cx, cy = 430, h - 150
    d.ellipse((cx - 40, cy - 24, cx + 40, cy + 20), fill=(200, 150, 90))
    d.ellipse((cx + 26, cy - 50, cx + 66, cy - 14), fill=(200, 150, 90))
    d.polygon([(cx + 30, cy - 44), (cx + 36, cy - 66), (cx + 44, cy - 46)], fill=(200, 150, 90))
    d.polygon([(cx + 50, cy - 46), (cx + 60, cy - 66), (cx + 64, cy - 42)], fill=(200, 150, 90))
    d.line([(cx - 40, cy), (cx - 70, cy - 30)], fill=(200, 150, 90), width=8)
    d.chord((cx - 90, cy - 150, cx + 110, cy - 30), 180, 360, fill=(60, 130, 80))
    d.line([(cx + 10, cy - 90), (cx + 10, cy - 20)], fill=(60, 110, 60), width=4)
    return im


def assets():
    if _c: return _c
    sc = scene()
    _c["clear"] = sc
    # versi berembun: kabur dan bergerigi menakutkan
    fog = sc.filter(ImageFilter.GaussianBlur(26))
    fd = ImageDraw.Draw(fog)
    for k in range(5):
        x = 120 + k * 170; y = 260 + (k % 2) * 60
        fd.polygon([(x, y + 260), (x + 30, y), (x + 60, y + 140), (x + 90, y - 30), (x + 120, y + 260)], fill=(6, 8, 14, 255))
        fd.ellipse((x + 40, y + 60, x + 56, y + 76), fill=(220, 60, 60, 255)); fd.ellipse((x + 70, y + 60, x + 86, y + 76), fill=(220, 60, 60, 255))
    fog = fog.filter(ImageFilter.GaussianBlur(9))
    fl = Image.new("RGBA", fog.size, (180, 190, 205, 70))
    fog.alpha_composite(fl)
    _c["fog"] = fog
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle((GX0 - 30, GY0 - 30, GX1 + 30, GY1 + 30), fill=(70, 56, 46))
    d.rectangle((GX0 - 30, GY1 + 10, GX1 + 30, GY1 + 50), fill=(90, 72, 58))
    _c["bg"] = c
    rng = np.random.default_rng(3781)
    _c["drops"] = [(rng.uniform(0, GX1 - GX0), rng.uniform(0, 1), rng.uniform(4, 9), rng.uniform(0.05, 0.14)) for _ in range(40)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 30 if cov else t
    cyc = 0.62 if cov else (tt / 36.0) % 1
    c = A["bg"].copy()
    wipe = ease(clamp((cyc - 0.15) / 0.4)) * (1 - ease(clamp((cyc - 0.88) / 0.12)))
    w, h = A["clear"].size
    m = Image.new("L", (w, h), 0)
    if wipe > 0:
        md = ImageDraw.Draw(m)
        R = 40 + wipe * 620
        md.pieslice((w / 2 - R, h - R * 0.9, w / 2 + R, h + R * 0.9), 180, 360, fill=255)
        m = m.filter(ImageFilter.GaussianBlur(20))
    glass = Image.composite(A["clear"], A["fog"], m)
    c.paste(glass, (GX0, GY0))
    d = ImageDraw.Draw(c)
    # tetes hujan meluncur
    for (x, y0, r, sp) in A["drops"]:
        y = ((y0 + tt * sp) % 1) * h
        d.ellipse((GX0 + x - r, GY0 + y - r * 1.3, GX0 + x + r, GY0 + y + r * 1.3), fill=(210, 225, 240, 140))
        d.line([(GX0 + x, GY0 + y - r * 1.3), (GX0 + x, GY0 + y - r * 6)], fill=(200, 215, 235, 60), width=2)
    # kusen
    d.line([((GX0 + GX1) / 2, GY0), ((GX0 + GX1) / 2, GY1)], fill=(70, 56, 46), width=14)
    d.line([(GX0, (GY0 + GY1) / 2), (GX1, (GY0 + GY1) / 2)], fill=(70, 56, 46), width=14)
    # lap
    if 0.15 < cyc < 0.6:
        R = 40 + wipe * 620
        th = math.pi + (math.sin(tt * 2.4) * 0.5 + 0.5) * math.pi
        lx = GX0 + w / 2 + R * math.cos(th); ly = GY1 + R * 0.9 * math.sin(th)
        d.rounded_rectangle((lx - 50, ly - 30, lx + 50, ly + 30), 16, fill=(240, 230, 200), outline=(180, 170, 140), width=3)
    lab = "tampak menakutkan…" if wipe < 0.2 else ("tabayyun…" if wipe < 0.9 else "ternyata hanya pohon dan kucing")
    d.text((W / 2, 1688), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3780, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("drop", "whoosh"))


CAPTION = make_caption2(E, "🌫️", PH,
    "Jauhilah prasangka, karena prasangka adalah ucapan yang paling dusta.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jauhilah prasangka, karena prasangka adalah ucapan yang paling dusta.\" (HR. Bukhari no. 6066; Muslim no. 2563)",
    "#husnuzhan #tabayyun #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 378, "Jauhi", "Prasangka", "iyyaakum wazh zhann", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
