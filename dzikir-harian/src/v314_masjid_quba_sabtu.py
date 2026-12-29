"""314 · Kebiasaan Nabi: mendatangi Masjid Quba setiap Sabtu — “Kaana yaatii masjida qubaa-in kulla sabtin maasyiyan wa raakibaa” (HR. Bukhari no. 1193; Muslim no. 1399); shalat di Masjid Quba seperti pahala umrah (HR. Ibnu Majah no. 1412).
Gaya: peta tangan antik — kertas perkamen bernoda, garis jalan putus-putus ditarik pena dari Madinah ke Quba, kompas mawar, palem kecil, dan nama-nama tempat berhuruf kaligrafi; masjid digambar ikon sederhana."""
from rich3 import *

NAME = "314_masjid_quba_sabtu"
INK = (66, 46, 30); ACC = (160, 60, 40); BG = (236, 220, 186)
PH = [("كَانَ يَأْتِي مَسْجِدَ قُبَاءٍ كُلَّ سَبْتٍ", "Kaana yaatii masjida qubaa-in kulla sabtin", "Beliau biasa mendatangi Masjid Quba setiap hari Sabtu", 86),
      ("مَاشِيًا وَرَاكِبًا", "maasyiyan wa raakibaa", "dengan berjalan kaki maupun berkendara", 124)]
REPS = 6
E = dict(no=314, title="Setiap Sabtu ke Quba", sub="Kebiasaan pekanan Rasulullah",
         story=[("Quba adalah masjid pertama yang dibangun", "saat Nabi shallallahu ‘alaihi wa sallam hijrah ke Madinah."),
                ("Setelah menetap di Madinah, setiap Sabtu", "beliau mendatanginya, berjalan kaki atau berkendara."),
                ("Di sana beliau shalat dua rakaat.", "Ibnu Umar pun meneladani kebiasaan itu.")],
         words=[("يَأْتِي", "mendatangi"), ("مَسْجِدَ قُبَاءٍ", "Masjid Quba"), ("كُلَّ سَبْتٍ", "setiap Sabtu"),
                ("مَاشِيًا", "berjalan kaki"), ("رَاكِبًا", "berkendara")],
         tips=["Berwudhu dari rumah sebelum berangkat", "Shalat dua rakaat di Masjid Quba",
               "Jika jauh, rutinkan mengunjungi masjid lain", "Jadikan satu hari pekanan untuk ziarah ibadah",
               "Ajak keluarga berjalan bersama", "Ikatkan hati dengan masjid"],
         msg=("Jalan putus-putus di atas peta", "kebiasaan pekanan menuju rumah Allah"),
         dalil="Ibnu Umar radhiyallahu ‘anhuma berkata: “Nabi shallallahu ‘alaihi wa sallam biasa mendatangi Masjid Quba setiap hari Sabtu, dengan berjalan kaki maupun berkendara.”",
         src="HR. BUKHARI NO. 1193 · MUSLIM NO. 1399", says="", dsize=44,
         virt=[("Barangsiapa bersuci di rumahnya lalu mendatangi Masjid Quba dan shalat di dalamnya, baginya pahala seperti umrah.", "HR. IBNU MAJAH NO. 1412"),
               ("Allah Ta'ala berfirman: “Sungguh masjid yang didirikan atas dasar takwa sejak hari pertama lebih pantas engkau shalat di dalamnya.”", "QS. AT-TAUBAH: 108")],
         when=[("SETIAP SABTU", "Kebiasaan pekanan Nabi"),
               ("BERSUCI DARI RUMAH", "Lalu berangkat ke Quba"),
               ("DUA RAKAAT", "Pahala seperti umrah")],
         points=["Masjid Quba adalah masjid pertama dalam Islam.",
                 "Nabi memiliki kebiasaan ibadah pekanan yang rutin.",
                 "Shalat di Quba setelah bersuci dari rumah seperti umrah."],
         reflect="Kebiasaan ibadah pekanan apa yang bisa kumulai Sabtu ini?",
         panel=(240, 228, 198, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
A0, A1 = (740, 1040), (300, 1540)  # Madinah -> Quba


def route():
    pts = []
    for k in range(120):
        u = k / 119
        x = A0[0] + (A1[0] - A0[0]) * u + 90 * math.sin(u * math.pi * 1.4)
        y = A0[1] + (A1[1] - A0[1]) * u + 30 * math.sin(u * math.pi * 3)
        pts.append((x, y))
    return pts


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 4, 3141)
    arr = np.array(BG)[None, None] * (0.86 + 0.18 * n[..., None])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    # noda kopi
    for (x, y, r) in [(200, 1000, 90), (900, 1650, 70)]:
        l = layer(); d = ImageDraw.Draw(l)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(150, 110, 60, 60), width=6)
        im.alpha_composite(l.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(im)
    d.rectangle((50, 820, W - 50, 1740), outline=INK, width=4); d.rectangle((62, 832, W - 62, 1728), outline=INK, width=1)
    # kontur bukit (garis hachure)
    rng = np.random.default_rng(3142)
    for (cx, cy) in [(220, 1220), (880, 1300), (620, 1680)]:
        for k in range(5):
            r = 40 + k * 22
            d.arc((cx - r * 1.4, cy - r, cx + r * 1.4, cy + r), 190, 350, fill=(120, 90, 60), width=2)
    # palem kecil
    for (x, y) in [(420, 1480), (380, 1630), (200, 1520), (870, 1000), (650, 920)]:
        d.line([(x, y), (x + 4, y - 40)], fill=INK, width=4)
        for a in np.linspace(-2.8, -0.3, 5):
            d.line([(x + 4, y - 40), (x + 4 + 26 * math.cos(a), y - 40 + 18 * math.sin(a) + 10)], fill=INK, width=3)
    # kompas mawar
    cx, cy = 880, 1560
    for k in range(8):
        a = k * math.pi / 4; L = 80 if k % 2 == 0 else 45
        d.polygon([(cx, cy), (cx + L * math.cos(a - 0.15) * 0.35, cy + L * math.sin(a - 0.15) * 0.35), (cx + L * math.cos(a), cy + L * math.sin(a)), (cx + L * math.cos(a + 0.15) * 0.35, cy + L * math.sin(a + 0.15) * 0.35)], fill=INK if k % 2 == 0 else (150, 110, 70))
    d.text((cx, cy - 100), "U", font=font("serif", 30, 700), fill=INK, anchor="mm")
    # label
    d.text((A0[0] + 90, A0[1] - 100), "Madinah", font=font("serif", 44, 700), fill=INK, anchor="mm")
    d.text((A1[0] + 150, A1[1] + 10), "Quba", font=font("serif", 44, 700), fill=ACC, anchor="mm")
    d.text((640, 1330), "± 3 km ke arah selatan", font=font("hand", 30, 400), fill=(110, 80, 50), anchor="mm")
    # ikon masjid sederhana di kedua titik
    for (x, y, col) in [(A0[0], A0[1], INK), (A1[0], A1[1], ACC)]:
        d.rectangle((x - 40, y - 20, x + 40, y + 24), outline=col, width=4)
        d.arc((x - 30, y - 56, x + 30, y + 4), 180, 360, fill=col, width=4)
        d.line([(x + 52, y + 24), (x + 52, y - 60)], fill=col, width=4)
    _c["map"] = im
    _c["route"] = route()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["map"].copy(); d = ImageDraw.Draw(c)
    pts = A["route"]
    # ulangi perjalanan setiap ~24 detik (setiap "Sabtu")
    u = ((tt / 24.0) % 1) if not cov else 0.95
    m = int(len(pts) * ease(clamp(u * 1.15)))
    for k in range(0, max(0, m - 1), 3):
        d.line([pts[k], pts[min(k + 2, len(pts) - 1)]], fill=ACC, width=6)
    if 1 < m < len(pts):
        x, y = pts[m - 1]
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=ACC, outline=(255, 240, 220), width=3)
    # hitung Sabtu
    weeks = int(tt / 24.0) + 1 if not cov else 4
    d.rounded_rectangle((90, 880, 380, 940), 12, fill=(240, 228, 198), outline=INK, width=2)
    d.text((235, 910), f"Sabtu ke-{weeks}", font=font("serif", 32, 700), fill=INK, anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3140, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("pen", "paper"))


CAPTION = make_caption2(E, "🕌", PH,
    "Beliau biasa mendatangi Masjid Quba setiap hari Sabtu, dengan berjalan kaki maupun berkendara.",
    "Ibnu Umar berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam yaatii masjida qubaa-in kulla sabtin maasyiyan wa raakibaa.\" (HR. Bukhari no. 1193; Muslim no. 1399)",
    "#masjidquba #madinah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 314, "Setiap Sabtu", "ke Quba", "kulla sabtin maasyiyan wa raakibaa", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
