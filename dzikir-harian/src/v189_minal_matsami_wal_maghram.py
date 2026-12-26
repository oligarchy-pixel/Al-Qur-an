"""189 · “Allaahumma innii a‘uudzu bika minal ma’tsami wal maghram” (HR. Al-Bukhari no. 832, Muslim no. 589). Gaya: tali tambang berpilin dengan simpul-simpul kusut — setiap bacaan melepaskan satu simpul hingga tali kembali lurus dan ringan."""
from common import *
from rich import *

NAME = "189_minal_matsami_wal_maghram"
INK = (244, 240, 230); ACC = (230, 190, 120); BG = (24, 44, 48)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ", "Allaahumma innii a‘uudzu bik", "Ya Allah, sesungguhnya aku berlindung kepada-Mu", 108),
      ("مِنَ الْمَأْثَمِ وَالْمَغْرَمِ", "minal ma’tsami wal maghram", "dari perbuatan dosa dan dari lilitan utang", 108)]
REPS = 5
E = dict(no=189, title="Berlindung dari Dosa dan Utang", sub="Doa Rasulullah di akhir shalat",
         story=[("Aisyah mendengar Rasulullah sering berdoa,", "memohon perlindungan dari utang…"),
                ("Seseorang bertanya: “Mengapa engkau begitu sering", "berlindung dari utang, wahai Rasulullah?”"),
                ("Beliau menjawab: utang menyeret pada dusta", "dan mengingkari janji")],
         words=[("أَعُوذُ بِكَ", "aku berlindung kepada-Mu"), ("الْمَأْثَمِ", "perbuatan dosa"), ("الْمَغْرَمِ", "utang / beban tanggungan")],
         points=["Dibaca di akhir shalat sebelum salam, bersama doa-doa perlindungan lainnya.",
                 "Hindari utang yang tidak perlu; jika berutang, catat dan segera lunasi.",
                 "Dosa dan utang sama-sama mengikat — mohonlah kepada Allah agar dibebaskan."],
         msg=("Simpul demi simpul,", "Allah mampu melepaskan semuanya"),
         dalil="Aisyah radhiyallahu ‘anha mengabarkan bahwa Rasulullah shallallahu ‘alaihi wa sallam berdoa dalam shalat: “…Allaahumma innii a‘uudzu bika minal ma’tsami wal maghram.” Seseorang berkata: “Betapa sering engkau berlindung dari utang!” Beliau bersabda: “Sesungguhnya seseorang apabila berutang, ia berbicara lalu berdusta, dan berjanji lalu mengingkari.”",
         src="HR. AL-BUKHARI NO. 832 · MUSLIM NO. 589", says="", panel=(16, 30, 34), dsize=38, dot_y=690)
SEQ, T = plan(3, 3, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
NK = len(SEQ)

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 90, 2, 1891)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.85 + 0.3 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = bg
    xs = np.linspace(-40, W + 40, 600)
    _c["xs"] = xs
    _c["kx"] = [80 + i * (W - 160) / (NK - 1) for i in range(NK)]
    return _c


def rope_y(x, t, slack):
    return 1260 + slack * math.sin(x * 0.006 + 0.6) * 60 + 6 * math.sin(x * 0.02 + t)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    slack = 1 - (1.0 if cov else P)
    xs = A["xs"]
    pts = [(x, rope_y(x, 0 if cov else t, slack + 0.3)) for x in xs]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line([(x, y + 14) for x, y in pts], fill=(0, 0, 0, 90), width=48, joint="curve")
    d.line(pts, fill=(196, 160, 104, 255), width=42, joint="curve")
    for k in range(0, len(pts) - 1, 4):  # pilinan
        x, y = pts[k]
        d.line([(x - 8, y - 15), (x + 8, y + 15)], fill=(150, 116, 70, 255), width=4)
    d.line([(x, y - 9) for x, y in pts], fill=(230, 204, 150, 160), width=4, joint="curve")
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(0.6)))
    # simpul
    d = ImageDraw.Draw(c)
    for i, kx in enumerate(A["kx"]):
        u = 0.0 if cov else clamp((t - SEQ[i][0]) / 1.4)
        if u >= 1: continue
        ky = rope_y(kx, 0 if cov else t, slack + 0.3)
        r = 64 * (1 - ease(u))
        if r < 2: continue
        K = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); kd = ImageDraw.Draw(K)
        for q, (dx, dy) in enumerate(((-r * 0.35, 0), (r * 0.35, 0), (0, -r * 0.25))):
            bb = (100 + dx - r * 0.7, 100 + dy - r * 0.8, 100 + dx + r * 0.7, 100 + dy + r * 0.8)
            kd.ellipse(bb, outline=(110, 82, 46), width=max(3, int(r * 0.42)))
            kd.ellipse(bb, outline=(196, 160, 104), width=max(2, int(r * 0.3)))
            kd.arc(bb, 200, 300, fill=(236, 210, 156), width=max(1, int(r * 0.08)))
        paste(c, K.rotate((0 if cov else t * 40 * u) + i * 30, resample=Image.BICUBIC), kx, ky, 1.0)
        if 0 < u < 1: paste(c, radial_glow(int(30 + 60 * u), (255, 220, 140, int(200 * (1 - u))), 2), kx, ky)
    # penghitung simpul
    left = NK if not cov else 0
    if not cov: left = sum(1 for i in range(NK) if t < SEQ[i][0] + 1.4)
    if SEQ[0][0] - 2 < t < T["FAD"][0]:
        paste(c, text_img(f"simpul tersisa: {left}", "sans", 30, ACC, weight=700, track=4), W / 2, 1520, 0.9)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.45), (123.5, 0.3), (164.8, 0.2), (207.7, 0.07)), 0.011, (200, 1500, 0.004), 1892)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for q in range(3): place(s, sfx("paper", 1893 + i * 3 + q), st + 0.2 + q * 0.25, 0.05, -0.6 + i * 0.12)
        place(s, sfx("sparkle", 1950 + i), st + 1.3, 0.06, -0.6 + i * 0.12)
    rich_sfx(s, T, E["words"], E["points"], 1970)
    return finish(x, s, SEQ)


CAPTION = make_caption(189, "Berlindung dari Dosa dan Utang", "🪢", PH,
    "Ya Allah, sesungguhnya aku berlindung kepada-Mu dari perbuatan dosa dan dari lilitan utang.",
    "Rasulullah shallallahu 'alaihi wa sallam berdoa dengan ini dalam shalat. Ketika ditanya mengapa sering berlindung dari utang, beliau bersabda: \"Sesungguhnya seseorang apabila berutang, ia berbicara lalu berdusta, dan berjanji lalu mengingkari.\" (HR. Al-Bukhari no. 832, Muslim no. 589)",
    E["words"], E["points"], "#doaterlilitutang #utang #lunasutang #dosa #doasetelahtasyahud")


def cover(im):
    std_cover(im, BG, 189, "Berlindung dari", "Dosa & Utang", "doa Rasulullah di akhir shalat", INK, ACC, 110, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
