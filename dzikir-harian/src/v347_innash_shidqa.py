"""347 · Kejujuran Rasulullah — “Innash shidqa yahdii ilal birr, wa innal birra yahdii ilal jannah” (HR. Bukhari no. 6094; Muslim no. 2607). Di bukit Shafa, kaum Quraisy berkata: “Kami tidak pernah mendapatimu berdusta” (HR. Bukhari no. 4770).
Gaya: ilustrasi vektor berlapis malam laut — mercusuar di tanjung menyapukan cahaya; sebuah perahu layar kecil mengikuti jalur cahaya melewati tiga pelampung yang menyala bergiliran: SHIDQ (jujur), BIRR (kebaikan), JANNAH (surga). Ombak berlapis bergerak paralaks pelan. Tanpa sosok manusia."""
from rich3 import *

NAME = "347_innash_shidqa"
INK = (230, 238, 248); ACC = (250, 214, 120); BG = (12, 22, 44)
PH = [("إِنَّ الصِّدْقَ يَهْدِي إِلَى الْبِرِّ", "Innash shidqa yahdii ilal birr", "Sesungguhnya kejujuran menuntun kepada kebaikan", 100)]
REPS = 12
E = dict(no=347, title="Jujur Menuntun ke Surga", sub="Tidak pernah sekali pun berdusta",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam naik ke bukit Shafa dan bertanya:", "“Jika kukabarkan ada pasukan di balik bukit ini, percayakah kalian?”"),
                ("Mereka menjawab serempak:", "“Kami tidak pernah sekali pun mendapatimu berdusta.”"),
                ("Bahkan Abu Sufyan, saat masih memusuhi beliau,", "mengakui di hadapan Heraklius bahwa beliau tidak pernah berdusta.")],
         words=[("الصِّدْقَ", "kejujuran"), ("يَهْدِي", "menuntun"), ("الْبِرِّ", "kebaikan"),
                ("الْجَنَّةِ", "surga"), ("صِدِّيقًا", "sangat jujur")],
         tips=["Jujur walau dalam bercanda", "Jujur kepada anak, jangan menjanjikan palsu",
               "Akui kesalahan dengan berani", "Jujur dalam timbangan dan laporan",
               "Tinggalkan yang meragukan", "Berkumpul dengan orang-orang jujur"],
         msg=("Satu kejujuran menyalakan", "jalan menuju surga"),
         dalil="Allah Ta'ala berfirman: “Wahai orang-orang yang beriman, bertakwalah kepada Allah dan hendaklah kalian bersama orang-orang yang jujur.”",
         src="QS. AT-TAUBAH: 119", says="", dsize=46,
         virt=[("Seseorang terus berlaku jujur dan berusaha jujur hingga dicatat di sisi Allah sebagai shiddiiq (orang yang sangat jujur).", "HR. BUKHARI NO. 6094"),
               ("Tinggalkan yang meragukanmu menuju yang tidak meragukanmu, karena kejujuran itu menenangkan dan dusta itu menggelisahkan.", "HR. TIRMIDZI NO. 2518")],
         when=[("SAAT BERBICARA", "Sesuai kenyataan"),
               ("SAAT BERDAGANG", "Jelaskan cacat barang"),
               ("SAAT BERSALAH", "Mengaku dan memperbaiki")],
         points=["Jujur menuntun kepada kebaikan dan surga.",
                 "Rasulullah dipercaya bahkan oleh musuhnya.",
                 "Kejujuran membawa ketenangan hati."],
         reflect="Pernahkah aku berdusta kecil hari ini dan menganggapnya biasa?",
         panel=(20, 32, 60, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
LX, LY = 190, 1080          # puncak mercusuar
BUOY = [(420, 1420, "SHIDQ"), (680, 1360, "BIRR"), (930, 1300, "JANNAH")]


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    sky = vgrad(W, H, [(0, (10, 18, 40, 255)), (0.6, (26, 40, 80, 255)), (1, (40, 54, 96, 255))])
    c.alpha_composite(sky)
    d = ImageDraw.Draw(c)
    rng = np.random.default_rng(3471)
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(820, 1250); r = rng.uniform(1, 2.6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(230, 236, 255, int(rng.uniform(90, 220))))
    # tanjung dan mercusuar
    d.polygon([(0, 1290), (120, 1240), (300, 1260), (380, 1320), (0, 1360)], fill=(18, 26, 40))
    d.polygon([(LX - 50, 1260), (LX + 50, 1260), (LX + 30, LY), (LX - 30, LY)], fill=(232, 232, 240))
    for k in range(3):
        y = 1240 - k * 50
        d.polygon([(LX - 46 + k * 6, y), (LX + 46 - k * 6, y), (LX + 44 - k * 6, y - 22), (LX - 44 + k * 6, y - 22)], fill=(200, 60, 60))
    d.rectangle((LX - 40, LY - 50, LX + 40, LY), fill=(40, 50, 70))
    d.polygon([(LX - 50, LY - 50), (LX + 50, LY - 50), (LX, LY - 100)], fill=(200, 60, 60))
    _c["bg"] = c
    return _c


def wave_layer(y0, amp, col, sp, ph, tt):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    xs = np.linspace(0, W, 60)
    ys = y0 + amp * np.sin(xs / 90 + tt * sp + ph) + amp * 0.5 * np.sin(xs / 37 - tt * sp * 0.7)
    d.polygon(list(zip(xs, ys)) + [(W, H), (0, H)], fill=col)
    return l


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.9 if cov else (tt / 36.0) % 1
    # sapuan cahaya
    ang = -0.35 + 0.25 * math.sin(tt * 0.35)
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(beam)
    L = 1100
    d.polygon([(LX, LY - 25), (LX + L * math.cos(ang - 0.07), LY - 25 + L * math.sin(ang - 0.07) + 300),
               (LX + L * math.cos(ang + 0.07), LY - 25 + L * math.sin(ang + 0.07) + 360)], fill=(255, 236, 170, 70))
    c.alpha_composite(beam.filter(ImageFilter.GaussianBlur(14)))
    paste(c, radial_glow(90, (255, 236, 170, 200), 1.5), LX, LY - 25, 1)
    c.alpha_composite(wave_layer(1300, 10, (22, 40, 76, 255), 0.4, 0, tt))
    # jalur cahaya di air
    lit = [clamp((cyc - 0.15 - k * 0.2) / 0.08) for k in range(3)]
    d = ImageDraw.Draw(c)
    c.alpha_composite(wave_layer(1380, 14, (18, 32, 64, 255), 0.55, 1.3, tt))
    d = ImageDraw.Draw(c)
    prev = (300, 1500)
    for k, (bx, by, lab) in enumerate(BUOY):
        if lit[k] > 0:
            ex = prev[0] + (bx - prev[0]) * lit[k]; ey = prev[1] + (by - prev[1]) * lit[k]
            d.line([prev, (ex, ey)], fill=(255, 220, 140, 150), width=6)
        prev = (bx, by)
    for k, (bx, by, lab) in enumerate(BUOY):
        bob = 6 * math.sin(tt * 1.2 + k)
        y = by + bob
        if lit[k] > 0:
            paste(c, radial_glow(80, (255, 220, 140, int(170 * lit[k])), 1.6), bx, y - 50, 1)
        d.polygon([(bx - 26, y), (bx + 26, y), (bx + 14, y - 60), (bx - 14, y - 60)], fill=(230, 90, 70))
        d.rectangle((bx - 20, y - 40, bx + 20, y - 30), fill=(250, 250, 250))
        d.ellipse((bx - 10, y - 76, bx + 10, y - 56), fill=(255, 230, 150) if lit[k] > 0.5 else (90, 90, 100))
        d.text((bx, y - 110), lab, font=font("sans", 26, 800), fill=(255, 226, 150, int(80 + 175 * lit[k])), anchor="mm")
    # perahu mengikuti jalur
    u = ease(clamp((cyc - 0.12) / 0.75))
    pts = [(300, 1500)] + [(b[0], b[1] + 40) for b in BUOY]
    seg = min(2, int(u * 3)); f = u * 3 - seg
    bx = pts[seg][0] + (pts[seg + 1][0] - pts[seg][0]) * f
    by = pts[seg][1] + (pts[seg + 1][1] - pts[seg][1]) * f + 5 * math.sin(tt * 1.5)
    fade = 1 - clamp((cyc - 0.93) / 0.07)
    if fade > 0:
        bl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
        bd.polygon([(bx - 60, by), (bx + 60, by), (bx + 40, by + 26), (bx - 40, by + 26)], fill=(120, 70, 40, 255))
        bd.line([(bx, by), (bx, by - 120)], fill=(80, 50, 30, 255), width=5)
        bd.polygon([(bx + 4, by - 116), (bx + 4, by - 8), (bx + 70, by - 8)], fill=(246, 240, 226, 255))
        bd.polygon([(bx - 4, by - 100), (bx - 4, by - 8), (bx - 46, by - 8)], fill=(226, 220, 206, 255))
        bl.putalpha(bl.split()[-1].point(lambda v: int(v * fade)))
        c.alpha_composite(bl)
    c.alpha_composite(wave_layer(1560, 18, (12, 24, 50, 255), 0.7, 2.1, tt))
    d = ImageDraw.Draw(c)
    d.text((W / 2, 1680), "jujur  ·  kebaikan  ·  surga", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3470, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("whoosh", "sparkle"))


CAPTION = make_caption2(E, "🗼", PH,
    "Sesungguhnya kejujuran menuntun kepada kebaikan, dan kebaikan menuntun ke surga.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya kejujuran menuntun kepada kebaikan, dan kebaikan menuntun ke surga.\" (HR. Bukhari no. 6094)",
    "#jujur #shidq #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 347, "Jujur Menuntun", "ke Surga", "innash shidqa yahdii ilal birr", INK, ACC, 116, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
