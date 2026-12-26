"""175 · "Innii uhibbuka fillaah" — "Ahabbakalladzii ahbabtanii lah" (HR. Abu Dawud no. 5125; hasan). Gaya: string art — paku pada papan kayu, dua benang (emas & toska) terentang bergantian hingga membentuk kardioid: dua hati yang terikat karena Allah."""
from common import *
from rich import *

NAME = "175_uhibbuka_fillaah"
INK = (252, 242, 228); ACC = (246, 196, 110); BG = (46, 30, 24)
PH = [("إِنِّي أُحِبُّكَ فِي اللَّهِ", "Innii uhibbuka fillaah", "Sungguh, aku mencintaimu karena Allah", 108),
      ("أَحَبَّكَ الَّذِي أَحْبَبْتَنِي لَهُ", "Ahabbakalladzii ahbabtanii lah", "Semoga Dzat yang karena-Nya engkau mencintaiku, mencintaimu pula", 100)]
REPS = 5
E = dict(no=175, title="Cinta Karena Allah", sub="Ungkapkan, dan jawablah dengan doa",
         story=[("Seorang sahabat duduk bersama Rasulullah,", "lalu lewatlah seorang laki-laki…"),
                ("“Wahai Rasulullah, aku mencintai orang itu.”", "“Sudahkah engkau memberitahunya?”"),
                ("“Belum.” — “Beritahukanlah kepadanya.”", "Maka ia pun menyusul dan mengucapkannya")],
         words=[("إِنِّي", "sungguh aku"), ("أُحِبُّكَ", "mencintaimu"), ("فِي اللَّهِ", "karena Allah"),
                ("أَحَبَّكَ", "semoga mencintaimu"), ("الَّذِي", "Dzat yang"), ("أَحْبَبْتَنِي لَهُ", "karena-Nya kau cintai aku")],
         points=["Ungkapkan cinta karena Allah kepada saudaramu.",
                 "Yang diberi ucapan menjawab dengan doa yang sama indahnya.",
                 "Cinta karena Allah termasuk sebab mendapat naungan-Nya kelak."],
         msg=("Ikatan paling kuat,", "adalah ikatan karena Allah"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu: Seorang laki-laki berada di sisi Nabi shallallahu ‘alaihi wa sallam, lalu lewat seorang laki-laki lain. Ia berkata: “Wahai Rasulullah, sungguh aku mencintai orang ini.” Nabi bertanya: “Sudahkah engkau memberitahunya?” Ia menjawab: “Belum.” Beliau bersabda: “Beritahukanlah kepadanya.” Maka ia menyusulnya dan berkata: “Innii uhibbuka fillaah.” Orang itu menjawab: “Ahabbakalladzii ahbabtanii lah.”",
         src="HR. ABU DAWUD NO. 5125 · HASAN", says="", panel=(30, 20, 16), dsize=37, dot_y=690)
SEQ, T = plan(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
CX, CY, R, N = 540, 1230, 400, 180

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 2, H // 2, 3, 2, 1751)
    yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
    grain = np.sin(xx * 0.05 + 5 * n) * 0.5 + 0.5
    base = np.stack([72 + 18 * grain, 46 + 10 * grain, 32 + 6 * grain], -1) * (0.92 + 0.12 * n[..., None])
    bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)).resize((W, H), Image.BICUBIC).convert("RGBA")
    vg = radial_glow(1100, (0, 0, 0, 170), 0.6)
    v = Image.new("RGBA", (W, H), (0, 0, 0, 160)); hole = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hole).ellipse((CX - 700, CY - 900, CX + 700, CY + 900), fill=255)
    v.putalpha(Image.eval(hole.filter(ImageFilter.GaussianBlur(220)), lambda a: 170 - int(a * 0.66)))
    bg.alpha_composite(v)
    d = ImageDraw.Draw(bg)
    pts = [(CX + R * math.cos(2 * math.pi * i / N + math.pi / 2), CY + R * math.sin(2 * math.pi * i / N + math.pi / 2)) for i in range(N)]
    for x, y in pts:
        d.ellipse((x - 6, y - 6 + 3, x + 6, y + 6 + 3), fill=(20, 12, 8))
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(196, 196, 204)); d.ellipse((x - 3, y - 4, x + 1, y), fill=(250, 250, 255))
    _c["bg"] = bg; _c["pts"] = pts
    # urutan benang: kardioid i -> 2i (emas) dan i -> 2i dari sisi lain (toska, dicerminkan)
    L = []
    for i in range(N):
        L.append((i, (2 * i) % N, i % 2))
    _c["lines"] = L
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    # sebelum dzikir: benang sedikit sebagai pemanasan (Latar)
    pre = 0 if cov else 0.08 * clamp((t - 5) / 20)
    k = 1.0 if cov else clamp(pre + P * 0.92 + (0.0 if t < T["SEQ0"] else 0))
    pts = A["pts"]; L = A["lines"]; n = int(len(L) * k)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    cols = ((246, 196, 110), (110, 210, 200))
    for j in range(n):
        a, b, s = L[j]
        ld.line([pts[a], pts[b]], fill=cols[s] + (150,), width=2)
    if n < len(L) and n > 0 and not cov:
        a, b, s = L[n]; f = (len(L) * k) % 1
        p0, p1 = pts[a], pts[b]
        ld.line([p0, (p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)], fill=cols[s] + (255,), width=3)
    glow = lay.filter(ImageFilter.GaussianBlur(5))
    c.alpha_composite(glow); c.alpha_composite(lay)
    # paku di atas benang (kilap)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (277.2, 0.1)), 0.011, (200, 2000, 0.003), 1752)
    s = np.zeros_like(x)
    m = len(s)
    # petikan senar lembut untuk setiap bacaan
    for i, (st, en, nm) in enumerate(SEQ):
        f0 = [220, 247, 277.2, 330, 370][i % 5]; n = int(1.6 * SR); u = np.arange(n) / SR
        pl = (np.sin(2 * np.pi * f0 * u) + 0.4 * np.sin(4 * np.pi * f0 * u)) * np.exp(-u * 3) * 0.05
        a = int((st + 0.2) * SR)
        if a + n < m: s[a:a + n, 0] += pl * (0.8 + 0.2 * (-1) ** i); s[a:a + n, 1] += pl * (0.8 - 0.2 * (-1) ** i)
    rich_sfx(s, T, E["words"], E["points"], 1780)
    return finish(x, s, SEQ)


CAPTION = make_caption(175, "Ungkapan Cinta Karena Allah", "🤝", PH,
    "Sungguh, aku mencintaimu karena Allah. — (Jawaban:) Semoga Dzat yang karena-Nya engkau mencintaiku, mencintaimu pula.",
    "Dari Anas bin Malik radhiyallahu 'anhu: seorang sahabat berkata kepada Nabi bahwa ia mencintai seseorang. Nabi bersabda: 'Beritahukanlah kepadanya.' Ia pun berkata: 'Innii uhibbuka fillaah', dan orang itu menjawab: 'Ahabbakalladzii ahbabtanii lah.' (HR. Abu Dawud no. 5125; hasan)",
    E["words"], E["points"], "#cintakarenaallah #ukhuwah #persahabatan #sahabatsurga")


def cover(im):
    std_cover(im, BG, 175, "Cinta", "Karena Allah", "ungkapkan, lalu jawablah dengan doa", INK, ACC, 120, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
