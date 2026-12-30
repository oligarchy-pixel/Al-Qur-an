"""329 · Sabda pertama Rasulullah di Madinah: “Afsyus salaama wa ath‘imuth tha‘aam” — sebarkan salam, berilah makan, shalatlah di malam hari saat manusia tidur, niscaya kalian masuk surga dengan selamat (HR. Tirmidzi no. 2485; Ibnu Majah no. 1334).
Gaya: pop art halftone ala panel komik — empat panel berbingkai hitam tebal dengan latar titik-titik raster: balon kata “Assalaamu‘alaikum”, semangkuk makanan mengepul, jendela malam bercahaya di bawah bulan sabit, dan gerbang surga bertuliskan “bi salaam”; panel menyala bergiliran. Tanpa sosok manusia."""
from rich3 import *

NAME = "329_afsyus_salaam"
INK = (24, 24, 30); ACC = (226, 60, 70); BG = (252, 246, 230)
PH = [("أَفْشُوا السَّلَامَ وَأَطْعِمُوا الطَّعَامَ", "Afsyus salaama wa ath‘imuth tha‘aam", "Sebarkanlah salam dan berilah makan", 86)]
REPS = 13
E = dict(no=329, title="Sabda Pertama di Madinah", sub="Empat kunci masuk surga dengan selamat",
         story=[("Ketika Rasulullah shallallahu ‘alaihi wa sallam tiba di Madinah,", "orang-orang berbondong-bondong datang menyambut."),
                ("Abdullah bin Salam ikut datang, dan kalimat pertama", "yang ia dengar dari beliau adalah nasihat ini."),
                ("“Wahai manusia, sebarkan salam, berilah makan,", "shalatlah malam saat manusia tidur — masuklah surga dengan selamat.”")],
         words=[("أَفْشُوا", "sebarkanlah"), ("السَّلَامَ", "salam"), ("أَطْعِمُوا", "berilah makan"),
                ("نِيَامٌ", "sedang tidur"), ("بِسَلَامٍ", "dengan selamat")],
         tips=["Ucapkan salam kepada yang dikenal dan tidak", "Mulai salam lebih dulu",
               "Berbagi makanan dengan tetangga", "Undang orang lain makan bersama",
               "Bangun dua rakaat sebelum Subuh", "Amalkan ketiganya setiap hari"],
         msg=("Salam, makanan, dan shalat malam", "pintu surga yang terbuka lebar"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Wahai manusia, sebarkanlah salam, berilah makan, dan shalatlah (di malam hari) ketika manusia sedang tidur, niscaya kalian masuk surga dengan selamat.”",
         src="HR. TIRMIDZI NO. 2485", says="", dsize=42,
         virt=[("Kalian tidak akan masuk surga hingga beriman, dan tidak beriman hingga saling mencintai. Maukah kutunjukkan sesuatu yang membuat kalian saling mencintai? Sebarkan salam di antara kalian.", "HR. MUSLIM NO. 54"),
               ("Amalan Islam terbaik: memberi makan dan mengucapkan salam kepada yang engkau kenal dan yang tidak engkau kenal.", "HR. BUKHARI NO. 12")],
         when=[("SETIAP BERTEMU", "Sebarkan salam"),
               ("SAAT MAKAN", "Bagikan kepada sesama"),
               ("SEPERTIGA MALAM", "Shalat saat manusia tidur")],
         points=["Kalimat pertama Nabi di Madinah adalah ajakan kebaikan.",
                 "Salam menumbuhkan cinta antarsesama.",
                 "Tiga amalan ringan, surga balasannya."],
         reflect="Mana di antara ketiga amalan ini yang paling jarang aku kerjakan?",
         panel=(252, 248, 236, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
BOX = [(60, 860, 530, 1280), (550, 860, 1020, 1280), (60, 1300, 530, 1720), (550, 1300, 1020, 1720)]
PCOL = [(255, 214, 60), (90, 200, 230), (60, 60, 140), (240, 110, 150)]
CAP = ["SEBARKAN SALAM!", "BERI MAKAN!", "SHALAT MALAM!", "MASUK SURGA!"]


def halftone(w, h, col, dot, seed):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = 0.35 + 0.5 * (xx + yy) / (w + h)
    cx = (xx % dot) - dot / 2; cy = (yy % dot) - dot / 2
    r = np.hypot(cx, cy)
    on = r < (dot * 0.48 * g)
    base = np.array(col, np.float32)
    light = base * 0.55 + 255 * 0.45
    img = np.where(on[..., None], base[None, None], light[None, None])
    return Image.fromarray(img.astype(np.uint8)).convert("RGBA")


def draw_icon(d, k, x0, y0, x1, y1):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 10
    o = INK + (255,)
    if k == 0:
        d.rounded_rectangle((cx - 190, cy - 110, cx + 190, cy + 60), 60, fill=(255, 255, 255), outline=o, width=7)
        d.polygon([(cx - 60, cy + 54), (cx - 110, cy + 130), (cx - 10, cy + 56)], fill=(255, 255, 255), outline=o)
        d.line([(cx - 58, cy + 56), (cx - 12, cy + 56)], fill=(255, 255, 255), width=8)
        d.text((cx, cy - 46), "Assalaamu", font=font("serif", 46, 700), fill=o, anchor="mm")
        d.text((cx, cy + 6), "‘alaikum!", font=font("serif", 46, 700), fill=o, anchor="mm")
    elif k == 1:
        d.chord((cx - 150, cy - 70, cx + 150, cy + 150), 0, 180, fill=(250, 250, 250), outline=o, width=7)
        d.ellipse((cx - 150, cy - 10, cx + 150, cy + 70), fill=(240, 150, 60), outline=o, width=7)
        for i in (-60, 0, 60):
            d.arc((cx + i - 26, cy - 150, cx + i + 26, cy - 40), 100, 260, fill=o, width=7)
        d.rectangle((cx - 50, cy + 140, cx + 50, cy + 156), fill=o)
    elif k == 2:
        d.ellipse((cx + 70, cy - 160, cx + 170, cy - 60), fill=(255, 236, 140), outline=o, width=6)
        d.ellipse((cx + 100, cy - 170, cx + 190, cy - 80), fill=PCOL[2])
        d.rectangle((cx - 160, cy - 40, cx + 40, cy + 170), fill=(40, 40, 90), outline=o, width=7)
        d.rounded_rectangle((cx - 110, cy + 10, cx - 10, cy + 130), 40, fill=(255, 220, 120), outline=o, width=6)
        for i in range(5):
            sx, sy = cx - 150 + i * 70, cy - 150 + (i % 2) * 40
            d.polygon([(sx, sy - 14), (sx + 4, sy - 4), (sx + 14, sy), (sx + 4, sy + 4), (sx, sy + 14), (sx - 4, sy + 4), (sx - 14, sy), (sx - 4, sy - 4)], fill=(255, 250, 220))
        d.text((cx + 110, cy + 120), "z z z", font=font("hand", 40), fill=(220, 220, 255), anchor="mm")
    else:
        d.rectangle((cx - 150, cy - 40, cx + 150, cy + 170), fill=(255, 240, 200), outline=o, width=7)
        d.pieslice((cx - 150, cy - 190, cx + 150, cy + 110), 180, 360, fill=(255, 240, 200), outline=o, width=7)
        d.rectangle((cx - 143, cy - 46, cx + 143, cy - 34), fill=(255, 240, 200))
        d.pieslice((cx - 80, cy - 110, cx + 80, cy + 50), 180, 360, fill=(255, 200, 90), outline=o, width=6)
        d.rectangle((cx - 80, cy - 32, cx + 80, cy + 170), fill=(255, 200, 90), outline=o, width=6)
        d.text((cx, cy + 70), "bi salaam", font=font("hand", 44), fill=o, anchor="mm")


def assets():
    if _c: return _c
    c = halftone(W, H, (250, 220, 200), 14, 1)
    _c["bg"] = c
    panels = []
    for k, (x0, y0, x1, y1) in enumerate(BOX):
        w, h = x1 - x0, y1 - y0
        p = halftone(w, h, PCOL[k], 16, k)
        d = ImageDraw.Draw(p)
        draw_icon(d, k, 0, 0, w, h)
        d.rectangle((0, 0, w - 1, h - 1), outline=INK, width=9)
        d.polygon([(14, 14), (14 + 260, 14), (14 + 240, 64), (14, 64)], fill=(255, 255, 240), outline=INK)
        d.text((28, 40), CAP[k], font=font("sans", 26, 900), fill=INK, anchor="lm")
        panels.append(p)
    _c["panels"] = panels
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.0 if cov else (tt / 24.0) % 1
    on = int(cyc * 4)
    for k, (p, (x0, y0, x1, y1)) in enumerate(zip(A["panels"], BOX)):
        act = cov or k == on
        sc = 1.0 + (0.025 * ease(clamp(((cyc * 4) % 1) / 0.2)) if act and not cov else 0)
        a = 1.0 if act else 0.55
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        sh = Image.new("RGBA", (p.width, p.height), INK + (255,))
        paste(c, sh, cx + 14, cy + 14, a, sc)
        paste(c, p, cx, cy, 1.0, sc)
        if not act:
            dim = Image.new("RGBA", (p.width, p.height), (250, 246, 236, 130))
            paste(c, dim, cx, cy, 1.0, sc)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.82, BG + (240,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3290, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("pop", "paper"))


CAPTION = make_caption2(E, "🤝", PH,
    "Sebarkanlah salam dan berilah makan.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Wahai manusia, sebarkanlah salam, berilah makan, dan shalatlah ketika manusia sedang tidur, niscaya kalian masuk surga dengan selamat.\" (HR. Tirmidzi no. 2485)",
    "#sebarkansalam #berbagimakanan #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 329, "Sabda Pertama", "di Madinah", "afsyus salaam", INK, ACC, 120, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
