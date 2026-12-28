"""270 · Ucapan Nabi Musa ‘alaihissalam: “Innii ‘udztu birabbii wa rabbikum min kulli mutakabbirin laa yu’minu biyaumil hisaab” (QS. Ghafir: 27) — berlindung kepada Allah dari setiap orang yang sombong.
Gaya: tenun songket emas — di atas kain merah marun, torak (alat tenun) bergerak kiri-kanan menenun baris demi baris motif pucuk rebung dan bunga emas, membentuk lengkung pelindung di sekeliling pelita kecil."""
from rich3 import *

NAME = "270_udztu_birabbii_wa_rabbikum"
INK = (250, 236, 206); ACC = (236, 190, 90); BG = (92, 18, 30)
PH = [("إِنِّي عُذْتُ بِرَبِّي وَرَبِّكُمْ", "Innii ‘udztu birabbii wa rabbikum", "Sesungguhnya aku berlindung kepada Rabbku dan Rabb kalian", 100),
      ("مِنْ كُلِّ مُتَكَبِّرٍ لَا يُؤْمِنُ بِيَوْمِ الْحِسَابِ", "min kulli mutakabbirin laa yu’minu biyaumil hisaab", "dari setiap orang yang menyombongkan diri yang tidak beriman kepada hari perhitungan", 80)]
REPS = 6
E = dict(no=270, title="Berlindung dari Orang Sombong", sub="Ucapan Nabi Musa di hadapan Fir‘aun",
         story=[("Fir‘aun berkata: “Biarkan aku membunuh Musa,", "dan hendaklah ia memanggil Rabbnya!”"),
                ("Ancaman datang dari penguasa paling sombong di zamannya.", "Musa tidak gentar, ia tidak membalas dengan kesombongan…"),
                ("Ia berkata dengan tenang:", "“Sesungguhnya aku berlindung kepada Rabbku dan Rabb kalian.”")],
         words=[("عُذْتُ", "aku berlindung"), ("بِرَبِّي", "kepada Rabbku"), ("وَرَبِّكُمْ", "dan Rabb kalian"),
                ("مُتَكَبِّرٍ", "orang yang sombong"), ("يَوْمِ الْحِسَابِ", "hari perhitungan")],
         tips=["Hadapi kesombongan dengan isti‘adzah", "Jangan membalas sombong dengan sombong",
               "Allah adalah Rabb semua orang, termasuk yang zalim", "Kesombongan lahir dari lupa hari hisab",
               "Rendah hati adalah benteng dari kesombongan", "Tetap tenang di bawah ancaman"],
         msg=("Benang demi benang ditenun Allah", "menjadi perlindungan bagi hamba yang berlindung"),
         dalil="Allah Ta’ala berfirman: “Dan Musa berkata: Sesungguhnya aku berlindung kepada Rabbku dan Rabb kalian dari setiap orang yang menyombongkan diri yang tidak beriman kepada hari berhisab.”",
         src="QS. GHAFIR: 27", says="", dsize=46,
         virt=[("Tidak akan masuk surga orang yang di dalam hatinya ada kesombongan seberat biji sawi.", "HR. MUSLIM NO. 91"),
               ("Dan aku berlindung kepada Rabbku dan Rabb kalian, dari ancaman kalian untuk merajamku.", "QS. AD-DUKHAN: 20")],
         when=[("SAAT DIANCAM", "Menghadapi orang yang zalim dan sombong"),
               ("SAAT DIREMEHKAN", "Berlindung kepada Allah, bukan membalas"),
               ("SAAT MELIHAT KESOMBONGAN DIRI", "Mengingat hari perhitungan")],
         points=["Musa menyebut “Rabbku dan Rabb kalian”: Fir‘aun pun hamba Allah.",
                 "Akar kesombongan adalah tidak beriman kepada hari hisab.",
                 "Isti‘adzah adalah senjata orang beriman saat lemah secara lahir."],
         reflect="Adakah sedikit kesombongan dalam hatiku yang perlu kumintakan perlindungan darinya?",
         panel=(84, 16, 28, 244), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.9) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
ROWS = 22
Y0, Y1 = 800, 1730
RH = (Y1 - Y0) / ROWS
GOLD = (232, 186, 88); GOLD2 = (250, 220, 140)
_c = {}


def row_img(r):
    """satu baris tenun emas (pola bergantian: pucuk rebung / bunga / garis)."""
    im = Image.new("RGBA", (W, int(RH) + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    h = RH
    kind = r % 4
    if kind == 0:
        for x in range(0, W + 60, 60):
            d.polygon([(x, h), (x + 30, 2), (x + 60, h)], fill=GOLD + (255,))
            d.polygon([(x + 18, h), (x + 30, h * 0.4), (x + 42, h)], fill=BG + (255,))
    elif kind == 1:
        d.rectangle((0, h * 0.4, W, h * 0.6), fill=GOLD + (255,))
        for x in range(30, W, 60): d.ellipse((x - 6, h / 2 - 6, x + 6, h / 2 + 6), fill=GOLD2 + (255,))
    elif kind == 2:
        for x in range(0, W + 60, 60):
            cx, cy = x + 30, h / 2
            d.polygon([(cx, cy - h * 0.45), (cx + h * 0.45, cy), (cx, cy + h * 0.45), (cx - h * 0.45, cy)], fill=GOLD + (255,))
            d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=BG + (255,))
    else:
        for x in range(0, W + 60, 60):
            d.polygon([(x, 0), (x + 30, h - 2), (x + 60, 0)], fill=GOLD + (255,))
            d.polygon([(x + 18, 0), (x + 30, h * 0.6), (x + 42, 0)], fill=BG + (255,))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 20, 3, 2701)
    yy, xx = np.mgrid[0:H, 0:W]
    weave = 0.95 + 0.05 * np.sin(xx * 1.4) * np.sin(yy * 1.4)
    arr = np.array(BG)[None, None] * (0.9 + 0.15 * n[..., None]) * weave[..., None]
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["rows"] = [row_img(r) for r in range(ROWS)]
    m = Image.new("L", (W, H), 255); dm = ImageDraw.Draw(m)
    # lengkung (mihrab) yang dibiarkan kosong di tengah: ruang perlindungan
    dm.rectangle((W / 2 - 190, 1280, W / 2 + 190, Y1), fill=0)
    dm.ellipse((W / 2 - 190, 1090, W / 2 + 190, 1470), fill=0)
    dm.polygon([(W / 2 - 60, 1110), (W / 2, 1020), (W / 2 + 60, 1110)], fill=0)
    _c["mask"] = m
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    woven = layer()
    done = P * ROWS * 1.05
    for r in range(ROWS):
        q = clamp(done - r)
        if q <= 0: break
        y = int(Y1 - (r + 1) * RH)
        im = A["rows"][r]
        if q < 1:
            dir_ = 1 if r % 2 == 0 else -1
            wq = int(W * q)
            if wq <= 0: continue
            crop = im.crop((0, 0, wq, im.height)) if dir_ > 0 else im.crop((W - wq, 0, W, im.height))
            woven.alpha_composite(crop, (0 if dir_ > 0 else W - wq, y))
        else:
            woven.alpha_composite(im, (0, y))
    woven.putalpha(Image.fromarray(np.minimum(np.array(woven)[..., 3], np.array(A["mask"]))))
    c.alpha_composite(woven)
    d = ImageDraw.Draw(c)
    # bingkai lengkung emas
    if done > 6:
        a = clamp((done - 6) / 6)
        d.arc((W / 2 - 196, 1084, W / 2 + 196, 1476), 180, 360, fill=GOLD2, width=int(8 * a) + 1)
        d.line([(W / 2 - 196, 1280), (W / 2 - 196, Y1)], fill=GOLD2, width=int(8 * a) + 1)
        d.line([(W / 2 + 196, 1280), (W / 2 + 196, Y1)], fill=GOLD2, width=int(8 * a) + 1)
    # pelita kecil dalam lengkung
    lx, ly = W / 2, 1560
    paste(c, radial_glow(200, (255, 210, 120, 150), 1.6), lx + 90, ly - 60, 0.5 + 0.5 * P)
    d = ImageDraw.Draw(c)
    d.ellipse((lx - 60, ly - 10, lx + 60, ly + 30), fill=(200, 150, 70))
    d.polygon([(lx + 50, ly), (lx + 90, ly - 20), (lx + 70, ly + 12)], fill=(200, 150, 70))
    fl = 1 + 0.06 * math.sin(tt * 3)
    d.polygon([(lx + 80, ly - 18), (lx + 92, ly - 80 * fl), (lx + 104, ly - 18)], fill=(255, 220, 120))
    d.polygon([(lx + 86, ly - 20), (lx + 92, ly - 50 * fl), (lx + 98, ly - 20)], fill=(255, 250, 220))
    # torak (shuttle) di baris yang sedang ditenun
    if not cov and P < 0.99:
        r = int(done); q = done - r
        if r < ROWS:
            y = Y1 - (r + 0.5) * RH
            x = W * q if r % 2 == 0 else W * (1 - q)
            d.polygon([(x - 60, y), (x - 30, y - 12), (x + 30, y - 12), (x + 60, y), (x + 30, y + 12), (x - 30, y + 12)], fill=(150, 100, 60), outline=GOLD2)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2700, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "🧶", PH,
    "Sesungguhnya aku berlindung kepada Rabbku dan Rabb kalian dari setiap orang yang menyombongkan diri yang tidak beriman kepada hari perhitungan.",
    "Allah Ta'ala berfirman: \"Dan Musa berkata: Sesungguhnya aku berlindung kepada Rabbku dan Rabb kalian dari setiap orang yang menyombongkan diri yang tidak beriman kepada hari berhisab.\" (QS. Ghafir: 27)",
    "#nabimusa #istiadzah #rendahhati #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 270, "Berlindung dari", "Orang Sombong", "innii ‘udztu birabbii wa rabbikum", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
