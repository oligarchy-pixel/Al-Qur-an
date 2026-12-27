"""232 · Doa Nabi ‘Isa ‘alaihissalam: “Allaahumma rabbanaa anzil ‘alainaa maa-idatam minas samaa-i… warzuqnaa wa anta khairur raaziqiin” (QS. Al-Ma’idah: 114).
Gaya: hijau toska tua dengan aksen daun emas — hidangan bundar turun perlahan dari langit dalam berkas cahaya, lentera-lentera kecil di bawah menyala menyambutnya."""
from common import *
from rich2 import *

NAME = "232_doa_isa_anzil_alainaa_maa_idah"
INK = (236, 240, 230); ACC = (230, 190, 100); BG = (12, 52, 54)
PH = [("اللَّهُمَّ رَبَّنَا أَنْزِلْ عَلَيْنَا مَائِدَةً مِنَ السَّمَاءِ", "Allaahumma rabbanaa anzil ‘alainaa maa-idatam minas samaa-i", "Ya Allah, Rabb kami, turunkanlah kepada kami hidangan dari langit", 70),
      ("تَكُونُ لَنَا عِيدًا لِأَوَّلِنَا وَآخِرِنَا وَآيَةً مِنْكَ", "takuunu lanaa ‘iidal li-awwalinaa wa aakhirinaa wa aayatam mink", "yang akan menjadi hari raya bagi kami, bagi yang sekarang dan yang datang kemudian, serta menjadi tanda dari-Mu", 62),
      ("وَارْزُقْنَا وَأَنْتَ خَيْرُ الرَّازِقِينَ", "warzuqnaa wa anta khairur raaziqiin", "berilah kami rezeki, dan Engkaulah sebaik-baik pemberi rezeki", 88)]
REPS = 3
E = dict(no=232, title="Hidangan dari Langit", sub="Doa Nabi ‘Isa yang menjadi nama surat Al-Ma’idah",
         story=[("Para hawariyyun, pengikut setia Nabi ‘Isa, berkata:", "“Mampukah Rabbmu menurunkan hidangan dari langit?”"),
                ("‘Isa menasihati mereka agar bertakwa.", "Mereka berkata: “Kami ingin makan darinya dan hati kami tenang.”"),
                ("Maka ‘Isa berdoa dengan adab yang indah,", "dan menutupnya: “Engkaulah sebaik-baik pemberi rezeki”")],
         words=[("أَنْزِلْ", "turunkanlah"), ("مَائِدَةً", "hidangan"), ("عِيدًا", "hari raya"),
                ("لِأَوَّلِنَا", "bagi generasi awal kami"), ("آيَةً", "tanda"), ("الرَّازِقِينَ", "para pemberi rezeki")],
         tips=["Rezeki datang dari langit, dari sisi-Nya", "Mohon rezeki yang menjadi tanda kebesaran-Nya",
               "Engkau sebaik-baik pemberi rezeki", "Nikmat besar menuntut syukur yang besar",
               "Mintalah dengan adab, bukan menguji", "Hidangan hari ini pun turun atas izin-Nya"],
         msg=("Setiap hidangan di meja kita", "adalah rezeki yang diturunkan Allah"),
         dalil="Allah Ta’ala berfirman: “‘Isa putra Maryam berdoa: ‘Ya Allah, Rabb kami, turunkanlah kepada kami hidangan dari langit, yang akan menjadi hari raya bagi kami, yaitu bagi orang-orang yang bersama kami dan yang datang sesudah kami, dan menjadi tanda bagi kekuasaan Engkau; berilah kami rezeki, dan Engkaulah pemberi rezeki yang paling utama.’”",
         src="QS. AL-MA’IDAH: 114", says="", dsize=38,
         virt=[("Allah menjawab: “Sesungguhnya Aku akan menurunkan hidangan itu kepadamu.”", "QS. AL-MA’IDAH: 115"),
               ("Dan di langit terdapat rezekimu dan apa yang dijanjikan kepadamu.", "QS. ADZ-DZARIYAT: 22")],
         when=[("SAAT MEMOHON REZEKI", "Menyebut Allah sebagai sebaik-baik pemberi rezeki"),
               ("SAAT BERSYUKUR", "Di hari raya dan hari bahagia"),
               ("SAAT BUTUH KETENANGAN", "Memohon tanda yang menguatkan hati")],
         points=["Adab berdoa: dibuka dengan menyebut Allah dan Rabb.",
                 "Nikmat yang besar diiringi tanggung jawab untuk bersyukur.",
                 "Rezeki sejati datang dari sisi Allah, bukan dari makhluk."],
         reflect="Hidangan apa hari ini yang kumakan tanpa sempat menyadari bahwa itu turun dari Allah?",
         panel=(10, 44, 46, 244), dot_y=740, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
TX = 540

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (8, 40, 44)), (0.6, (14, 60, 62)), (1, (8, 36, 40))])
    d = ImageDraw.Draw(bg); rng = np.random.default_rng(232)
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(760, 1500); r = rng.uniform(0.8, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 240, 230, int(rng.uniform(60, 180))))
    d.polygon([(0, 1700)] + [(x, 1690 - 20 * math.sin(x / 120)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(6, 30, 32))
    _c["bg"] = bg
    tb = Image.new("RGBA", (520, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(tb)
    d.ellipse((10, 60, 510, 220), fill=(236, 200, 120)); d.ellipse((30, 70, 490, 200), fill=(250, 240, 220))
    for k in range(10):
        a = 2 * math.pi * k / 10; x = 260 + 200 * math.cos(a) * 0.8; y = 135 + 55 * math.sin(a) * 0.8
        d.ellipse((x - 30, y - 16, x + 30, y + 16), fill=(220, 210, 190))
    d.ellipse((200, 100, 320, 160), fill=(214, 150, 80)); d.ellipse((150, 110, 200, 140), fill=(130, 60, 40)); d.ellipse((320, 110, 370, 140), fill=(130, 60, 40))
    d.arc((10, 60, 510, 220), 0, 180, fill=(200, 150, 70), width=6)
    for k in range(14):
        a = math.pi * k / 13; d.ellipse((260 + 250 * math.cos(a) - 6, 140 + 80 * math.sin(a) - 6, 260 + 250 * math.cos(a) + 6, 140 + 80 * math.sin(a) + 6), fill=(230, 190, 100))
    _c["tb"] = tb
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    ty = 820 + 640 * ease(P)
    # taburan cahaya yang ikut turun
    d0 = ImageDraw.Draw(c)
    for k in range(26):
        ph = (t * 0.12 + k * 0.137) % 1
        x = TX + 300 * math.sin(k * 2.3) * (0.4 + 0.6 * ph)
        y = ty - 260 + 420 * ph
        r = 3 + 3 * math.sin(t * 3 + k) ** 2
        d0.ellipse((x - r, y - r, x + r, y + r), fill=(255, 226, 160, int(220 * (1 - ph))))
    paste(c, radial_glow(320, (255, 220, 150, 140), 2), TX, ty, 0.6)
    sway = 0 if cov else 2 * math.sin(t * 0.7)
    tb = A["tb"].rotate(sway, resample=Image.BICUBIC)
    c.alpha_composite(tb, (int(TX - tb.width / 2), int(ty - tb.height / 2)))
    d = ImageDraw.Draw(c)
    # lentera di bawah menyala
    for k in range(7):
        q = 1.0 if cov else clamp(P * 7.5 - k)
        x = 110 + k * 143; y = 1740 + 16 * math.sin(k * 1.7)
        d.line([(x, y - 60), (x, y - 30)], fill=(150, 120, 70), width=3)
        d.rounded_rectangle((x - 16, y - 30, x + 16, y + 14), 6, fill=mix((60, 70, 60), (255, 210, 120), q))
        if q > 0: paste(c, radial_glow(46, (255, 210, 130, 170), 2), x, y - 8, q * (0.85 + 0.15 * math.sin(t * 3 + k))); d = ImageDraw.Draw(c)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (261.6, 0.05)), 0.011, (600, 3000, 0.003), 2321)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 2322 + i), st + 0.2, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2350)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "🍽️", PH,
    "Ya Allah, Rabb kami, turunkanlah kepada kami hidangan dari langit, yang akan menjadi hari raya bagi kami, bagi yang sekarang dan yang datang kemudian, serta menjadi tanda dari-Mu. Berilah kami rezeki, dan Engkaulah sebaik-baik pemberi rezeki.",
    "Allah Ta'ala berfirman: \"'Isa putra Maryam berdoa: 'Ya Allah, Rabb kami, turunkanlah kepada kami hidangan dari langit, yang akan menjadi hari raya bagi kami, yaitu bagi orang-orang yang bersama kami dan yang datang sesudah kami, dan menjadi tanda bagi kekuasaan Engkau; berilah kami rezeki, dan Engkaulah pemberi rezeki yang paling utama.'\" (QS. Al-Ma'idah: 114)",
    "#doanabiisa #almaidah #doarezeki #doaquran #kisahnabi")


def cover(im):
    std_cover(im, BG, 232, "Hidangan", "dari Langit", "anzil ‘alainaa maa-idatam minas samaa-i", INK, ACC, 140, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
