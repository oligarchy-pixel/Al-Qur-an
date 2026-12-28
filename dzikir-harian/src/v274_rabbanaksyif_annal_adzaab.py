"""274 · “Rabbanaksyif ‘annal ‘adzaaba innaa mu’minuun” (QS. Ad-Dukhan: 12) — memohon agar azab/bala diangkat.
Gaya: seni asap (smoke art) — kabut asap kelabu bergulung menutupi lembah dan desa; setiap doa menyibak asap sedikit demi sedikit hingga langit biru dan matahari pagi tampak."""
from rich3 import *

NAME = "274_rabbanaksyif_annal_adzaab"
INK = (240, 240, 236); ACC = (150, 200, 230); BG = (46, 48, 54)
PH = [("رَبَّنَا اكْشِفْ عَنَّا الْعَذَابَ", "Rabbanaksyif ‘annal ‘adzaaba", "Wahai Rabb kami, angkatlah azab ini dari kami", 104),
      ("إِنَّا مُؤْمِنُونَ", "innaa mu’minuun", "sesungguhnya kami adalah orang-orang yang beriman", 116)]
REPS = 7
E = dict(no=274, title="Angkatlah Bala dari Kami", sub="Doa saat musibah menyelimuti",
         story=[("Allah berfirman tentang hari ketika langit", "mendatangkan kabut asap yang nyata."),
                ("Asap itu meliputi manusia.", "“Inilah azab yang pedih.”"),
                ("Saat itulah manusia berseru kepada Rabb mereka", "memohon agar bala diangkat…")],
         words=[("رَبَّنَا", "wahai Rabb kami"), ("اكْشِفْ", "angkatlah, singkaplah"), ("عَنَّا", "dari kami"),
                ("الْعَذَابَ", "azab, bala"), ("مُؤْمِنُونَ", "orang-orang beriman")],
         tips=["Hadapi musibah dengan doa dan taubat", "Iman yang jujur bertahan setelah bala diangkat",
               "Jangan hanya mengingat Allah saat sempit", "Musibah umum adalah peringatan bersama",
               "Perbanyak istighfar ketika bencana datang", "Bantu sesama yang tertimpa bala"],
         msg=("Asap tersibak oleh doa", "di baliknya, langit Allah selalu biru"),
         dalil="Allah Ta’ala berfirman: “Asap itu meliputi manusia. Inilah azab yang pedih. (Mereka berdoa): Ya Rabb kami, lenyapkanlah dari kami azab itu. Sesungguhnya kami akan beriman.”",
         src="QS. AD-DUKHAN: 11–12", says="", dsize=46,
         virt=[("Atau siapakah yang memperkenankan doa orang yang dalam kesulitan apabila ia berdoa kepada-Nya, dan yang menghilangkan kesusahan?", "QS. AN-NAML: 62"),
               ("Maka Kami pun memperkenankan doanya, lalu Kami lenyapkan penyakit yang ada padanya.", "QS. AL-ANBIYA: 84")],
         when=[("SAAT BENCANA", "Asap, banjir, wabah, atau musibah bersama"),
               ("SAAT SAKIT BERKEPANJANGAN", "Memohon agar penyakit diangkat"),
               ("SAAT HATI MERASA SEMPIT", "Kembali kepada Allah dengan iman")],
         points=["Doa ini diabadikan agar kita menghadapi musibah dengan kembali kepada Allah.",
                 "Ayat sesudahnya mengingatkan: jangan kembali lalai setelah bala diangkat.",
                 "Hanya Allah yang mampu menyingkap kesulitan, bukan selain-Nya."],
         reflect="Saat bala diangkat dariku, apakah aku tetap sedekat ketika sedang berdoa?",
         panel=(40, 42, 48, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
SW, SH = 270, 240
_c = {}


def assets():
    if _c: return _c
    yy = np.linspace(0, 1, H)[:, None]
    sky = np.array((120, 176, 220)) * (1 - yy[..., None] * 0.4) + np.array((250, 226, 190)) * (yy[..., None] * 0.4)
    sky = np.repeat(sky, W, axis=1)
    _c["sky"] = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).convert("RGBA")
    l = layer(); d = ImageDraw.Draw(l)
    d.polygon([(0, 1380), (180, 1300), (400, 1360), (620, 1270), (860, 1340), (W, 1290), (W, H), (0, H)], fill=(96, 130, 110))
    d.polygon([(0, 1500), (260, 1440), (560, 1490), (W, 1430), (W, H), (0, H)], fill=(74, 108, 88))
    rng = np.random.default_rng(2741)
    for k in range(9):
        x = 120 + k * 105 + rng.uniform(-20, 20); y = 1520 + rng.uniform(-20, 40)
        d.rectangle((x - 34, y - 36, x + 34, y + 30), fill=(236, 226, 206))
        d.polygon([(x - 44, y - 34), (x, y - 76), (x + 44, y - 34)], fill=(170, 86, 64))
        d.rectangle((x - 10, y - 4, x + 10, y + 30), fill=(110, 80, 60))
    for k in range(14):
        x = rng.uniform(30, W - 30); y = rng.uniform(1600, 1720)
        d.ellipse((x - 26, y - 50, x + 26, y), fill=(58, 92, 70)); d.line([(x, y), (x, y + 30)], fill=(80, 60, 40), width=6)
    _c["land"] = l
    _c["n1"] = value_noise(SW * 2, SH, 60, 4, 2742)
    _c["n2"] = value_noise(SW * 2, SH, 34, 3, 2743)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.75 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["sky"].copy()
    paste(c, radial_glow(260, (255, 236, 170, 230), 1.4), 760, 1050, 0.3 + 0.7 * ease(P))
    d = ImageDraw.Draw(c)
    d.ellipse((760 - 60, 1050 - 60, 760 + 60, 1050 + 60), fill=(255, 240, 200))
    c.alpha_composite(A["land"])
    # asap: dua lapis noise bergeser, ambang naik seiring progres
    o1 = int(tt * 6) % SW; o2 = int(tt * 10) % SW
    n = A["n1"][:, o1:o1 + SW] * 0.6 + A["n2"][:, o2:o2 + SW] * 0.4
    yy = np.linspace(0, 1, SH)[:, None]
    th = -0.25 + 1.25 * ease(P)
    dens = np.clip((n - th + 0.35 * (1 - yy) * 0.2) * 2.6, 0, 1)
    a = (dens * 245).astype(np.uint8)
    col = np.zeros((SH, SW, 4), np.uint8)
    shade = (90 + 80 * n).astype(np.uint8)
    col[..., 0] = shade; col[..., 1] = shade; col[..., 2] = (shade * 1.04).clip(0, 255).astype(np.uint8); col[..., 3] = a
    sm = Image.fromarray(col, "RGBA").resize((W, H - 760), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10))
    c.alpha_composite(sm, (0, 760))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2740, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("whoosh", "tick"), noise=(300, 1200, 0.005))


CAPTION = make_caption2(E, "🌫️", PH,
    "Wahai Rabb kami, angkatlah azab ini dari kami, sesungguhnya kami adalah orang-orang yang beriman.",
    "Allah Ta'ala berfirman: \"Asap itu meliputi manusia. Inilah azab yang pedih. (Mereka berdoa): Ya Rabb kami, lenyapkanlah dari kami azab itu. Sesungguhnya kami akan beriman.\" (QS. Ad-Dukhan: 11-12)",
    "#doaquran #musibah #doabencana #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 274, "Angkatlah Bala", "dari Kami", "rabbanaksyif ‘annal ‘adzaab", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
