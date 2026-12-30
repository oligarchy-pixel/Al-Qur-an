"""323 · Amalan Rasulullah di hari Jumat: mandi lalu bersegera ke masjid — “Faka-annamaa qarraba badanah” (HR. Bukhari no. 881; Muslim no. 850).
Gaya: pin enamel (enamel pins) di atas kain denim — lima pin bergaya ikon tersemat satu per satu sesuai jam kedatangan: unta, sapi, domba bertanduk, ayam, telur; lalu buku catatan malaikat menutup saat khatib naik mimbar. Tanpa sosok manusia."""
from rich3 import *

NAME = "323_bersegera_ke_jumat"
INK = (30, 42, 70); ACC = (214, 150, 40); BG = (232, 236, 244)
PH = [("فَكَأَنَّمَا قَرَّبَ بَدَنَةً", "Faka-annamaa qarraba badanah", "Seakan-akan ia berkurban seekor unta", 110)]
REPS = 14
E = dict(no=323, title="Bersegera ke Shalat Jumat", sub="Lima jam, lima tingkatan pahala",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam mandi di hari Jumat,", "memakai pakaian terbaik dan wewangian."),
                ("Beliau menjelaskan: yang datang paling awal", "pahalanya seperti berkurban unta, lalu sapi, domba, ayam, telur."),
                ("Ketika imam keluar, para malaikat", "menutup catatan dan hadir mendengarkan khutbah.")],
         words=[("اغْتَسَلَ", "mandi"), ("رَاحَ", "berangkat (awal)"), ("قَرَّبَ", "berkurban, mendekatkan diri"),
                ("بَدَنَةً", "seekor unta"), ("الْإِمَامُ", "imam, khatib")],
         tips=["Mandi Jumat sebelum berangkat", "Berpakaian terbaik dan memakai wewangian",
               "Berangkat sedini mungkin", "Shalat sunnah sebelum khutbah",
               "Diam dan dengarkan khutbah", "Perbanyak shalawat di hari Jumat"],
         msg=("Siapa yang lebih awal datang", "lebih besar persembahannya"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Barang siapa mandi pada hari Jumat seperti mandi janabah lalu berangkat (di jam pertama), seakan-akan ia berkurban seekor unta. Jam kedua seekor sapi, jam ketiga seekor domba bertanduk, jam keempat seekor ayam, jam kelima sebutir telur. Jika imam telah keluar, para malaikat hadir mendengarkan dzikir (khutbah).”",
         src="HR. BUKHARI NO. 881", says="", dsize=36,
         virt=[("Barang siapa mandi, berangkat awal, mendekat ke imam, diam, dan mendengarkan khutbah, setiap langkahnya bernilai puasa dan shalat malam setahun.", "HR. ABU DAWUD NO. 345"),
               ("Sebaik-baik hari yang matahari terbit padanya adalah hari Jumat.", "HR. MUSLIM NO. 854")],
         when=[("PAGI JUMAT", "Mandi, wangi, pakaian terbaik"),
               ("JAM PERTAMA", "Berangkat sedini mungkin"),
               ("SAAT KHUTBAH", "Diam dan mendengarkan")],
         points=["Jumat adalah hari raya pekanan umat Islam.",
                 "Datang lebih awal, pahala lebih besar.",
                 "Malaikat mencatat urutan kedatangan."],
         reflect="Di urutan berapa aku biasanya tiba di masjid pada hari Jumat?",
         panel=(240, 243, 250, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
PINS = [(300, 1080, "UNTA", (214, 160, 90)), (780, 1110, "SAPI", (170, 110, 80)),
        (540, 1330, "DOMBA", (236, 230, 214)), (290, 1580, "AYAM", (220, 80, 60)), (790, 1580, "TELUR", (246, 236, 210))]


def icon(d, k, cx, cy, col):
    o = INK + (255,)
    if k == 0:   # unta
        d.ellipse((cx - 70, cy - 20, cx + 50, cy + 40), fill=col, outline=o, width=5)
        d.ellipse((cx - 40, cy - 60, cx + 10, cy - 2), fill=col, outline=o, width=5)
        d.line([(cx + 40, cy), (cx + 70, cy - 60)], fill=o, width=14)
        d.ellipse((cx + 58, cy - 82, cx + 96, cy - 54), fill=col, outline=o, width=5)
        for x in (-55, -25, 15, 40): d.line([(cx + x, cy + 34), (cx + x, cy + 80)], fill=o, width=9)
    elif k == 1:  # sapi
        d.rounded_rectangle((cx - 80, cy - 30, cx + 50, cy + 40), 24, fill=col, outline=o, width=5)
        d.rounded_rectangle((cx + 30, cy - 52, cx + 92, cy + 4), 16, fill=col, outline=o, width=5)
        d.arc((cx + 26, cy - 84, cx + 60, cy - 44), 180, 300, fill=o, width=6)
        d.arc((cx + 64, cy - 84, cx + 98, cy - 44), 240, 360, fill=o, width=6)
        d.ellipse((cx - 50, cy - 14, cx - 20, cy + 12), fill=(250, 246, 236))
        for x in (-65, -40, 15, 38): d.line([(cx + x, cy + 36), (cx + x, cy + 78)], fill=o, width=9)
    elif k == 2:  # domba bertanduk
        for (x, y) in [(-50, -10), (-20, -30), (15, -26), (40, -6), (-35, 22), (5, 26), (35, 20)]:
            d.ellipse((cx + x - 32, cy + y - 28, cx + x + 32, cy + y + 28), fill=col, outline=o, width=4)
        d.ellipse((cx + 50, cy - 40, cx + 100, cy + 12), fill=(90, 80, 70), outline=o, width=4)
        d.arc((cx + 40, cy - 60, cx + 90, cy - 10), 160, 420, fill=(200, 150, 70), width=9)
        for x in (-40, -10, 20, 45): d.line([(cx + x, cy + 44), (cx + x, cy + 80)], fill=o, width=9)
    elif k == 3:  # ayam
        d.ellipse((cx - 60, cy - 30, cx + 50, cy + 60), fill=(250, 244, 230), outline=o, width=5)
        d.ellipse((cx + 10, cy - 76, cx + 66, cy - 20), fill=(250, 244, 230), outline=o, width=5)
        d.polygon([(cx + 20, cy - 74), (cx + 34, cy - 100), (cx + 46, cy - 76), (cx + 58, cy - 96), (cx + 62, cy - 70)], fill=col, outline=o)
        d.polygon([(cx + 64, cy - 52), (cx + 90, cy - 44), (cx + 64, cy - 36)], fill=ACC + (255,), outline=o)
        d.polygon([(cx - 60, cy), (cx - 100, cy - 50), (cx - 84, cy + 20)], fill=col, outline=o)
        for x in (-10, 20): d.line([(cx + x, cy + 56), (cx + x, cy + 86)], fill=ACC + (255,), width=7)
    else:         # telur
        d.ellipse((cx - 52, cy - 74, cx + 52, cy + 64), fill=col, outline=o, width=6)
        d.ellipse((cx - 30, cy - 50, cx - 6, cy - 20), fill=(255, 255, 250))


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 3, 2, 3231)
    tw = 0.5 + 0.5 * np.sin((xx + yy) * 0.9)
    base = np.array([58, 86, 136], np.float32)
    den = base[None, None] * (0.78 + 0.16 * tw + 0.12 * n)[..., None]
    c = Image.fromarray(np.clip(den, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    for y in (870, H - 60):
        for x in range(0, W, 26): d.line([(x, y), (x + 14, y)], fill=(230, 170, 70), width=4)
    _c["denim"] = c
    pins = []
    for k, (cx, cy, lab, col) in enumerate(PINS):
        p = layer(); dp = ImageDraw.Draw(p)
        dp.ellipse((cx - 150 + 10, cy - 150 + 16, cx + 150 + 10, cy + 150 + 16), fill=(10, 20, 40, 120))
        p = p.filter(ImageFilter.GaussianBlur(12)); dp = ImageDraw.Draw(p)
        dp.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(212, 170, 70, 255))
        dp.ellipse((cx - 138, cy - 138, cx + 138, cy + 138), fill=(250, 246, 236, 255), outline=INK + (255,), width=4)
        icon(dp, k, cx, cy - 10, col + (255,))
        dp.rounded_rectangle((cx - 74, cy + 92, cx + 74, cy + 130), 19, fill=INK + (255,))
        dp.text((cx, cy + 111), f"JAM {k + 1} · {lab}", font=font("sans", 18, 800), fill=(250, 240, 210), anchor="mm")
        dp.arc((cx - 128, cy - 128, cx + 128, cy + 128), 200, 250, fill=(255, 255, 255, 200), width=8)
        pins.append(p)
    _c["pins"] = pins
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 54 if cov else t
    c = A["denim"].copy()
    cyc = 0.62 if cov else (tt / 36.0) % 1    # satu putaran Jumat tiap 36 detik
    for k, p in enumerate(A["pins"]):
        ap = clamp((cyc - 0.08 - k * 0.13) / 0.06)
        if cyc > 0.9: ap *= clamp((1.0 - cyc) / 0.08)
        if ap <= 0: continue
        sc = 0.9 + 0.1 * back_out(ap)
        if sc != 1:
            cx, cy = PINS[k][0], PINS[k][1]
            box = (cx - 180, cy - 180, cx + 180, cy + 180)
            cr = p.crop(box).resize((int(360 * sc), int(360 * sc)))
            paste(c, cr, cx, cy, ap)
        else:
            c.alpha_composite(p)
    # buku catatan malaikat menutup setelah jam kelima
    d = ImageDraw.Draw(c)
    bk = clamp((cyc - 0.76) / 0.08)
    bx, by = W / 2, 1610
    wl = 88 * (1 - ease(bk)) + 8
    d.polygon([(bx, by - 40), (bx - wl, by - 50), (bx - wl, by + 30), (bx, by + 40)], fill=(250, 244, 226), outline=INK)
    d.polygon([(bx, by - 40), (bx + wl, by - 50), (bx + wl, by + 30), (bx, by + 40)], fill=(244, 236, 214), outline=INK)
    if bk < 0.5:
        for k in range(4):
            d.line([(bx - wl + 14, by - 30 + k * 16), (bx - 14, by - 26 + k * 16)], fill=INK + (120,), width=2)
    if bk >= 1:
        d.text((bx, by + 210), "catatan ditutup · khutbah dimulai", font=font("hand", 32), fill=(250, 236, 200), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3230, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("pop", "tick"))


CAPTION = make_caption2(E, "🕌", PH,
    "Seakan-akan ia berkurban seekor unta.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Barang siapa mandi pada hari Jumat lalu berangkat di jam pertama, seakan-akan ia berkurban seekor unta...\" (HR. Bukhari no. 881)",
    "#harijumat #sunnahjumat #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 323, "Bersegera ke", "Shalat Jumat", "seperti berkurban unta", INK, ACC, 118, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
