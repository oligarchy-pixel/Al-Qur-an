"""183 · “Laa tahzan, innallaaha ma‘anaa” (QS. At-Taubah: 40). Gaya: dari dalam gua di malam hari — mulut gua membingkai langit berbintang; benang laba-laba terajut perlahan helai demi helai pada setiap bacaan, rembulan naik menerangi."""
from common import *
from rich import *

NAME = "183_laa_tahzan_innallaaha_maanaa"
INK = (240, 240, 250); ACC = (200, 214, 255); BG = (12, 14, 26)
PH = [("لَا تَحْزَنْ", "Laa tahzan", "Janganlah engkau bersedih", 140),
      ("إِنَّ اللَّهَ مَعَنَا", "innallaaha ma‘anaa", "Sesungguhnya Allah bersama kita", 130)]
REPS = 6
E = dict(no=183, title="Jangan Bersedih, Allah Bersama Kita", sub="Bisikan Rasulullah di Gua Tsur",
         story=[("Malam hijrah, para pengejar mendaki bukit,", "Rasulullah dan Abu Bakar bersembunyi di gua…"),
                ("Langkah kaki terdengar di mulut gua,", "Abu Bakar berbisik: “Jika mereka menunduk, kita terlihat.”"),
                ("Rasulullah menjawab dengan tenang,", "kalimat yang diabadikan Al-Qur’an")],
         words=[("لَا", "jangan"), ("تَحْزَنْ", "engkau bersedih"), ("إِنَّ اللَّهَ", "sesungguhnya Allah"), ("مَعَنَا", "bersama kita")],
         points=["Ingat kalimat ini saat takut, cemas, atau merasa sendirian.",
                 "Kebersamaan Allah (ma‘iyyah) dengan orang beriman: menolong dan menjaga.",
                 "Rasulullah tetap berusaha (bersembunyi, menyiapkan bekal), lalu bertawakal."],
         msg=("Kamu tidak pernah sendirian,", "Allah bersama orang yang beriman"),
         dalil="Allah Ta‘ala berfirman: “…ketika keduanya berada dalam gua, ketika dia berkata kepada sahabatnya: ‘Janganlah engkau bersedih, sesungguhnya Allah bersama kita.’ Maka Allah menurunkan ketenangan kepadanya…”\n\nAbu Bakar berkata: “Wahai Rasulullah, seandainya salah seorang dari mereka melihat ke bawah kakinya, tentu ia melihat kita.” Beliau bersabda: “Apa dugaanmu terhadap dua orang, sedangkan Allah yang ketiganya?”",
         src="QS. AT-TAUBAH: 40 · HR. AL-BUKHARI 3653, MUSLIM 2381", says="", panel=(10, 12, 22), dsize=37, dot_y=640)
SEQ, T = plan(3, 4, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.5)
DUR = T["DUR"]
WX, WY, WR = 540, 1180, 300

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(183)
    sky = vgrad(W, H, [(0, (8, 10, 28)), (0.6, (24, 30, 70)), (1, (40, 40, 80))])
    d = ImageDraw.Draw(sky)
    for k in range(260):
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(0.8, 2.4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.uniform(80, 240))))
    _c["sky"] = sky
    # dinding gua (lubang tak beraturan)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = np.arctan2(yy - WY, xx - WX); rr = np.hypot((xx - WX) / 1.0, (yy - WY) / 1.35)
    edge = WR * (1 + 0.12 * np.sin(ang * 3 + 1) + 0.07 * np.sin(ang * 7 + 2) + 0.04 * np.sin(ang * 13))
    n = value_noise(W, H, 30, 4, 1831)
    rock = np.clip(rr - edge, 0, None)
    inside = rock > 0
    shade = np.clip(0.35 + 0.65 * np.exp(-rock / 260), 0, 1) * (0.7 + 0.5 * n)
    col = np.stack([60 * shade, 46 * shade, 40 * shade], -1)
    a = np.where(inside, 255, 0).astype(np.uint8)
    cave = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a])
    cave = Image.fromarray(cave, "RGBA").filter(ImageFilter.GaussianBlur(1.2))
    # rim cahaya bulan
    rim = Image.fromarray(((inside & (rock < 18)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    rl = Image.new("RGBA", (W, H), (150, 170, 230, 0)); rl.putalpha(Image.eval(rim, lambda v: int(v * 0.45)))
    cave.alpha_composite(rl)
    _c["cave"] = cave
    # benang laba-laba: jari-jari + spiral
    spokes = 14; R = WR * 1.05
    ctr = (WX + 20, WY - 10)
    sp = [(ctr[0] + math.cos(2 * math.pi * k / spokes) * R * (1 + 0.08 * math.sin(k * 3)), ctr[1] + math.sin(2 * math.pi * k / spokes) * R * 1.3 * (1 + 0.08 * math.sin(k * 2))) for k in range(spokes)]
    segs = [(ctr, p) for p in sp]
    for ring in range(1, 16):
        f = ring / 16
        for k in range(spokes):
            a0, a1 = sp[k], sp[(k + 1) % spokes]
            p0 = (ctr[0] + (a0[0] - ctr[0]) * f, ctr[1] + (a0[1] - ctr[1]) * f)
            p1 = (ctr[0] + (a1[0] - ctr[0]) * f, ctr[1] + (a1[1] - ctr[1]) * f)
            segs.append((p0, p1))
    _c["web"] = segs
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    P = prog(t, SEQ)
    my = 1500 - 520 * (P if not cov else 0.8)
    paste(c, radial_glow(200, (200, 214, 255, 120), 1.5), 640, my)
    d = ImageDraw.Draw(c); d.ellipse((600, my - 40, 680, my + 40), fill=(236, 240, 255))
    # siluet langkah pengejar (bayangan) saat latar
    if not cov and T["STORY"][1][0] < t < T["STORY"][2][1]:
        a = window(t, T["STORY"][1][0], T["STORY"][2][1], 1, 1)
        for k in range(3):
            x = 300 + k * 220 + 20 * math.sin(t + k)
            s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
            sd.rounded_rectangle((x - 30, 1300, x + 30, 1500), 24, fill=(0, 0, 0, int(200 * a))); sd.ellipse((x - 26, 1250, x + 26, 1302), fill=(0, 0, 0, int(200 * a)))
            c.alpha_composite(s)
    # sarang
    segs = A["web"]
    n = len(segs) if cov else int(len(segs) * clamp(P * 1.05))
    if n > 0:
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        for p0, p1 in segs[:n]: ld.line([p0, p1], fill=(230, 236, 255, 170), width=2)
        c.alpha_composite(L.filter(ImageFilter.GaussianBlur(2.5))); c.alpha_composite(L)
    c.alpha_composite(A["cave"])
    # merpati di bibir gua
    dv = 1.0 if cov else clamp((P - 0.5) / 0.15)
    if dv > 0:
        x, y = WX - 180, WY + WR * 1.3 * 0.86 - 10
        L = Image.new("RGBA", (180, 120), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.ellipse((40, 40, 140, 100), fill=(210, 214, 226)); ld.ellipse((110, 24, 150, 64), fill=(210, 214, 226))
        ld.polygon([(150, 40), (168, 46), (150, 50)], fill=(220, 160, 90)); ld.ellipse((134, 36, 140, 42), fill=(20, 20, 30))
        ld.polygon([(40, 60), (0, 50), (14, 80)], fill=(180, 186, 200)); ld.pieslice((50, 30, 120, 90), 180, 300, fill=(180, 186, 200))
        paste(c, L, x, y - 50, dv, 0.9)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.45), (123.5, 0.3), (164.8, 0.2), (246.9, 0.06)), 0.011, (2000, 7000, 0.0025), 1832)
    s = np.zeros_like(x)
    for k in range(10):
        st = T["STORY"][1][0] + k * 0.9
        if st < T["STORY"][2][1]: place(s, sfx("thump", 1833 + k), st, 0.05, -0.3 + 0.06 * k)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1850 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1910)
    return finish(x, s, SEQ, (2.0, 0.3))


CAPTION = make_caption(183, "Jangan Bersedih, Allah Bersama Kita", "🕸️", PH,
    "Janganlah engkau bersedih, sesungguhnya Allah bersama kita.",
    "Allah Ta'ala berfirman: \"…ketika keduanya berada dalam gua, ketika dia berkata kepada sahabatnya: 'Janganlah engkau bersedih, sesungguhnya Allah bersama kita.' Maka Allah menurunkan ketenangan kepadanya…\" (QS. At-Taubah: 40)\nRasulullah bersabda kepada Abu Bakar: \"Apa dugaanmu terhadap dua orang, sedangkan Allah yang ketiganya?\" (HR. Al-Bukhari no. 3653, Muslim no. 2381)",
    E["words"], E["points"], "#laatahzan #hijrah #guatsur #jangansedih #tawakal")


def cover(im):
    std_cover(im, BG, 183, "Laa Tahzan", "Allah Bersama Kita", "bisikan Rasulullah di Gua Tsur", INK, ACC, 120, 100)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
