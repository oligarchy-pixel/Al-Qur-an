"""370 · Manisnya iman — “Tsalaatsun man kunna fiihi wajada halaawatal iimaan”: Allah dan Rasul-Nya lebih ia cintai daripada selain keduanya; mencintai seseorang hanya karena Allah; dan benci kembali kepada kekufuran sebagaimana benci dilemparkan ke dalam api (HR. Bukhari no. 16; Muslim no. 43). Episode penutup seri akhlak dan amalan Rasulullah.
Gaya: sarang madu heksagonal keemasan dengan cahaya tembus — kamera perlahan menyusuri sel-sel lilin; tiga sel istimewa terisi madu bercahaya satu per satu sesuai tiga perkara dalam hadits, masing-masing diberi label; tetes madu mengalir ke bawah ke sebuah mangkuk; lebah-lebah kecil berupa titik cahaya beterbangan. Tanpa sosok manusia."""
from rich3 import *

NAME = "370_halaawatul_iimaan"
INK = (60, 36, 10); ACC = (200, 110, 10); BG = (252, 236, 196)
PH = [("ثَلَاثٌ مَنْ كُنَّ فِيهِ وَجَدَ حَلَاوَةَ الْإِيمَانِ", "Tsalaatsun man kunna fiihi wajada halaawatal iimaan", "Tiga perkara, siapa yang memilikinya akan merasakan manisnya iman", 66)]
REPS = 10
E = dict(no=370, title="Manisnya Iman", sub="Tiga perkara yang menghadirkan rasa manis",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: Tiga perkara, siapa yang memilikinya", "akan merasakan manisnya iman."),
                ("Pertama: Allah dan Rasul-Nya lebih ia cintai daripada selain keduanya.", "Kedua: mencintai seseorang semata-mata karena Allah."),
                ("Ketiga: benci kembali kepada kekufuran", "sebagaimana ia benci dilemparkan ke dalam api.")],
         words=[("ثَلَاثٌ", "tiga perkara"), ("وَجَدَ", "merasakan"), ("حَلَاوَةَ", "manisnya"),
                ("الْإِيمَانِ", "iman"), ("أَحَبَّ", "lebih dicintai")],
         tips=["Dahulukan perintah Allah di atas keinginan", "Pelajari sirah Rasulullah agar makin cinta",
               "Bersahabat karena Allah, bukan karena dunia", "Jaga diri dari hal yang merusak iman",
               "Perbanyak shalawat kepada Rasulullah", "Syukuri nikmat iman setiap hari"],
         msg=("Tiga sel terisi cahaya", "iman terasa manis di hati"),
         dalil="Allah Ta'ala berfirman: “Katakanlah: Jika bapak-bapakmu, anak-anakmu, saudara-saudaramu, istri-istrimu, keluargamu, harta yang kamu usahakan, perdagangan yang kamu khawatirkan kerugiannya, dan rumah yang kamu sukai lebih kamu cintai daripada Allah dan Rasul-Nya serta berjihad di jalan-Nya, maka tunggulah sampai Allah mendatangkan keputusan-Nya.”",
         src="QS. AT-TAUBAH: 24", says="", dsize=34,
         virt=[("Akan merasakan lezatnya iman orang yang ridha Allah sebagai Rabb, Islam sebagai agama, dan Muhammad sebagai rasul.", "HR. MUSLIM NO. 34"),
               ("Tidak beriman salah seorang dari kalian hingga aku lebih ia cintai daripada orang tuanya, anaknya, dan seluruh manusia.", "HR. BUKHARI NO. 15")],
         when=[("SETIAP PAGI", "Ucapkan radhiitu billaahi rabbaa"),
               ("SAAT BERSAHABAT", "Niatkan karena Allah"),
               ("SAAT DIUJI", "Teguhkan iman")],
         points=["Cinta kepada Allah dan Rasul-Nya di atas segalanya.",
                 "Mencintai sesama karena Allah.",
                 "Benci kepada kekufuran seperti benci kepada api."],
         reflect="Sudahkah aku merasakan manisnya iman dalam ibadahku?",
         panel=(254, 244, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
HR = 74                    # radius heksagon
SPECIAL = [(-2, 0, "cinta Allah\ndan Rasul-Nya"), (2, -2, "cinta\nkarena Allah"), (0, 1, "benci\nkekufuran")]


def hex_pts(cx, cy, r):
    return [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]


def cell_xy(q, r):
    x = W / 2 + q * HR * 1.5
    y = 1260 + (r + q * 0.5) * HR * math.sqrt(3)
    return x, y


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (250, 220, 150, 255)), (0.6, (240, 180, 80, 255)), (1, (200, 120, 30, 255))]))
    d = ImageDraw.Draw(c)
    for q in range(-6, 7):
        for r in range(-8, 8):
            x, y = cell_xy(q, r)
            if 860 < y < 1720 and -100 < x < W + 100:
                d.polygon(hex_pts(x, y, HR - 4), fill=(236, 170, 60), outline=(170, 100, 20))
                d.polygon(hex_pts(x, y, HR - 18), fill=(214, 140, 40))
                d.line([hex_pts(x, y, HR - 18)[3], hex_pts(x, y, HR - 18)[4], hex_pts(x, y, HR - 18)[5]], fill=(250, 210, 120), width=3)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.8 if cov else (tt / 42.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    for i, (q, r, lab) in enumerate(SPECIAL):
        x, y = cell_xy(q, r)
        f = ease(clamp((cyc - 0.06 - i * 0.18) / 0.15)) * fade
        if f > 0:
            paste(c, radial_glow(150, (255, 220, 120, int(170 * f)), 1.4), x, y, 1)
            hp = hex_pts(x, y, HR - 18)
            # madu terisi dari bawah
            lvl = y + (HR - 18) * (1 - 2 * f)
            mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
            md.polygon(hp, fill=255); md.rectangle((0, 0, W, lvl), fill=0)
            honey = Image.new("RGBA", (W, H), (255, 190, 40, 255))
            c.paste(honey, (0, 0), mask)
            d = ImageDraw.Draw(c)
            d.ellipse((x - 20, lvl + 6, x + 4, lvl + 18), fill=(255, 240, 180, int(200 * f)))
            lines = lab.split("\n")
            d.rounded_rectangle((x - 120, y + HR - 4, x + 120, y + HR + 84), 18, fill=(255, 246, 222, int(235 * f)), outline=ACC + (int(255 * f),), width=2)
            for j, ln in enumerate(lines):
                d.text((x, y + HR + 20 + j * 40), ln, font=font("hand", 38), fill=INK + (int(255 * f),), anchor="mm")
            # tetes madu mengalir
            if f > 0.9:
                for k in range(3):
                    u = ((tt * 0.3 + k / 3 + i * 0.2) % 1)
                    yy = y + HR + 90 + u * (1590 - y - HR - 90)
                    if yy < 1590:
                        d.ellipse((x - 7, yy - 7, x + 7, yy + 11), fill=(255, 180, 40, int(230 * (1 - u * 0.5))))
    # mangkuk penampung
    d.chord((W / 2 - 240, 1562, W / 2 + 240, 1672), 0, 180, fill=(120, 70, 30), outline=(70, 40, 16), width=4)
    full = clamp((cyc - 0.6) / 0.3) * fade
    d.ellipse((W / 2 - 230, 1602, W / 2 + 230, 1632), fill=(int(150 + 105 * full), int(90 + 100 * full), int(30 + 10 * full)))
    # lebah cahaya
    for k in range(7):
        bx = W / 2 + 420 * math.sin(tt * 0.3 + k * 0.9) * math.cos(tt * 0.17 + k)
        by = 1200 + 260 * math.sin(tt * 0.23 + k * 1.7)
        paste(c, radial_glow(16, (255, 250, 210, 220), 1.6), bx, by, 1)
    d.text((W / 2, 1712), "manisnya iman", font=font("hand", 46), fill=(255, 248, 225), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3700, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("drop", "sparkle"))


CAPTION = make_caption2(E, "🍯", PH,
    "Tiga perkara yang menghadirkan manisnya iman.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tiga perkara, siapa yang memilikinya akan merasakan manisnya iman: Allah dan Rasul-Nya lebih ia cintai daripada selain keduanya, ia mencintai seseorang hanya karena Allah, dan ia benci kembali kepada kekufuran sebagaimana ia benci dilemparkan ke dalam api.\" (HR. Bukhari no. 16; Muslim no. 43)",
    "#manisnyaiman #cintaallah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 370, "Manisnya", "Iman", "halaawatul iimaan", INK, ACC, 132, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
