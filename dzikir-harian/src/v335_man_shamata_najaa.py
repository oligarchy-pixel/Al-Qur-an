"""335 · Ajaran Rasulullah: menjaga lisan — “Man shamata najaa” (HR. Tirmidzi no. 2501); “Hendaklah ia berkata baik atau diam” (HR. Bukhari no. 6018); Rasulullah memegang lisannya sendiri saat menasihati Mu‘adz (HR. Tirmidzi no. 2616).
Gaya: poster tipografi Swiss (International Typographic Style) — kisi tegas, huruf sans tebal hitam, satu aksen merah; kata-kata obrolan sia-sia (GHIBAH, DUSTA, MENCELA, DEBAT, SIA-SIA) bergeser keluar kisi satu per satu, menyisakan ruang putih dan satu titik merah yang tenang. Tanpa sosok manusia."""
from rich3 import *

NAME = "335_man_shamata_najaa"
INK = (20, 20, 20); ACC = (220, 40, 40); BG = (244, 242, 236)
PH = [("مَنْ صَمَتَ نَجَا", "Man shamata najaa", "Siapa yang diam, ia selamat", 140)]
REPS = 14
E = dict(no=335, title="Diam yang Menyelamatkan", sub="Menjaga lisan seperti Rasulullah",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam dikenal panjang diamnya", "dan sedikit tertawa; bila berbicara, kata-katanya jelas dan bermakna."),
                ("Mu‘adz bertanya tentang amalan yang memasukkan ke surga.", "Di akhir nasihat, beliau memegang lisannya sendiri."),
                ("“Jagalah ini,” sabda beliau,", "“bukankah manusia tersungkur ke neraka karena hasil lisannya?”")],
         words=[("مَنْ", "siapa"), ("صَمَتَ", "diam"), ("نَجَا", "selamat"),
                ("لِيَصْمُتْ", "hendaklah diam"), ("حَصَائِدُ أَلْسِنَتِهِمْ", "hasil lisan mereka")],
         tips=["Berpikir sebelum berbicara", "Tinggalkan ghibah dan gosip",
               "Jangan ikut menyebarkan kabar belum pasti", "Hindari debat kusir",
               "Ganti obrolan sia-sia dengan dzikir", "Diam juga saat jarimu ingin mengetik"],
         msg=("Tidak setiap yang terlintas", "harus diucapkan"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Siapa yang diam, ia selamat.”",
         src="HR. TIRMIDZI NO. 2501", says="", dsize=54,
         virt=[("Barang siapa beriman kepada Allah dan hari akhir, hendaklah ia berkata baik atau diam.", "HR. BUKHARI NO. 6018"),
               ("Siapa yang menjamin untukku apa yang ada di antara kedua rahangnya dan kedua kakinya, aku menjamin surga baginya.", "HR. BUKHARI NO. 6474")],
         when=[("SAAT MARAH", "Diam lebih menyelamatkan"),
               ("SAAT BERKUMPUL", "Hindari ghibah"),
               ("DI MEDIA SOSIAL", "Saring sebelum berbagi")],
         points=["Diam dari keburukan adalah keselamatan.",
                 "Lisan bisa mengantar ke surga atau neraka.",
                 "Berkata baik atau diam adalah tanda iman."],
         reflect="Dari semua yang kuucapkan hari ini, berapa yang sebenarnya tidak perlu?",
         panel=(248, 246, 240, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
WORDS = [("GHIBAH", 150, 960), ("DUSTA", 170, 1110), ("MENCELA", 130, 1260), ("DEBAT", 160, 1400), ("SIA-SIA", 140, 1540)]


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for x in range(60, W, 120): d.line([(x, 860), (x, H - 120)], fill=(222, 218, 210), width=1)
    for y in range(880, H - 120, 120): d.line([(60, y), (W - 60, y)], fill=(222, 218, 210), width=1)
    d.rectangle((60, 1700, W - 60, 1706), fill=INK)
    d.text((60, 1730), "LISAN · 335", font=font("sans", 22, 800), fill=INK, anchor="la")
    d.text((W - 60, 1730), "TIRMIDZI 2501", font=font("sans", 22, 800), fill=INK, anchor="ra")
    _c["bg"] = c
    imgs = []
    for w, s, y in WORDS:
        im = text_img(w, "sans", s, INK, weight=900)
        imgs.append(im)
    _c["words"] = imgs
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.85 if cov else (tt / 36.0) % 1
    for k, ((w, s, y), im) in enumerate(zip(WORDS, A["words"])):
        u = ease(clamp((cyc - 0.08 - k * 0.1) / 0.14))
        back = ease(clamp((cyc - 0.92) / 0.08))
        u = u * (1 - back)
        x = 60 + im.width / 2 + (k % 2) * 80 - u * (im.width + 300) * (1 if k % 2 == 0 else -1.2)
        a = 1 - u * 0.9
        paste(c, im, x, y, a)
    d = ImageDraw.Draw(c)
    quiet = ease(clamp((cyc - 0.6) / 0.15)) * (1 - ease(clamp((cyc - 0.92) / 0.08)))
    r = 26 + 70 * quiet + 4 * math.sin(tt * 1.5) * quiet
    d.ellipse((W - 240 - r, 1250 - r, W - 240 + r, 1250 + r), fill=ACC)
    if quiet > 0.3:
        a = int(255 * clamp((quiet - 0.3) / 0.4))
        d.text((120, 1250), "diam.", font=font("sans", 120, 900), fill=INK + (a,), anchor="lm")
        d.text((124, 1350), "selamat.", font=font("sans", 54, 500), fill=ACC + (a,), anchor="lm")
    top = vgrad(W, 860, [(0, BG + (255,)), (0.82, BG + (240,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3350, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("tick", "whoosh"))


CAPTION = make_caption2(E, "🤫", PH,
    "Siapa yang diam, ia selamat.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Man shamata najaa — siapa yang diam, ia selamat.\" (HR. Tirmidzi no. 2501)",
    "#jagalisan #diamituemas #akhlaknabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 335, "Diam yang", "Menyelamatkan", "man shamata najaa", INK, ACC, 124, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
