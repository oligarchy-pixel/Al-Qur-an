"""246 · Ucapan Nabi Syu‘aib ‘alaihissalam: “In uriidu illal ishlaaha mastatha‘tu, wa maa taufiiqii illaa billaah, ‘alaihi tawakkaltu wa ilaihi uniib” (QS. Hud: 88).
Gaya: domino kayu di atas kain felt hijau — barisan domino berliku jatuh satu per satu; usaha kecil yang berantai, namun keberhasilannya hanya dengan taufik Allah. Di ujung, lentera kecil menyala."""
from common import *
from rich2 import *

NAME = "246_wa_maa_taufiiqii_illaa_billaah"
INK = (240, 236, 220); ACC = (236, 196, 110); BG = (24, 66, 50)
PH = [("إِنْ أُرِيدُ إِلَّا الْإِصْلَاحَ مَا اسْتَطَعْتُ", "In uriidu illal ishlaaha mastatha‘tu", "Aku hanya bermaksud mendatangkan perbaikan selama aku masih sanggup", 74),
      ("وَمَا تَوْفِيقِي إِلَّا بِاللَّهِ", "wa maa taufiiqii illaa billaah", "dan tidak ada taufik bagiku melainkan dengan (pertolongan) Allah", 108),
      ("عَلَيْهِ تَوَكَّلْتُ وَإِلَيْهِ أُنِيبُ", "‘alaihi tawakkaltu wa ilaihi uniib", "hanya kepada-Nya aku bertawakal dan hanya kepada-Nya aku kembali", 100)]
REPS = 4
E = dict(no=246, title="Taufik Hanya dari Allah", sub="Kalimat Nabi Syu‘aib saat menasihati kaumnya",
         story=[("Kaum Madyan curang dalam takaran dan timbangan.", "Nabi Syu‘aib menasihati mereka dengan lembut…"),
                ("Ia berkata: “Aku hanya ingin memperbaiki,", "sebatas kemampuanku.”"),
                ("Lalu ia menutup dengan pengakuan seorang hamba:", "“Tidak ada taufik bagiku kecuali dengan Allah.”")],
         words=[("الْإِصْلَاحَ", "perbaikan"), ("اسْتَطَعْتُ", "aku sanggup"), ("تَوْفِيقِي", "taufikku, keberhasilanku"),
                ("تَوَكَّلْتُ", "aku bertawakal"), ("أُنِيبُ", "aku kembali")],
         tips=["Usaha adalah bagianku, hasil adalah ketetapan-Nya", "Niatkan setiap langkah untuk perbaikan",
               "Lakukan sebatas mampu, sisanya serahkan", "Jangan sombong saat berhasil",
               "Jangan putus asa saat belum berhasil", "Kembali kepada Allah di setiap urusan"],
         msg=("Kita yang mendorong domino pertama,", "Allah yang menyempurnakan sampai akhir"),
         dalil="Allah Ta’ala berfirman: “Syu‘aib berkata: … Aku tidak bermaksud kecuali (mendatangkan) perbaikan selama aku masih berkesanggupan. Dan tidak ada taufik bagiku melainkan dengan (pertolongan) Allah. Hanya kepada Allah aku bertawakal dan hanya kepada-Nya-lah aku kembali.”",
         src="QS. HUD: 88", says="", dsize=40,
         virt=[("Barang siapa bertawakal kepada Allah, niscaya Allah akan mencukupkan (keperluan)nya.", "QS. ATH-THALAQ: 3"),
               ("Bersungguh-sungguhlah terhadap apa yang bermanfaat bagimu, mohonlah pertolongan kepada Allah, dan jangan lemah.", "HR. MUSLIM NO. 2664")],
         when=[("SEBELUM MEMULAI USAHA", "Meluruskan niat untuk perbaikan"),
               ("SAAT MENASIHATI", "Menasihati dengan rendah hati"),
               ("SAAT BERHASIL", "Mengembalikan keberhasilan kepada Allah")],
         points=["Taufik adalah pertolongan Allah agar usaha sampai pada kebaikan.",
                 "Seorang da‘i berbuat sebatas kemampuan, bukan memaksa hasil.",
                 "Tawakal dan inabah adalah dua sayap seorang mukmin."],
         reflect="Usaha apa yang sedang kujalani, dan sudahkah kuserahkan hasilnya kepada Allah?",
         panel=(20, 56, 42, 244), dot_y=680, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.1) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
N = 24


def path_pts():
    pts = []
    for k in range(N):
        u = k / (N - 1)
        y = 900 + 760 * u
        x = 540 + 300 * math.sin(u * math.pi * 2.2 + 0.4)
        pts.append((x, y))
    return pts


PTS = path_pts()
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 2, 2461)
    arr = np.array(BG)[None, None] * (0.92 + 0.12 * n[..., None])
    yy, xx = np.mgrid[0:H, 0:W]
    vig = 1 - 0.35 * (((xx - W / 2) / W) ** 2 + ((yy - 1300) / 1200) ** 2)
    _c["bg"] = Image.fromarray(np.clip(arr * vig[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.55 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # bayangan lintasan tipis
    d.line(PTS, fill=(30, 80, 60), width=50, joint="curve")
    order = sorted(range(N), key=lambda k: PTS[k][1])
    for k in order:
        x, y = PTS[k]
        q = 1.0 if cov and k < N * 0.55 else clamp(P * (N + 2) * 0.95 - k)
        if cov and k >= N * 0.55: q = 0
        a = ease(q) * math.radians(72)
        k2 = min(N - 1, k + 1); k1 = max(0, k - 1)
        dx, dy = PTS[k2][0] - PTS[k1][0], PTS[k2][1] - PTS[k1][1]
        L = math.hypot(dx, dy) or 1; dx, dy = dx / L, dy / L
        nx, ny = -dy, dx
        h, w = 96, 40
        bx0, by0 = x + nx * w / 2, y + ny * w / 2 * 0.4
        bx1, by1 = x - nx * w / 2, y - ny * w / 2 * 0.4
        tx, ty = dx * h * math.sin(a) * 0.7, dy * h * math.sin(a) * 0.5 - h * math.cos(a)
        face = [(bx0, by0), (bx1, by1), (bx1 + tx, by1 + ty), (bx0 + tx, by0 + ty)]
        d.polygon([(px + 6, py + 6) for px, py in face], fill=(14, 40, 30))
        shade = 1 - 0.35 * math.sin(a)
        col = tuple(int(v * shade) for v in (236, 222, 196))
        d.polygon(face, fill=col, outline=(120, 96, 70))
        # garis tengah & pips
        mx0, my0 = (bx0 + bx1) / 2, (by0 + by1) / 2
        d.line([(bx0 + tx * 0.5, by0 + ty * 0.5), (bx1 + tx * 0.5, by1 + ty * 0.5)], fill=(120, 96, 70), width=2)
        for f in (0.25, 0.75):
            px, py = mx0 + tx * f, my0 + ty * f
            d.ellipse((px - 5, py - 4, px + 5, py + 4), fill=(50, 40, 30))
    # lentera di ujung
    ex, ey = PTS[-1][0] + 120, PTS[-1][1] + 40
    lit = clamp((P - 0.96) / 0.04) if not cov else 0.0
    if lit > 0: paste(c, radial_glow(160, (255, 220, 140, 220), 1.5), ex, ey - 40, lit); d = ImageDraw.Draw(c)
    d.line([(ex, ey - 110), (ex, ey - 80)], fill=(180, 150, 90), width=4)
    d.rounded_rectangle((ex - 26, ey - 80, ex + 26, ey), 10, fill=mix((70, 90, 70), (255, 220, 140), lit), outline=(180, 150, 90), width=4)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.010, (800, 3000, 0.003), 2461)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick" if i % 2 else "bead", 2462 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2490)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🁢", PH,
    "Aku hanya bermaksud mendatangkan perbaikan selama aku masih sanggup. Tidak ada taufik bagiku melainkan dengan (pertolongan) Allah. Hanya kepada-Nya aku bertawakal dan hanya kepada-Nya aku kembali.",
    "Allah Ta'ala berfirman: \"Syu'aib berkata: ... Aku tidak bermaksud kecuali (mendatangkan) perbaikan selama aku masih berkesanggupan. Dan tidak ada taufik bagiku melainkan dengan (pertolongan) Allah. Hanya kepada Allah aku bertawakal dan hanya kepada-Nya-lah aku kembali.\" (QS. Hud: 88)",
    "#taufik #tawakal #nabisyuaib #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 246, "Taufik Hanya", "dari Allah", "wa maa taufiiqii illaa billaah", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
