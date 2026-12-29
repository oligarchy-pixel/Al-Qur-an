"""300 · Amalan Nabi: puasa tiga hari setiap bulan (Ayyamul Bidh: 13, 14, 15) — “Shaumu tsalaatsati ayyaamin min kulli syahrin shaumud dahri kullih” (HR. Bukhari no. 1979).
Gaya: lukisan tinta (sumi-e) di atas sutra — fase bulan bergeser dari sabit ke purnama; tiga malam purnama (13, 14, 15) bercahaya putih di atas pegunungan kabut. Episode ke-300."""
from rich3 import *

NAME = "300_puasa_ayyamul_bidh"
INK = (40, 40, 44); ACC = (170, 60, 50); BG = (234, 228, 214)
PH = [("صَوْمُ ثَلَاثَةِ أَيَّامٍ مِنْ كُلِّ شَهْرٍ", "Shaumu tsalaatsati ayyaamin min kulli syahrin", "Puasa tiga hari setiap bulan", 100),
      ("صَوْمُ الدَّهْرِ كُلِّهِ", "shaumud dahri kullih", "(pahalanya) seperti puasa sepanjang tahun", 116)]
REPS = 6
E = dict(no=300, title="Puasa di Malam-Malam Purnama", sub="Episode ke-300 · tiga hari setiap bulan",
         story=[("Setiap bulan, langit menghadirkan tiga malam paling terang:", "malam ke-13, 14, dan 15."),
                ("Di hari-hari itulah Nabi shallallahu ‘alaihi wa sallam menganjurkan", "puasa tiga hari, Ayyamul Bidh."),
                ("Tiga hari yang ringan, namun pahalanya", "seperti berpuasa sepanjang tahun…")],
         words=[("صَوْمُ", "puasa"), ("ثَلَاثَةِ", "tiga"), ("أَيَّامٍ", "hari-hari"),
                ("شَهْرٍ", "bulan"), ("الدَّهْرِ", "sepanjang masa")],
         tips=["Tandai tanggal 13, 14, 15 Hijriah di kalender", "Bila terlewat, puasa tiga hari lain di bulan itu",
               "Satu kebaikan dilipatgandakan sepuluh", "Gabungkan dengan puasa Senin-Kamis bila bertepatan",
               "Pandangi purnama dan bertasbih", "Konsisten setiap bulan, sepanjang tahun"],
         msg=("Tiga malam purnama setiap bulan", "tiga hari puasa, pahala sepanjang tahun"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda kepada Abdullah bin Amr: “Puasa tiga hari setiap bulan adalah (seperti) puasa sepanjang tahun.”",
         src="HR. BUKHARI NO. 1979", says="", dsize=46,
         virt=[("Wahai Abu Dzar, jika engkau berpuasa tiga hari dalam sebulan, maka berpuasalah pada tanggal 13, 14, dan 15.", "HR. TIRMIDZI NO. 761"),
               ("Kekasihku berwasiat kepadaku tiga hal: puasa tiga hari setiap bulan, dua rakaat Dhuha, dan witir sebelum tidur.", "HR. BUKHARI NO. 1981")],
         when=[("TANGGAL 13, 14, 15 HIJRIAH", "Ayyamul Bidh: hari-hari putih bercahaya"),
               ("TIGA HARI MANA SAJA", "Tetap sah dan berpahala jika tidak sempat"),
               ("SETIAP BULAN", "Dijadikan kebiasaan sepanjang tahun")],
         points=["Satu kebaikan dibalas sepuluh: tiga hari menjadi tiga puluh hari.",
                 "Nabi mewasiatkan amalan ini kepada para sahabat.",
                 "Mengikuti kalender bulan mengikat ibadah dengan tanda-tanda alam."],
         reflect="Kapan purnama berikutnya, dan sudahkah aku berniat puasa di hari-hari itu?",
         panel=(240, 234, 222, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, BG + (255,)), (0.42, (44, 44, 54, 255)), (0.72, (90, 88, 96, 255)), (1, (150, 146, 140, 255))])
    n = value_noise(W, H, 3, 2, 3001)
    arr = np.array(sky)[..., :3].astype(np.float32) * (0.95 + 0.06 * n[..., None])
    silk = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    for k, (y, a, amp) in enumerate([(1500, 120, 120), (1590, 190, 90), (1680, 250, 70)]):
        xs = np.arange(W)
        prof = y - amp * (0.5 + 0.5 * np.sin(xs / (140 + 60 * k) + k * 2)) - 0.4 * amp * np.sin(xs / (47 + 9 * k) + k)
        l = layer(); d = ImageDraw.Draw(l)
        d.polygon([(int(x), float(prof[x])) for x in range(0, W, 4)] + [(W, H), (0, H)], fill=(24, 24, 30, a))
        silk.alpha_composite(l.filter(ImageFilter.GaussianBlur(2 + 3 * (2 - k))))
    _c["silk"] = silk
    return _c


def moon(c, x, y, r, phase, glow):
    if glow > 0: paste(c, radial_glow(int(r * 2.4), (255, 255, 250, int(140 * glow)), 1.4), x, y, 1)
    n = int(r * 2) + 2
    vv, uu = np.mgrid[0:n, 0:n].astype(np.float32)
    u = (uu - r) / r; v = (vv - r) / r
    inside = u * u + v * v <= 1
    rt = np.sqrt(np.clip(1 - v * v, 0, 1)); k = math.cos(phase * 2 * math.pi)
    lit = (u >= rt * k) if phase <= 0.5 else (u <= -rt * k)
    a = np.where(inside, np.where(lit, 255, 70), 0).astype(np.uint8)
    col = np.zeros((n, n, 4), np.uint8)
    col[..., :3] = np.where(lit[..., None], np.array([252, 250, 240]), np.array([70, 70, 78]))
    col[..., 3] = a
    im = Image.fromarray(col, "RGBA").filter(ImageFilter.GaussianBlur(0.8))
    c.alpha_composite(im, (int(x - r), int(y - r)))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.55 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["silk"].copy()
    # langit senja tinta gelap di bagian atas seni
    day = 1 + clamp(P / 0.9) * 28
    # deret fase bulan kecil
    for k in range(15):
        dd = k * 2 + 1
        x = 70 + k * 67; y = 880
        on = dd <= day
        moon(c, x, y, 22, dd / 29.5, 0)
        if dd in (13, 15) or k == 6:
            pass
    # bulan utama sesuai hari
    bx, by, br = W / 2 - 40, 1170, 160
    full = 1 - clamp(abs(day - 14) / 1.5)
    moon(c, bx, by, br, (day % 29.5) / 29.5, 0.3 + 0.7 * full)
    d = ImageDraw.Draw(c)
    d.text((bx, by + br + 50), f"malam ke-{int(day)}", font=font("serif", 34, 700), fill=(250, 248, 236), anchor="mm")
    # tiga cap merah 13/14/15
    for i, n in enumerate((13, 14, 15)):
        x = W - 110; y = 1000 + i * 120
        on = day >= n or cov
        d.rounded_rectangle((x - 50, y - 50, x + 50, y + 50), 8, fill=(170, 50, 44) if on else (210, 200, 186))
        d.text((x, y), str(n), font=font("serif", 46, 700), fill=(250, 240, 230) if on else (170, 160, 150), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3000, ((49, 0.4), (73.4, 0.3), (98, 0.12), (146.8, 0.04)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "🌕", PH,
    "Puasa tiga hari setiap bulan adalah (seperti) puasa sepanjang tahun.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Shaumu tsalaatsati ayyaamin min kulli syahrin shaumud dahri kullih.\" (HR. Bukhari no. 1979)",
    "#ayyamulbidh #puasasunnah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 300, "Puasa di Malam", "Purnama", "ayyamul bidh · 13 · 14 · 15", INK, ACC, 120, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
