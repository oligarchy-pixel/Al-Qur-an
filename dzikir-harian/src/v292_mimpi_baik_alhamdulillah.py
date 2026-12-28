"""292 · Adab mimpi baik: memuji Allah “Al-hamdu lillaah” dan menceritakannya hanya kepada yang dicintai (HR. Bukhari no. 6985).
Gaya: gradien holografik berkilau (iridescent) — gelembung-gelembung pelangi lembut melayang dan berubah warna seperti lapisan sabun, dengan bulan sabit tipis."""
from rich3 import *

NAME = "292_mimpi_baik_alhamdulillah"
INK = (40, 36, 70); ACC = (130, 90, 210); BG = (236, 232, 248)
PH = [("الْحَمْدُ لِلَّهِ", "Al-hamdu lillaah", "Segala puji bagi Allah", 130)]
REPS = 16
E = dict(no=292, title="Saat Bermimpi Indah", sub="Memuji Allah atas mimpi yang baik",
         story=[("Kadang kita terbangun dengan hati yang lapang", "setelah bermimpi sesuatu yang indah."),
                ("Nabi shallallahu ‘alaihi wa sallam mengajarkan adabnya:", "mimpi baik datang dari Allah."),
                ("Maka pujilah Allah atas mimpi itu,", "dan ceritakan hanya kepada orang yang engkau cintai…")],
         words=[("الْحَمْدُ", "segala puji"), ("لِلَّهِ", "bagi Allah"), ("رُؤْيَا", "mimpi baik"),
                ("حُلُمٌ", "mimpi buruk"), ("الْمُبَشِّرَاتُ", "kabar-kabar gembira")],
         tips=["Ucapkan al-hamdu lillaah saat bangun dari mimpi baik", "Ceritakan hanya kepada orang yang dicintai",
               "Jangan mengarang mimpi yang tidak terjadi", "Jangan jadikan mimpi sebagai dalil hukum",
               "Mimpi buruk: berlindung kepada Allah, jangan diceritakan", "Tidur dalam keadaan suci dan berdzikir"],
         msg=("Mimpi indah datang dari Allah", "sambutlah dengan pujian kepada-Nya"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Apabila salah seorang dari kalian melihat mimpi yang ia sukai, maka sesungguhnya itu dari Allah. Hendaklah ia memuji Allah atasnya dan menceritakannya.”",
         src="HR. BUKHARI NO. 6985", says="", dsize=44,
         virt=[("Mimpi yang baik dari Allah… Apabila ia melihat mimpi yang baik, janganlah ia menceritakannya kecuali kepada orang yang ia cintai.", "HR. BUKHARI NO. 6989"),
               ("Mimpi seorang mukmin adalah satu bagian dari empat puluh enam bagian kenabian.", "HR. MUSLIM NO. 2263")],
         when=[("SAAT TERBANGUN", "Setelah bermimpi sesuatu yang menyenangkan"),
               ("SAAT INGIN BERCERITA", "Hanya kepada orang yang dicintai dan berilmu"),
               ("SEBELUM TIDUR", "Membaca dzikir tidur agar mimpi terjaga")],
         points=["Mimpi baik adalah kabar gembira dari Allah bagi orang beriman.",
                 "Adabnya: memuji Allah dan memilih kepada siapa diceritakan.",
                 "Mimpi buruk dari setan: tidak diceritakan dan tidak membahayakan."],
         reflect="Sudahkah aku memuji Allah atas nikmat kecil, bahkan dalam tidurku?",
         panel=(244, 240, 252, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def hsv2rgb(h, s, v):
    i = int(h * 6) % 6; f = h * 6 - int(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    r, g, b = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]
    return int(r * 255), int(g * 255), int(b * 255)


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    _c["xx"], _c["yy"] = xx, yy
    rng = np.random.default_rng(2921)
    _c["bub"] = [(rng.uniform(100, W - 100), rng.uniform(0, 1), rng.uniform(40, 120), rng.uniform(0, 1), rng.uniform(0.3, 1)) for _ in range(14)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    xx, yy = A["xx"], A["yy"]
    # latar holografik: hue mengalir lembut
    h = (xx / 270 + yy / 480 + np.sin(xx / 60 + tt * 0.25) * 0.12 + np.cos(yy / 80 - tt * 0.2) * 0.12 + tt * 0.02) % 1.0
    r = 0.5 + 0.5 * np.cos(2 * np.pi * (h + 0.0)); g = 0.5 + 0.5 * np.cos(2 * np.pi * (h + 0.33)); b = 0.5 + 0.5 * np.cos(2 * np.pi * (h + 0.67))
    base = np.array(BG, np.float32) / 255
    mix = 0.28
    img = np.stack([base[0] * (1 - mix) + r * mix, base[1] * (1 - mix) + g * mix, base[2] * (1 - mix) + b * mix], -1)
    small = Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8))
    c = small.resize((W, H), Image.BICUBIC).convert("RGBA")
    # bulan sabit tipis
    l = layer(); d = ImageDraw.Draw(l)
    mx, my = 820, 950
    d.ellipse((mx - 60, my - 60, mx + 60, my + 60), fill=(255, 255, 255, 230))
    d.ellipse((mx - 34, my - 74, mx + 86, my + 46), fill=(0, 0, 0, 0))
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((mx - 60, my - 60, mx + 60, my + 60), fill=255); dm.ellipse((mx - 34, my - 74, mx + 86, my + 46), fill=0)
    moon = Image.new("RGBA", (W, H), (255, 252, 240, 255)); c.paste(moon, (0, 0), m)
    paste(c, radial_glow(140, (255, 250, 230, 120), 1.5), mx, my, 1)
    # gelembung iridescent
    n_on = 4 + P * 10
    for k, (x, ph, R, hu, sp) in enumerate(A["bub"]):
        if k >= n_on: continue
        y = 1760 - ((tt * 14 * sp + ph * 1000) % 1000)
        if y < 800 or y > 1800: continue
        x2 = x + 40 * math.sin(tt * 0.5 * sp + ph * 6)
        bl = layer(); db = ImageDraw.Draw(bl)
        for j in range(6):
            col = hsv2rgb((hu + tt * 0.05 + j * 0.12) % 1, 0.5, 1)
            rr = R - j * 2
            db.arc((x2 - rr, y - rr, x2 + rr, y + rr), j * 60 + tt * 20, j * 60 + tt * 20 + 140, fill=col + (150,), width=4)
        db.ellipse((x2 - R, y - R, x2 + R, y + R), outline=(255, 255, 255, 160), width=2)
        db.ellipse((x2 - R * 0.55, y - R * 0.6, x2 - R * 0.25, y - R * 0.3), fill=(255, 255, 255, 200))
        c.alpha_composite(bl)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2920, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("sparkle", "pop"))


CAPTION = make_caption2(E, "🫧", PH,
    "Segala puji bagi Allah.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Apabila salah seorang dari kalian melihat mimpi yang ia sukai, maka sesungguhnya itu dari Allah. Hendaklah ia memuji Allah atasnya dan menceritakannya.\" (HR. Bukhari no. 6985)",
    "#adabmimpi #alhamdulillah #sunnahnabi #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 292, "Saat Bermimpi", "Indah", "al-hamdu lillaah", INK, ACC, 128, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
