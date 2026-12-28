"""273 · Doa penghuni A‘raf: “Rabbanaa laa taj‘alnaa ma‘al qaumizh zhaalimiin” (QS. Al-A‘raf: 47).
Gaya: lukisan dinding fresko — plester bertekstur, pigmen tanah; sebuah tembok tinggi di tengah, di satu sisi taman yang perlahan mekar dan bercahaya, di sisi lain lembah redup; lentera-lentera menyala di sepanjang puncak tembok."""
from rich3 import *

NAME = "273_laa_tajalnaa_maal_qaumizh_zhaalimiin"
INK = (60, 44, 34); ACC = (176, 84, 52); BG = (232, 216, 190)
PH = [("رَبَّنَا لَا تَجْعَلْنَا", "Rabbanaa laa taj‘alnaa", "Wahai Rabb kami, janganlah Engkau jadikan kami", 112),
      ("مَعَ الْقَوْمِ الظَّالِمِينَ", "ma‘al qaumizh zhaalimiin", "bersama orang-orang yang zalim", 108)]
REPS = 7
E = dict(no=273, title="Jangan Satukan Kami dengan yang Zalim", sub="Doa orang-orang di atas A‘raf",
         story=[("Di antara surga dan neraka ada sebuah tembok tinggi,", "dan di atasnya ada orang-orang yang mengenali semua."),
                ("Mereka menyeru penghuni surga dengan salam,", "berharap segera dapat memasukinya."),
                ("Ketika pandangan mereka dipalingkan ke arah neraka,", "mereka segera berdoa memohon perlindungan…")],
         words=[("رَبَّنَا", "wahai Rabb kami"), ("لَا تَجْعَلْنَا", "jangan jadikan kami"), ("مَعَ", "bersama"),
                ("الْقَوْمِ", "kaum"), ("الظَّالِمِينَ", "orang-orang yang zalim")],
         tips=["Pilih teman yang mendekatkan kepada Allah", "Jangan duduk bersama orang yang merendahkan agama",
               "Hindari ikut serta dalam kezaliman sekecil apa pun", "Zalim juga bisa pada diri sendiri",
               "Takut akhir yang buruk adalah tanda iman", "Berharap surga sambil berlindung dari neraka"],
         msg=("Lentera di atas tembok menyala satu per satu", "langkah kita menuju taman, bukan lembah redup"),
         dalil="Allah Ta’ala berfirman: “Dan apabila pandangan mereka dialihkan ke arah penghuni neraka, mereka berkata: Ya Rabb kami, janganlah Engkau tempatkan kami bersama orang-orang yang zalim.”",
         src="QS. AL-A‘RAF: 47", says="", dsize=46,
         virt=[("Seseorang akan bersama dengan orang yang ia cintai.", "HR. BUKHARI NO. 6168"),
               ("Wahai orang-orang yang beriman, bertakwalah kepada Allah dan hendaklah kalian bersama orang-orang yang benar.", "QS. AT-TAUBAH: 119")],
         when=[("SAAT MEMILIH TEMAN", "Memohon dijauhkan dari lingkungan zalim"),
               ("SAAT MENDENGAR AYAT NERAKA", "Berlindung dan memohon keselamatan"),
               ("SAAT TERGODA MENGIKUTI ARUS", "Teguh di atas kebenaran")],
         points=["Penghuni A‘raf berada di antara harap dan cemas, namun tetap berdoa.",
                 "Kebersamaan menentukan tempat kembali: di dunia dan di akhirat.",
                 "Kezaliman terbesar adalah syirik, lalu menzalimi sesama dan diri sendiri."],
         reflect="Siapa saja orang yang paling sering bersamaku, dan ke mana mereka membawaku?",
         panel=(240, 228, 206, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
WX = W / 2; WTOP = 980; WBOT = 1720
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 14, 4, 2731); m = value_noise(W, H, 90, 2, 2732)
    arr = np.array(BG)[None, None] * (0.88 + 0.12 * n[..., None] + 0.05 * m[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["grain"] = Image.fromarray((n * 40).astype(np.uint8))
    # retakan plester
    cr = layer(); d = ImageDraw.Draw(cr); rng = np.random.default_rng(2733)
    for k in range(9):
        x, y = rng.uniform(0, W), rng.uniform(820, 1800)
        for s in range(10):
            nx, ny = x + rng.uniform(-40, 40), y + rng.uniform(-10, 50)
            d.line([(x, y), (nx, ny)], fill=(120, 96, 76, 90), width=2); x, y = nx, ny
    _c["crack"] = cr
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    art = layer(); d = ImageDraw.Draw(art)
    # langit fresko
    d.rectangle((40, 820, W - 40, WBOT), fill=(214, 196, 164))
    # sisi kiri: lembah redup (tanpa api, hanya merah tanah yang muram)
    d.polygon([(40, 1300), (200, 1220), (380, 1290), (WX - 70, 1240), (WX - 70, WBOT), (40, WBOT)], fill=(122, 74, 58))
    d.polygon([(40, 1450), (240, 1390), (WX - 70, 1430), (WX - 70, WBOT), (40, WBOT)], fill=(98, 58, 48))
    # sisi kanan: taman yang mekar
    g = ease(P)
    d.polygon([(WX + 70, 1260), (700, 1210), (W - 40, 1250), (W - 40, WBOT), (WX + 70, WBOT)], fill=(118, 146, 92))
    d.polygon([(WX + 70, 1420), (760, 1380), (W - 40, 1400), (W - 40, WBOT), (WX + 70, WBOT)], fill=(96, 128, 78))
    rng = np.random.default_rng(7)
    for k in range(18):
        x = rng.uniform(WX + 110, W - 80); y = rng.uniform(1260, 1680)
        q = clamp(g * 18 - k)
        if q <= 0: continue
        r = 14 + 26 * q * rng.uniform(0.7, 1.2)
        d.line([(x, y + r), (x, y + r + 40)], fill=(80, 70, 50), width=6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(84, 120, 70))
        if q > 0.6:
            for j in range(4):
                fx, fy = x + rng.uniform(-r, r) * 0.7, y + rng.uniform(-r, r) * 0.7
                d.ellipse((fx - 6, fy - 6, fx + 6, fy + 6), fill=[(214, 120, 96), (236, 200, 120), (240, 236, 220)][j % 3])
    # sungai di taman
    d.line([(WX + 80, 1600), (800, 1560), (W - 40, 1620)], fill=(140, 176, 186), width=18)
    # tembok A‘raf
    d.rectangle((WX - 70, WTOP, WX + 70, WBOT), fill=(186, 160, 126))
    for yy in range(WTOP, WBOT, 44):
        d.line([(WX - 70, yy), (WX + 70, yy)], fill=(150, 124, 96), width=3)
        off = 0 if (yy // 44) % 2 else 35
        for xx in range(int(WX - 70 + off), int(WX + 70), 70):
            d.line([(xx, yy), (xx, yy + 44)], fill=(150, 124, 96), width=3)
    d.rectangle((WX - 92, WTOP - 22, WX + 92, WTOP), fill=(160, 134, 104))
    c.alpha_composite(art)
    # lentera di puncak tembok & tiang-tiang
    n_l = 6
    for k in range(n_l):
        q = clamp(P * n_l * 1.1 - k)
        x = WX - 75 + k * 30
        y = WTOP - 40
        if q > 0:
            paste(c, radial_glow(70, (255, 210, 120, 160), 1.6), x, y, q * (0.8 + 0.2 * math.sin(tt * 2 + k)))
        dd = ImageDraw.Draw(c)
        dd.rectangle((x - 6, y - 8, x + 6, y + 10), fill=(110, 80, 50) if q <= 0 else (250, 210, 120))
    # cahaya lembut dari arah taman
    paste(c, radial_glow(420, (255, 236, 180, 90), 1.6), W - 160, 1150, 0.3 + 0.6 * g)
    c.alpha_composite(A["crack"])
    gr = Image.new("RGBA", (W, H), (90, 70, 50, 0)); gr.putalpha(A["grain"])
    c.alpha_composite(gr)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2730, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("thump", "tick"))


CAPTION = make_caption2(E, "🧱", PH,
    "Wahai Rabb kami, janganlah Engkau jadikan kami bersama orang-orang yang zalim.",
    "Allah Ta'ala berfirman: \"Dan apabila pandangan mereka dialihkan ke arah penghuni neraka, mereka berkata: Ya Rabb kami, janganlah Engkau tempatkan kami bersama orang-orang yang zalim.\" (QS. Al-A'raf: 47)",
    "#doaquran #alaraf #temanshalih #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 273, "Jangan Satukan Kami", "dengan yang Zalim", "rabbanaa laa taj‘alnaa ma‘al qaumizh zhaalimiin", INK, ACC, 104, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
