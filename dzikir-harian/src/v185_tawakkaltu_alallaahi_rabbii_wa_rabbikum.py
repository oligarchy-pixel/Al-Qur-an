"""185 · Doa tawakal Nabi Hud: “Innii tawakkaltu ‘alallaahi rabbii wa rabbikum…” (QS. Hud: 56). Gaya: parade siluet aneka hewan bergaya geometris berjalan di atas satu garis lurus keemasan (shirath mustaqim) di bawah langit gurun; jumlahnya bertambah pada setiap bacaan."""
from common import *
from rich import *

NAME = "185_tawakkaltu_alallaahi_rabbii_wa_rabbikum"
INK = (255, 246, 230); ACC = (255, 204, 110); BG = (60, 34, 30)
PH = [("إِنِّي تَوَكَّلْتُ عَلَى اللَّهِ رَبِّي وَرَبِّكُمْ", "Innii tawakkaltu ‘alallaahi rabbii wa rabbikum", "Sesungguhnya aku bertawakal kepada Allah, Tuhanku dan Tuhanmu", 86),
      ("مَا مِنْ دَابَّةٍ إِلَّا هُوَ آخِذٌ بِنَاصِيَتِهَا", "maa min daabbatin illaa huwa aakhidzum binaashiyatihaa", "Tidak ada satu makhluk melata pun melainkan Dia yang memegang ubun-ubunnya", 80),
      ("إِنَّ رَبِّي عَلَىٰ صِرَاطٍ مُسْتَقِيمٍ", "inna rabbii ‘alaa shiraathim mustaqiim", "Sesungguhnya Tuhanku di atas jalan yang lurus", 92)]
REPS = 3
E = dict(no=185, title="Ubun-Ubun Setiap Makhluk di Tangan-Nya", sub="Tawakal Nabi Hud di hadapan kaum ‘Ad",
         story=[("Kaum ‘Ad: bertubuh kuat, membangun istana tinggi,", "mereka mengancam Nabi Hud seorang diri…"),
                ("Nabi Hud tidak gentar sedikit pun,", "ia justru menantang mereka semua"),
                ("Rahasianya: semua makhluk dalam genggaman Allah,", "tak satu pun bergerak tanpa izin-Nya")],
         words=[("تَوَكَّلْتُ", "aku bertawakal"), ("دَابَّةٍ", "makhluk melata"), ("آخِذٌ", "yang memegang"),
                ("نَاصِيَتِهَا", "ubun-ubunnya"), ("صِرَاطٍ مُسْتَقِيمٍ", "jalan yang lurus")],
         points=["Jika semua makhluk dalam genggaman Allah, mengapa takut kepada makhluk?",
                 "Ucapkan saat merasa terancam atau diintimidasi.",
                 "Allah di atas jalan yang lurus: adil, tidak menzalimi siapa pun."],
         msg=("Yang kau takuti pun,", "ubun-ubunnya di tangan Allah"),
         dalil="Allah Ta‘ala berfirman (tentang Nabi Hud): “Sesungguhnya aku bertawakal kepada Allah, Tuhanku dan Tuhanmu. Tidak ada satu makhluk melata pun melainkan Dia-lah yang memegang ubun-ubunnya. Sesungguhnya Tuhanku di atas jalan yang lurus.”",
         src="QS. HUD: 56", says="", panel=(40, 22, 20), dsize=46, dot_y=720)
SEQ, T = plan(3, 5, [rlen(p[0], base=2.9) for p in PH] * REPS, 1.3)
DUR = T["DUR"]
GY = 1480

# hewan: (nama, tubuh w,h, kaki, leher, kepala, ekstra)
ANIM = ["unta", "gajah", "kuda", "rusa", "domba", "singa", "jerapah", "kambing", "sapi", "burung", "kucing", "kura"]


def animal(kind, col):
    L = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    b = {"unta": (150, 70, 120, 90), "gajah": (190, 120, 90, 40), "kuda": (150, 66, 110, 80), "rusa": (120, 54, 110, 80),
         "domba": (120, 70, 60, 30), "singa": (150, 70, 80, 40), "jerapah": (120, 60, 140, 200), "kambing": (100, 50, 70, 40),
         "sapi": (160, 76, 80, 30), "burung": (60, 40, 50, 20), "kucing": (90, 40, 50, 30), "kura": (110, 50, 26, 10)}[kind]
    bw, bh, leg, neck = b
    cx, base = 210, 400
    top = base - leg - bh
    d.rounded_rectangle((cx - bw / 2, top, cx + bw / 2, top + bh), int(bh * 0.45), fill=col)
    for lx in (cx - bw / 2 + 14, cx - bw / 2 + 34, cx + bw / 2 - 34, cx + bw / 2 - 14):
        d.rectangle((lx - 6, top + bh - 10, lx + 6, base), fill=col)
    hx = cx + bw / 2 - 6; hy = top - neck + 10
    d.polygon([(cx + bw / 2 - 40, top + 20), (cx + bw / 2 - 4, top + 10), (hx + 12, hy + 10), (hx - 12, hy + 16)], fill=col)
    d.ellipse((hx - 22, hy - 16, hx + 30, hy + 20), fill=col)
    if kind == "unta": d.ellipse((cx - 40, top - 40, cx + 30, top + 30), fill=col)
    if kind == "gajah":
        d.line([(hx + 26, hy + 6), (hx + 40, hy + 70), (hx + 30, hy + 110)], fill=col, width=16); d.ellipse((hx - 40, hy - 30, hx + 10, hy + 40), fill=col)
    if kind == "rusa":
        for s in (-1, 1): d.line([(hx, hy - 12), (hx + 10 * s, hy - 60), (hx + 26 * s, hy - 80)], fill=col, width=5); d.line([(hx + 6 * s, hy - 40), (hx + 26 * s, hy - 48)], fill=col, width=4)
    if kind == "singa": d.ellipse((hx - 40, hy - 36, hx + 30, hy + 40), fill=col)
    if kind in ("kambing", "domba"): d.arc((hx - 20, hy - 30, hx + 10, hy), 180, 360, fill=col, width=6)
    if kind == "kura": d.pieslice((cx - bw / 2, top - 40, cx + bw / 2, top + bh + 30), 180, 360, fill=col)
    if kind == "burung":
        d.polygon([(cx - 10, top + 10), (cx - 70, top - 30), (cx + 20, top + 10)], fill=col); d.polygon([(hx + 28, hy), (hx + 46, hy + 4), (hx + 28, hy + 10)], fill=col)
    d.line([(cx - bw / 2 + 4, top + 16), (cx - bw / 2 - 24, top + 50)], fill=col, width=5)
    return L


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(185)
    bg = vgrad(W, H, [(0, (40, 24, 50)), (0.4, (170, 80, 60)), (0.62, (250, 170, 90)), (0.77, (210, 120, 70)), (1, (90, 46, 30))])
    d = ImageDraw.Draw(bg)
    for k, (yb, col) in enumerate(((1250, (180, 96, 66)), (1340, (150, 74, 50)), (1420, (120, 58, 40)))):
        pts = [(x, yb - 50 * math.sin(x * 0.004 + k * 1.7) - 30 * math.sin(x * 0.011 + k)) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W, H), (0, H)], fill=col)
    d.rectangle((0, GY, W, H), fill=(80, 40, 28))
    _c["bg"] = bg
    _c["order"] = [ANIM[i % len(ANIM)] for i in range(len(SEQ) + 6)]
    _c["imgs"] = {k: animal(k, (34, 18, 18, 255)) for k in ANIM}
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    paste(c, radial_glow(260, (255, 230, 160, 200), 1.4), 540, 1150)
    d = ImageDraw.Draw(c); d.ellipse((470, 1080, 610, 1220), fill=(255, 230, 170))
    # garis lurus emas
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(G).line([(0, GY), (W, GY)], fill=(255, 210, 120, 255), width=6)
    c.alpha_composite(G.filter(ImageFilter.GaussianBlur(6))); c.alpha_composite(G)
    n = 8 if cov else 3 + sum(t >= s for s, e, _ in SEQ)
    sp = 22
    for i in range(n):
        kind = A["order"][i]
        x = ((i * 150 + sp * t) % (W + 400)) - 200 if not cov else 60 + i * 135
        bob = 0 if cov else 3 * abs(math.sin(t * 3 + i))
        im = A["imgs"][kind]
        sc = {"gajah": 0.7, "jerapah": 0.72, "unta": 0.62, "burung": 0.5, "kucing": 0.5, "kura": 0.48}.get(kind, 0.56)
        enter = 1.0 if cov else clamp((t - (SEQ[i - 3][0] if i >= 3 else 0)) / 1.0)
        paste(c, im, x, GY - 210 * sc - bob, enter, sc)
    rf = c.crop((0, GY - 300, W, GY)).transpose(Image.FLIP_TOP_BOTTOM)
    ra = Image.new("L", rf.size, 0); ra.putdata([int(70 * (1 - y / 300)) for y in range(300) for x in range(W)])
    rf.putalpha(ra); c.alpha_composite(rf.filter(ImageFilter.GaussianBlur(3)), (0, GY + 4))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.45), (110, 0.3), (146.8, 0.2), (174.6, 0.08)), 0.011, (200, 1500, 0.007), 1851)
    s = np.zeros_like(x)
    for k in range(int(DUR * 1.2)):
        place(s, sfx("tick", 1852 + k), 5 + k * 0.83, 0.025, math.sin(k) * 0.5)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("thump", 1990 + i), st, 0.09)
    rich_sfx(s, T, E["words"], E["points"], 1930)
    return finish(x, s, SEQ, (1.8, 0.24))


CAPTION = make_caption(185, "Ubun-Ubun Setiap Makhluk di Tangan-Nya", "🐪", PH,
    "Sesungguhnya aku bertawakal kepada Allah, Tuhanku dan Tuhanmu. Tidak ada satu makhluk melata pun melainkan Dia yang memegang ubun-ubunnya. Sesungguhnya Tuhanku di atas jalan yang lurus.",
    "Allah Ta'ala berfirman tentang Nabi Hud 'alaihissalam: \"Sesungguhnya aku bertawakal kepada Allah, Tuhanku dan Tuhanmu…\" (QS. Hud: 56)",
    E["words"], E["points"], "#nabihud #tawakal #kaumad #kisahnabi #berani")


def cover(im):
    std_cover(im, BG, 185, "Aku Bertawakal", "kepada Allah", "doa Nabi Hud di hadapan kaum ‘Ad", INK, ACC, 110, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
