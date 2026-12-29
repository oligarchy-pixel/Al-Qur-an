"""297 · Amalan Nabi saat minum: duduk, bernapas di luar gelas tiga kali — “innahuu arwaa wa abra-u wa amra-u” (HR. Muslim no. 2028).
Gaya: still life keramik glasir — kendi dan cangkir tanah liat di atas meja kayu; air dalam cangkir berkurang dalam tiga tegukan, tiga napas lembut ditandai tiga lingkaran uap."""
from rich3 import *

NAME = "297_minum_tiga_tegukan"
INK = (240, 236, 226); ACC = (120, 190, 200); BG = (40, 52, 58)
PH = [("يَتَنَفَّسُ فِي الشَّرَابِ ثَلَاثًا", "Yatanaffasu fisy syaraabi tsalaatsaa", "Beliau mengambil napas tiga kali ketika minum", 104),
      ("إِنَّهُ أَرْوَىٰ وَأَبْرَأُ وَأَمْرَأُ", "innahuu arwaa wa abra-u wa amra-u", "cara ini lebih melegakan, lebih menyehatkan, dan lebih nikmat", 104)]
REPS = 6
E = dict(no=297, title="Tiga Tegukan Air", sub="Adab minum Rasulullah",
         story=[("Ketika minum, Nabi shallallahu ‘alaihi wa sallam tidak meneguk sekaligus.", "Beliau minum perlahan."),
                ("Beliau menjauhkan gelas dari mulut untuk bernapas,", "lalu minum lagi, hingga tiga kali."),
                ("Anas bin Malik meriwayatkan sabda beliau tentang cara itu:", "“Ini lebih melegakan, lebih sehat, dan lebih nikmat.”")],
         words=[("يَتَنَفَّسُ", "bernapas"), ("الشَّرَابِ", "minuman"), ("ثَلَاثًا", "tiga kali"),
                ("أَرْوَىٰ", "lebih melegakan dahaga"), ("أَمْرَأُ", "lebih nikmat")],
         tips=["Awali dengan bismillah", "Minum sambil duduk",
               "Bernapas di luar gelas, bukan di dalamnya", "Minum dengan tangan kanan",
               "Akhiri dengan al-hamdu lillaah", "Syukuri seteguk air yang sering terlupa"],
         msg=("Tiga tegukan yang tenang", "kesehatan, adab, dan syukur dalam satu gelas"),
         dalil="Anas bin Malik berkata: Rasulullah shallallahu ‘alaihi wa sallam bernapas tiga kali ketika minum, dan beliau bersabda: “Sesungguhnya cara ini lebih melegakan, lebih menyehatkan, dan lebih nikmat.”",
         src="HR. MUSLIM NO. 2028", says="", dsize=44,
         virt=[("Apabila salah seorang dari kalian minum, janganlah ia bernapas di dalam bejana.", "HR. BUKHARI NO. 5630"),
               ("Sesungguhnya Allah ridha kepada hamba yang makan sesuap lalu memuji-Nya, dan minum seteguk lalu memuji-Nya.", "HR. MUSLIM NO. 2734")],
         when=[("SETIAP KALI MINUM", "Duduk, bismillah, tangan kanan"),
               ("DI SELA TEGUKAN", "Jauhkan gelas dari mulut untuk bernapas"),
               ("SETELAH MINUM", "Ucapkan al-hamdu lillaah")],
         points=["Adab minum Nabi mengandung hikmah kesehatan dan ketenangan.",
                 "Bernapas di luar gelas menjaga kebersihan minuman.",
                 "Pujian kepada Allah setelah minum mendatangkan ridha-Nya."],
         reflect="Kapan terakhir kali aku minum dengan tenang dan bersyukur?",
         panel=(44, 56, 62, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, 400, 30, 3, 2971)
    stripes = (np.sin(np.linspace(0, 40, W))[None, :] * 0.04)
    arr = np.array((120, 82, 56))[None, None] * (0.88 + 0.12 * n[..., None] + stripes[..., None])
    _c["table"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def glaze(d, box, col, col2):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 30, fill=col)
    d.rounded_rectangle((x0, y0, x1, y0 + (y1 - y0) * 0.45), 30, fill=col2)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.55 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (30, 40, 46, 255))])
    paste(c, radial_glow(420, (255, 220, 170, 60), 1.3), 320, 1000, 1)
    c.alpha_composite(A["table"], (0, 1480))
    d = ImageDraw.Draw(c)
    # kendi (kiri)
    jx, jy = 300, 1480
    sh = blur_shape((320, 60), lambda dd: dd.ellipse((20, 10, 300, 50), fill=255), 10, (0, 0, 0), 110)
    c.alpha_composite(sh, (jx - 160, jy - 30))
    d.ellipse((jx - 140, jy - 330, jx + 140, jy - 10), fill=(70, 120, 130))
    d.rectangle((jx - 50, jy - 430, jx + 50, jy - 300), fill=(70, 120, 130))
    d.ellipse((jx - 62, jy - 450, jx + 62, jy - 410), fill=(90, 150, 160))
    d.ellipse((jx - 44, jy - 444, jx + 44, jy - 418), fill=(30, 50, 56))
    d.arc((jx + 90, jy - 330, jx + 200, jy - 160), -80, 90, fill=(70, 120, 130), width=22)
    d.chord((jx - 140, jy - 330, jx + 140, jy - 10), 200, 340, fill=(110, 170, 176))
    for k in range(6):
        d.arc((jx - 120 + k * 6, jy - 300 + k * 6, jx + 120 - k * 6, jy - 30 - k * 6), 20, 60, fill=(150, 200, 206), width=2)
    # cangkir (kanan)
    cx, cy, cw, ch = 720, 1480, 260, 300
    c.alpha_composite(blur_shape((340, 60), lambda dd: dd.ellipse((20, 10, 320, 50), fill=255), 10, (0, 0, 0), 120), (cx - 170, cy - 30))
    sips = clamp(P / 0.9) * 3
    lvl = 1 - 0.3 * min(3, int(sips)) - 0.3 * ease(clamp((sips % 1) * 3 - 2)) if sips < 3 else 0.1
    gl = layer(); dg = ImageDraw.Draw(gl)
    def xat(y):
        u = (y - (cy - ch)) / ch
        return cw / 2 - (cw / 2 - cw * 0.4) * u
    wy = cy - 10 - (ch - 30) * lvl
    dg.polygon([(cx - cw / 2, cy - ch), (cx + cw / 2, cy - ch), (cx + cw * 0.4, cy), (cx - cw * 0.4, cy)], fill=(220, 240, 245, 50))
    dg.polygon([(cx - xat(wy) + 6, wy), (cx + xat(wy) - 6, wy), (cx + cw * 0.4 - 6, cy - 8), (cx - cw * 0.4 + 6, cy - 8)], fill=(90, 160, 185, 200))
    dg.ellipse((cx - xat(wy) + 6, wy - 10, cx + xat(wy) - 6, wy + 10), fill=(150, 210, 225, 230))
    dg.line([(cx - cw / 2, cy - ch), (cx - cw * 0.4, cy), (cx + cw * 0.4, cy), (cx + cw / 2, cy - ch)], fill=(230, 245, 250, 200), width=4)
    dg.ellipse((cx - cw / 2, cy - ch - 16, cx + cw / 2, cy - ch + 16), outline=(230, 245, 250, 220), width=4)
    dg.line([(cx - cw / 2 + 30, cy - ch + 30), (cx - cw * 0.4 + 26, cy - 30)], fill=(255, 255, 255, 120), width=8)
    c.alpha_composite(gl)
    d = ImageDraw.Draw(c)
    # indikator level di samping cangkir
    for k in range(3):
        y = cy - ch + 40 + k * 80
        on = k < int(sips) or cov and k < 2
        d.ellipse((cx + cw / 2 + 40, y, cx + cw / 2 + 70, y + 30), fill=ACC if on else (80, 96, 100))
    d.text((cx + cw / 2 + 55, cy - ch + 300), "napas", font=font("sans", 22, 600), fill=(200, 210, 210), anchor="mm")
    # uap napas: tiga lingkaran lembut setiap jeda
    ph = (sips % 1)
    if 0.66 < ph < 1 and sips < 3 and not cov:
        q = (ph - 0.66) / 0.34
        for k in range(3):
            r = 20 + 60 * q + k * 20
            paste(c, radial_glow(int(r), (230, 240, 240, int(70 * (1 - q))), 1.2), cx - 140 - k * 30, cy - ch - 120 - 60 * q, 1)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2970, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("drop", "bead"))


CAPTION = make_caption2(E, "💧", PH,
    "Beliau mengambil napas tiga kali ketika minum, (dan bersabda): cara ini lebih melegakan, lebih menyehatkan, dan lebih nikmat.",
    "Anas bin Malik berkata: Rasulullah shallallahu 'alaihi wa sallam bernapas tiga kali ketika minum, dan bersabda: \"Innahuu arwaa wa abra-u wa amra-u.\" (HR. Muslim no. 2028)",
    "#adabminum #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 297, "Tiga Tegukan", "Air", "innahuu arwaa wa abra-u wa amra-u", INK, ACC, 132, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
