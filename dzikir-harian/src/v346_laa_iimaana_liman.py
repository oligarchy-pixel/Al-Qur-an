"""346 · Al-Amiin: Rasulullah menjaga amanah — “Laa iimaana liman laa amaanata lah” (HR. Ahmad no. 12383); Allah Ta'ala berfirman “Innallaaha ya'murukum an tu'adduul amaanaati ilaa ahlihaa” (QS. An-Nisa: 58). Sebelum hijrah, beliau menugaskan Ali mengembalikan titipan penduduk Makkah, padahal mereka memusuhinya.
Gaya: skeuomorfik kuningan dan kayu walnut — sebuah peti amanah dengan cakram kombinasi; tiga titipan (kunci, gulungan surat, kantong uang) masuk satu per satu, pintu menutup, cakram berputar, waktu berlalu (debu dan sarang laba-laba tipis), lalu pintu terbuka dan titipan kembali utuh dengan tanda centang emas. Tanpa sosok manusia."""
from rich3 import *

NAME = "346_laa_iimaana_liman"
INK = (240, 226, 196); ACC = (222, 176, 92); BG = (36, 24, 18)
PH = [("لَا إِيمَانَ لِمَنْ لَا أَمَانَةَ لَهُ", "Laa iimaana liman laa amaanata lah", "Tidak (sempurna) iman orang yang tidak menjaga amanah", 96)]
REPS = 11
E = dict(no=346, title="Menjaga Amanah", sub="Gelar Al-Amiin sejak muda",
         story=[("Sejak muda, Rasulullah shallallahu ‘alaihi wa sallam digelari Al-Amiin,", "orang yang paling dapat dipercaya di Makkah."),
                ("Malam hijrah, rumah beliau dikepung musuh.", "Namun beliau menugaskan Ali mengembalikan titipan mereka."),
                ("Titipan musuh pun beliau kembalikan utuh,", "karena amanah bukan soal suka atau benci.")],
         words=[("إِيمَانَ", "iman"), ("أَمَانَةَ", "amanah, titipan"), ("الْأَمِينُ", "yang tepercaya"),
                ("تُؤَدُّوا", "kalian tunaikan"), ("أَهْلِهَا", "pemiliknya")],
         tips=["Kembalikan barang pinjaman tepat waktu", "Jaga rahasia yang dititipkan",
               "Kerjakan tugas kantor dengan jujur", "Jangan pakai titipan tanpa izin",
               "Amanah tetap ditunaikan walau kepada yang tidak disukai", "Jabatan adalah amanah"],
         msg=("Titipan kembali utuh", "kepercayaan pun tumbuh"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya Allah menyuruh kalian menyampaikan amanah kepada pemiliknya, dan apabila kalian menetapkan hukum di antara manusia, hendaklah kalian menetapkannya dengan adil.”",
         src="QS. AN-NISA: 58", says="", dsize=40,
         virt=[("Tunaikanlah amanah kepada orang yang memberimu amanah, dan janganlah engkau mengkhianati orang yang mengkhianatimu.", "HR. ABU DAWUD NO. 3535"),
               ("Tidak (sempurna) iman orang yang tidak menjaga amanah, dan tidak (sempurna) agama orang yang tidak menepati janji.", "HR. AHMAD NO. 12383")],
         when=[("SAAT DIPINJAMI", "Rawat dan kembalikan utuh"),
               ("SAAT DIPERCAYA", "Jaga rahasia dan tugas"),
               ("SAAT MEMIMPIN", "Adil kepada semua")],
         points=["Amanah adalah bagian dari iman.",
                 "Rasulullah mengembalikan titipan musuhnya.",
                 "Khianat adalah tanda kemunafikan."],
         reflect="Adakah titipan, pinjaman, atau rahasia orang lain yang belum kutunaikan?",
         panel=(48, 34, 26, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SX0, SY0, SX1, SY1 = 200, 1080, 880, 1640   # peti


def item_img(kind):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind == 0:   # kunci
        d.ellipse((20, 50, 80, 110), outline=(230, 190, 100), width=12)
        d.rectangle((76, 74, 146, 86), fill=(230, 190, 100))
        d.rectangle((120, 86, 130, 106), fill=(230, 190, 100)); d.rectangle((136, 86, 146, 100), fill=(230, 190, 100))
    elif kind == 1:  # gulungan surat
        d.rounded_rectangle((30, 40, 130, 120), 10, fill=(240, 226, 190), outline=(150, 110, 60), width=3)
        d.ellipse((18, 36, 42, 124), fill=(220, 200, 160), outline=(150, 110, 60), width=3)
        for y in (62, 80, 98): d.line([(52, y), (118, y)], fill=(150, 120, 80), width=3)
        d.ellipse((70, 100, 96, 126), fill=(170, 40, 40))
    else:            # kantong
        d.polygon([(50, 50), (110, 50), (140, 120), (128, 140), (32, 140), (20, 120)], fill=(130, 80, 50), outline=(80, 50, 30))
        d.rectangle((52, 42, 108, 56), fill=(200, 160, 80))
        d.ellipse((66, 90, 94, 118), outline=(230, 190, 100), width=4)
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 2, 3461)
    wood = np.stack([70 + 30 * n, 44 + 18 * n, 30 + 10 * n], -1)
    grain = 0.88 + 0.12 * np.sin(np.arange(H)[:, None] * 0.05 + n * 18)
    _c["bg"] = Image.fromarray(np.clip(wood * grain[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["items"] = [item_img(k) for k in range(3)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 30 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.3 if cov else (tt / 42.0) % 1
    # badan peti
    d.rounded_rectangle((SX0 - 20, SY0 - 20, SX1 + 20, SY1 + 20), 30, fill=(60, 42, 30), outline=(20, 12, 8), width=6)
    d.rounded_rectangle((SX0, SY0, SX1, SY1), 20, fill=(28, 18, 12))
    # isi: titipan tersusun di rak dalam
    placed = [clamp((cyc - 0.04 - k * 0.07) / 0.06) for k in range(3)]
    ret = clamp((cyc - 0.78) / 0.1)
    for k in range(3):
        if placed[k] <= 0: continue
        x = SX0 + 150 + k * 190
        y0 = 960; y1 = SY0 + 300
        y = y0 + (y1 - y0) * ease(placed[k])
        if ret > 0: y = y1 - (y1 - 980) * ease(ret)
        paste(c, A["items"][k], x, y, 1, 1.15)
    d.line([(SX0 + 30, SY0 + 380), (SX1 - 30, SY0 + 380)], fill=(90, 64, 40), width=8)
    # pintu (berengsel kiri): menutup 0.28-0.36, membuka 0.7-0.78
    close = ease(clamp((cyc - 0.28) / 0.08)) * (1 - ease(clamp((cyc - 0.7) / 0.08)))
    if close > 0.01:
        dw = (SX1 - SX0) * close
        door = [(SX0, SY0), (SX0 + dw, SY0 + 30 * (1 - close)), (SX0 + dw, SY1 - 30 * (1 - close)), (SX0, SY1)]
        d.polygon(door, fill=(176, 128, 60), outline=(90, 60, 26))
        if close > 0.6:
            cx, cy = SX0 + dw / 2, (SY0 + SY1) / 2
            for k in range(4):
                bx = SX0 + 40 if k < 2 else SX0 + dw - 40
                by = SY0 + 40 if k % 2 == 0 else SY1 - 40
                d.ellipse((bx - 12, by - 12, bx + 12, by + 12), fill=(210, 170, 90), outline=(90, 60, 26), width=3)
            R = 120
            d.ellipse((cx - R - 16, cy - R - 16, cx + R + 16, cy + R + 16), fill=(120, 84, 36))
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(214, 170, 90), outline=(90, 60, 26), width=5)
            rot = (tt * 0.6) if 0.36 < cyc < 0.7 else 0
            for k in range(24):
                a = rot + k * math.pi / 12
                r0 = R - (26 if k % 2 == 0 else 14)
                d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + (R - 4) * math.cos(a), cy + (R - 4) * math.sin(a))], fill=(80, 54, 24), width=4)
            d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=(150, 106, 46))
            d.line([(cx, cy), (cx + 70 * math.cos(rot - 1.57), cy + 70 * math.sin(rot - 1.57))], fill=(60, 36, 16), width=10)
            d.polygon([(cx - 10, cy - R - 18), (cx + 10, cy - R - 18), (cx, cy - R - 2)], fill=(250, 220, 140))
            # debu waktu berlalu
            dust = clamp((cyc - 0.45) / 0.2)
            if dust > 0:
                d.line([(SX0, SY0), (SX0 + 120, SY0 + 40), (SX0 + 60, SY0 + 120)], fill=(230, 220, 200, int(90 * dust)), width=2)
                d.arc((SX0 - 40, SY0 - 40, SX0 + 150, SY0 + 150), 0, 90, fill=(230, 220, 200, int(80 * dust)), width=2)
            d.text((cx, SY1 - 60), "AMANAH", font=font("serif", 40, 700), fill=(90, 60, 26), anchor="mm")
    # centang emas saat dikembalikan
    if ret > 0.6:
        a = clamp((ret - 0.6) / 0.4)
        paste(c, radial_glow(200, (255, 220, 140, int(120 * a)), 1.5), W / 2, 1360, 1)
        d.line([(W / 2 - 90, 1360), (W / 2 - 20, 1430), (W / 2 + 110, 1290)], fill=(255, 220, 140, int(255 * a)), width=22)
        d.text((W / 2, 1700), "kembali utuh kepada pemiliknya", font=font("hand", 42), fill=ACC + (int(255 * a),), anchor="mm")
    elif 0.36 < cyc < 0.7:
        d.text((W / 2, 1700), "dijaga, tidak disentuh", font=font("hand", 42), fill=ACC, anchor="mm")
    elif cyc < 0.28:
        d.text((W / 2, 1700), "dititipkan…", font=font("hand", 42), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3460, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "thump"))


CAPTION = make_caption2(E, "🔐", PH,
    "Tidak (sempurna) iman orang yang tidak menjaga amanah.",
    "Allah Ta'ala berfirman: \"Sesungguhnya Allah menyuruh kalian menyampaikan amanah kepada pemiliknya.\" (QS. An-Nisa: 58)",
    "#amanah #alamiin #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 346, "Menjaga", "Amanah", "laa iimaana liman laa amaanata lah", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
