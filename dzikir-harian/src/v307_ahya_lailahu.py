"""307 · Amalan Nabi di sepuluh malam terakhir Ramadhan — “Syadda mi’zarahu wa ahyaa lailahu wa aiqazha ahlah” (HR. Bukhari no. 2024; Muslim no. 1174); beliau beri‘tikaf di sepuluh hari terakhir (HR. Bukhari no. 2026).
Gaya: sepuluh lentera Maroko berukir yang tergantung — menyala satu per satu (malam 21 sampai 30), memancarkan pola bintang berlubang ke dinding; malam ganjil sedikit lebih terang."""
from rich3 import *

NAME = "307_ahya_lailahu"
INK = (246, 238, 220); ACC = (240, 190, 100); BG = (22, 18, 30)
PH = [("شَدَّ مِئْزَرَهُ وَأَحْيَا لَيْلَهُ", "Syadda mi’zarahu wa ahyaa lailahu", "Beliau mengencangkan sarungnya dan menghidupkan malamnya", 100),
      ("وَأَيْقَظَ أَهْلَهُ", "wa aiqazha ahlah", "dan membangunkan keluarganya", 120)]
REPS = 7
E = dict(no=307, title="Sepuluh Malam Terakhir", sub="Kesungguhan Rasulullah di akhir Ramadhan",
         story=[("Ketika sepuluh malam terakhir Ramadhan tiba,", "Nabi shallallahu ‘alaihi wa sallam berubah."),
                ("Beliau mengencangkan sarungnya, menghidupkan malamnya,", "dan membangunkan keluarganya."),
                ("Beliau beri‘tikaf di masjid,", "mencari malam yang lebih baik dari seribu bulan…")],
         words=[("شَدَّ", "mengencangkan"), ("مِئْزَرَهُ", "sarungnya"), ("أَحْيَا", "menghidupkan"),
                ("لَيْلَهُ", "malamnya"), ("أَيْقَظَ", "membangunkan")],
         tips=["Kurangi tidur, perbanyak ibadah malam", "Bangunkan keluarga untuk shalat malam",
               "I‘tikaf walau sebagian malam", "Perbanyak doa memohon ampunan (al-‘afwu)",
               "Cari Lailatul Qadr di malam-malam ganjil", "Akhiri Ramadhan lebih baik dari awalnya"],
         msg=("Sepuluh lentera menyala satu per satu", "malam-malam terbaik untuk bersungguh-sungguh"),
         dalil="Aisyah radhiyallahu ‘anha berkata: “Apabila masuk sepuluh (malam terakhir Ramadhan), Nabi shallallahu ‘alaihi wa sallam mengencangkan sarungnya, menghidupkan malamnya, dan membangunkan keluarganya.”",
         src="HR. BUKHARI NO. 2024 · MUSLIM NO. 1174", says="", dsize=42,
         virt=[("Nabi shallallahu ‘alaihi wa sallam beri‘tikaf pada sepuluh hari terakhir Ramadhan hingga Allah mewafatkannya.", "HR. BUKHARI NO. 2026"),
               ("Allah Ta'ala berfirman: “Lailatul Qadr itu lebih baik daripada seribu bulan.”", "QS. AL-QADR: 3")],
         when=[("MALAM 21–30 RAMADHAN", "Sepuluh malam terakhir"),
               ("MALAM GANJIL", "Paling diharapkan Lailatul Qadr"),
               ("I‘TIKAF", "Berdiam di masjid untuk ibadah")],
         points=["Nabi meningkatkan ibadah di akhir Ramadhan, bukan menurunkannya.",
                 "Keluarga diajak menghidupkan malam bersama.",
                 "Lailatul Qadr dicari dengan kesungguhan dan i‘tikaf."],
         reflect="Akankah sepuluh malam terakhirku nanti lebih hidup dari malam-malam sebelumnya?",
         panel=(30, 24, 40, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
POS = [(150, 1010), (345, 1080), (540, 990), (735, 1080), (930, 1010), (150, 1420), (345, 1490), (540, 1400), (735, 1490), (930, 1420)]


def lantern(s):
    im = Image.new("RGBA", (int(s * 1.2), int(s * 2)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); cx = im.width / 2
    body = [(cx, s * 0.25), (cx + s * 0.45, s * 0.7), (cx + s * 0.5, s * 1.2), (cx + s * 0.3, s * 1.6), (cx - s * 0.3, s * 1.6), (cx - s * 0.5, s * 1.2), (cx - s * 0.45, s * 0.7)]
    d.polygon(body, fill=(255, 255, 255, 255))
    m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
    # lubang-lubang bintang: mask cahaya
    for row in range(5):
        for col in range(-2, 3):
            x = cx + col * s * 0.17 + (s * 0.085 if row % 2 else 0); y = s * 0.6 + row * s * 0.2
            r = s * 0.05
            pts = []
            for k in range(16):
                a = k * math.pi / 8; rr = r if k % 2 == 0 else r * 0.45
                pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
            dm.polygon(pts, fill=255)
    bm = Image.new("L", im.size, 0); ImageDraw.Draw(bm).polygon(body, fill=255)
    holes = Image.fromarray(np.minimum(np.array(m), np.array(bm)))
    frame = Image.new("RGBA", im.size, (0, 0, 0, 0)); df = ImageDraw.Draw(frame)
    df.polygon(body, fill=(120, 84, 40, 255))
    df.line(body + [body[0]], fill=(200, 160, 80, 255), width=4)
    df.polygon([(cx - s * 0.12, s * 0.25), (cx + s * 0.12, s * 0.25), (cx, s * 0.05)], fill=(200, 160, 80, 255))
    df.rectangle((cx - s * 0.32, s * 1.6, cx + s * 0.32, s * 1.68), fill=(200, 160, 80, 255))
    df.line([(cx, 0), (cx, s * 0.06)], fill=(200, 160, 80, 255), width=3)
    return frame, holes


def assets():
    if _c: return _c
    _c["L"] = lantern(122)
    n = value_noise(W, H, 60, 3, 3071)
    arr = np.array((50, 34, 40))[None, None] * (0.8 + 0.3 * n[..., None])
    _c["wall"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.75 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["wall"].copy()
    fr, holes = A["L"]
    n_on = clamp(P / 0.88) * 10
    d = ImageDraw.Draw(c)
    for k, (x, y) in enumerate(POS):
        d.line([(x, 780), (x, y - fr.height / 2 + 4)], fill=(150, 120, 70), width=2)
    for k, (x, y) in enumerate(POS):
        q = clamp(n_on - k)
        odd = (21 + k) % 2 == 1
        sway = 2.5 * math.sin(tt * 0.5 + k)
        if q > 0:
            fl = 0.85 + 0.15 * math.sin(tt * 6 + k * 2) * math.sin(tt * 2.3 + k)
            g = int((110 if odd else 70) * q * fl)
            paste(c, radial_glow(200 if odd else 150, (255, 180, 90, g), 1.4), x, y + 10, 1)
        lam = Image.new("RGBA", fr.size, (0, 0, 0, 0)); lam.alpha_composite(fr)
        lit = Image.new("RGBA", fr.size, (255, 214, 130, 255) if q > 0 else (60, 44, 30, 255))
        lit.putalpha(holes.point(lambda v: int(v * (0.25 + 0.75 * q))))
        lam.alpha_composite(lit)
        lam = lam.rotate(sway, resample=Image.BICUBIC, center=(fr.width / 2, 0))
        paste(c, lam, x, y, 0.45 + 0.55 * q)
        d = ImageDraw.Draw(c)
        d.text((x, y + fr.height / 2 + 26), str(21 + k), font=font("serif", 30, 700),
               fill=(ACC if odd else (200, 190, 170)) + (int(120 + 135 * q),), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3070, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "🏮", PH,
    "Beliau mengencangkan sarungnya, menghidupkan malamnya, dan membangunkan keluarganya.",
    "Aisyah radhiyallahu 'anha berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam idzaa dakhalal 'asyru syadda mi'zarahu wa ahyaa lailahu wa aiqazha ahlah.\" (HR. Bukhari no. 2024; Muslim no. 1174)",
    "#10malamterakhir #itikaf #lailatulqadr #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 307, "Sepuluh Malam", "Terakhir", "wa ahyaa lailahu wa aiqazha ahlah", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
