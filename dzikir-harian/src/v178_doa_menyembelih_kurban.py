"""178 · Doa menyembelih kurban "Bismillaahi wallaahu akbar, Allaahumma minka wa laka" (HR. Muslim no. 1966; Abu Dawud no. 2795). Gaya: cetak linocut dua warna — padang berbukit, domba merumput, matahari terbit perlahan; tiap bacaan memancarkan satu berkas cahaya takwa."""
from common import *
from rich import *

NAME = "178_doa_menyembelih_kurban"
INK = (34, 28, 24); ACC = (178, 46, 34); BG = (240, 230, 208)
PH = [("بِسْمِ اللَّهِ وَاللَّهُ أَكْبَرُ", "Bismillaahi wallaahu akbar", "Dengan nama Allah, dan Allah Mahabesar", 108),
      ("اللَّهُمَّ مِنْكَ وَلَكَ", "Allaahumma minka wa laka", "Ya Allah, (kurban ini) dari-Mu dan untuk-Mu", 112)]
REPS = 5
E = dict(no=178, title="Doa Menyembelih Kurban", sub="Dari-Mu dan untuk-Mu, ya Allah",
         story=[("Nabi Ibrahim diuji dengan yang paling dicintai,", "dan beliau pun berserah sepenuhnya…"),
                ("Allah menggantinya dengan sembelihan yang agung,", "menjadi syariat hingga hari ini"),
                ("Yang sampai kepada Allah bukan daging dan darah,", "melainkan takwa dari hati kita")],
         words=[("بِسْمِ اللَّهِ", "dengan nama Allah"), ("اللَّهُ أَكْبَرُ", "Allah Mahabesar"), ("مِنْكَ", "dari-Mu"), ("وَلَكَ", "dan untuk-Mu")],
         points=["Ucapkan saat menyembelih; menyebut nama Allah adalah syarat halalnya sembelihan.",
                 "Tajamkan pisau dan perlakukan hewan dengan ihsan.",
                 "Niatkan karena Allah; semua rezeki berasal dari-Nya dan kembali untuk-Nya."],
         msg=("Bukan daging yang sampai,", "tetapi takwa yang Allah terima"),
         dalil="Allah Ta‘ala berfirman: “Daging (hewan kurban) dan darahnya itu sekali-kali tidak akan sampai kepada Allah, tetapi yang sampai kepada-Nya adalah ketakwaan kamu.” (QS. Al-Hajj: 37)\n\nAnas radhiyallahu ‘anhu berkata: Nabi shallallahu ‘alaihi wa sallam berkurban dengan dua domba, beliau menyembelihnya dengan tangannya sendiri, menyebut nama Allah dan bertakbir. (HR. Muslim no. 1966)",
         src="QS. AL-HAJJ: 37 · HR. MUSLIM 1966 · ABU DAWUD 2795", says="", panel=(244, 236, 216, 248), dsize=38, dot_y=690)
SEQ, T = plan(3, 4, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
SX, SY0 = 540, 1330

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(178)
    n = value_noise(W, H, 5, 2, 1781)
    base = np.array(BG, np.float32)[None, None] * (0.94 + 0.08 * n[..., None])
    bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["paper"] = bg
    # bukit (lapisan depan) dengan arsiran ukiran
    hills = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hills)
    for k, (yb, amp, fr, ph) in enumerate(((1340, 50, 0.006, 0.4), (1440, 60, 0.008, 2.0), (1560, 40, 0.01, 4.0))):
        top = [(x, yb - amp * math.sin(x * fr + ph) - 18 * math.sin(x * fr * 3 + k)) for x in range(-10, W + 20, 10)]
        d.polygon(top + [(W + 10, H), (-10, H)], fill=(34, 28, 24) if k == 2 else ((60, 50, 42) if k == 1 else (90, 76, 62)))
        # garis ukiran putih mengikuti kontur
        for q in range(1, 12):
            off = q * (22 + k * 6)
            pts = [(x, y + off + 6 * math.sin(x * 0.03 + q)) for x, y in top]
            for s in range(0, len(pts) - 1, 1):
                if (s + q * 3) % 7 < 4: d.line([pts[s], pts[s + 1]], fill=BG + (255,), width=2)
    _c["hills"] = hills
    # rumput
    gr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gr)
    for k in range(260):
        x = rng.uniform(0, W); y = rng.uniform(1600, 1800); h = rng.uniform(16, 40)
        gd.line([(x, y), (x + rng.uniform(-8, 8), y - h)], fill=BG + (255,), width=2)
    _c["grass"] = gr
    _c["sheep"] = [(rng.uniform(80, 1000), rng.uniform(1470, 1720), rng.uniform(0.6, 1.0), rng.uniform(-6, 6), int(rng.integers(0, 2))) for _ in range(9)]
    return _c


def sheep(c, x, y, s, flip, t, i):
    L = Image.new("RGBA", (200, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(9):
        a = k / 9 * 2 * math.pi
        d.ellipse((100 + 40 * math.cos(a) - 26, 70 + 22 * math.sin(a) - 26, 100 + 40 * math.cos(a) + 26, 70 + 22 * math.sin(a) + 26), fill=(246, 238, 220), outline=INK, width=3)
    d.ellipse((60, 46, 140, 96), fill=(246, 238, 220))
    for k in range(5): d.arc((70 + k * 12, 56, 90 + k * 12, 76), 200, 340, fill=INK, width=2)
    bob = 4 * math.sin(t * 1.5 + i)
    d.ellipse((140, 50 + bob, 180, 82 + bob), fill=INK)
    d.ellipse((160, 58 + bob, 166, 64 + bob), fill=(246, 238, 220))
    for lx in (76, 96, 112, 128): d.line([(lx, 96), (lx, 124)], fill=INK, width=6)
    if flip: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    paste(c, L, x, y, 1.0, s)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["paper"].copy()
    P = prog(t, SEQ)
    sy = SY0 - 220 * (ease(clamp(t / 30)) if not cov else 1) - 60 * P
    # berkas sinar (satu per bacaan)
    R = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(R)
    nr = 12 if cov else 4 + sum(t >= s for s, e, _ in SEQ)
    for k in range(nr):
        an = math.pi + (k + 0.5) / max(nr, 1) * math.pi
        w = 0.05
        rd.polygon([(SX, sy), (SX + math.cos(an - w) * 1300, sy + math.sin(an - w) * 1300), (SX + math.cos(an + w) * 1300, sy + math.sin(an + w) * 1300)], fill=ACC + (60,))
    c.alpha_composite(R)
    d = ImageDraw.Draw(c)
    d.ellipse((SX - 150, sy - 150, SX + 150, sy + 150), fill=ACC)
    for q in range(5):
        yy = sy - 100 + q * 50
        d.line([(SX - 150, yy), (SX + 150, yy)], fill=BG, width=3)
    d.ellipse((SX - 150, sy - 150, SX + 150, sy + 150), outline=ACC, width=4)
    c.alpha_composite(A["hills"])
    for i, (x, y, s, v, flip) in enumerate(A["sheep"]):
        xx = x + v * t * (1 if flip == 0 else -1) * 0.6
        sheep(c, (xx % (W + 200)) - 100, y, s * (0.6 + (y - 1470) / 250 * 0.5), flip, t, i)
    c.alpha_composite(A["grass"])
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.2), (293.7, 0.08)), 0.011, (300, 3000, 0.004), 1782)
    s = np.zeros_like(x); rng = np.random.default_rng(1783)
    m = len(x)
    for k in range(int(DUR / 6)):  # embik lembut di kejauhan
        st = rng.uniform(5, DUR - 3); n = int(0.6 * SR); u = np.arange(n) / SR
        f = 300 + 40 * np.sin(2 * np.pi * 7 * u)
        b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / u[-1]) * 0.006
        a = int(st * SR)
        if a + n < m: s[a:a + n, 0] += b * 0.6; s[a:a + n, 1] += b
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("paper", 1784 + i), st, 0.06, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1820)
    return finish(x, s, SEQ)


CAPTION = make_caption(178, "Doa Ketika Menyembelih Kurban", "🐑", PH,
    "Dengan nama Allah, dan Allah Mahabesar. Ya Allah, (kurban ini) dari-Mu dan untuk-Mu.",
    "Allah Ta'ala berfirman: \"Daging dan darahnya itu sekali-kali tidak akan sampai kepada Allah, tetapi yang sampai kepada-Nya adalah ketakwaan kamu.\" (QS. Al-Hajj: 37)\nNabi shallallahu 'alaihi wa sallam menyembelih kurban dengan menyebut nama Allah dan bertakbir. (HR. Muslim no. 1966; lafaz \"Allaahumma minka wa laka\": HR. Abu Dawud no. 2795)",
    E["words"], E["points"], "#iduladha #kurban #qurban #doamenyembelih #takwa")


def cover(im):
    std_cover(im, BG, 178, "Doa Menyembelih", "Kurban", "dari-Mu dan untuk-Mu, ya Allah", INK, ACC, 104, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
