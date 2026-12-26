"""177 · Takbir hari raya "Allaahu akbar, Allaahu akbar, laa ilaaha illallaah…" (atsar Ibnu Mas‘ud, Ibnu Abi Syaibah no. 5679; QS. Al-Baqarah: 185). Gaya: malam takbiran di kampung — siluet atap & kubah, rangkaian ketupat anyaman bergantung satu per satu, dan pijar lembut di langit pada setiap takbir."""
from common import *
from rich import *

NAME = "177_takbir_hari_raya"
INK = (255, 246, 222); ACC = (250, 210, 90); BG = (18, 26, 52)
PH = [("اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ", "Allaahu akbar, Allaahu akbar", "Allah Mahabesar, Allah Mahabesar", 112),
      ("لَا إِلَٰهَ إِلَّا اللَّهُ وَاللَّهُ أَكْبَرُ", "laa ilaaha illallaahu wallaahu akbar", "tiada ilah yang berhak disembah selain Allah, dan Allah Mahabesar", 98),
      ("اللَّهُ أَكْبَرُ وَلِلَّهِ الْحَمْدُ", "Allaahu akbar wa lillaahil hamd", "Allah Mahabesar, dan hanya bagi Allah segala puji", 104)]
REPS = 3
E = dict(no=177, title="Takbir Hari Raya", sub="Mengagungkan Allah atas petunjuk-Nya",
         story=[("Ramadhan telah usai, hilal Syawal terlihat,", "langit malam dipenuhi gema yang sama…"),
                ("Bukan sekadar tradisi atau perayaan,", "takbir adalah perintah Allah dalam Al-Qur’an"),
                ("Mengagungkan Allah atas hidayah-Nya,", "dan mensyukuri ibadah yang telah ditunaikan")],
         words=[("اللَّهُ أَكْبَرُ", "Allah Mahabesar"), ("لَا إِلَٰهَ إِلَّا اللَّهُ", "tiada ilah selain Allah"), ("وَلِلَّهِ", "dan hanya bagi Allah"),
                ("الْحَمْدُ", "segala puji")],
         points=["Idul Fitri: takbir sejak terbenam matahari malam hari raya hingga shalat Id.",
                 "Idul Adha: sejak awal Dzulhijjah, dan setelah shalat hingga akhir hari tasyrik.",
                 "Dikeraskan oleh laki-laki di rumah, jalan, pasar, dan masjid."],
         msg=("Allah lebih besar", "dari segala kesibukan dan kesedihan"),
         dalil="Allah Ta‘ala berfirman: “…dan hendaklah kamu mencukupkan bilangannya dan mengagungkan Allah atas petunjuk-Nya yang diberikan kepadamu, agar kamu bersyukur.” (QS. Al-Baqarah: 185)\n\nIbnu Mas‘ud radhiyallahu ‘anhu bertakbir pada hari-hari tasyrik: “Allaahu akbar, Allaahu akbar, laa ilaaha illallaah, wallaahu akbar, Allaahu akbar wa lillaahil hamd.”",
         src="QS. AL-BAQARAH: 185 · IBNU ABI SYAIBAH NO. 5679", says="", panel=(14, 20, 40), dsize=38, dot_y=700)
SEQ, T = plan(3, 4, [rlen(p[0], base=3.1) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
NK = len(SEQ)

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(177)
    bg = vgrad(W, H, [(0, (10, 14, 36)), (0.55, (26, 36, 76)), (0.8, (60, 50, 90)), (1, (20, 18, 30))])
    d = ImageDraw.Draw(bg)
    for k in range(160):
        x, y = rng.uniform(0, W), rng.uniform(0, 1000); r = rng.uniform(0.8, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, int(rng.uniform(90, 220))))
    # bulan sabit
    mk = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mk); md.ellipse((800, 760, 900, 860), fill=255); md.ellipse((826, 748, 926, 848), fill=0)
    bg.paste((255, 240, 200), (0, 0), mk.filter(ImageFilter.GaussianBlur(0.8)))
    # siluet kampung
    sil = (12, 12, 22)
    base = 1520
    x = -20
    while x < W:
        w = rng.uniform(110, 190); h = rng.uniform(90, 200)
        if 380 < x < 560:
            d.rectangle((420, base - 300, 660, base), fill=sil)
            d.ellipse((450, base - 470, 630, base - 250), fill=sil)
            d.rectangle((536, base - 540, 544, base - 460), fill=sil)
            d.rectangle((660, base - 520, 700, base), fill=sil); d.polygon([(656, base - 520), (680, base - 580), (704, base - 520)], fill=sil)
            x = 720; continue
        d.rectangle((x, base - h, x + w, base), fill=sil)
        d.polygon([(x - 14, base - h), (x + w / 2, base - h - 70), (x + w + 14, base - h)], fill=sil)
        for wy in range(int(base - h + 30), base - 30, 50):
            for wx in range(int(x + 20), int(x + w - 20), 46):
                if rng.random() < 0.5: d.rectangle((wx, wy, wx + 18, wy + 24), fill=(250, 200, 110))
        x += w + rng.uniform(10, 40)
    d.rectangle((0, base, W, H), fill=(14, 14, 24))
    _c["bg"] = bg
    _c["bursts"] = [(rng.uniform(150, 930), rng.uniform(820, 1150), [(250, 210, 90), (120, 220, 200), (250, 140, 160), (180, 180, 255)][i % 4]) for i in range(NK)]
    return _c


def ketupat(sz, seed):
    L = Image.new("RGBA", (sz * 2 + 4, sz * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = sz + 2, sz * 1.6
    poly = [(cx, cy - sz), (cx + sz, cy), (cx, cy + sz), (cx - sz, cy)]
    d.polygon(poly, fill=(120, 170, 60), outline=(70, 110, 30))
    for k in range(1, 5):
        f = k / 5
        d.line([(cx - sz + f * sz, cy - f * sz), (cx + f * sz, cy + sz - f * sz)], fill=(200, 220, 110), width=3)
        d.line([(cx + sz - f * sz, cy - f * sz), (cx - f * sz, cy + sz - f * sz)], fill=(80, 130, 40), width=3)
    d.line([(cx, cy + sz), (cx - 6, cy + sz + 30)], fill=(150, 190, 80), width=4)
    d.line([(cx, cy + sz), (cx + 8, cy + sz + 24)], fill=(150, 190, 80), width=4)
    return L


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # pijar langit
    for i, (s, e, _) in enumerate(SEQ):
        if cov: break
        ph = (t - s) / 2.4
        if 0 < ph < 1:
            bx, by, col = A["bursts"][i]
            G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
            for q in range(24):
                an = q / 24 * 2 * math.pi; r = 160 * ease_out(ph)
                x = bx + math.cos(an) * r; y = by + math.sin(an) * r + 50 * ph * ph
                gd.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col + (int(255 * (1 - ph)),))
            c.alpha_composite(G.filter(ImageFilter.GaussianBlur(4)))
            c.alpha_composite(G.filter(ImageFilter.GaussianBlur(1.5)))
    # tali + ketupat
    d = ImageDraw.Draw(c)
    y0 = 1640
    d.line([(0, y0 - 40), (W / 2, y0 + 10), (W, y0 - 40)], fill=(200, 180, 140), width=3)
    n = NK if cov else sum(t >= s for s, e, _ in SEQ)
    for i in range(NK):
        if i >= n: break
        x = 70 + i * (W - 140) / (NK - 1)
        yy = y0 - 40 + 50 * (1 - abs(x - W / 2) / (W / 2))
        k = 1.0 if cov else clamp((t - SEQ[i][0]) / 0.6)
        sw = 0 if cov else math.sin(t * 2 + i) * 6 * (1 - 0.5 * k)
        im = ketupat(34, i).rotate(sw, center=(36, 0), resample=Image.BICUBIC)
        d.line([(x, yy), (x + sw, yy + 14)], fill=(200, 180, 140), width=2)
        paste(c, im, x, yy + 14 + im.height / 2 - 20 * (1 - back_out(k)), k)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (138.6, 0.3), (164.8, 0.25), (220, 0.1)), 0.011, (150, 900, 0.004), 1771)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1772 + i), st, 0.16, 0); place(s, sfx("thump", 1790 + i), st + 0.45, 0.1, 0)
        place(s, sfx("sparkle", 1800 + i), st + 0.3, 0.06, (-1) ** i * 0.4)
    rich_sfx(s, T, E["words"], E["points"], 1810)
    return finish(x, s, SEQ, (1.8, 0.25))


CAPTION = make_caption(177, "Takbir Hari Raya", "🌙", PH,
    "Allah Mahabesar, Allah Mahabesar, tiada ilah yang berhak disembah selain Allah, dan Allah Mahabesar. Allah Mahabesar, dan hanya bagi Allah segala puji.",
    "Allah Ta'ala berfirman: \"…dan hendaklah kamu mencukupkan bilangannya dan mengagungkan Allah atas petunjuk-Nya, agar kamu bersyukur.\" (QS. Al-Baqarah: 185)\nLafaz takbir ini dari Ibnu Mas'ud radhiyallahu 'anhu. (Ibnu Abi Syaibah no. 5679; sanad sahih)",
    E["words"], E["points"], "#takbiran #idulfitri #iduladha #harirayaidulfitri #takbir")


def cover(im):
    std_cover(im, BG, 177, "Takbir", "Hari Raya", "Allah Mahabesar, bagi-Nya segala puji", INK, ACC, 120, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
