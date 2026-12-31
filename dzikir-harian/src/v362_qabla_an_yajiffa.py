"""362 · Menunaikan upah pekerja — “A‘thul ajiira ajrahu qabla an yajiffa ‘araquh” (HR. Ibnu Majah no. 2443); dalam hadits qudsi, Allah menjadi musuh bagi orang yang mempekerjakan lalu tidak membayar upahnya (HR. Bukhari no. 2227). Kisah tiga orang di gua: salah satunya menyimpan upah pekerja yang pergi, mengembangkannya menjadi unta, sapi, dan kambing, lalu menyerahkan semuanya (HR. Bukhari no. 2272).
Gaya: makro 3D lembut di gurun siang — setetes keringat besar yang berkilau membiaskan cahaya di atas batu hangat, mengecil perlahan karena panas; sebuah kantong upah meluncur tiba sebelum tetes itu kering, tanda centang muncul. Di latar, ternak kecil bertambah satu per satu, mengenang upah yang dijaga dan dikembangkan. Tanpa sosok manusia."""
from rich3 import *

NAME = "362_qabla_an_yajiffa"
INK = (70, 46, 30); ACC = (220, 120, 50); BG = (252, 236, 212)
PH = [("أَعْطُوا الْأَجِيرَ أَجْرَهُ قَبْلَ أَنْ يَجِفَّ عَرَقُهُ", "A‘thul ajiira ajrahu qabla an yajiffa ‘araquh", "Berikanlah upah pekerja sebelum keringatnya kering", 72)]
REPS = 10
E = dict(no=362, title="Upah Sebelum Keringat Kering", sub="Menyegerakan hak pekerja",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam menceritakan tiga orang yang terkurung di gua.", "Masing-masing berdoa dengan amal terbaiknya."),
                ("Salah seorang berkata: “Ya Allah, aku pernah menyimpan upah pekerja yang pergi.", "Aku kembangkan hingga menjadi unta, sapi, kambing, dan penggembalanya.”"),
                ("“Ketika ia kembali, kuserahkan semuanya.” Batu pun bergeser,", "dan mereka keluar dengan selamat.")],
         words=[("أَعْطُوا", "berikanlah"), ("الْأَجِيرَ", "pekerja"), ("أَجْرَهُ", "upahnya"),
                ("يَجِفَّ", "kering"), ("عَرَقُهُ", "keringatnya")],
         tips=["Bayar upah tepat waktu, bahkan lebih cepat", "Sepakati upah dengan jelas di awal",
               "Jangan menunda gaji tanpa uzur", "Beri bonus untuk kerja yang baik",
               "Hormati pekerja rumah tangga", "Doakan keberkahan untuk yang bekerja untukmu"],
         msg=("Hak dibayar sebelum kering", "keberkahan tidak tertunda"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Allah Ta'ala berfirman: Tiga golongan yang Aku menjadi musuh mereka pada hari kiamat... dan seseorang yang mempekerjakan pekerja, lalu pekerja itu menyelesaikan tugasnya namun ia tidak memberikan upahnya.”",
         src="HR. BUKHARI NO. 2227", says="", dsize=38,
         virt=[("Berikanlah upah pekerja sebelum keringatnya kering.", "HR. IBNU MAJAH NO. 2443"),
               ("Menunda-nunda pembayaran oleh orang yang mampu adalah kezaliman.", "HR. BUKHARI NO. 2287")],
         when=[("SAAT MEMPEKERJAKAN", "Jelaskan upah di awal"),
               ("SETELAH SELESAI", "Bayar segera"),
               ("SAAT MAMPU", "Jangan menunda")],
         points=["Upah pekerja harus disegerakan.",
                 "Menunda hak orang adalah kezaliman.",
                 "Menjaga hak pekerja dapat menjadi wasilah doa."],
         reflect="Adakah hak orang lain yang masih kutunda pembayarannya?",
         panel=(254, 244, 228, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
DX, DY = W / 2, 1400


def drop_img(r):
    s = int(r * 3); im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    cx, cy = s / 2, s * 0.58
    dx, dy = (xx - cx) / r, (yy - cy) / r
    tip = np.clip((cy - yy) / (r * 1.4), 0, 1)
    inside = (dx ** 2 / (1 - tip * 0.9 + 1e-3) ** 2 + np.where(dy > 0, dy ** 2, (dy / 1.4) ** 2)) < 1
    shade = np.clip(0.55 + 0.45 * (-dx * 0.5 - dy * 0.6), 0, 1)
    rgb = np.stack([180 + 60 * shade, 214 + 30 * shade, 240 + 10 * shade], -1)
    a = inside.astype(np.float32) * (150 + 90 * (1 - shade))
    arr = np.dstack([rgb, a]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA").filter(ImageFilter.GaussianBlur(1.2))
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r * 0.55, cy - r * 0.55, cx - r * 0.2, cy - r * 0.15), fill=(255, 255, 255, 220))
    d.ellipse((cx + r * 0.2, cy + r * 0.35, cx + r * 0.5, cy + r * 0.55), fill=(255, 255, 255, 120))
    return im


def sheep(d, x, y, s, a):
    d.ellipse((x - 26 * s, y - 16 * s, x + 26 * s, y + 16 * s), fill=(250, 246, 236, a), outline=(120, 90, 60, a), width=2)
    d.ellipse((x + 18 * s, y - 14 * s, x + 34 * s, y + 2 * s), fill=(90, 70, 60, a))
    for k in (-14, -4, 8, 18):
        d.line([(x + k * s, y + 14 * s), (x + k * s, y + 28 * s)], fill=(90, 70, 60, a), width=3)


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (252, 220, 170, 255)), (0.55, (250, 236, 210, 255)), (1, (236, 200, 150, 255))]))
    d = ImageDraw.Draw(c)
    d.polygon([(0, 1250), (250, 1200), (520, 1240), (800, 1190), (W, 1230), (W, H), (0, H)], fill=(236, 190, 130))
    d.polygon([(0, 1320), (300, 1290), (640, 1330), (W, 1300), (W, H), (0, H)], fill=(226, 176, 116))
    # batu tempat tetes
    d.ellipse((DX - 260, DY + 40, DX + 260, DY + 200), fill=(170, 130, 100))
    d.ellipse((DX - 240, DY + 30, DX + 240, DY + 150), fill=(196, 156, 120))
    _c["bg"] = c
    _c["drop"] = drop_img(120)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 50 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.6 if cov else (tt / 36.0) % 1
    # matahari bergerak
    sx = 140 + 800 * cyc; sy = 1000 - 80 * math.sin(math.pi * cyc)
    paste(c, radial_glow(160, (255, 230, 150, 160), 1.4), sx, sy, 1)
    d.ellipse((sx - 50, sy - 50, sx + 50, sy + 50), fill=(255, 240, 190))
    # gelombang panas
    for k in range(4):
        y = 1180 + k * 30
        pts = [(x, y + 6 * math.sin(x / 40 + tt * 3 + k)) for x in range(0, W, 20)]
        d.line(pts, fill=(255, 240, 220, 60), width=2)
    paid = cyc > 0.42
    shrink = 1 - 0.55 * clamp(cyc / 0.42) if not paid else 0.45 + 0.55 * 0
    shrink = max(0.45, shrink) if not paid else 0.45
    if cyc < 0.95:
        paste(c, A["drop"], DX, DY - 20, 1 - clamp((cyc - 0.88) / 0.07), shrink)
    # kantong upah meluncur
    u = ease(clamp((cyc - 0.25) / 0.17))
    if u > 0:
        bx = -120 + (DX - 230 + 120) * u; by = DY + 40
        d.polygon([(bx - 50, by - 40), (bx + 50, by - 40), (bx + 70, by + 50), (bx - 70, by + 50)], fill=(150, 96, 60), outline=(90, 56, 30), width=3)
        d.rectangle((bx - 40, by - 54, bx + 40, by - 38), fill=(220, 170, 80))
        d.text((bx, by + 8), "UPAH", font=font("sans", 22, 800), fill=(250, 230, 180), anchor="mm")
    if paid:
        a = int(255 * clamp((cyc - 0.42) / 0.06) * (1 - clamp((cyc - 0.94) / 0.06)))
        d.line([(DX + 150, DY - 60), (DX + 185, DY - 25), (DX + 250, DY - 110)], fill=(60, 150, 90, a), width=14)
        d.text((DX + 200, DY - 160), "sebelum kering", font=font("hand", 42), fill=(60, 120, 80, a), anchor="mm")
    # ternak bertambah (kisah tiga orang di gua)
    n_sheep = int(clamp((cyc - 0.5) / 0.4) * 8)
    for k in range(n_sheep):
        x = 110 + k * 122; y = 1620 + (k % 2) * 34
        sheep(d, x, y, 1.35, 235)
    if n_sheep:
        d.text((W / 2 - 170, 1222), "upah yang dijaga, dikembangkan", font=font("hand", 36), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3620, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("drop", "bead"))


CAPTION = make_caption2(E, "💧", PH,
    "Berikanlah upah pekerja sebelum keringatnya kering.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Berikanlah upah pekerja sebelum keringatnya kering.\" (HR. Ibnu Majah no. 2443)",
    "#upahpekerja #keadilan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 362, "Upah Sebelum", "Keringat Kering", "qabla an yajiffa ‘araquh", INK, ACC, 112, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
