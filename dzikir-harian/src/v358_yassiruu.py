"""358 · Rasulullah memudahkan, tidak mempersulit — “Yassiruu wa laa tu‘assiruu, wa basysyiruu wa laa tunaffiruu” (HR. Bukhari no. 69). Ketika seorang Arab badui buang air di masjid, beliau bersabda: “Biarkan dia, siramlah dengan seember air. Kalian diutus untuk memudahkan, bukan untuk mempersulit” (HR. Bukhari no. 220). Jika diberi dua pilihan, beliau memilih yang paling mudah selama bukan dosa (HR. Bukhari no. 3560).
Gaya: cetak biru (blueprint) teknik — garis putih tipis di atas kertas biru dengan grid dan anotasi; sebuah titik terjebak dalam labirin berliku, lalu dinding-dinding labirin terlipat dan bergeser perlahan membuka jalan lurus menuju tujuan, dengan panah dan catatan “dimudahkan”. Tanpa sosok manusia."""
from rich3 import *

NAME = "358_yassiruu"
INK = (230, 240, 250); ACC = (250, 220, 120); BG = (20, 60, 120)
PH = [("يَسِّرُوا وَلَا تُعَسِّرُوا وَبَشِّرُوا وَلَا تُنَفِّرُوا", "Yassiruu wa laa tu‘assiruu, wa basysyiruu wa laa tunaffiruu", "Mudahkanlah, jangan persulit; berilah kabar gembira, jangan membuat lari", 74)]
REPS = 11
E = dict(no=358, title="Mudahkan, Jangan Persulit", sub="Diutus untuk memudahkan",
         story=[("Seorang Arab badui buang air di dalam masjid.", "Para sahabat hendak menghardiknya."),
                ("Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Biarkan dia,", "siramlah bekasnya dengan seember air.”"),
                ("Lalu beliau menasihatinya dengan lembut dan bersabda:", "“Kalian diutus untuk memudahkan, bukan untuk mempersulit.”")],
         words=[("يَسِّرُوا", "mudahkanlah"), ("تُعَسِّرُوا", "kalian persulit"), ("بَشِّرُوا", "berilah kabar gembira"),
                ("تُنَفِّرُوا", "membuat orang lari"), ("الْيُسْرَ", "kemudahan")],
         tips=["Ajarkan agama dengan bertahap", "Mulai dari kabar gembira, bukan ancaman",
               "Pilih cara yang paling mudah selama halal", "Maklumi orang yang baru belajar",
               "Permudah urusan administrasi orang lain", "Beri tenggang waktu bagi yang kesulitan"],
         msg=("Jalan yang berliku diluruskan", "dengan kelembutan dan kemudahan"),
         dalil="Allah Ta'ala berfirman: “Allah menghendaki kemudahan bagi kalian, dan tidak menghendaki kesukaran bagi kalian.”",
         src="QS. AL-BAQARAH: 185", says="", dsize=46,
         virt=[("Kalian diutus untuk memudahkan, bukan untuk mempersulit.", "HR. BUKHARI NO. 220"),
               ("Tidaklah Rasulullah diberi pilihan antara dua perkara kecuali beliau memilih yang paling mudah, selama bukan dosa.", "HR. BUKHARI NO. 3560")],
         when=[("SAAT MENGAJAR", "Bertahap dan lembut"),
               ("SAAT MEMIMPIN", "Ringankan beban orang"),
               ("SAAT MENEGUR", "Kabar gembira lebih dulu")],
         points=["Islam adalah agama kemudahan.",
                 "Rasulullah menegur dengan lembut.",
                 "Membuat orang lari dari agama itu tercela."],
         reflect="Apakah caraku menasihati membuat orang mendekat atau menjauh?",
         panel=(26, 70, 134, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
MX0, MY0, CS, NC, NRW = 150, 990, 78, 10, 8


def maze_walls():
    rng = np.random.default_rng(3581)
    vis = np.zeros((NRW, NC), bool)
    walls = set()
    for r in range(NRW):
        for c in range(NC):
            walls.add(("h", r, c)); walls.add(("v", r, c))
    stack = [(0, 0)]; vis[0, 0] = True
    while stack:
        r, c = stack[-1]
        nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + dr < NRW and 0 <= c + dc < NC and not vis[r + dr, c + dc]]
        if not nb: stack.pop(); continue
        nr, nc = nb[rng.integers(len(nb))]
        if nr == r + 1: walls.discard(("h", r + 1, c))
        if nr == r - 1: walls.discard(("h", r, c))
        if nc == c + 1: walls.discard(("v", r, c + 1))
        if nc == c - 1: walls.discard(("v", r, c))
        vis[nr, nc] = True; stack.append((nr, nc))
    out = []
    for kind, r, c in walls:
        if kind == "h" and r == 0: continue
        if kind == "v" and c == 0: continue
        x = MX0 + c * CS; y = MY0 + r * CS
        if kind == "h": out.append((x, y, x + CS, y))
        else: out.append((x, y, x, y + CS))
    return out


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for x in range(0, W, 30): d.line([(x, 0), (x, H)], fill=(36, 80, 144), width=1)
    for y in range(0, H, 30): d.line([(0, y), (W, y)], fill=(36, 80, 144), width=1)
    for x in range(0, W, 150): d.line([(x, 0), (x, H)], fill=(52, 100, 166), width=2)
    for y in range(0, H, 150): d.line([(0, y), (W, y)], fill=(52, 100, 166), width=2)
    n = value_noise(W, H, 30, 2, 3582)
    a = np.array(c).astype(np.float32); a[..., :3] *= (0.94 + 0.08 * n)[..., None]
    _c["bg"] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    _c["walls"] = maze_walls()
    rng = np.random.default_rng(3583)
    _c["dir"] = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.4)) for _ in _c["walls"]]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.8 if cov else (tt / 40.0) % 1
    open_ = ease(clamp((cyc - 0.35) / 0.3)) * (1 - ease(clamp((cyc - 0.93) / 0.07)))
    mx1 = MX0 + NC * CS; my1 = MY0 + NRW * CS
    d.rectangle((MX0, MY0, mx1, my1), outline=(230, 240, 250), width=4)
    ymid = MY0 + (NRW // 2) * CS + CS / 2
    for (x0, y0, x1, y1), (dx, sp) in zip(A["walls"], A["dir"]):
        u = ease(clamp(open_ * (0.8 + 0.4 * sp)))
        cy = (y0 + y1) / 2
        if abs(cy - ymid) < 1:
            d.line([(x0, y0), (x1, y1)], fill=(230, 240, 250, int(255 * (1 - u))), width=4)
            continue
        sg = 1 if cy > ymid else -1
        half = NRW * CS / 2
        def tr(y):
            dy = abs(y - ymid)
            return ymid + sg * (dy + u * CS * 0.9 * (1 - min(1, dy / half)))
        d.line([(x0, tr(y0)), (x1, tr(y1))], fill=(230, 240, 250), width=4)
    # pintu masuk & tujuan
    d.text((MX0 - 20, ymid), "MULAI", font=font("mono", 22), fill=INK, anchor="rm")
    d.text((mx1 + 20, ymid), "TUJUAN", font=font("mono", 22), fill=ACC, anchor="lm")
    # titik bergerak
    if open_ < 0.05:
        u = (tt * 0.6) % 1
        px = MX0 + CS / 2 + 30 * math.sin(tt * 2.1)
        py = ymid + 26 * math.sin(tt * 1.4)
    else:
        u = clamp((cyc - 0.5) / 0.35)
        px = MX0 + CS / 2 + (NC - 1) * CS * ease(u)
        py = ymid
        d.line([(MX0 + CS / 2, ymid), (px, ymid)], fill=ACC, width=4)
        for k in range(int(ease(u) * 8)):
            ax = MX0 + CS * (k + 1.2)
            d.polygon([(ax, ymid - 10), (ax + 14, ymid), (ax, ymid + 10)], fill=ACC)
    paste(c, radial_glow(30, (255, 230, 150, 200), 1.6), px, py, 1)
    d.ellipse((px - 12, py - 12, px + 12, py + 12), fill=ACC)
    # anotasi
    if open_ > 0.5:
        d.text((W / 2, my1 + 70), "→ dimudahkan", font=font("hand", 46), fill=ACC, anchor="mm") if False else d.text((W / 2, my1 + 70), "dimudahkan", font=font("hand", 46), fill=ACC, anchor="mm")
    else:
        d.text((W / 2, my1 + 70), "berliku dan mempersulit", font=font("hand", 46), fill=INK, anchor="mm")
    d.text((MX0, 950), "REV. 01  ·  JALAN KEMUDAHAN", font=font("mono", 20), fill=(180, 210, 240), anchor="lm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3580, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("pen", "whoosh"))


CAPTION = make_caption2(E, "🧭", PH,
    "Mudahkanlah, jangan persulit; berilah kabar gembira, jangan membuat orang lari.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Mudahkanlah dan jangan mempersulit, berilah kabar gembira dan jangan membuat orang lari.\" (HR. Bukhari no. 69)",
    "#memudahkan #dakwah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 358, "Mudahkan,", "Jangan Persulit", "yassiruu wa laa tu‘assiruu", INK, ACC, 124, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
