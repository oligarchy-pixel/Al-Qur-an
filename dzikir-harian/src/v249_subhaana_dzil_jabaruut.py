"""249 · Dzikir rukuk & sujud: “Subhaana dzil jabaruuti wal malakuuti wal kibriyaa-i wal ‘azhamah” (HR. Abu Dawud no. 873, An-Nasa-i no. 1132 — dari ‘Auf bin Malik).
Gaya: orrery kuningan (model tata surya mekanis) di atas beludru biru malam — cincin-cincin orbit berputar pelan dengan roda gigi halus; seluruh alam beredar dalam keagungan-Nya."""
from rich3 import *

NAME = "249_subhaana_dzil_jabaruut"
INK = (240, 228, 200); ACC = (226, 182, 96); BG = (16, 22, 44)
PH = [("سُبْحَانَ ذِي الْجَبَرُوتِ وَالْمَلَكُوتِ", "Subhaana dzil jabaruuti wal malakuuti", "Mahasuci Dzat yang memiliki keperkasaan dan kerajaan", 78),
      ("وَالْكِبْرِيَاءِ وَالْعَظَمَةِ", "wal kibriyaa-i wal ‘azhamah", "kebesaran dan keagungan", 104)]
REPS = 7
E = dict(no=249, title="Pemilik Segala Keagungan", sub="Dzikir rukuk & sujud dalam shalat malam",
         story=[("‘Auf bin Malik shalat malam bersama Rasulullah shallallahu ‘alaihi wa sallam.", "Beliau membaca Al-Baqarah, lalu rukuk selama berdiri…"),
                ("Dalam rukuknya beliau mengucapkan:", "“Subhaana dzil jabaruuti wal malakuut…”"),
                ("Lalu dalam sujudnya pun beliau membaca yang serupa.", "Shalat yang panjang, penuh pengagungan.")],
         words=[("الْجَبَرُوتِ", "keperkasaan, kuasa memaksa"), ("الْمَلَكُوتِ", "kerajaan, kekuasaan penuh"),
                ("الْكِبْرِيَاءِ", "kebesaran"), ("الْعَظَمَةِ", "keagungan"), ("سُبْحَانَ", "Mahasuci")],
         tips=["Rukuk adalah saat mengagungkan Rabb", "Hadirkan makna tiap kata saat membacanya",
               "Variasikan dzikir rukuk sesuai sunnah", "Panjangkan rukuk di shalat malam",
               "Semua orbit tunduk pada ketetapan-Nya", "Kecilkan diri, besarkan Allah"],
         msg=("Planet beredar, bintang bergerak;", "semuanya bertasbih dalam keagungan-Nya"),
         dalil="Dari ‘Auf bin Malik radhiyallahu ‘anhu: Aku shalat malam bersama Rasulullah shallallahu ‘alaihi wa sallam … kemudian beliau rukuk selama berdirinya, dan dalam rukuknya beliau mengucapkan: “Subhaana dzil jabaruuti wal malakuuti wal kibriyaa-i wal ‘azhamah.” Kemudian beliau sujud dan mengucapkan dalam sujudnya seperti itu.",
         src="HR. ABU DAWUD NO. 873 · AN-NASA-I NO. 1132", says="", dsize=40,
         virt=[("Adapun rukuk, maka agungkanlah Rabb padanya.", "HR. MUSLIM NO. 479"),
               ("Bertasbih kepada-Nya langit yang tujuh, bumi dan semua yang ada di dalamnya.", "QS. AL-ISRA: 44")],
         when=[("DALAM RUKUK", "Sebagai variasi dzikir pengagungan"),
               ("DALAM SUJUD", "Mengagungkan Allah saat paling dekat"),
               ("SHALAT MALAM", "Saat rukuk dan sujud dipanjangkan")],
         points=["Jabaruut: Allah Maha Perkasa, kehendak-Nya pasti terlaksana.",
                 "Malakuut: kerajaan langit dan bumi sepenuhnya milik-Nya.",
                 "Kibriyaa’ & ‘azhamah: hanya milik-Nya, tak pantas bagi makhluk."],
         reflect="Saat rukuk tadi, apakah hatiku ikut tunduk, atau hanya punggungku?",
         panel=(14, 20, 40, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
CX, CY = W / 2, 1200
ORB = [(115, 0.9, (200, 120, 90), 18), (180, 0.55, (220, 200, 160), 24), (255, 0.34, (110, 150, 210), 30),
       (330, 0.22, (210, 110, 80), 24), (410, 0.12, (220, 180, 120), 44), (480, 0.08, (230, 210, 160), 36)]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 80, 2, 2491)
    base = np.array(BG)[None, None] * (0.9 + 0.2 * n[..., None])
    yy, xx = np.mgrid[0:H, 0:W]
    vig = np.clip(1.25 - np.hypot(xx - CX, (yy - CY) * 0.9) / 900, 0.55, 1.25)
    _c["bg"] = Image.fromarray(np.clip(base * vig[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    rng = np.random.default_rng(2492)
    st = layer(); d = ImageDraw.Draw(st)
    for _ in range(140):
        x, y, r = rng.uniform(0, W), rng.uniform(700, H), rng.uniform(1, 2.4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 210, int(rng.uniform(60, 160))))
    _c["stars"] = st
    _c["sun"] = sphere(54, (240, 180, 70), light=(-0.3, -0.5, 0.8))
    _c["pl"] = [sphere(r, col) for (_, _, col, r) in ORB]
    return _c


def gear(d, cx, cy, r, teeth, rot, col):
    pts = []
    for k in range(teeth * 2):
        a = rot + k * math.pi / teeth
        rr = r if k % 2 == 0 else r * 0.86
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    d.polygon(pts, fill=col)
    d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), fill=(40, 34, 30))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); c.alpha_composite(A["stars"])
    P = 0.6 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    glow = 0.4 + 0.6 * P
    paste(c, radial_glow(320, (255, 200, 110, 170), 1.8), CX, CY, glow)
    d = ImageDraw.Draw(c)
    # dasar & tiang kuningan
    d.polygon([(CX - 150, 1690), (CX + 150, 1690), (CX + 60, 1610), (CX - 60, 1610)], fill=(150, 110, 50))
    d.rectangle((CX - 10, CY + 40, CX + 10, 1615), fill=(180, 140, 70))
    gear(d, CX - 90, 1560, 46, 14, tt * 0.3, (176, 132, 62))
    gear(d, CX + 40, 1530, 30, 10, -tt * 0.42, (196, 152, 76))
    # cincin orbit (elips perspektif)
    lay = layer(); dl = ImageDraw.Draw(lay)
    for i, (rr, sp, col, pr) in enumerate(ORB):
        lit = clamp(P * len(ORB) * 1.1 - i)
        dl.ellipse((CX - rr, CY - rr * 0.36, CX + rr, CY + rr * 0.36), outline=(200, 160, 90, int(70 + 130 * lit)), width=3)
    c.alpha_composite(lay)
    # planet: belakang dulu, matahari, lalu depan
    pos = []
    for i, (rr, sp, col, pr) in enumerate(ORB):
        a = tt * sp * 0.6 + i * 1.3
        pos.append((math.sin(a), CX + math.cos(a) * rr, CY + math.sin(a) * rr * 0.36, i))
    d = ImageDraw.Draw(c)
    for front in (False, True):
        if front:
            paste(c, A["sun"], CX, CY); d = ImageDraw.Draw(c)
        for s_, x, y, i in sorted(pos):
            if (s_ > 0) != front: continue
            d.line([(CX, CY), (x, y)], fill=(170, 130, 60), width=2)
            sc = 0.85 + 0.15 * s_
            paste(c, A["pl"][i], x, y, 1.0, sc)
            if i == 4:
                d = ImageDraw.Draw(c)
                d.ellipse((x - 74 * sc, y - 15 * sc, x + 74 * sc, y + 15 * sc), outline=(230, 200, 140), width=3)
            d = ImageDraw.Draw(c)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2490, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.06)), ("tick", "bead"), rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🪐", PH,
    "Mahasuci Dzat yang memiliki keperkasaan, kerajaan, kebesaran, dan keagungan.",
    "Dari 'Auf bin Malik radhiyallahu 'anhu: Rasulullah shallallahu ‘alaihi wa sallam dalam rukuknya mengucapkan: \"Subhaana dzil jabaruuti wal malakuuti wal kibriyaa-i wal 'azhamah\", kemudian beliau sujud dan mengucapkan dalam sujudnya seperti itu. (HR. Abu Dawud no. 873, An-Nasa-i no. 1132)",
    "#dzikirrukuk #sujud #shalatmalam #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 249, "Pemilik Segala", "Keagungan", "subhaana dzil jabaruuti wal malakuut", INK, ACC, 130, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
