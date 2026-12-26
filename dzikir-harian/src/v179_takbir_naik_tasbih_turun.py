"""179 · Takbir saat naik, tasbih saat turun (HR. Al-Bukhari no. 2993). Gaya: pegunungan berlapis paralaks saat senja — seorang pendaki menapaki jalur zig-zag: tiap “Allaahu akbar” ia mendaki satu tanjakan, tiap “Subhaanallaah” ia menuruni lembah."""
from common import *
from rich import *

NAME = "179_takbir_naik_tasbih_turun"
INK = (255, 246, 236); ACC = (255, 196, 120); BG = (44, 36, 66)
PH = [("اللَّهُ أَكْبَرُ", "Allaahu akbar", "Allah Mahabesar — (ketika jalan menanjak)", 130),
      ("سُبْحَانَ اللَّهِ", "Subhaanallaah", "Mahasuci Allah — (ketika jalan menurun)", 130)]
REPS = 6
E = dict(no=179, title="Naik Bertakbir, Turun Bertasbih", sub="Dzikir sepanjang perjalanan",
         story=[("Dalam perjalanan, jalan tak selalu datar,", "ada tanjakan, ada turunan…"),
                ("Para sahabat punya kebiasaan indah:", "setiap naik bertakbir, setiap turun bertasbih"),
                ("Saat naik, ingat: Allah lebih tinggi.", "Saat turun, ingat: Allah Mahasuci dari kerendahan")],
         words=[("اللَّهُ", "Allah"), ("أَكْبَرُ", "Mahabesar"), ("سُبْحَانَ", "Mahasuci")],
         points=["Bertakbir ketika naik: tangga, tanjakan, pesawat lepas landas.",
                 "Bertasbih ketika turun: lembah, tangga turun, pesawat mendarat.",
                 "Jadikan setiap perubahan arah sebagai pengingat kepada Allah."],
         msg=("Naik atau turun,", "lisan tetap terhubung dengan Allah"),
         dalil="Jabir bin ‘Abdillah radhiyallahu ‘anhuma berkata: “Kami, apabila berjalan naik, kami bertakbir; dan apabila berjalan turun, kami bertasbih.”",
         src="HR. AL-BUKHARI NO. 2993", says="", panel=(30, 24, 46), dsize=48, dot_y=640)
SEQ, T = plan(3, 3, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.6)
DUR = T["DUR"]
NSEG = len(SEQ)

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(179)
    bg = vgrad(W, H, [(0, (40, 34, 74)), (0.4, (120, 70, 110)), (0.62, (250, 150, 110)), (0.72, (255, 200, 140)), (1, (60, 40, 60))])
    _c["sky"] = bg
    layers = []
    for k, (col, yb, amp) in enumerate((((150, 90, 120), 980, 160), ((110, 64, 100), 1080, 140), ((76, 46, 80), 1200, 120))):
        pts = []
        x = -40; y = yb
        while x < 2 * W + 60:
            pts.append((x, yb - amp * (0.5 + 0.5 * math.sin(x * 0.004 + k * 2)) - rng.uniform(0, amp * 0.4))); x += rng.uniform(60, 140)
        L = Image.new("RGBA", (2 * W, H), (0, 0, 0, 0))
        ImageDraw.Draw(L).polygon(pts + [(2 * W + 60, H), (-40, H)], fill=col)
        layers.append(L)
    _c["layers"] = layers
    # jalur zig-zag (naik/turun bergantian)
    path = [(80, 1640)]
    for i in range(NSEG):
        up = i % 2 == 0
        x = 80 + (i + 1) * (W - 160) / NSEG
        y = 1640 - (i // 2 + 1) * 60 if up else 1640 - (i // 2 + 1) * 60 + 40
        path.append((x, y))
    _c["path"] = path
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy()
    paste(c, radial_glow(240, (255, 230, 170, 200), 1.6), 760, 800)
    d = ImageDraw.Draw(c); d.ellipse((710, 750, 810, 850), fill=(255, 236, 190))
    for k, L in enumerate(A["layers"]):
        off = int((t * (2 + k * 2)) % W)
        c.alpha_composite(L.crop((off, 0, off + W, H)))
    # tanah depan
    path = A["path"]
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    gd.polygon(path + [(W - 80, path[-1][1] + 400), (W, H), (0, H), (0, path[0][1])], fill=(40, 26, 44))
    gd.line(path, fill=(255, 210, 150), width=4, joint="curve")
    for i, (x, y) in enumerate(path):
        gd.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 210, 150))
    c.alpha_composite(G)
    # posisi pendaki
    if cov: seg, f = NSEG - 1, 1.0
    else:
        seg, f = 0, 0.0
        for i, (s, e, _) in enumerate(SEQ):
            if t >= s: seg, f = i, clamp((t - s) / (e - s + 1.2))
    p0, p1 = path[seg], path[seg + 1]
    x = p0[0] + (p1[0] - p0[0]) * ease(f); y = p0[1] + (p1[1] - p0[1]) * ease(f)
    step = math.sin(t * 8) * 4 if (not cov and 0 < f < 1) else 0
    H_ = Image.new("RGBA", (60, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(H_); hx, hy = 30, 72
    d.line([(hx, hy - 8), (hx - 6 + step, hy + 6)], fill=(20, 14, 24), width=5); d.line([(hx, hy - 8), (hx + 6 - step, hy + 6)], fill=(20, 14, 24), width=5)
    d.rounded_rectangle((hx - 8, hy - 40, hx + 8, hy - 8), 5, fill=(20, 14, 24)); d.rounded_rectangle((hx - 16, hy - 38, hx - 4, hy - 16), 4, fill=(150, 70, 40))
    d.ellipse((hx - 7, hy - 56, hx + 7, hy - 42), fill=(20, 14, 24)); d.line([(hx + 10, hy - 30), (hx + 18, hy + 6)], fill=(20, 14, 24), width=3)
    paste(c, radial_glow(40, (255, 200, 140, 90), 2), x, y - 30)
    paste(c, H_, x, y - 40 * 1.7 + 14, 1.0, 1.7)
    # label naik/turun di atas pendaki
    if not cov and SEQ[0][0] <= t < T["T1"]:
        up = seg % 2 == 0
        paste(c, text_img("▲ naik · Allaahu akbar" if up else "▼ turun · Subhaanallaah", "sans", 26, ACC, weight=700), x if 160 < x < 920 else clamp(x, 180, 900), y - 130, window(t, SEQ[seg][0], SEQ[seg][0] + 3.5, 0.3, 0.5))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.18), (329.6, 0.08)), 0.011, (100, 900, 0.008), 1791)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for q in range(4): place(s, sfx("tick", 1792 + i * 4 + q), st + 0.2 + q * 0.5, 0.05, -0.3 + q * 0.2)
        place(s, sfx("sparkle" if i % 2 == 0 else "drop", 1850 + i), st + 0.1, 0.07)
    rich_sfx(s, T, E["words"], E["points"], 1870)
    return finish(x, s, SEQ, (1.8, 0.24))


CAPTION = make_caption(179, "Naik Bertakbir, Turun Bertasbih", "⛰️", PH,
    "Allah Mahabesar (saat jalan menanjak). Mahasuci Allah (saat jalan menurun).",
    "Jabir bin 'Abdillah radhiyallahu 'anhuma berkata: \"Kami, apabila berjalan naik, kami bertakbir; dan apabila berjalan turun, kami bertasbih.\" (HR. Al-Bukhari no. 2993)",
    E["words"], E["points"], "#dzikirperjalanan #safar #takbir #tasbih #hiking")


def cover(im):
    std_cover(im, BG, 179, "Naik Bertakbir", "Turun Bertasbih", "dzikir di setiap tanjakan & turunan", INK, ACC, 104, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
