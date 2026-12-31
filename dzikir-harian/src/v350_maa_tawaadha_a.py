"""350 · Ketawadhuan Rasulullah — “Wa maa tawaadha‘a ahadun lillaahi illaa rafa‘ahullaah” (HR. Muslim no. 2588). Beliau menjahit sandalnya sendiri dan memerah susu kambingnya (HR. Ahmad no. 24903), dan memenuhi undangan walau hanya kaki kambing (HR. Bukhari no. 2568).
Gaya: lukisan gouache ladang gandum senja — batang-batang gandum bergoyang ditiup angin; bulir yang makin berisi makin merunduk, sementara batang kosong tetap tegak. Setiap kali batang berisi merunduk, butir-butir cahaya keemasan naik ke langit: yang merendah karena Allah, diangkat oleh Allah. Tanpa sosok manusia."""
from rich3 import *

NAME = "350_maa_tawaadha_a"
INK = (70, 46, 30); ACC = (190, 110, 40); BG = (250, 232, 200)
PH = [("وَمَا تَوَاضَعَ أَحَدٌ لِلَّهِ إِلَّا رَفَعَهُ اللَّهُ", "Wa maa tawaadha‘a ahadun lillaahi illaa rafa‘ahullaah", "Tidaklah seseorang merendah karena Allah, melainkan Allah mengangkatnya", 86)]
REPS = 10
E = dict(no=350, title="Rendah Hati (Tawadhu)", sub="Merunduk seperti padi yang berisi",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam menjahit sandalnya sendiri,", "menambal bajunya, dan memerah susu kambingnya."),
                ("Beliau bersabda: “Seandainya aku diundang makan kaki kambing,", "niscaya aku penuhi undangan itu.”"),
                ("Pemimpin terbesar umat ini duduk bersama orang miskin,", "dan tidak suka diistimewakan di hadapan para sahabat.")],
         words=[("تَوَاضَعَ", "merendahkan diri"), ("أَحَدٌ", "seseorang"), ("لِلَّهِ", "karena Allah"),
                ("رَفَعَهُ", "mengangkatnya"), ("هَوْنًا", "dengan rendah hati")],
         tips=["Kerjakan urusan rumah sendiri", "Terima nasihat walau dari yang lebih muda",
               "Penuhi undangan orang sederhana", "Jangan membanggakan nasab dan harta",
               "Ucapkan salam lebih dulu", "Duduk bersama siapa pun tanpa membedakan"],
         msg=("Makin berisi, makin merunduk", "makin dekat kepada Allah"),
         dalil="Allah Ta'ala berfirman: “Dan hamba-hamba Ar-Rahman itu adalah orang-orang yang berjalan di bumi dengan rendah hati, dan apabila orang-orang jahil menyapa mereka, mereka mengucapkan kata-kata yang baik.”",
         src="QS. AL-FURQAN: 63", says="", dsize=40,
         virt=[("Sesungguhnya Allah mewahyukan kepadaku agar kalian bersikap rendah hati, sehingga tidak ada seorang pun yang membanggakan diri atas yang lain.", "HR. MUSLIM NO. 2865"),
               ("Tidaklah seseorang merendah karena Allah, melainkan Allah akan mengangkat derajatnya.", "HR. MUSLIM NO. 2588")],
         when=[("DI RUMAH", "Bantu pekerjaan keluarga"),
               ("DI MAJELIS", "Duduk di mana saja yang lapang"),
               ("SAAT DIPUJI", "Kembalikan pujian kepada Allah")],
         points=["Tawadhu mengangkat derajat di sisi Allah.",
                 "Rasulullah melayani dirinya sendiri.",
                 "Sombong adalah menolak kebenaran dan meremehkan manusia."],
         reflect="Kepada siapa aku masih merasa lebih tinggi?",
         panel=(252, 240, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
N = 26


def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, (250, 214, 160, 255)), (0.55, (246, 190, 130, 255)), (0.75, (236, 160, 110, 255)), (1, (200, 130, 90, 255))])
    c = Image.new("RGBA", (W, H), BG + (255,)); c.alpha_composite(sky)
    d = ImageDraw.Draw(c)
    d.ellipse((W / 2 - 150, 1080, W / 2 + 150, 1380), fill=(255, 232, 180))
    paste(c, radial_glow(340, (255, 230, 170, 120), 1.4), W / 2, 1230, 1)
    d.polygon([(0, 1290), (200, 1250), (420, 1280), (640, 1240), (860, 1270), (W, 1250), (W, H), (0, H)], fill=(200, 140, 90))
    d.polygon([(0, 1360), (300, 1330), (600, 1350), (900, 1320), (W, 1340), (W, H), (0, H)], fill=(214, 160, 90))
    n = value_noise(W, H, 4, 2, 3501)
    a = np.array(c).astype(np.float32); a[..., :3] *= (0.95 + 0.07 * n)[..., None]
    _c["bg"] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    rng = np.random.default_rng(3502)
    _c["st"] = [(80 + i * (W - 160) / (N - 1) + rng.uniform(-14, 14), 1700 + rng.uniform(-10, 30), rng.uniform(360, 520), i % 3 != 1, rng.uniform(0, 6.28)) for i in range(N)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 70 if cov else t
    c = A["bg"].copy()
    l = layer(); d = ImageDraw.Draw(l)
    fill = clamp((tt % 36) / 18) if not cov else 1
    motes = []
    for (x, by, h, full, ph) in A["st"]:
        wind = 0.06 * math.sin(tt * 0.6 + x / 160)
        bow = (0.5 * ease(fill) if full else 0.03) + wind
        pts = []
        for k in range(12):
            u = k / 11
            a = bow * u * u * 1.6
            px = x + math.sin(a) * h * u * 0.9
            py = by - h * u * math.cos(a * 0.85)
            pts.append((px, py))
        d.line(pts, fill=(150, 100, 40, 255), width=5)
        # daun
        mx, my = pts[4]
        d.line([(mx, my), (mx + 40 * math.cos(ph), my - 30)], fill=(150, 110, 50, 255), width=4)
        tx, ty = pts[-1]
        dirx, diry = pts[-1][0] - pts[-3][0], pts[-1][1] - pts[-3][1]
        L = math.hypot(dirx, diry) + 1e-6; dirx, diry = dirx / L, diry / L
        if full:
            gs = 0.5 + 0.5 * ease(fill)
            for g in range(7):
                gx = tx + dirx * g * 13 * gs; gy = ty + diry * g * 13 * gs
                for side in (-1, 1):
                    ox, oy = -diry * side * 9 * gs, dirx * side * 9 * gs
                    d.ellipse((gx + ox - 8 * gs, gy + oy - 11 * gs, gx + ox + 8 * gs, gy + oy + 11 * gs), fill=(226, 170, 70, 255), outline=(160, 110, 40, 255))
            if fill > 0.7: motes.append((tx, ty))
        else:
            for g in range(5):
                gx = tx + dirx * g * 9; gy = ty + diry * g * 9
                d.line([(gx - 6, gy), (gx + 6, gy)], fill=(190, 160, 110, 255), width=3)
    c.alpha_composite(l)
    # butir cahaya naik
    for i, (mx, my) in enumerate(motes):
        for k in range(2):
            u = ((tt * 0.12 + i * 0.137 + k * 0.5) % 1)
            y = my - u * 500
            x = mx + 20 * math.sin(tt + i + k * 3)
            a = int(220 * math.sin(u * math.pi) * clamp((fill - 0.7) / 0.3))
            if y > 880: paste(c, radial_glow(16, (255, 240, 190, a), 1.6), x, y, 1)
    d = ImageDraw.Draw(c)
    d.text((W / 2, 960), "merunduk karena Allah  ·  diangkat oleh Allah", font=font("hand", 40), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3500, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("whoosh", "sparkle"))


CAPTION = make_caption2(E, "🌾", PH,
    "Tidaklah seseorang merendah karena Allah, melainkan Allah mengangkatnya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tidaklah seseorang merendah karena Allah, melainkan Allah akan mengangkat derajatnya.\" (HR. Muslim no. 2588)",
    "#tawadhu #rendahhati #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 350, "Rendah Hati", "(Tawadhu)", "wa maa tawaadha‘a ahadun lillaah", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
