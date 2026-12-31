"""369 · Menjaga pandangan — “Qul lil mu'miniina yaghudhdhuu min abshaarihim wa yahfazhuu furuujahum” (QS. An-Nur: 30). Jarir bin Abdillah bertanya tentang pandangan tiba-tiba, maka Rasulullah memerintahkannya untuk memalingkan pandangan (HR. Muslim no. 2159). Kepada Ali beliau bersabda: “Jangan ikuti pandangan dengan pandangan berikutnya; yang pertama untukmu, yang kedua bukan” (HR. Abu Dawud no. 2149).
Gaya: diagram teknik optik bergaris biru-putih di atas latar gelap — bilah-bilah diafragma kamera (aperture) berputar membuka dan menutup; berkas cahaya masuk melalui lensa; ketika berkas yang buram/berbahaya datang, diafragma menutup perlahan dan lensa berpaling ke arah cahaya yang jernih; panel angka f-stop berubah. Tanpa sosok manusia."""
from rich3 import *
from PIL import ImageChops

NAME = "369_yaghudhdhuu_min_abshaarihim"
INK = (220, 236, 250); ACC = (110, 200, 250); BG = (12, 20, 36)
PH = [("قُلْ لِلْمُؤْمِنِينَ يَغُضُّوا مِنْ أَبْصَارِهِمْ", "Qul lil mu'miniina yaghudhdhuu min abshaarihim", "Katakanlah kepada orang beriman agar menundukkan pandangannya", 84)]
REPS = 12
E = dict(no=369, title="Menjaga Pandangan", sub="Menutup diafragma dari yang haram",
         story=[("Jarir bin Abdillah bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam", "tentang pandangan yang tiba-tiba tanpa sengaja."),
                ("Beliau memerintahkan: “Palingkanlah pandanganmu.”", "Jangan biarkan pandangan pertama berlanjut."),
                ("Kepada Ali beliau berpesan: “Jangan ikuti pandangan dengan pandangan berikutnya.", "Yang pertama untukmu, yang kedua bukan untukmu.”")],
         words=[("يَغُضُّوا", "menundukkan"), ("أَبْصَارِهِمْ", "pandangan mereka"), ("يَحْفَظُوا", "menjaga"),
                ("أَزْكَى", "lebih suci"), ("خَبِيرٌ", "Maha Mengetahui")],
         tips=["Palingkan pandangan pada kesempatan pertama", "Saring tontonan dan media sosial",
               "Isi mata dengan membaca Al-Qur'an", "Hindari tempat yang memancing pandangan haram",
               "Perbanyak puasa untuk menundukkan nafsu", "Ingat bahwa mata kelak menjadi saksi"],
         msg=("Diafragma ditutup, hati terjaga", "pandangan dipalingkan, iman bersinar"),
         dalil="Allah Ta'ala berfirman: “Katakanlah kepada laki-laki yang beriman agar mereka menundukkan pandangannya dan memelihara kemaluannya; yang demikian itu lebih suci bagi mereka. Sungguh, Allah Maha Mengetahui apa yang mereka perbuat.”",
         src="QS. AN-NUR: 30", says="", dsize=38,
         virt=[("Jangan ikuti pandangan dengan pandangan berikutnya. Yang pertama untukmu, yang kedua bukan untukmu.", "HR. ABU DAWUD NO. 2149"),
               ("Sungguh, pendengaran, penglihatan, dan hati, semuanya itu akan diminta pertanggungjawabannya.", "QS. AL-ISRA': 36")],
         when=[("DI JALAN", "Tundukkan pandangan"),
               ("DI LAYAR", "Pilih yang bermanfaat"),
               ("TIBA-TIBA MELIHAT", "Segera palingkan")],
         points=["Menundukkan pandangan adalah perintah Allah.",
                 "Pandangan pertama dimaafkan, yang kedua tidak.",
                 "Mata akan dimintai pertanggungjawaban."],
         reflect="Apa yang paling sering mengambil pandanganku, dan bagaimana menjaganya?",
         panel=(20, 32, 54, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, R = W / 2, 1300, 300
NBL = 8


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for x in range(0, W, 40): d.line([(x, 880), (x, H)], fill=(22, 34, 56), width=1)
    for y in range(880, H, 40): d.line([(0, y), (W, y)], fill=(22, 34, 56), width=1)
    for x in range(0, W, 200): d.line([(x, 880), (x, H)], fill=(30, 46, 74), width=2)
    for y in range(880, H, 200): d.line([(0, y), (W, y)], fill=(30, 46, 74), width=2)
    # cincin lensa
    d.ellipse((CX - R - 40, CY - R - 40, CX + R + 40, CY + R + 40), outline=ACC, width=4)
    d.ellipse((CX - R - 20, CY - R - 20, CX + R + 20, CY + R + 20), outline=(60, 110, 150), width=2)
    for k in range(60):
        th = math.radians(k * 6)
        r0 = R + 40; r1 = R + (56 if k % 5 == 0 else 48)
        d.line([(CX + r0 * math.cos(th), CY + r0 * math.sin(th)), (CX + r1 * math.cos(th), CY + r1 * math.sin(th))], fill=ACC, width=2)
    d.text((70, 940), "FIG. 7 — DIAFRAGMA PANDANGAN", font=font("mono", 26), fill=INK, anchor="lm")
    _c["bg"] = c
    return _c


def blades(open_r):
    """Kembalikan poligon bilah diafragma untuk bukaan radius open_r."""
    polys = []
    for k in range(NBL):
        th = 2 * math.pi * k / NBL
        th2 = th + 2 * math.pi / NBL
        # titik dalam pada lingkaran bukaan, titik luar di tepi lensa
        a = (CX + open_r * math.cos(th), CY + open_r * math.sin(th))
        b = (CX + open_r * math.cos(th2 + 0.5), CY + open_r * math.sin(th2 + 0.5))
        o1 = (CX + (R + 6) * math.cos(th - 0.6), CY + (R + 6) * math.sin(th - 0.6))
        o2 = (CX + (R + 6) * math.cos(th2 + 0.9), CY + (R + 6) * math.sin(th2 + 0.9))
        polys.append([a, b, o2, o1])
    return polys


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 20 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.75 if cov else (tt / 30.0) % 1
    # fase: 0-0.3 cahaya jernih (terbuka), 0.3-0.5 berkas buram datang -> menutup, 0.5-0.7 tertutup & berpaling, 0.7-1 terbuka lagi ke cahaya jernih
    if cyc < 0.3: op = 1.0
    elif cyc < 0.45: op = 1 - 0.9 * ease((cyc - 0.3) / 0.15)
    elif cyc < 0.7: op = 0.1
    else: op = 0.1 + 0.9 * ease(clamp((cyc - 0.7) / 0.15))
    open_r = 30 + (R - 60) * op
    bad = clamp((cyc - 0.25) / 0.08) * (1 - clamp((cyc - 0.55) / 0.1))
    good = 1 - bad
    # berkas cahaya masuk dari kiri atas
    for k in range(7):
        y0 = 1000 + k * 40
        col = (int(250 * good + 200 * bad), int(240 * good + 80 * bad), int(200 * good + 90 * bad))
        a = int(120 * (0.5 + 0.5 * math.sin(tt * 2 + k)))
        d.line([(0, y0), (CX, CY - 60 + k * 20)], fill=col + (a,), width=4)
    # isi lensa (yang terlihat melalui bukaan)
    lens = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
    if good > 0.5:
        ld.ellipse((CX - R, CY - R, CX + R, CY + R), fill=(40, 90, 130, 255))
        for k in range(6):
            rr = R * (1 - k / 6)
            ld.ellipse((CX - rr, CY - rr, CX + rr, CY + rr), outline=(120, 200, 250, 120), width=2)
        ld.ellipse((CX - 80, CY - 80, CX + 80, CY + 80), fill=(250, 240, 200, 200))
    else:
        ld.ellipse((CX - R, CY - R, CX + R, CY + R), fill=(110, 40, 50, 255))
        for k in range(12):
            ld.ellipse((CX - R + k * 50, CY - 40 + 30 * math.sin(k + tt), CX - R + k * 50 + 80, CY + 40 + 30 * math.sin(k + tt)), fill=(160, 60, 70, 140))
    lens = lens.filter(ImageFilter.GaussianBlur(4 if good > 0.5 else 10))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((CX - open_r, CY - open_r, CX + open_r, CY + open_r), fill=255)
    c.paste(lens, (0, 0), ImageChops.multiply(m, lens.split()[3]))
    d = ImageDraw.Draw(c)
    # bilah diafragma: cakram gelap dengan lubang segi-8 yang berputar sesuai bukaan
    rot = (1 - op) * 0.9
    hole = [(CX + open_r * math.cos(rot + 2 * math.pi * k / NBL), CY + open_r * math.sin(rot + 2 * math.pi * k / NBL)) for k in range(NBL)]
    bl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for k in range(NBL):
        th0 = rot + 2 * math.pi * k / NBL
        sh = 46 + (k % 2) * 12
        bd.pieslice((CX - R, CY - R, CX + R, CY + R), math.degrees(th0) - 10, math.degrees(th0 + 2 * math.pi / NBL) - 10, fill=(sh, sh + 12, sh + 28, 255))
    for k in range(NBL):
        p0 = hole[k]; p1 = hole[(k + 1) % NBL]
        dx, dy = p0[0] - p1[0], p0[1] - p1[1]; L = math.hypot(dx, dy) or 1
        q = (p0[0] + dx / L * 2 * R, p0[1] + dy / L * 2 * R)
        bd.line([p1, q], fill=ACC + (255,), width=3)
    mk = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mk)
    md.ellipse((CX - R, CY - R, CX + R, CY + R), fill=255)
    md.polygon(hole, fill=0)
    c.paste(bl, (0, 0), ImageChops.multiply(mk, bl.split()[3]))
    d = ImageDraw.Draw(c)
    d.polygon(hole, outline=ACC)
    # angka f-stop
    fstop = 1.4 * (2 ** ((1 - op) * 4))
    d.text((W - 70, 940), f"f/{fstop:0.1f}", font=font("mono", 30), fill=ACC, anchor="rm")
    lab = "cahaya yang jernih" if cyc < 0.3 or cyc > 0.8 else ("tutup dan palingkan" if cyc < 0.7 else "membuka kembali")
    d.text((W / 2, 1700), lab, font=font("hand", 46), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3690, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "whoosh"))


CAPTION = make_caption2(E, "👁️", PH,
    "Katakanlah kepada orang beriman agar menundukkan pandangannya.",
    "Allah Ta'ala berfirman: \"Katakanlah kepada laki-laki yang beriman agar mereka menundukkan pandangannya dan memelihara kemaluannya; yang demikian itu lebih suci bagi mereka.\" (QS. An-Nur: 30)",
    "#menjagapandangan #ghadhdhulbashar #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 369, "Menjaga", "Pandangan", "yaghudhdhuu min abshaarihim", INK, ACC, 132, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
