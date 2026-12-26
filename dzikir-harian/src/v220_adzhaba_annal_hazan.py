"""220 · Episode penutup: “Alhamdulillaahil ladzii adzhaba ‘annal hazan, inna rabbanaa laghafuurun syakuur” (QS. Fathir: 34) — ucapan penghuni surga.
Gaya: malam teduh di tepi danau — lentera-lentera kertas dilepas satu per satu dan naik perlahan ke langit fajar; setiap lentera membawa satu kesedihan yang dihapuskan, hingga langit berubah keemasan."""
from common import *
from rich2 import *

NAME = "220_adzhaba_annal_hazan"
INK = (246, 238, 226); ACC = (244, 196, 110); BG = (24, 26, 52)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي أَذْهَبَ عَنَّا الْحَزَنَ", "Alhamdulillaahil ladzii adzhaba ‘annal hazan", "Segala puji bagi Allah yang telah menghilangkan kesedihan dari kami", 82),
      ("إِنَّ رَبَّنَا لَغَفُورٌ شَكُورٌ", "inna rabbanaa laghafuurun syakuur", "Sungguh, Rabb kami benar-benar Maha Pengampun, Maha Mensyukuri", 100)]
REPS = 5
E = dict(no=220, title="Saat Semua Kesedihan Dihapuskan", sub="Episode penutup: ucapan penghuni surga",
         story=[("Ada hari ketika semua air mata berhenti selamanya.", "Penghuni surga memasuki taman-taman ‘Adn…"),
                ("Mereka memakai gelang emas, mutiara, dan sutra.", "Tak ada lagi lelah, tak ada lagi duka"),
                ("Yang pertama mereka ucapkan bukan tentang perhiasan,", "melainkan: “Segala puji bagi Allah yang menghapus kesedihan kami”")],
         words=[("أَذْهَبَ", "menghilangkan"), ("عَنَّا", "dari kami"), ("الْحَزَنَ", "kesedihan"),
                ("غَفُورٌ", "Maha Pengampun"), ("شَكُورٌ", "Maha Mensyukuri (membalas amal)")],
         tips=["Kesedihan dunia ini ada ujungnya", "Setiap duka yang dihadapi dengan sabar dicatat",
               "Allah mengampuni dosa yang banyak", "Allah membalas amal kecil dengan balasan besar",
               "Semoga kita mengucapkannya bersama di surga"],
         msg=("Setiap kesedihan hari ini", "punya hari terakhirnya"),
         dalil="Allah Ta’ala berfirman: “(Bagi mereka) surga ‘Adn, mereka masuk ke dalamnya, di dalamnya mereka diberi perhiasan gelang-gelang dari emas dan mutiara, dan pakaian mereka di dalamnya adalah sutra. Dan mereka berkata: ‘Segala puji bagi Allah yang telah menghilangkan kesedihan dari kami. Sesungguhnya Rabb kami benar-benar Maha Pengampun lagi Maha Mensyukuri.’”",
         src="QS. FATHIR: 33–34", says="", dsize=38,
         virt=[("Di surga tidak ada lagi kelelahan dan kelesuan.", "QS. FATHIR: 35"),
               ("Allah Asy-Syakuur membalas amal sedikit dengan pahala yang berlipat.", "QS. FATHIR: 30")],
         when=[("SAAT KESEDIHAN DIANGKAT", "Ketika Allah melapangkan masalah"),
               ("SAAT BERDUKA", "Mengingat bahwa duka dunia akan berakhir"),
               ("SAAT MERINDUKAN SURGA", "Melatih lisan dengan ucapan penduduknya")],
         points=["Menyimpan harapan: kesedihan bukan akhir cerita.",
                 "Bersyukur atas setiap duka yang Allah angkat.",
                 "Istiqamah berdzikir hingga mengucapkannya di surga, aamiin."],
         reflect="Kesedihan apa yang ingin kuserahkan kepada Allah malam ini?",
         panel=(22, 24, 48, 244), dot_y=680, tip_y=1770, ph_y=330, out_dy=0)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]

_c = {}
def lantern(s=1.0):
    w, h = int(70 * s), int(96 * s)
    im = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0))
    im.alpha_composite(radial_glow(int(w * 1.4), (255, 190, 110, 150), 1.8), (int(w * 1.5 - w * 1.4), int(h * 1.5 - w * 1.4)))
    d = ImageDraw.Draw(im)
    x0, y0 = w, h
    d.polygon([(x0 + w * 0.1, y0), (x0 + w * 0.9, y0), (x0 + w, y0 + h * 0.9), (x0, y0 + h * 0.9)], fill=(255, 196, 120))
    d.polygon([(x0 + w * 0.25, y0 + h * 0.1), (x0 + w * 0.75, y0 + h * 0.1), (x0 + w * 0.8, y0 + h * 0.8), (x0 + w * 0.2, y0 + h * 0.8)], fill=(255, 236, 190))
    d.rectangle((x0 + w * 0.15, y0 + h * 0.88, x0 + w * 0.85, y0 + h * 0.96), fill=(170, 100, 60))
    return im


def assets():
    if _c: return _c
    _c["night"] = vgrad(W, H, [(0, (16, 18, 44)), (0.55, (34, 34, 70)), (0.68, (70, 56, 90)), (1, (20, 22, 44))])
    _c["dawn"] = vgrad(W, H, [(0, (60, 70, 120)), (0.4, (200, 140, 130)), (0.6, (250, 200, 140)), (0.68, (250, 220, 170)), (1, (40, 40, 60))])
    sil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sil)
    d.polygon([(0, 1300)] + [(x, 1290 - 60 * math.exp(-((x - 260) / 160) ** 2) - 30 * math.exp(-((x - 820) / 200) ** 2)) for x in range(0, W + 1, 20)] + [(W, 1320), (0, 1320)], fill=(20, 18, 34, 255))
    d.rectangle((0, 1310, W, H), fill=(18, 22, 44, 255))
    for k in range(20):
        y = 1340 + k * 28; d.line([(80 + k * 6, y), (W - 80 - k * 6, y)], fill=(30, 36, 64, 40), width=2) if k % 4 == 0 else None
    d.polygon([(380, 1640), (700, 1640), (660, 1700), (420, 1700)], fill=(30, 22, 30, 255))     # perahu
    _c["sil"] = sil
    _c["lan"] = [lantern(s) for s in (0.6, 0.8, 1.0, 1.2)]
    rng = np.random.default_rng(220)
    _c["L"] = [(rng.uniform(140, W - 140), rng.uniform(-0.5, 0.5), int(rng.integers(0, 4)), rng.uniform(0, 6.28)) for _ in range(40)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.85 if cov else prog(t, SEQ)
    dawn = clamp((P - 0.25) / 0.75) ** 1.3
    if not cov and t > T["SEQ0"]: pass
    c = Image.blend(A["night"], A["dawn"], dawn)
    paste(c, radial_glow(420, (255, 220, 160, 200), 2), 540, 1290, dawn)
    c.alpha_composite(A["sil"])
    # lentera: satu dilepas per frasa, naik pelan
    nl = len(SEQ)
    launched = []
    for i, (st, en, _) in enumerate(SEQ):
        launched.append(st)
    extra = A["L"]
    for k, (x0, drift, si, ph) in enumerate(extra):
        if k < nl:
            st = launched[k]
            age = (t - st) if not cov else 40 - k * 3
        else:
            st = T["MSG"][0] + (k - nl) * 0.7
            age = t - st if not cov else -1
        if age <= 0: continue
        y = 1660 - age * (13 + 3 * (k % 3))
        fa = clamp((y - 820) / 260)
        if fa <= 0: continue
        x = x0 + 40 * math.sin(age * 0.3 + ph) + drift * age * 4
        sc = max(0.4, 1 - age / 60)
        im = A["lan"][si]
        if sc < 0.98: im = im.resize((max(4, int(im.width * sc)), max(4, int(im.height * sc))))
        paste(c, im, x, y, fa)
        # pantulan di air
        ry = 1310 + (1310 - y) * 0.25
        if 1310 < ry < 1900 and y < 1300:
            d = ImageDraw.Draw(c)
            d.line([(x - 10 * sc, ry), (x + 10 * sc, ry)], fill=(255, 200, 130, 120), width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (130.8, 0.3), (196, 0.25), (293.7, 0.06)), 0.011, (1200, 5000, 0.004), 2201)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh" if i % 3 == 0 else "sparkle", 2202 + i), st + 0.2, 0.045, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2230)
    return finish(x, s, SEQ, rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🏮", PH,
    "Segala puji bagi Allah yang telah menghilangkan kesedihan dari kami. Sungguh, Rabb kami benar-benar Maha Pengampun, Maha Mensyukuri.",
    "Allah Ta'ala berfirman: \"(Bagi mereka) surga 'Adn, mereka masuk ke dalamnya, di dalamnya mereka diberi perhiasan gelang-gelang dari emas dan mutiara, dan pakaian mereka di dalamnya adalah sutra. Dan mereka berkata: 'Segala puji bagi Allah yang telah menghilangkan kesedihan dari kami. Sesungguhnya Rabb kami benar-benar Maha Pengampun lagi Maha Mensyukuri.'\" (QS. Fathir: 33-34)",
    "#penghunisurga #kesedihan #alhamdulillah #doaquran #episodepenutup")


def cover(im):
    std_cover(im, BG, 220, "Saat Semua Kesedihan", "Dihapuskan", "alhamdulillaahil ladzii adzhaba ‘annal hazan", INK, ACC, 100, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
