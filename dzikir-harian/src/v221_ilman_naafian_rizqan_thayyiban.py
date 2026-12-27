"""221 · Doa setelah shalat Subuh: “Allaahumma innii as-aluka ‘ilman naafi‘aa, wa rizqan thayyibaa, wa ‘amalan mutaqabbalaa” (HR. Ibnu Majah no. 925, Ahmad no. 26602; shahih).
Gaya: meja pagi isometrik di depan jendela fajar — tiga toples kaca berlabel ILMU, RIZKI, AMAL terisi cahaya perlahan seiring dzikir; uap teh dan buku terbuka."""
from common import *
from rich2 import *

NAME = "221_ilman_naafian_rizqan_thayyiban"
INK = (50, 46, 60); ACC = (204, 120, 70); BG = (246, 236, 222)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا", "Allaahumma innii as-aluka ‘ilman naafi‘aa", "Ya Allah, sungguh aku memohon kepada-Mu ilmu yang bermanfaat", 90),
      ("وَرِزْقًا طَيِّبًا، وَعَمَلًا مُتَقَبَّلًا", "wa rizqan thayyibaa, wa ‘amalan mutaqabbalaa", "rezeki yang baik, dan amal yang diterima", 92)]
REPS = 5
E = dict(no=221, title="Tiga Permintaan Setiap Pagi", sub="Doa Rasulullah setiap selesai shalat Subuh",
         story=[("Ummu Salamah menceritakan kebiasaan Rasulullah:", "setiap kali salam dari shalat Subuh…"),
                ("Beliau tidak langsung beranjak.", "Beliau memohon tiga hal untuk hari yang baru"),
                ("Ilmu, rezeki, dan amal.", "Tiga bekal yang menentukan nilai sebuah hari")],
         words=[("عِلْمًا", "ilmu"), ("نَافِعًا", "yang bermanfaat"), ("رِزْقًا", "rezeki"),
                ("طَيِّبًا", "yang baik, halal"), ("عَمَلًا", "amal"), ("مُتَقَبَّلًا", "yang diterima")],
         tips=["Ilmu yang mengubah diriku, bukan sekadar hafalan", "Rezeki halal yang menenangkan hati",
               "Amal kecil yang ikhlas lebih berharga", "Hari ini kuserahkan kepada-Mu sejak pagi",
               "Ilmu dahulu, lalu rezeki, lalu amal"],
         msg=("Awali hari dengan meminta", "yang paling berharga"),
         dalil="Dari Ummu Salamah radhiyallahu ‘anha, bahwa Nabi shallallahu ‘alaihi wa sallam apabila selesai salam dari shalat Subuh, beliau mengucapkan: “Allaahumma innii as-aluka ‘ilman naafi‘an, wa rizqan thayyiban, wa ‘amalan mutaqabbalan.”",
         src="HR. IBNU MAJAH NO. 925 · AHMAD NO. 26602", says="", dsize=42,
         virt=[("Ilmu yang bermanfaat termasuk amal yang pahalanya terus mengalir setelah wafat.", "HR. MUSLIM NO. 1631"),
               ("Allah Mahabaik dan tidak menerima kecuali yang baik.", "HR. MUSLIM NO. 1015")],
         when=[("SETELAH SALAM SUBUH", "Sebelum beranjak dari tempat shalat"),
               ("AWAL HARI", "Sebelum berangkat belajar atau bekerja"),
               ("SAAT MENCARI NAFKAH", "Mengingatkan agar rezeki tetap halal")],
         points=["Ilmu yang bermanfaat adalah yang diamalkan.",
                 "Rezeki yang thayyib lebih utama daripada yang banyak.",
                 "Amal baru bernilai jika diterima oleh Allah."],
         reflect="Dari tiga hal ini, mana yang paling sering kulupakan saat memulai hari?",
         panel=(250, 244, 234, 248), dot_y=650, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
JARS = [(270, "ILMU", (120, 170, 220)), (540, "RIZKI", (130, 190, 120)), (810, "AMAL", (240, 180, 90))]
JY, JW, JH = 1522, 190, 250

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (248, 236, 222)), (1, (236, 220, 200))])
    d = ImageDraw.Draw(bg)
    # jendela fajar
    win = vgrad(560, 320, [(0, (150, 170, 220)), (0.55, (250, 190, 160)), (1, (255, 226, 170))])
    wd = ImageDraw.Draw(win); wd.ellipse((220, 220, 340, 340), fill=(255, 240, 200))
    for k in range(3): wd.polygon([(0, 270 + k * 18), (180 + k * 120, 220 + k * 26), (560, 290 + k * 10), (560, 320), (0, 320)], fill=(120 - k * 20, 110 - k * 15, 140 - k * 10))
    bg.paste(win, (260, 830))
    d.rectangle((250, 820, 830, 1160), outline=(250, 250, 246), width=18)
    d.line([(540, 820), (540, 1160)], fill=(250, 250, 246), width=12); d.line([(250, 990), (830, 990)], fill=(250, 250, 246), width=12)
    # meja
    d.rectangle((0, 1530, W, H), fill=(196, 150, 110)); d.rectangle((0, 1520, W, 1545), fill=(214, 170, 128))
    # buku terbuka
    d.polygon([(60, 1650), (250, 1620), (250, 1700), (60, 1730)], fill=(250, 248, 240)); d.polygon([(250, 1620), (440, 1650), (440, 1730), (250, 1700)], fill=(240, 236, 226))
    for k in range(5): d.line([(80, 1660 + k * 12), (230, 1634 + k * 12)], fill=(190, 180, 170), width=2); d.line([(270, 1634 + k * 12), (420, 1660 + k * 12)], fill=(190, 180, 170), width=2)
    # cangkir
    d.rounded_rectangle((740, 1640, 860, 1740), 18, fill=(250, 250, 246)); d.arc((840, 1660, 900, 1720), -90, 90, fill=(250, 250, 246), width=12)
    d.ellipse((750, 1630, 850, 1656), fill=(170, 110, 70))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    nl = len(SEQ)
    lv = [0.0, 0.0, 0.0]
    for i, (s, e, _) in enumerate(SEQ):
        u = clamp((t - s) / (e - s))
        if i % 2 == 0: lv[0] += u / REPS
        else: lv[1] += u / REPS; lv[2] += clamp(u * 1.4 - 0.4) / REPS
    if cov: lv = [0.8, 0.65, 0.5]
    for k, (x, lab, col) in enumerate(JARS):
        x0, y0 = x - JW / 2, JY - JH
        h = (JH - 60) * min(1, lv[k])
        if h > 1:
            d.rounded_rectangle((x0 + 12, JY - 12 - h, x0 + JW - 12, JY - 12), 18, fill=col)
            d.ellipse((x0 + 12, JY - 22 - h, x0 + JW - 12, JY - 2 - h), fill=tuple(min(255, v + 40) for v in col))
            for j in range(3):
                a = t * 1.2 + j * 2.1 + k
                px = x + 50 * math.sin(a); py = JY - 12 - h * ((j * 0.33 + t * 0.15) % 1)
                d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=(255, 255, 255, 180))
        if lv[k] >= 0.999: paste(c, radial_glow(150, col + (110,), 2), x, JY - JH / 2, 0.6 + 0.3 * math.sin(t * 2 + k))
        d = ImageDraw.Draw(c)
        G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
        gd.rounded_rectangle((x0, y0, x0 + JW, JY), 30, outline=(255, 255, 255, 220), width=6)
        gd.rounded_rectangle((x0 + 20, y0 - 36, x0 + JW - 20, y0 + 4), 10, fill=(150, 100, 70, 255))
        gd.line([(x0 + 26, y0 + 40), (x0 + 26, JY - 50)], fill=(255, 255, 255, 120), width=8)
        gd.rounded_rectangle((x - 70, JY - 150, x + 70, JY - 100), 8, fill=(255, 250, 240, 235))
        c.alpha_composite(G); d = ImageDraw.Draw(c)
        tf = font("sans", 26, 700); tw = d.textlength(lab, font=tf)
        d.text((x - tw / 2, JY - 140), lab, font=tf, fill=INK)
    # uap teh
    for j in range(3):
        y = 1610 - ((t * 30 + j * 40) % 120); a = clamp(1 - (1610 - y) / 120)
        d.ellipse((790 + 10 * math.sin(t + j) - 10, y - 10, 790 + 10 * math.sin(t + j) + 10, y + 10), fill=(255, 255, 255, int(120 * a)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (329.6, 0.05)), 0.010, (2000, 6000, 0.002), 2211)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for k in range(4): place(s, sfx("drop", 2212 + i * 4 + k), st + 0.4 + k * 0.7, 0.03, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2240)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌅", PH,
    "Ya Allah, sungguh aku memohon kepada-Mu ilmu yang bermanfaat, rezeki yang baik, dan amal yang diterima.",
    "Dari Ummu Salamah radhiyallahu 'anha, bahwa Nabi shallallahu 'alaihi wa sallam apabila selesai salam dari shalat Subuh, beliau mengucapkan: \"Allaahumma innii as-aluka 'ilman naafi'an, wa rizqan thayyiban, wa 'amalan mutaqabbalan.\" (HR. Ibnu Majah no. 925, Ahmad no. 26602)",
    "#doasetelahsubuh #ilmubermanfaat #rezekihalal #dzikirpagi #doaharian")


def cover(im):
    std_cover(im, BG, 221, "Tiga Permintaan", "di Awal Hari", "‘ilman naafi‘aa, wa rizqan thayyibaa, wa ‘amalan mutaqabbalaa", INK, ACC, 120, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
