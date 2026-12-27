"""240 · Doa yang mencakup semua kebaikan: “Allaahumma innii as-aluka min khairi maa sa-alaka minhu nabiyyuka Muhammadun shallallahu ‘alaihi wa sallam, wa a‘uudzu bika min syarri masta‘aadza minhu nabiyyuka Muhammadun shallallahu ‘alaihi wa sallam…” (HR. At-Tirmidzi no. 3521).
Gaya: peta harta karun di atas kertas kuno — garis putus-putus merah menempuh jalur dari pulau ke pulau menuju peti cahaya; bahaya (pusaran, karang) dihindari di sepanjang jalan."""
from common import *
from rich2 import *

NAME = "240_min_khairi_maa_saalaka_nabiyyuka"
INK = (70, 46, 28); ACC = (180, 50, 40); BG = (236, 214, 170)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ خَيْرِ مَا سَأَلَكَ مِنْهُ نَبِيُّكَ مُحَمَّدٌ ﷺ", "Allaahumma innii as-aluka min khairi maa sa-alaka minhu nabiyyuka Muhammadun shallallahu ‘alaihi wa sallam", "Ya Allah, aku memohon kepada-Mu kebaikan yang dimohon oleh Nabi-Mu Muhammad shallallahu ‘alaihi wa sallam", 46),
      ("وَأَعُوذُ بِكَ مِنْ شَرِّ مَا اسْتَعَاذَ مِنْهُ نَبِيُّكَ مُحَمَّدٌ ﷺ", "wa a‘uudzu bika min syarri masta‘aadza minhu nabiyyuka Muhammadun shallallahu ‘alaihi wa sallam", "dan aku berlindung kepada-Mu dari keburukan yang Nabi-Mu Muhammad shallallahu ‘alaihi wa sallam berlindung darinya", 46),
      ("وَأَنْتَ الْمُسْتَعَانُ وَعَلَيْكَ الْبَلَاغُ وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ", "wa antal musta‘aan, wa ‘alaikal balaagh, wa laa haula wa laa quwwata illaa billaah", "Engkaulah tempat memohon pertolongan, kepada-Mu tujuan akhir, dan tiada daya dan kekuatan kecuali dengan Allah", 48)]
REPS = 2
E = dict(no=240, title="Peta Semua Kebaikan", sub="Doa ringkas yang mencakup seluruh doa Rasulullah",
         story=[("Abu Umamah berkata: “Wahai Rasulullah, engkau berdoa dengan banyak doa", "yang tidak kami hafal sedikit pun…”"),
                ("Beliau bersabda: “Maukah aku tunjukkan", "doa yang mencakup semuanya?”"),
                ("Mintalah kebaikan yang diminta Nabi,", "dan berlindunglah dari apa yang beliau berlindung darinya")],
         words=[("خَيْرِ", "kebaikan"), ("سَأَلَكَ", "memohon kepada-Mu"), ("نَبِيُّكَ", "Nabi-Mu"),
                ("اسْتَعَاذَ", "berlindung"), ("الْمُسْتَعَانُ", "tempat memohon pertolongan"), ("الْبَلَاغُ", "tujuan akhir, penyampaian")],
         tips=["Satu doa yang merangkum ribuan doa", "Ikuti jejak permintaan Rasulullah",
               "Hindari yang beliau hindari", "Tak hafal banyak doa? Bacalah ini",
               "Pertolongan hanya dari Allah", "Laa haula wa laa quwwata illaa billaah",
               "Doa terbaik adalah doa Nabi", "Peta kebaikan telah digambar untukmu"],
         msg=("Tidak perlu hafal semua doa,", "cukup minta apa yang diminta Nabi"),
         dalil="Dari Abu Umamah radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam berdoa dengan banyak doa yang tidak kami hafal. Kami berkata: “Wahai Rasulullah, engkau berdoa dengan banyak doa yang tidak kami hafal.” Beliau bersabda: “Maukah aku tunjukkan kepada kalian sesuatu yang mencakup semua itu? Ucapkanlah: Allaahumma innii as-aluka min khairi maa sa-alaka minhu nabiyyuka Muhammad, wa na‘uudzu bika min syarri masta‘aadza minhu nabiyyuka Muhammad, wa antal musta‘aan, wa ‘alaikal balaagh, wa laa haula wa laa quwwata illaa billaah.”",
         src="HR. AT-TIRMIDZI NO. 3521", says="", dsize=30,
         virt=[("Sungguh telah ada pada diri Rasulullah itu suri teladan yang baik bagimu.", "QS. AL-AHZAB: 21"),
               ("Laa haula wa laa quwwata illaa billaah adalah salah satu perbendaharaan surga.", "HR. AL-BUKHARI NO. 6384")],
         when=[("SAAT TAK TAHU HARUS MEMINTA APA", "Doa yang merangkum semua kebaikan"),
               ("PENUTUP DOA", "Setelah doa-doa pribadi"),
               ("SETIAP HARI", "Ringan, padat, dan menyeluruh")],
         points=["Rasulullah adalah teladan bahkan dalam berdoa.",
                 "Doa jawami‘ul kalim: kata sedikit, makna luas.",
                 "Semua usaha bergantung pada daya dan kekuatan dari Allah."],
         reflect="Kebaikan apa yang selama ini lupa kuminta, padahal Rasulullah memintanya?",
         panel=(242, 226, 192, 248), dot_y=812, tip_y=1770, ph_y=320)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
WP = [(150, 960), (420, 900), (700, 1000), (900, 1180), (640, 1300), (330, 1360), (160, 1520), (420, 1640), (760, 1620), (920, 1480)]

_c = {}
def catmull(pts, n=16):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n; u2, u3 = u * u, u * u * u
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u3) for j in range(2)))
    out.append(pts[-1]); return out


def assets():
    if _c: return _c
    n = value_noise(W, H, 120, 2, 2401)
    arr = np.array(BG)[None, None] * (0.92 + 0.1 * n[..., None])
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1 - 0.25 * (((xx - W / 2) / W) ** 2 + ((yy - 1300) / 1100) ** 2)
    bg = Image.fromarray(np.clip(arr * vig[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg); rng = np.random.default_rng(240)
    for (x, y) in WP[1:-1]:
        pts = [(x + (50 + 16 * math.sin(a * 3 + x)) * math.cos(a), y + (34 + 10 * math.cos(a * 2 + y)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 30)]
        d.polygon(pts, fill=(214, 186, 130), outline=INK)
        d.line([(x - 6, y - 4), (x + 8, y - 20)], fill=(90, 120, 70), width=4)
    # bahaya: pusaran & karang
    for x, y in ((560, 1150), (250, 1180), (560, 1500), (820, 880)):
        for r in range(10, 50, 10): d.arc((x - r, y - r, x + r, y + r), r * 7, r * 7 + 260, fill=(120, 90, 70), width=3)
    for x, y in ((880, 1350), (120, 1300), (300, 1750)):
        for k in range(4): d.polygon([(x + k * 18 - 10, y), (x + k * 18, y - 22 - (k % 2) * 10), (x + k * 18 + 10, y)], fill=(120, 90, 70))
    d.rectangle((30, 850, W - 30, 1860), outline=INK, width=4)
    # mawar arah kecil
    cx, cy = 900, 1780
    d.polygon([(cx, cy - 50), (cx + 12, cy), (cx, cy + 50), (cx - 12, cy)], fill=INK); d.polygon([(cx - 50, cy), (cx, cy - 12), (cx + 50, cy), (cx, cy + 12)], fill=(150, 120, 90))
    _c["bg"] = bg; _c["path"] = catmull(WP)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    path = A["path"]; m = max(2, int(len(path) * P))
    d = ImageDraw.Draw(c)
    for k in range(0, m - 2, 4): d.line(path[k:k + 3], fill=ACC, width=7)
    # tanda X & peti
    ex, ey = WP[-1]
    pv = clamp((P - 0.9) / 0.1)
    paste(c, radial_glow(140, (255, 220, 120, 200), 1.6), ex, ey - 30, 0.2 + 0.8 * pv)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((ex - 50, ey - 40, ex + 50, ey + 20), 8, fill=(150, 90, 50), outline=INK, width=3)
    d.rectangle((ex - 50, ey - 40, ex + 50, ey - 30), fill=(200, 160, 70))
    d.rectangle((ex - 8, ey - 30, ex + 8, ey - 14), fill=(230, 200, 100))
    # kapal kecil di ujung jalur
    hx, hy = path[m - 1]
    d.polygon([(hx - 26, hy + 2), (hx + 26, hy + 2), (hx + 16, hy + 18), (hx - 16, hy + 18)], fill=(120, 70, 40))
    d.line([(hx, hy + 2), (hx, hy - 36)], fill=INK, width=3)
    d.polygon([(hx + 2, hy - 34), (hx + 2, hy - 4), (hx + 26, hy - 6)], fill=(250, 244, 230))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (800, 3000, 0.004), 2402)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("paper" if i % 2 else "pen", 2403 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2430)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🗺️", PH,
    "Ya Allah, aku memohon kepada-Mu kebaikan yang dimohon oleh Nabi-Mu Muhammad shallallahu 'alaihi wa sallam, dan aku berlindung kepada-Mu dari keburukan yang Nabi-Mu Muhammad shallallahu 'alaihi wa sallam berlindung darinya. Engkaulah tempat memohon pertolongan, kepada-Mu tujuan akhir, dan tiada daya dan kekuatan kecuali dengan Allah.",
    "Dari Abu Umamah radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Maukah aku tunjukkan kepada kalian sesuatu yang mencakup semua itu?\" lalu beliau mengajarkan doa ini. (HR. At-Tirmidzi no. 3521)",
    "#doajami #doanabi #sunnahnabi #lahaulawalaquwwata #dzikirharian")


def cover(im):
    std_cover(im, BG, 240, "Peta Menuju", "Semua Kebaikan", "min khairi maa sa-alaka minhu nabiyyuka Muhammad", INK, ACC, 130, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
