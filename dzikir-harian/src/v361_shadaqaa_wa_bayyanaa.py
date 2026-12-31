"""361 · Jual beli yang jujur — “Fa in shadaqaa wa bayyanaa buurika lahumaa fii bai‘ihimaa, wa in katamaa wa kadzabaa muhiqat barakatu bai‘ihimaa” (HR. Bukhari no. 2079). Rasulullah memasukkan tangannya ke tumpukan makanan dan mendapati bagian bawahnya basah, lalu bersabda: “Mengapa tidak kau letakkan di atas agar orang melihatnya? Siapa yang menipu, bukan golonganku” (HR. Muslim no. 102).
Gaya: ilustrasi isometrik pastel — lapak pasar pagi beratap kain bergaris; timbangan dua piring menimbang dengan seimbang; tumpukan gandum terlihat dalam potongan melintang dengan lapisan basah di bawah, lalu bagian basah dipindah ke atas dan diberi papan keterangan “sebagian basah”; kilau berkah bertaburan. Tanpa sosok manusia."""
from rich3 import *

NAME = "361_shadaqaa_wa_bayyanaa"
INK = (60, 50, 70); ACC = (226, 120, 80); BG = (246, 240, 232)
PH = [("فَإِنْ صَدَقَا وَبَيَّنَا بُورِكَ لَهُمَا فِي بَيْعِهِمَا", "Fa in shadaqaa wa bayyanaa buurika lahumaa fii bai‘ihimaa", "Jika keduanya jujur dan menjelaskan, jual beli mereka diberkahi", 80)]
REPS = 10
E = dict(no=361, title="Jual Beli yang Jujur", sub="Jujur dan terbuka, berkah pun datang",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam melewati tumpukan makanan di pasar,", "lalu memasukkan tangannya ke dalamnya."),
                ("Jari beliau mendapati bagian bawahnya basah. Beliau bertanya:", "“Mengapa tidak kau letakkan di atas agar orang dapat melihatnya?”"),
                ("Lalu beliau bersabda: “Siapa yang menipu, bukan termasuk golonganku.”", "Kejujuran membawa berkah, dusta menghapusnya.")],
         words=[("صَدَقَا", "keduanya jujur"), ("بَيَّنَا", "keduanya menjelaskan"), ("بُورِكَ", "diberkahi"),
                ("بَيْعِهِمَا", "jual beli mereka"), ("غَشَّ", "menipu")],
         tips=["Jelaskan cacat barang dengan terbuka", "Timbang dan takar dengan sempurna",
               "Jangan bersumpah untuk melariskan dagangan", "Foto produk sesuai aslinya",
               "Tepati waktu pengiriman dan janji", "Mudahkan pembeli yang ingin membatalkan"],
         msg=("Jujur dan terbuka", "laris yang diberkahi"),
         dalil="Allah Ta'ala berfirman: “Celakalah orang-orang yang curang, yaitu orang-orang yang apabila menerima takaran dari orang lain mereka minta dicukupkan, dan apabila mereka menakar atau menimbang untuk orang lain, mereka mengurangi.”",
         src="QS. AL-MUTHAFFIFIN: 1–3", says="", dsize=38,
         virt=[("Siapa yang menipu, maka ia bukan termasuk golonganku.", "HR. MUSLIM NO. 102"),
               ("Allah merahmati seseorang yang mudah ketika menjual, mudah ketika membeli, dan mudah ketika menagih.", "HR. BUKHARI NO. 2076")],
         when=[("SAAT MEMAJANG", "Tampilkan apa adanya"),
               ("SAAT MENIMBANG", "Sempurnakan takaran"),
               ("SAAT BERTRANSAKSI", "Jelaskan dan mudahkan")],
         points=["Jujur dan terbuka mendatangkan berkah.",
                 "Menyembunyikan cacat menghapus berkah.",
                 "Rasulullah memeriksa pasar sendiri."],
         reflect="Apakah ada yang kusembunyikan dalam jual beliku?",
         panel=(250, 246, 240, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SCX, SCY = 330, 1360
PX0, PY = 650, 1560


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (250, 226, 200, 255)), (0.55, (246, 236, 224, 255)), (1, (232, 220, 206, 255))]))
    d = ImageDraw.Draw(c)
    # meja lapak (isometrik sederhana)
    d.polygon([(60, 1560), (W - 60, 1560), (W - 20, 1620), (20, 1620)], fill=(200, 150, 100))
    d.polygon([(20, 1620), (W - 20, 1620), (W - 20, 1700), (20, 1700)], fill=(170, 120, 76))
    for x in range(20, W - 20, 90): d.line([(x, 1620), (x, 1700)], fill=(150, 104, 64), width=3)
    # tiang & atap bergaris
    for x in (70, W - 70): d.rectangle((x - 8, 960, x + 8, 1560), fill=(150, 104, 64))
    for k in range(10):
        x0 = 40 + k * (W - 80) / 10
        col = (236, 110, 90) if k % 2 == 0 else (250, 240, 226)
        d.polygon([(x0, 960), (x0 + (W - 80) / 10, 960), (x0 + (W - 80) / 10 + 10, 1040), (x0 + 10, 1040)], fill=col)
        d.chord((x0 + 10, 1010, x0 + (W - 80) / 10 + 10, 1070), 0, 180, fill=col)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.85 if cov else (tt / 40.0) % 1
    # timbangan: piring kiri buah, kanan anak timbangan; seimbang setelah ditambah
    add = ease(clamp((cyc - 0.08) / 0.12))
    tilt = (1 - add) * 0.18 + 0.01 * math.sin(tt * 2) * add
    d.rectangle((SCX - 8, SCY - 220, SCX + 8, SCY + 190), fill=(190, 150, 70))
    d.polygon([(SCX - 70, SCY + 200), (SCX + 70, SCY + 200), (SCX + 40, SCY + 180), (SCX - 40, SCY + 180)], fill=(170, 130, 60))
    L = 200
    lx, ly = SCX - L * math.cos(tilt), SCY - 220 + L * math.sin(tilt)
    rx, ry = SCX + L * math.cos(tilt), SCY - 220 - L * math.sin(tilt)
    d.line([(lx, ly), (rx, ry)], fill=(200, 160, 80), width=10)
    d.ellipse((SCX - 16, SCY - 236, SCX + 16, SCY - 204), fill=(220, 180, 90))
    for (px, py) in ((lx, ly), (rx, ry)):
        d.line([(px, py), (px - 60, py + 150)], fill=(150, 120, 60), width=2)
        d.line([(px, py), (px + 60, py + 150)], fill=(150, 120, 60), width=2)
        d.chord((px - 80, py + 120, px + 80, py + 180), 0, 180, fill=(210, 170, 90), outline=(150, 120, 60))
    for k, (ox, oy, col) in enumerate(((-30, 0, (240, 120, 70)), (10, -4, (250, 170, 60)), (40, 2, (230, 90, 70)), (-5, -30, (240, 150, 60)))):
        d.ellipse((lx + ox - 22, ly + 128 + oy - 22, lx + ox + 22, ly + 128 + oy + 22), fill=col, outline=(150, 60, 40))
    d.rectangle((rx - 30, ry + 104, rx + 30, ry + 148), fill=(110, 110, 120))
    if add > 0:
        yy = ry + 70 - 40 * (1 - add)
        d.rectangle((rx - 18, yy, rx + 18, yy + 34), fill=(130, 130, 140))
    d.text((SCX, SCY - 280), "TAKARAN SEMPURNA", font=font("sans", 22, 800), fill=INK, anchor="mm")
    # tumpukan gandum potongan melintang
    rise = ease(clamp((cyc - 0.35) / 0.25))
    w = 320; h = 260
    x0 = PX0; y1 = PY
    d.polygon([(x0, y1), (x0 + w, y1), (x0 + w * 0.5, y1 - h)], fill=(236, 196, 110), outline=(180, 140, 70))
    # lapisan basah: di bawah (tersembunyi) lalu naik ke atas
    wy0 = y1 - 70 * (1 - rise) - (h - 70) * rise
    def tri_band(ya, yb, col):
        def xl(y): return x0 + w * 0.5 * (y1 - y) / h
        def xr(y): return x0 + w - w * 0.5 * (y1 - y) / h
        d.polygon([(xl(ya), ya), (xr(ya), ya), (xr(yb), yb), (xl(yb), yb)], fill=col)
    tri_band(min(y1, wy0 + 70), max(y1 - h + 4, wy0), (150, 110, 70))
    for k in range(40):
        gx = x0 + 30 + (k * 53) % (w - 60); gy = y1 - 10 - (k * 37) % (h - 40)
        if gx - x0 > w * 0.5 * (y1 - gy) / h + 6 and x0 + w - gx > w * 0.5 * (y1 - gy) / h + 6:
            d.ellipse((gx - 4, gy - 6, gx + 4, gy + 6), fill=(210, 170, 90))
    if rise > 0.8:
        a = int(255 * (rise - 0.8) * 5)
        d.rounded_rectangle((x0 + 20, y1 - h - 120, x0 + w - 20, y1 - h - 50), 14, fill=(255, 250, 240, a), outline=INK + (a,), width=3)
        d.text((x0 + w / 2, y1 - h - 85), "sebagian basah", font=font("hand", 36), fill=INK + (a,), anchor="mm")
    # kilau berkah
    bl = clamp((cyc - 0.62) / 0.1) * (1 - clamp((cyc - 0.94) / 0.06))
    if bl > 0:
        for k in range(12):
            u = ((tt * 0.2 + k / 12) % 1)
            x = 120 + (k * 83) % (W - 240); y = 1500 - u * 420
            paste(c, radial_glow(18, (255, 220, 140, int(220 * bl * math.sin(u * math.pi))), 1.6), x, y, 1)
    lab = "jujur" if cyc < 0.35 else ("dijelaskan" if cyc < 0.62 else "diberkahi")
    d.text((W / 2 + 160, 1130), lab, font=font("hand", 50), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3610, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "⚖️", PH,
    "Jika keduanya jujur dan menjelaskan, jual beli mereka diberkahi.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jika keduanya jujur dan menjelaskan, jual beli mereka diberkahi. Jika keduanya menyembunyikan dan berdusta, dihapuslah berkah jual beli mereka.\" (HR. Bukhari no. 2079)",
    "#jualbeli #jujur #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 361, "Jual Beli", "yang Jujur", "shadaqaa wa bayyanaa", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
