"""321 · Amalan Rasulullah: berjalan menuju shalat dengan tenang — “Wa ‘alaikum bis sakiinati wal waqaar” (HR. Bukhari no. 636; Muslim no. 602); setiap langkah ke masjid menghapus dosa dan mengangkat derajat (HR. Muslim no. 666).
Gaya: taman batu Zen (karesansui) tampak atas — pasir putih yang digaruk membentuk alur-alur sejajar; jalur garukan tumbuh perlahan dari bawah menuju gerbang lengkung masjid di atas, melingkari batu-batu dengan riak konsentris. Tenang, tanpa sosok manusia."""
from rich3 import *
from PIL import ImageChops

NAME = "321_bis_sakiinati_wal_waqaar"
INK = (52, 56, 50); ACC = (120, 110, 70); BG = (238, 236, 228)
PH = [("وَعَلَيْكُمْ بِالسَّكِينَةِ وَالْوَقَارِ", "Wa ‘alaikum bis sakiinati wal waqaar", "Hendaklah kalian tenang dan berwibawa", 92)]
REPS = 14
E = dict(no=321, title="Berjalan Tenang ke Masjid", sub="Langkah Rasulullah menuju shalat",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam pernah mendengar", "suara gaduh orang-orang yang tergesa-gesa menuju shalat."),
                ("Selesai shalat beliau bertanya, lalu menasihati:", "“Jika kalian mendatangi shalat, datanglah dengan tenang.”"),
                ("Rakaat yang sempat didapati, kerjakanlah;", "yang tertinggal, sempurnakanlah.")],
         words=[("السَّكِينَةُ", "ketenangan"), ("الْوَقَارُ", "wibawa, tidak tergesa"), ("فَامْشُوا", "maka berjalanlah"),
                ("لَا تُسْرِعُوا", "jangan terburu-buru"), ("فَأَتِمُّوا", "sempurnakanlah")],
         tips=["Berangkat lebih awal agar tidak tergesa", "Melangkah pelan sambil berdzikir",
               "Tidak berlari walau iqamah terdengar", "Rapi dan bersih sebelum berangkat",
               "Rakaat yang tertinggal disempurnakan", "Tenang di jalan, khusyuk di shaf"],
         msg=("Langkah yang pelan dan tenang", "adalah bagian dari ibadah"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Jika kalian mendengar iqamah, berjalanlah menuju shalat dan hendaklah kalian tenang dan berwibawa. Jangan tergesa-gesa. Apa yang kalian dapati, shalatlah; dan apa yang tertinggal, sempurnakanlah.”",
         src="HR. BUKHARI NO. 636", says="", dsize=40,
         virt=[("Barang siapa bersuci di rumahnya lalu berjalan ke masjid, satu langkahnya menghapus dosa dan langkah lainnya mengangkat derajat.", "HR. MUSLIM NO. 666"),
               ("Seseorang tetap terhitung dalam shalat selama ia menunggu shalat.", "HR. BUKHARI NO. 659")],
         when=[("SAAT ADZAN", "Bersiap dan berangkat lebih awal"),
               ("DI PERJALANAN", "Langkah pelan, lisan berdzikir"),
               ("SAAT IQAMAH", "Tetap tenang, jangan berlari")],
         points=["Ketenangan adalah adab menuju shalat.",
                 "Setiap langkah ke masjid bernilai pahala.",
                 "Datang lebih awal menjaga khusyuk."],
         reflect="Apakah langkahku ke masjid tenang, atau selalu tergesa karena terlambat?",
         panel=(244, 242, 234, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
STONES = [(300, 1420, 70), (790, 1250, 92), (660, 1640, 54), (230, 1080, 46)]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 6, 2, 3211)
    base = np.array([232, 228, 214], np.float32)
    raw = base[None, None] * (0.96 + 0.06 * n)[..., None]
    _c["sand"] = Image.fromarray(np.clip(raw, 0, 255).astype(np.uint8)).convert("RGBA")
    # alur garukan penuh (peta jarak terhadap batu dan jalur)
    d = np.full((H, W), 1e9, np.float32)
    for sx, sy, r in STONES:
        d = np.minimum(d, np.hypot(xx - sx, yy - sy) - r)
    ring = (np.sin(d / 7.0) > 0.55) & (d < 150)
    straight = (np.sin(yy / 7.0) > 0.55) & (d >= 150)
    lines = (ring | straight).astype(np.float32)
    _c["lines"] = lines
    _c["ymap"] = yy
    # batu
    st = layer(); ds = ImageDraw.Draw(st)
    for sx, sy, r in STONES:
        ds.ellipse((sx - r + 10, sy - r * 0.8 + 14, sx + r + 10, sy + r * 0.8 + 14), fill=(60, 60, 50, 70))
    st = st.filter(ImageFilter.GaussianBlur(10)); ds = ImageDraw.Draw(st)
    for k, (sx, sy, r) in enumerate(STONES):
        ds.ellipse((sx - r, sy - r * 0.8, sx + r, sy + r * 0.8), fill=(96, 98, 88, 255))
        ds.ellipse((sx - r * 0.7, sy - r * 0.65, sx + r * 0.3, sy + r * 0.1), fill=(124, 126, 114, 255))
        ds.ellipse((sx + r * 0.1, sy - r * 0.2, sx + r * 0.6, sy + r * 0.5), fill=(84, 86, 76, 160))
        ds.arc((sx - r * 0.95, sy - r * 0.75, sx + r * 0.95, sy + r * 0.75), 200, 320, fill=(160, 170, 120, 255), width=6)
    _c["stones"] = st
    # gerbang lengkung masjid (tampak atas: ambang pintu)
    g = layer(); dg = ImageDraw.Draw(g)
    dg.rounded_rectangle((330, 820, 750, 900), 14, fill=(214, 206, 186, 255), outline=INK + (255,), width=3)
    dg.pieslice((420, 760, 660, 1000), 180, 360, fill=(170, 150, 100, 255))
    dg.rectangle((420, 878, 660, 900), fill=(214, 206, 186, 255))
    for x in range(352, 740, 34): dg.line([(x, 832), (x, 888)], fill=(190, 180, 156, 255), width=2)
    _c["gate"] = g
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.75 if cov else prog(t, SEQ)
    tt = 40 if cov else t
    c = A["sand"].copy()
    # garukan tumbuh pelan dari bawah ke atas, mengikuti waktu
    front = H - (H - 900) * clamp(0.15 + 0.85 * ((tt / DUR) * 0.6 + P * 0.4))
    mask = A["lines"] * np.clip((A["ymap"] - front) / 60, 0, 1)
    sh = Image.fromarray((mask * 115).astype(np.uint8))
    groove = Image.new("RGBA", (W, H), (150, 144, 124, 0)); groove.putalpha(sh)
    hl = Image.new("RGBA", (W, H), (252, 250, 242, 0)); hl.putalpha(ImageChops.offset(sh, 0, -3))
    c.alpha_composite(hl); c.alpha_composite(groove)
    c.alpha_composite(A["stones"]); c.alpha_composite(A["gate"])
    d = ImageDraw.Draw(c)
    # garu bambu di ujung jalur, bergerak pelan kiri-kanan
    gx = W / 2 + 260 * math.sin(tt * 0.18)
    gy = max(930, front)
    d.line([(gx - 70, gy), (gx + 70, gy)], fill=(130, 100, 60), width=8)
    for k in range(-60, 61, 15): d.line([(gx + k, gy), (gx + k, gy + 18)], fill=(130, 100, 60), width=4)
    d.line([(gx, gy), (gx + 30, gy + 150)], fill=(150, 116, 70), width=7)
    # lentera kecil di ambang masjid berdenyut pelan
    a = 0.5 + 0.5 * math.sin(tt * 0.8)
    paste(c, radial_glow(70, (255, 220, 140, int(70 + 60 * a)), 1.6), W / 2, 880, 1)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.78, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3210, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("paper", "tick"))


CAPTION = make_caption2(E, "🕌", PH,
    "Hendaklah kalian tenang dan berwibawa.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jika kalian mendengar iqamah, berjalanlah menuju shalat dengan tenang dan berwibawa, jangan tergesa-gesa.\" (HR. Bukhari no. 636)",
    "#adabkemasjid #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 321, "Berjalan Tenang", "ke Masjid", "bis sakiinati wal waqaar", INK, ACC, 120, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
