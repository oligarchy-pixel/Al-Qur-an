"""324 · Amalan Rasulullah: dua belas rakaat sunnah rawatib setiap hari — “Buniya lahu bihinna baitun fil jannah” (HR. Muslim no. 728); rinciannya: 4 sebelum Zhuhur, 2 sesudahnya, 2 sesudah Maghrib, 2 sesudah Isya, 2 sebelum Subuh (HR. Tirmidzi no. 415).
Gaya: voxel isometrik — dua belas balok kubus berwarna tersusun satu per satu menjadi sebuah rumah (3 × 2 × 2), lalu kubah emas dan pintu bercahaya muncul ketika genap dua belas. Warna balok mengikuti kelompok waktu shalat. Tanpa sosok manusia."""
from rich3 import *

NAME = "324_rawatib_dua_belas"
INK = (36, 44, 60); ACC = (40, 140, 130); BG = (236, 242, 240)
PH = [("بُنِيَ لَهُ بِهِنَّ بَيْتٌ فِي الْجَنَّةِ", "Buniya lahu bihinna baitun fil jannah", "Dibangunkan baginya sebuah rumah di surga", 92)]
REPS = 11
E = dict(no=324, title="Dua Belas Rakaat Rawatib", sub="Rumah di surga, dibangun setiap hari",
         story=[("Ummu Habibah radhiyallahu ‘anha mendengar Rasulullah", "shallallahu ‘alaihi wa sallam bersabda tentang 12 rakaat sunnah."),
                ("Siapa yang shalat dua belas rakaat dalam sehari semalam,", "Allah bangunkan baginya sebuah rumah di surga."),
                ("Ummu Habibah berkata: “Sejak mendengarnya,", "aku tidak pernah meninggalkannya.”")],
         words=[("بُنِيَ", "dibangunkan"), ("بِهِنَّ", "dengan sebab rakaat itu"), ("بَيْتٌ", "sebuah rumah"),
                ("اثْنَتَيْ عَشْرَةَ", "dua belas"), ("تَطَوُّعًا", "sunnah, sukarela")],
         tips=["2 rakaat sebelum Subuh — paling dijaga Nabi", "4 rakaat sebelum Zhuhur",
               "2 rakaat sesudah Zhuhur", "2 rakaat sesudah Maghrib",
               "2 rakaat sesudah Isya", "Utamakan dikerjakan di rumah"],
         msg=("Setiap hari, dua belas balok", "untuk rumahmu di surga"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Tidaklah seorang hamba muslim shalat karena Allah setiap hari dua belas rakaat sunnah selain yang wajib, melainkan Allah membangunkan baginya sebuah rumah di surga.”",
         src="HR. MUSLIM NO. 728", says="", dsize=42,
         virt=[("Empat rakaat sebelum Zhuhur, dua sesudahnya, dua sesudah Maghrib, dua sesudah Isya, dan dua sebelum Subuh.", "HR. TIRMIDZI NO. 415"),
               ("Yang pertama kali dihisab dari amal hamba adalah shalat; jika kurang, dilihat apakah ia punya shalat sunnah untuk menyempurnakannya.", "HR. TIRMIDZI NO. 413")],
         when=[("SEBELUM WAJIB", "Subuh 2 · Zhuhur 4"),
               ("SESUDAH WAJIB", "Zhuhur 2 · Maghrib 2 · Isya 2"),
               ("TEMPATNYA", "Utamanya di rumah")],
         points=["Rawatib menyempurnakan shalat wajib.",
                 "Dua belas rakaat, satu rumah di surga.",
                 "Rasulullah tidak pernah meninggalkan sunnah Subuh."],
         reflect="Berapa balok yang sudah kususun hari ini untuk rumahku di surga?",
         panel=(244, 248, 246, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
# urutan & warna: 2 Subuh, 4 sebelum Zhuhur, 2 sesudah Zhuhur, 2 Maghrib, 2 Isya
GROUPS = [("SUBUH", (110, 170, 230), 2), ("QABLIYAH ZHUHUR", (240, 196, 80), 4), ("BA'DIYAH ZHUHUR", (236, 150, 70), 2),
          ("MAGHRIB", (214, 100, 90), 2), ("ISYA", (110, 100, 190), 2)]
S = 120
OX, OY = W / 2, 1380


def iso(x, y, z):
    return (OX + (x - y) * S * 0.866, OY + (x + y) * S * 0.5 - z * S)


def cube(d, x, y, z, col, a=255):
    top = [iso(x, y, z + 1), iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x, y + 1, z + 1)]
    left = [iso(x, y + 1, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x, y + 1, z)]
    right = [iso(x + 1, y, z + 1), iso(x + 1, y + 1, z + 1), iso(x + 1, y + 1, z), iso(x + 1, y, z)]
    o = INK + (a,)
    d.polygon(top, fill=tuple(min(255, int(v * 1.12)) for v in col) + (a,), outline=o)
    d.polygon(left, fill=tuple(int(v * 0.86) for v in col) + (a,), outline=o)
    d.polygon(right, fill=tuple(int(v * 0.7) for v in col) + (a,), outline=o)


ORDER = [(x, y, z) for z in (0, 1) for y in (1, 0) for x in (0, 1, 2)]   # 12 posisi
ORDER = sorted(ORDER, key=lambda p: (p[2], p[0] + p[1], p[0]))  # bawah dulu, belakang dulu
COLS = [g[1] for g in GROUPS for _ in range(g[2])]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.clip((yy - 800) / 1100, 0, 1)
    top = np.array([214, 236, 232]); bot = np.array([170, 210, 200])
    col = top[None, None] * (1 - g[..., None]) + bot[None, None] * g[..., None]
    c = Image.fromarray(col.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # alas rumput isometrik
    base = [iso(-0.6, -0.6, 0), iso(3.6, -0.6, 0), iso(3.6, 2.6, 0), iso(-0.6, 2.6, 0)]
    d.polygon(base, fill=(150, 200, 140), outline=INK)
    d.polygon([base[3], base[2], (base[2][0], base[2][1] + 30), (base[3][0], base[3][1] + 30)], fill=(110, 160, 100), outline=INK)
    d.polygon([base[1], base[2], (base[2][0], base[2][1] + 30), (base[1][0], base[1][1] + 30)], fill=(90, 140, 86), outline=INK)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.8 if cov else (tt / 40.0) % 1      # rumah tersusun tiap 40 detik
    nb = 12 if cov else min(12, int(cyc / 0.06))
    l = layer(); d = ImageDraw.Draw(l)
    # bayangan
    d.polygon([iso(0, 0, 0), iso(3, 0, 0), iso(3, 2, 0), iso(0, 2, 0)], fill=(60, 100, 60, 60))
    for k in range(12):
        if k >= nb + 1: break
        x, y, z = ORDER[k]
        if k == nb:
            u = (cyc / 0.06) % 1
            dz = (1 - ease(u)) * 1.6
            cube(d, x, y, z + dz, COLS[k], int(255 * u))
        else:
            cube(d, x, y, z, COLS[k])
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    done = clamp((cyc - 0.74) / 0.08) if not cov else 1
    if done > 0:
        cx, cy = iso(1.5, 1, 2)
        cy += S * 0.0
        a = int(255 * done)
        d.pieslice((cx - 120, cy - 150, cx + 120, cy + 90), 180, 360, fill=(236, 190, 70, a), outline=INK + (a,), width=3)
        d.line([(cx, cy - 150), (cx, cy - 200)], fill=INK + (a,), width=4)
        d.ellipse((cx - 12, cy - 214, cx + 12, cy - 190), fill=(236, 190, 70, a))
        px, py = iso(1.5, 2, 0)
        d.rounded_rectangle((px - 30, py - 110, px + 30, py - 4), 20, fill=(255, 236, 170, a), outline=INK + (a,), width=2)
        paste(c, radial_glow(260, (255, 230, 150, int(80 * done)), 1.5), cx, cy - 40, 1)
    # legenda warna
    f = font("sans", 20, 700)
    ly = 1640
    for i, (lab, col, n) in enumerate(GROUPS):
        x = 110 + (i % 3) * 300; y = ly + (i // 3) * 46
        d.rounded_rectangle((x, y - 14, x + 28, y + 14), 6, fill=col, outline=INK)
        d.text((x + 40, y), f"{lab} · {n}", font=f, fill=INK, anchor="lm")
    d.text((W - 80, 960), f"{nb:02d} / 12", font=font("serif", 54, 700), fill=INK, anchor="rm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3240, ((65.4, 0.35), (82.4, 0.3), (98, 0.2), (130.8, 0.06)), ("thump", "pop"))


CAPTION = make_caption2(E, "🏠", PH,
    "Dibangunkan baginya sebuah rumah di surga.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidaklah seorang hamba muslim shalat karena Allah setiap hari dua belas rakaat sunnah selain yang wajib, melainkan Allah membangunkan baginya sebuah rumah di surga.\" (HR. Muslim no. 728)",
    "#sunnahrawatib #shalatsunnah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 324, "Dua Belas Rakaat", "Rawatib", "rumah di surga", INK, ACC, 112, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
