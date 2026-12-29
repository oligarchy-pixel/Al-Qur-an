"""319 · Amalan Nabi: menyantuni anak yatim — “Ana wa kaafilul yatiimi fil jannati haakadzaa” (HR. Bukhari no. 5304), beliau mengisyaratkan jari telunjuk dan jari tengah.
Gaya: selimut perca (patchwork quilt) — kotak-kotak kain bermotif dijahit satu per satu dengan jahitan putus-putus, perlahan membentuk selimut hangat; di tengah, dua jahitan sejajar yang berdekatan seperti dua jari."""
from rich3 import *

NAME = "319_kaafilul_yatiim"
INK = (70, 46, 40); ACC = (196, 96, 70); BG = (244, 234, 218)
PH = [("أَنَا وَكَافِلُ الْيَتِيمِ فِي الْجَنَّةِ هَكَذَا", "Ana wa kaafilul yatiimi fil jannati haakadzaa", "Aku dan penanggung anak yatim di surga seperti ini", 80)]
REPS = 11
E = dict(no=319, title="Sedekat Dua Jari di Surga", sub="Kasih Rasulullah kepada anak yatim",
         story=[("Nabi shallallahu ‘alaihi wa sallam sendiri tumbuh sebagai yatim:", "ayahnya wafat sebelum beliau lahir."),
                ("Beliau mengangkat jari telunjuk dan jari tengahnya,", "lalu sedikit merenggangkannya."),
                ("“Aku dan orang yang menanggung anak yatim", "di surga seperti ini.”")],
         words=[("أَنَا", "aku"), ("كَافِلُ", "penanggung, pengasuh"), ("الْيَتِيمِ", "anak yatim"),
                ("الْجَنَّةِ", "surga"), ("هَكَذَا", "seperti ini")],
         tips=["Sisihkan rezeki rutin untuk anak yatim", "Usap kepala mereka dengan kasih sayang",
               "Hadiri dan kunjungi panti asuhan", "Penuhi pendidikan, bukan hanya makan",
               "Jangan menghardik anak yatim", "Kebaikan kecil, kedekatan besar di surga"],
         msg=("Perca demi perca dijahit menjadi selimut", "kehangatan bagi yang kehilangan"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Aku dan orang yang menanggung anak yatim di surga seperti ini,” dan beliau mengisyaratkan jari telunjuk dan jari tengahnya serta sedikit merenggangkannya.",
         src="HR. BUKHARI NO. 5304", says="", dsize=44,
         virt=[("Seseorang mengadukan kerasnya hati kepada Nabi. Beliau bersabda: Usaplah kepala anak yatim dan berilah makan orang miskin.", "HR. AHMAD NO. 7576"),
               ("Allah Ta'ala berfirman: “Adapun terhadap anak yatim, janganlah engkau berlaku sewenang-wenang.”", "QS. ADH-DHUHA: 9")],
         when=[("SETIAP BULAN", "Santunan rutin, walau sedikit"),
               ("SAAT BERTEMU", "Usap kepala, sapa dengan lembut"),
               ("SEPANJANG HIDUP", "Tanggung pendidikan dan masa depannya")],
         points=["Penanggung anak yatim sangat dekat dengan Nabi di surga.",
                 "Mengusap kepala yatim melunakkan hati yang keras.",
                 "Nabi sendiri merasakan menjadi yatim."],
         reflect="Anak yatim mana yang bisa kuhangatkan hidupnya bulan ini?",
         panel=(246, 238, 224, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
GX, GY, CS, NC, NR = 140, 870, 160, 5, 5
PAL = [(196, 96, 70), (90, 130, 120), (230, 186, 100), (120, 100, 150), (200, 150, 140), (80, 110, 150)]
_c = {}


def patch(k, rng):
    s = CS
    base = PAL[k % len(PAL)]
    im = Image.new("RGBA", (s, s), base + (255,)); d = ImageDraw.Draw(im)
    kind = k % 4
    light = tuple(min(255, v + 50) for v in base)
    if kind == 0:
        for y in range(10, s, 26):
            for x in range(10 + (y // 26 % 2) * 13, s, 26): d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=light)
    elif kind == 1:
        for x in range(-s, s, 20): d.line([(x, s), (x + s, 0)], fill=light, width=6)
    elif kind == 2:
        for y in range(0, s, 30): d.rectangle((0, y, s, y + 12), fill=light)
    else:
        c = s / 2
        for r in range(64, 0, -16): d.ellipse((c - r, c - r, c + r, c + r), outline=light, width=6)
    # jahitan tepi putus-putus
    for x in range(8, s - 8, 14):
        d.line([(x, 7), (x + 7, 7)], fill=(250, 244, 230), width=2); d.line([(x, s - 8), (x + 7, s - 8)], fill=(250, 244, 230), width=2)
    for y in range(8, s - 8, 14):
        d.line([(7, y), (7, y + 7)], fill=(250, 244, 230), width=2); d.line([(s - 8, y), (s - 8, y + 7)], fill=(250, 244, 230), width=2)
    return im


def assets():
    if _c: return _c
    rng = np.random.default_rng(3191)
    order = list(range(NC * NR)); rng.shuffle(order)
    center = (NR // 2) * NC + NC // 2
    order.remove(center); order.append(center)
    _c["order"] = order
    _c["patch"] = [patch(int(rng.integers(0, 24)), rng) for _ in range(NC * NR)]
    # petak tengah: dua jahitan berdekatan (dua jari)
    m = Image.new("RGBA", (CS, CS), (250, 240, 220, 255)); d = ImageDraw.Draw(m)
    for x0 in (CS / 2 - 22, CS / 2 + 10):
        d.rounded_rectangle((x0, 26, x0 + 14, CS - 26), 7, fill=(196, 96, 70))
    for y in range(30, CS - 30, 12):
        d.line([(CS / 2 - 26, y), (CS / 2 + 26, y + 5)], fill=(250, 240, 220), width=2)
    _c["patch"][center] = m
    n = value_noise(W, H, 10, 2, 3192)
    arr = np.array((110, 80, 60))[None, None] * (0.9 + 0.12 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((GX - 20, GY - 20, GX + NC * CS + 20, GY + NR * CS + 20), 30, fill=(236, 222, 196))
    n = clamp(P / 0.9) * len(A["order"])
    for j, idx in enumerate(A["order"]):
        q = clamp(n - j)
        if q <= 0: continue
        r, col = divmod(idx, NC)
        x = GX + col * CS + CS / 2; y = GY + r * CS + CS / 2
        s = 0.7 + 0.3 * ease(q)
        sh = blur_shape((CS, CS), lambda dd: dd.rectangle((10, 10, CS - 10, CS - 10), fill=255), 8, (40, 20, 10), int(80 * q))
        c.alpha_composite(sh, (int(x - CS / 2 + 4), int(y - CS / 2 + 6)))
        paste(c, A["patch"][idx], x, y - 30 * (1 - ease(q)), q, s)
    # jarum & benang bergerak di petak berikutnya
    k = int(n)
    if k < len(A["order"]):
        r, col = divmod(A["order"][k], NC)
        x = GX + col * CS + CS / 2 + 40 * math.sin(tt * 2); y = GY + r * CS + CS / 2
        d = ImageDraw.Draw(c)
        d.line([(x - 60, y + 50), (x + 60, y - 50)], fill=(200, 200, 210), width=5)
        d.ellipse((x + 50, y - 60, x + 66, y - 44), outline=(200, 200, 210), width=3)
        d.line([(x + 58, y - 52), (x + 140, y - 120 + 20 * math.sin(tt))], fill=ACC, width=3)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3190, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("pen", "paper"))


CAPTION = make_caption2(E, "🧵", PH,
    "Aku dan orang yang menanggung anak yatim di surga seperti ini (sambil mengisyaratkan jari telunjuk dan jari tengah).",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Ana wa kaafilul yatiimi fil jannati haakadzaa,\" wa asyaara bis sabbaabati wal wusthaa. (HR. Bukhari no. 5304)",
    "#anakyatim #sedekah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 319, "Sedekat Dua Jari", "di Surga", "ana wa kaafilul yatiimi fil jannah", INK, ACC, 116, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
