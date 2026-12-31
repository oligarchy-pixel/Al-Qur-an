"""357 · Saling menolong — “Wallaahu fii ‘aunil ‘abdi maa kaanal ‘abdu fii ‘auni akhiih” (HR. Muslim no. 2699); “Siapa yang memenuhi kebutuhan saudaranya, Allah akan memenuhi kebutuhannya” (HR. Bukhari no. 2442). Rasulullah ikut mengangkut tanah saat menggali parit Khandaq hingga debu menutupi kulit perutnya (HR. Bukhari no. 2837).
Gaya: mesin roda gigi kuningan bergaya steampunk — deretan roda gigi berputar pelan; satu roda gigi kecil macet dan bergetar, lalu roda gigi lain datang mengait dan membantunya berputar; seluruh rangkaian bergerak serempak, rantai menarik sebuah lentera naik dan menyala. Tanpa sosok manusia."""
from rich3 import *

NAME = "357_fii_aunil_abdi"
INK = (240, 226, 196); ACC = (230, 170, 80); BG = (30, 26, 24)
PH = [("وَاللَّهُ فِي عَوْنِ الْعَبْدِ مَا كَانَ الْعَبْدُ فِي عَوْنِ أَخِيهِ", "Wallaahu fii ‘aunil ‘abdi maa kaanal ‘abdu fii ‘auni akhiih", "Allah menolong hamba selama hamba itu menolong saudaranya", 60)]
REPS = 8
E = dict(no=357, title="Menolong Saudara", sub="Allah menolong yang menolong",
         story=[("Saat menggali parit Khandaq, Rasulullah shallallahu ‘alaihi wa sallam", "ikut mengangkut tanah bersama para sahabat."),
                ("Debu menutupi kulit perut beliau,", "sementara beliau menyemangati mereka dengan syair."),
                ("Beliau bersabda: siapa yang memudahkan kesulitan seorang mukmin,", "Allah akan memudahkan kesulitannya pada hari kiamat.")],
         words=[("عَوْنِ", "pertolongan"), ("الْعَبْدِ", "hamba"), ("أَخِيهِ", "saudaranya"),
                ("تَعَاوَنُوا", "tolong-menolonglah"), ("الْبِرِّ", "kebaikan")],
         tips=["Tawarkan bantuan sebelum diminta", "Bantu tetangga yang sedang sakit",
               "Pinjamkan alat atau tenaga", "Mudahkan urusan orang yang berutang",
               "Ajarkan ilmu yang kau kuasai", "Tolong dengan doa jika tak mampu dengan tangan"],
         msg=("Satu roda membantu yang lain", "seluruh mesin pun bergerak"),
         dalil="Allah Ta'ala berfirman: “Dan tolong-menolonglah kalian dalam kebaikan dan takwa, dan jangan tolong-menolong dalam dosa dan permusuhan. Dan bertakwalah kepada Allah.”",
         src="QS. AL-MA'IDAH: 2", says="", dsize=42,
         virt=[("Siapa yang memenuhi kebutuhan saudaranya, Allah akan memenuhi kebutuhannya.", "HR. BUKHARI NO. 2442"),
               ("Siapa yang menghilangkan satu kesusahan dunia dari seorang mukmin, Allah akan menghilangkan darinya satu kesusahan pada hari kiamat.", "HR. MUSLIM NO. 2699")],
         when=[("DI RUMAH", "Bantu pekerjaan keluarga"),
               ("DI LINGKUNGAN", "Gotong royong"),
               ("SAAT ADA MUSIBAH", "Hadir dan ringankan beban")],
         points=["Allah menolong hamba yang menolong saudaranya.",
                 "Rasulullah ikut bekerja bersama sahabat.",
                 "Tolong-menolong dalam kebaikan dan takwa."],
         reflect="Siapa di sekitarku yang sedang butuh pertolongan?",
         panel=(40, 34, 30, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
# roda gigi: (x, y, jari-jari, jumlah gigi)
G = [(260, 1420, 150, 18), (480, 1270, 90, 11), (680, 1390, 130, 16), (880, 1250, 80, 10)]
HELP = (455, 1545, 72, 9)


def gear_img(r, n, col):
    s = int(r * 2 + 40); im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    pts = []
    for k in range(n * 4):
        a = k * math.pi * 2 / (n * 4)
        rr = r + 16 if k % 4 in (1, 2) else r - 4
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    dk = tuple(int(v * 0.6) for v in col)
    d.polygon(pts, fill=col, outline=dk)
    d.ellipse((c - r * 0.7, c - r * 0.7, c + r * 0.7, c + r * 0.7), fill=tuple(int(v * 0.85) for v in col), outline=dk, width=3)
    for k in range(5):
        a = k * math.pi * 2 / 5
        hx, hy = c + r * 0.42 * math.cos(a), c + r * 0.42 * math.sin(a)
        d.ellipse((hx - r * 0.14, hy - r * 0.14, hx + r * 0.14, hy + r * 0.14), fill=(30, 26, 24, 0))
    d.ellipse((c - r * 0.16, c - r * 0.16, c + r * 0.16, c + r * 0.16), fill=dk)
    d.ellipse((c - 6, c - 6, c + 6, c + 6), fill=(250, 230, 170))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 8, 2, 3571)
    base = np.stack([40 + 16 * n, 34 + 12 * n, 30 + 10 * n], -1)
    c = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    for y in range(900, H, 120):
        d.line([(0, y), (W, y)], fill=(54, 46, 40), width=2)
        for x in range(30, W, 120): d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(80, 66, 50))
    _c["bg"] = c
    cols = [(196, 150, 80), (214, 170, 96), (180, 130, 70), (206, 160, 90)]
    _c["g"] = [gear_img(r, n_, cols[i]) for i, (x, y, r, n_) in enumerate(G)]
    _c["h"] = gear_img(HELP[2], HELP[3], (160, 190, 200))
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.8 if cov else (tt / 36.0) % 1
    come = ease(clamp((cyc - 0.25) / 0.15)) * (1 - ease(clamp((cyc - 0.93) / 0.07)))
    run = clamp((cyc - 0.4) / 0.05) * (1 - clamp((cyc - 0.92) / 0.05))
    base_ang = tt * 25 * run if run > 0 else 0
    jam = 1 - run
    # roda gigi utama
    for i, (x, y, r, n_) in enumerate(G):
        ratio = G[0][2] / r
        ang = base_ang * ratio * (1 if i % 2 == 0 else -1)
        shake = 0
        if i == 1 and jam > 0.5 and cyc < 0.4: shake = 3 * math.sin(tt * 40)
        if i == 1 and jam > 0.5 and cyc < 0.4:
            ang += 3 * math.sin(tt * 40)
        paste(c, A["g"][i].rotate(ang, resample=Image.BICUBIC), x + shake, y, 1)
    # roda gigi penolong datang dari bawah
    hx, hy, hr, hn = HELP
    yy = hy + (1 - come) * 400
    if come > 0:
        paste(c, A["h"].rotate(-base_ang * G[0][2] / hr, resample=Image.BICUBIC), hx, yy, min(1, come * 2))
    # rantai ke lentera
    lift = ease(clamp((cyc - 0.45) / 0.35)) * (1 - ease(clamp((cyc - 0.92) / 0.08)))
    gx, gy = G[3][0], G[3][1]
    ly = 1600 - 560 * lift
    d.line([(gx + 60, gy), (gx + 60, ly - 40)], fill=(150, 120, 80), width=4)
    for yv in range(int(min(gy, ly)), int(max(gy, ly)), 16):
        d.ellipse((gx + 54, yv, gx + 66, yv + 12), outline=(170, 140, 90), width=2)
    lx = gx + 60
    d.rectangle((lx - 24, ly - 40, lx + 24, ly + 30), fill=(250, 210, 120) if lift > 0.5 else (90, 80, 70), outline=(120, 90, 50), width=4)
    d.polygon([(lx - 30, ly - 40), (lx + 30, ly - 40), (lx, ly - 66)], fill=(150, 110, 60))
    if lift > 0.5:
        paste(c, radial_glow(120, (255, 210, 120, int(200 * (lift - 0.5) * 2)), 1.5), lx, ly - 5, 1)
    lab = "macet sendirian…" if cyc < 0.25 else ("dibantu" if cyc < 0.45 else "bergerak bersama")
    d.text((W / 2, 1715), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3570, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "thump"))


CAPTION = make_caption2(E, "⚙️", PH,
    "Allah menolong hamba selama hamba itu menolong saudaranya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Allah senantiasa menolong seorang hamba selama hamba itu menolong saudaranya.\" (HR. Muslim no. 2699)",
    "#tolongmenolong #ukhuwah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 357, "Menolong", "Saudara", "fii ‘aunil ‘abdi", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
