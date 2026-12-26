"""172 · Doa istikharah (HR. Al-Bukhari no. 1162). Gaya: persimpangan jalan berkabut dilihat dari ketinggian — kabut tebal perlahan tersibak bait demi bait, lalu seorang musafir berlentera melangkah di jalan yang diterangi cahaya."""
from common import *
from rich import *

NAME = "172_doa_istikharah"
INK = (240, 244, 250); ACC = (255, 206, 120); BG = (30, 38, 52)
PH = [("اللَّهُمَّ إِنِّي أَسْتَخِيرُكَ بِعِلْمِكَ وَأَسْتَقْدِرُكَ بِقُدْرَتِكَ", "Allaahumma innii astakhiiruka bi‘ilmika wa astaqdiruka biqudratik", "Ya Allah, aku memohon pilihan kepada-Mu dengan ilmu-Mu, dan memohon kemampuan dengan kekuasaan-Mu", 62),
      ("وَأَسْأَلُكَ مِنْ فَضْلِكَ الْعَظِيمِ", "wa as-aluka min fadhlikal ‘azhiim", "dan aku memohon kepada-Mu sebagian karunia-Mu yang agung", 100),
      ("فَإِنَّكَ تَقْدِرُ وَلَا أَقْدِرُ وَتَعْلَمُ وَلَا أَعْلَمُ وَأَنْتَ عَلَّامُ الْغُيُوبِ", "fa innaka taqdiru wa laa aqdir, wa ta‘lamu wa laa a‘lam, wa anta ‘allaamul ghuyuub", "karena Engkau Mahakuasa sedang aku tidak kuasa, Engkau Maha Mengetahui sedang aku tidak mengetahui, dan Engkaulah Maha Mengetahui yang gaib", 56),
      ("اللَّهُمَّ إِنْ كُنْتَ تَعْلَمُ أَنَّ هَٰذَا الْأَمْرَ خَيْرٌ لِي فِي دِينِي وَمَعَاشِي وَعَاقِبَةِ أَمْرِي", "Allaahumma in kunta ta‘lamu anna haadzal amra khairul lii fii diinii wa ma‘aasyii wa ‘aaqibati amrii", "Ya Allah, jika Engkau mengetahui bahwa urusan ini baik bagiku dalam agamaku, kehidupanku, dan akhir urusanku", 54),
      ("فَاقْدُرْهُ لِي وَيَسِّرْهُ لِي ثُمَّ بَارِكْ لِي فِيهِ", "faqdurhu lii wa yassirhu lii tsumma baarik lii fiih", "maka takdirkanlah ia untukku, mudahkanlah, lalu berkahilah aku di dalamnya", 84),
      ("وَإِنْ كُنْتَ تَعْلَمُ أَنَّ هَٰذَا الْأَمْرَ شَرٌّ لِي فِي دِينِي وَمَعَاشِي وَعَاقِبَةِ أَمْرِي", "wa in kunta ta‘lamu anna haadzal amra syarrul lii fii diinii wa ma‘aasyii wa ‘aaqibati amrii", "Dan jika Engkau mengetahui bahwa urusan ini buruk bagiku dalam agamaku, kehidupanku, dan akhir urusanku", 54),
      ("فَاصْرِفْهُ عَنِّي وَاصْرِفْنِي عَنْهُ", "fashrifhu ‘annii washrifnii ‘anh", "maka jauhkanlah ia dariku dan jauhkanlah aku darinya", 100),
      ("وَاقْدُرْ لِيَ الْخَيْرَ حَيْثُ كَانَ ثُمَّ أَرْضِنِي بِهِ", "waqdur liyal khaira haitsu kaana tsumma ardhinii bih", "dan takdirkanlah kebaikan untukku di mana pun ia berada, lalu jadikan aku ridha dengannya", 70)]
STORY = [("Dua pilihan, sama-sama tampak baik,", "hati bimbang, akal tak mampu memastikan…"),
         ("Para sahabat diajari doa ini", "seperti diajari surah dari Al-Qur’an"),
         ("Serahkan pilihan kepada Yang Maha Mengetahui,", "lalu melangkahlah dengan tenang")]
WORDS = [("أَسْتَخِيرُكَ", "memohon pilihan terbaik"), ("أَسْتَقْدِرُكَ", "memohon kemampuan"), ("عَلَّامُ الْغُيُوبِ", "Maha Mengetahui yang gaib"),
         ("فَاقْدُرْهُ لِي", "takdirkanlah untukku"), ("وَاصْرِفْهُ عَنِّي", "jauhkanlah dariku"), ("أَرْضِنِي بِهِ", "jadikan aku ridha")]
POINTS = ["Shalat dua rakaat (selain shalat wajib), lalu baca doa ini.",
          "Sebut urusanmu pada kalimat “haadzal amr” (urusan ini).",
          "Lalu melangkahlah; yakini pilihan Allah adalah yang terbaik."]
SEQ, T = plan(len(STORY), len(WORDS), [rlen(p[0], base=2.6) for p in PH], 1.2)
DUR = T["DUR"]
JX, JY = 540, 1420   # titik persimpangan


def road_pts(side):
    # dari bawah ke persimpangan, lalu bercabang ke kiri/kanan atas
    if side == 0: return [(540, 1800), (545, 1600), (JX, JY)]
    if side < 0: return [(JX, JY), (430, 1260), (260, 1080), (150, 900)]
    return [(JX, JY), (660, 1250), (800, 1060), (920, 880)]


def smooth(pts, n=60):
    pts = np.array(pts, float); out = []
    for k in range(len(pts) - 1):
        for u in np.linspace(0, 1, n, endpoint=False):
            p0 = pts[max(k - 1, 0)]; p1 = pts[k]; p2 = pts[k + 1]; p3 = pts[min(k + 2, len(pts) - 1)]
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(pts[-1]); return np.array(out)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(172)
    bg = vgrad(W, H, [(0, (26, 34, 50)), (0.4, (60, 74, 92)), (0.48, (150, 140, 130)), (0.52, (70, 90, 80)), (1, (36, 52, 44))])
    d = ImageDraw.Draw(bg)
    # bukit jauh
    for k, (yb, col) in enumerate(((840, (60, 80, 84)), (880, (52, 72, 66)), (930, (44, 64, 56)))):
        pts = [(0, H)] + [(x, yb - 60 * math.sin(x / (180 + 60 * k) + k) - 30 * math.sin(x / 70 + k * 2)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    # padang rumput & pohon
    for k in range(110):
        x, y = rng.uniform(0, W), rng.uniform(950, 1800)
        s = 6 + (y - 900) / 900 * 26
        if abs(x - 540) < 60 + (y - 900) * 0.5 and y > 1350: continue
        g = (22 + int(rng.integers(0, 14)), 48 + int(rng.integers(0, 20)), 36)
        d.line([(x, y), (x, y - s * 0.6)], fill=(60, 44, 30), width=max(2, int(s / 4)))
        for q in range(3):
            yy = y - s * 0.5 - q * s * 0.9
            d.polygon([(x - s * (1.1 - q * 0.25), yy), (x + s * (1.1 - q * 0.25), yy), (x, yy - s * 1.4)], fill=g)
    roads = [smooth(road_pts(0)), smooth(road_pts(-1)), smooth(road_pts(1))]
    for rd in roads:
        n = len(rd)
        for i in range(n - 1):
            y = rd[i][1]; w = 8 + (y - 860) / 940 * 90
            d.line([tuple(rd[i]), tuple(rd[i + 1])], fill=(170, 150, 112), width=int(w))
        for i in range(n - 1):
            y = rd[i][1]; w = 2 + (y - 860) / 940 * 6
            if i % 10 < 5: d.line([tuple(rd[i]), tuple(rd[i + 1])], fill=(210, 196, 160), width=max(1, int(w)))
    # papan penunjuk
    d.line([(JX + 70, JY + 10), (JX + 70, JY - 120)], fill=(90, 64, 40), width=8)
    d.polygon([(JX + 74, JY - 120), (JX + 170, JY - 136), (JX + 186, JY - 118), (JX + 170, JY - 100), (JX + 74, JY - 96)], fill=(130, 96, 60))
    d.polygon([(JX + 66, JY - 86), (JX - 30, JY - 100), (JX - 46, JY - 82), (JX - 30, JY - 64), (JX + 66, JY - 60)], fill=(130, 96, 60))
    d.text((JX + 128, JY - 118), "?", font=font("serif", 30, 700), fill=(240, 220, 180), anchor="mm")
    d.text((JX + 10, JY - 82), "?", font=font("serif", 30, 700), fill=(240, 220, 180), anchor="mm")
    _c["bg"] = bg
    _c["roads"] = roads
    n = value_noise(W // 4, H // 4, 18, 4, 1721)
    _c["fog"] = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W * 2, H), Image.BICUBIC)).astype(np.float32) / 255
    return _c


def prog(t):
    if FLAGS["cover"]: return 1.0
    return sum(clamp((t - s) / (e - s)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t)
    # cahaya jalan (bait 5 & 8)
    lit = 1.0 if cov else clamp((t - SEQ[7][0]) / 3.0)
    yb = 0.0 if cov else clamp((t - SEQ[4][0]) / 2.5) * (1 - clamp((t - SEQ[5][0]) / 2))
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    for rd, k in ((A["roads"][0], max(lit, yb)), (A["roads"][2], max(lit, yb))):
        if k <= 0: continue
        n = int(len(rd) * (k if rd is A["roads"][2] else 1))
        if n > 1: gd.line([tuple(p) for p in rd[:n]], fill=(255, 210, 120, int(150 * k)), width=18)
    c.alpha_composite(G.filter(ImageFilter.GaussianBlur(14)))
    c.alpha_composite(G.filter(ImageFilter.GaussianBlur(4)))
    # musafir
    rd = A["roads"][0] if lit <= 0 else A["roads"][2]
    if lit <= 0:
        u = 0.45 + 0.55 * ease(clamp((t - SEQ[0][0]) / 40)) if not cov else 1.0
        i = min(int(len(A["roads"][0]) * u), len(A["roads"][0]) - 1); p = A["roads"][0][i]
    else:
        i = min(int(len(A["roads"][2]) * 0.45 * ease(lit)), len(A["roads"][2]) - 1); p = A["roads"][2][i]
    sc = 0.8 + (p[1] - 860) / 940 * 1.3
    d = ImageDraw.Draw(c)
    x, y = p
    d.ellipse((x - 14 * sc, y - 5 * sc, x + 14 * sc, y + 5 * sc), fill=(40, 40, 30))
    d.polygon([(x - 12 * sc, y), (x + 12 * sc, y), (x + 7 * sc, y - 46 * sc), (x - 7 * sc, y - 46 * sc)], fill=(70, 60, 80))
    d.ellipse((x - 8 * sc, y - 62 * sc, x + 8 * sc, y - 46 * sc), fill=(200, 170, 140))
    paste(c, radial_glow(int(40 * sc), (255, 210, 130, 220), 2.0), x + 16 * sc, y - 30 * sc)
    # kabut
    fogk = (1 - P) ** 1.2 * 0.95 if not cov else 0.0
    if fogk > 0.01:
        off = int(t * 12) % W
        f = A["fog"][:, off:off + W]
        yy = np.linspace(0, 1, H)[:, None]
        alpha = np.clip((f * 1.3 - 0.15) * fogk * np.clip((yy - 0.38) * 4, 0, 1), 0, 1)
        F = np.zeros((H, W, 4), np.uint8); F[..., :3] = (200, 206, 214); F[..., 3] = (alpha * 255).astype(np.uint8)
        c.alpha_composite(Image.fromarray(F, "RGBA"))
    chapter_bar(c, t, T, INK, ACC)
    card_intro(c, t, 172, "Doa Istikharah", "Saat bimbang memilih · HR. Al-Bukhari 1162", INK, ACC, y=420)
    scene_story(c, t, T, STORY, INK, ACC)
    scene_words(c, t, T, WORDS, INK, ACC)
    if not cov:
        show_seq(c, t, SEQ, PH, 320, INK, ACC, T["T1"] + 0.1)
        if SEQ[0][0] - 0.3 < t < T["T1"] + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, len(SEQ), 735, ACC, gap=36, r=7)
        a = window(t, *T["MSG"], 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Allah Maha Mengetahui,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("kita hanya perlu berserah", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T["FAD"], 0.7, 0.6), (50, 170, W - 50, 1780), (22, 28, 40), 246)
    card_text(c, t, *T["FAD"], "Jabir radhiyallahu ‘anhu berkata: “Rasulullah shallallahu ‘alaihi wa sallam mengajari kami istikharah dalam segala urusan sebagaimana beliau mengajari kami surah dari Al-Qur’an. Beliau bersabda: ‘Apabila salah seorang dari kalian berkehendak melakukan suatu urusan, hendaklah ia shalat dua rakaat selain shalat wajib, kemudian berdoa…’”",
              "HR. AL-BUKHARI NO. 1162", INK, ACC, y=960, size=42, label="DALIL", says="")
    scene_points(c, t, T, POINTS, INK, ACC, (22, 28, 40))
    card_outro(c, t, *T["OUT"], INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    wind = noise_bed(DUR, 80, 800, seed=1722, lfo=0.12, depth=0.7) * 0.012
    birds = np.zeros(m); rng = np.random.default_rng(1723)
    for k in range(int(DUR / 4)):
        st = rng.uniform(T["SEQ0"], DUR - 1); a = int(st * SR); n = int(0.14 * SR); uu = np.arange(n) / SR
        birds[a:a + n] += np.sin(2 * np.pi * (3000 + 1200 * np.sin(2 * np.pi * 14 * uu)) * uu) * np.sin(np.pi * uu / uu[-1]) * 0.002
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.08))) * 0.011 * np.clip(u / 5, 0, 1)
    x = wind + np.stack([birds + pad, birds * 0.6 + pad], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop", 1724 + i), st, 0.07, (-1) ** i * 0.3)
    place(s, sfx("sparkle", 1740), SEQ[4][0] + 0.4, 0.1); place(s, sfx("sparkle", 1741), SEQ[7][0] + 0.4, 0.12)
    rich_sfx(s, T, WORDS, POINTS, 1750)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = make_caption(172, "Doa Istikharah: Saat Bimbang Memilih", "🧭", PH,
    "Ya Allah, aku memohon pilihan kepada-Mu dengan ilmu-Mu, memohon kemampuan dengan kekuasaan-Mu, dan memohon karunia-Mu yang agung. Engkau Mahakuasa sedang aku tidak, Engkau Maha Mengetahui sedang aku tidak, Engkaulah Maha Mengetahui yang gaib. Ya Allah, jika urusan ini baik bagiku dalam agama, kehidupan, dan akhir urusanku, takdirkanlah, mudahkanlah, lalu berkahilah. Jika buruk bagiku, jauhkanlah ia dariku dan jauhkan aku darinya, takdirkan kebaikan untukku di mana pun berada, lalu jadikan aku ridha dengannya.",
    "Jabir radhiyallahu 'anhu berkata: Rasulullah shallallahu 'alaihi wa sallam mengajari kami istikharah dalam segala urusan sebagaimana mengajari kami surah dari Al-Qur'an. (HR. Al-Bukhari no. 1162)",
    WORDS, POINTS, "#istikharah #doaistikharah #shalatistikharah #galau #tawakal")


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 172", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Istikharah", "serif", 128, ACC, weight=600), W / 2, 460)
    paste(im, text_img("saat bimbang memilih jalan", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
