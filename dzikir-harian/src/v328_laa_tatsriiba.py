"""328 · Akhlak Rasulullah: memaafkan saat berkuasa — pada Fathu Makkah beliau memaafkan penduduk Makkah yang dahulu memusuhinya dengan mengutip ucapan Nabi Yusuf: “Laa tatsriiba ‘alaikumul yaum, yaghfirullaahu lakum” (QS. Yusuf: 92); “Allah tidak menambah seorang hamba karena memaafkan kecuali kemuliaan” (HR. Muslim no. 2588).
Gaya: kintsugi — mangkuk keramik yang pecah, kepingannya melayang perlahan kembali menyatu, lalu retakannya disambung dengan emas berkilau; yang retak menjadi lebih indah. Tanpa sosok manusia."""
from rich3 import *

NAME = "328_laa_tatsriiba"
INK = (40, 36, 34); ACC = (196, 150, 60); BG = (236, 232, 226)
PH = [("لَا تَثْرِيبَ عَلَيْكُمُ الْيَوْمَ يَغْفِرُ اللَّهُ لَكُمْ", "Laa tatsriiba ‘alaikumul yauma yaghfirullaahu lakum", "Tiada cercaan atas kalian hari ini, semoga Allah mengampuni kalian", 72)]
REPS = 10
E = dict(no=328, title="Memaafkan Saat Berkuasa", sub="Fathu Makkah, hari kasih sayang",
         story=[("Bertahun-tahun Rasulullah shallallahu ‘alaihi wa sallam", "diusir, disakiti, dan diperangi oleh penduduk Makkah."),
                ("Saat beliau kembali sebagai pemenang, mereka cemas", "menunggu: balasan apa yang akan mereka terima?"),
                ("Beliau memaafkan mereka, seperti ucapan Nabi Yusuf:", "“Tiada cercaan atas kalian pada hari ini.”")],
         words=[("لَا تَثْرِيبَ", "tiada cercaan"), ("عَلَيْكُمُ", "atas kalian"), ("الْيَوْمَ", "pada hari ini"),
                ("يَغْفِرُ اللَّهُ", "semoga Allah mengampuni"), ("الْعَفْوُ", "maaf")],
         tips=["Maafkan saat engkau mampu membalas", "Jangan mengungkit kesalahan lama",
               "Doakan kebaikan bagi yang menyakiti", "Mulai dengan salam setelah berselisih",
               "Ingat: Allah Maha Pemaaf", "Maaf adalah jalan kemuliaan"],
         msg=("Retak yang dimaafkan", "menjadi lebih indah dari sebelumnya"),
         dalil="Allah Ta'ala berfirman: “Dia (Yusuf) berkata: Pada hari ini tiada cercaan terhadap kalian. Semoga Allah mengampuni kalian, dan Dia Maha Penyayang di antara para penyayang.”",
         src="QS. YUSUF: 92", says="", dsize=44,
         virt=[("Sedekah tidak mengurangi harta, dan Allah tidak menambah seorang hamba karena memaafkan kecuali kemuliaan.", "HR. MUSLIM NO. 2588"),
               ("Dan hendaklah mereka memaafkan dan berlapang dada. Tidakkah kalian ingin Allah mengampuni kalian?", "QS. AN-NUR: 22")],
         when=[("SAAT MARAH", "Tahan dan maafkan"),
               ("SAAT MAMPU MEMBALAS", "Pilih memaafkan"),
               ("SETIAP MALAM", "Lapangkan hati sebelum tidur")],
         points=["Rasulullah memaafkan musuh terbesarnya.",
                 "Memaafkan menambah kemuliaan, bukan kehinaan.",
                 "Yang dimaafkan berharap ampunan Allah."],
         reflect="Siapa yang masih belum kumaafkan, padahal aku berharap Allah memaafkanku?",
         panel=(244, 240, 234, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY = W / 2, 1300
NP = 7


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 50, 3, 3281)
    base = np.array([214, 206, 194], np.float32)
    c = Image.fromarray(np.clip(base[None, None] * (0.9 + 0.12 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    d.rectangle((0, 1560, W, H), fill=(160, 120, 90))
    for y in range(1570, H, 18): d.line([(0, y), (W, y + 6)], fill=(146, 108, 80), width=2)
    _c["bg"] = c
    # mangkuk (tampak samping)
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.chord((CX - 330, CY - 380, CX + 330, CY + 280), 0, 180, fill=255)
    dm.ellipse((CX - 330, CY - 70, CX + 330, CY + 50), fill=255)
    dm.rectangle((CX - 110, CY + 250, CX + 110, CY + 300), fill=255)
    bowl_mask = np.array(m) > 0
    # glasir: biru indigo di luar, krem di dalam bibir
    gx = (xx - CX) / 330
    sh = np.clip(0.75 + 0.35 * (-gx) + 0.1 * n, 0.4, 1.2)
    col = np.stack([60 * sh, 80 * sh, 130 * sh], -1)
    inner = ((xx - CX) / 330) ** 2 + ((yy - (CY - 10)) / 60) ** 2 < 1
    col[inner] = np.stack([236 * sh, 228 * sh, 210 * sh], -1)[inner] * 0.9
    spk = value_noise(W, H, 4, 1, 3282) > 0.8
    col[spk & ~inner] *= 1.15
    img = np.zeros((H, W, 4), np.uint8)
    img[..., :3] = np.clip(col, 0, 255); img[..., 3] = bowl_mask * 255
    # bagi kepingan (Voronoi)
    rng = np.random.default_rng(3283)
    seeds = np.array([(CX + rng.uniform(-260, 260), CY + rng.uniform(-60, 240)) for _ in range(NP)])
    dist = np.stack([np.hypot(xx - sx, yy - sy) for sx, sy in seeds], 0)
    lab = np.argmin(dist, 0)
    pieces = []
    for k in range(NP):
        a = img.copy(); a[..., 3] = np.where(lab == k, a[..., 3], 0)
        pieces.append(Image.fromarray(a))
    _c["pieces"] = pieces
    _c["dirs"] = [((sx - CX) / 260, (sy - CY) / 260 - 0.3) for sx, sy in seeds]
    # garis emas: batas antar label di dalam mangkuk
    edge = np.zeros((H, W), bool)
    edge[:, 1:] |= lab[:, 1:] != lab[:, :-1]
    edge[1:, :] |= lab[1:, :] != lab[:-1, :]
    edge &= bowl_mask
    em = Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
    _c["seam"] = em
    _c["ymap"] = yy
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.9 if cov else (tt / 36.0) % 1
    join = ease(clamp(cyc / 0.45))
    gold = clamp((cyc - 0.45) / 0.3)
    if cyc > 0.94: join = 1 - ease(clamp((cyc - 0.94) / 0.06)) * 0.0
    sep = (1 - join)
    fa = 1.0 if cov else clamp((0.995 - cyc) / 0.05) * clamp(cyc / 0.05)
    # bayangan
    sh = layer(); ds = ImageDraw.Draw(sh)
    ds.ellipse((CX - 300, 1540, CX + 300, 1600), fill=(40, 30, 20, int(90 * (0.4 + 0.6 * join))))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    for k, (p, (dx, dy)) in enumerate(zip(A["pieces"], A["dirs"])):
        ox = int(dx * 160 * sep + 6 * sep * math.sin(tt * 0.8 + k))
        oy = int(dy * 160 * sep + 6 * sep * math.cos(tt * 0.7 + k))
        paste(c, p, W / 2 + ox, H / 2 + oy, fa)
    if gold > 0 and fa > 0:
        # emas mengalir dari atas ke bawah sepanjang retakan
        lim = 900 + 700 * ease(gold)
        m = np.array(A["seam"]).astype(np.float32) * np.clip((lim - A["ymap"]) / 40, 0, 1) * fa
        mm = Image.fromarray(m.astype(np.uint8))
        glow = Image.new("RGBA", (W, H), (255, 210, 110, 0)); glow.putalpha(mm.filter(ImageFilter.GaussianBlur(8)).point(lambda v: v * 3 // 4))
        g = Image.new("RGBA", (W, H), (214, 164, 60, 0)); g.putalpha(mm)
        hl = Image.new("RGBA", (W, H), (255, 240, 180, 0)); hl.putalpha(mm.filter(ImageFilter.MinFilter(3)))
        c.alpha_composite(glow); c.alpha_composite(g); c.alpha_composite(hl)
        sp = 0.5 + 0.5 * math.sin(tt * 2.0)
        paste(c, radial_glow(40, (255, 250, 220, int(160 * sp * gold)), 1.8), CX - 120, CY + 60, 1)
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3280, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "🤍", PH,
    "Tiada cercaan atas kalian hari ini, semoga Allah mengampuni kalian.",
    "Allah Ta'ala berfirman: \"Laa tatsriiba ‘alaikumul yaum, yaghfirullaahu lakum, wa huwa arhamur raahimiin.\" (QS. Yusuf: 92) — kalimat yang diucapkan Rasulullah shallallahu ‘alaihi wa sallam saat memaafkan penduduk Makkah.",
    "#memaafkan #fathumakkah #akhlaknabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 328, "Memaafkan", "Saat Berkuasa", "laa tatsriiba ‘alaikumul yaum", INK, ACC, 124, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
