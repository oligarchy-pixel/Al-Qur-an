"""29 · Doa naik kendaraan / safar (HR. Muslim 1342; QS. Az-Zukhruf 13–14). Gaya: parallax perjalanan senja, siluet berlapis."""
from common import *

NAME = "29_doa_naik_kendaraan"
CREAM = (252, 244, 228); GOLD = (255, 206, 120); INK = (30, 20, 34)
PH_T = ("اللهُ أَكْبَرُ", "Allaahu akbar", "Allah Mahabesar", 110)
PH = [("سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ", "Subhaanalladzii sakhkhara lanaa haadzaa wa maa kunnaa lahu muqriniin",
       "Mahasuci Allah yang telah menundukkan (kendaraan) ini untuk kami, padahal kami sebelumnya tidak mampu menguasainya", 64),
      ("وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ", "Wa innaa ilaa rabbinaa lamunqalibuun", "dan sesungguhnya kami akan kembali kepada Rabb kami", 76)]
SEQ_T, t0 = seq(["allahuakbar"] * 3, 5.8, 1.1)
SEQ, t1 = seq(["safar1", "safar2", "safar1", "safar2"], t0 + 0.8, 1.6)
T_FAD = (t1 + 0.2, t1 + 11.8)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
TW = W * 2
YO = 150           # geser lanskap ke bawah


def dist(t):
    if FLAGS["cover"]: return 3.0
    return t * t / 6 if t < 3 else 1.5 + (t - 3)


def periodic(n_terms, seed, amp, base, x):
    rng = np.random.default_rng(seed)
    y = np.zeros_like(x, dtype=np.float64)
    for k in range(1, n_terms + 1):
        f = k + (k > 2) * rng.integers(0, 3)
        y += rng.uniform(0.5, 1) / k ** 1.3 * np.sin(2 * np.pi * f * x / TW + rng.uniform(0, 6.28))
    return base - amp * y / max(1e-6, np.abs(y).max())


def ridge(seed, amp, base, col, terms=6, extra=None):
    S = 2
    x = np.arange(0, TW + 1, 4)
    y = periodic(terms, seed, amp, base, x)
    im = Image.new("RGBA", (TW * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(xx * S, yy * S) for xx, yy in zip(x, y)] + [(TW * S, H * S), (0, H * S)], fill=col + (255,))
    if extra: extra(d, S, x, y)
    return im.resize((TW, H), Image.LANCZOS)


_c = {}
def assets():
    if _c: return _c
    _c["sky"] = vgrad(W, H, [(0, (40, 54, 110)), (0.3, (120, 90, 140)), (0.55, (240, 150, 110)), (0.68, (255, 200, 130)), (1, (255, 214, 150))])
    _c["sky"].alpha_composite(radial_glow(380, (255, 236, 180, 180), 1.5), (W // 2 + 160 - 380, 1080 + YO - 380))
    _c["sun"] = radial_glow(110, (255, 246, 214, 255), 0.5)
    _c["far"] = ridge(1, 150, 1080 + YO, (176, 112, 132), 7)
    _c["mid"] = ridge(2, 90, 1230 + YO, (120, 74, 110), 6)
    def trees(d, S, x, y):
        rng = np.random.default_rng(9)
        for tx in range(0, TW, 70):
            if rng.random() < 0.45: continue
            ty = 1360 + YO
            h = rng.uniform(60, 150)
            if rng.random() < 0.3:     # pohon kurma
                d.line([(tx * S, ty * S), ((tx + 8) * S, (ty - h) * S)], fill=(60, 34, 58, 255), width=6 * S)
                for k in range(6):
                    a = -math.pi / 2 + (k - 2.5) * 0.55
                    ex, ey = tx + 8 + 60 * math.cos(a), ty - h + 30 * math.sin(a) + 26
                    d.line([((tx + 8) * S, (ty - h) * S), (((tx + 8 + ex) / 2) * S, (ty - h - 14) * S), (ex * S, ey * S)], fill=(60, 34, 58, 255), width=6 * S, joint="curve")
            else:
                d.ellipse(((tx - h * 0.35) * S, (ty - h) * S, (tx + h * 0.35) * S, (ty - h * 0.25) * S), fill=(60, 34, 58, 255))
                d.line([(tx * S, ty * S), (tx * S, (ty - h * 0.3) * S)], fill=(60, 34, 58, 255), width=6 * S)
    _c["near"] = ridge(3, 24, 1370 + YO, (74, 42, 70), 4, trees)
    # jalan
    road = Image.new("RGBA", (TW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(road)
    d.rectangle((0, 1440 + YO, TW, 1600 + YO), fill=(44, 30, 44, 255))
    d.rectangle((0, 1436 + YO, TW, 1446 + YO), fill=(110, 80, 96, 255))
    for x in range(0, TW, 160):
        d.rounded_rectangle((x, 1516 + YO, x + 80, 1526 + YO), 4, fill=(255, 210, 140, 255))
    d.rectangle((0, 1600 + YO, TW, H), fill=(30, 20, 32, 255))
    _c["road"] = road
    # tiang lampu / rambu
    poles = Image.new("RGBA", (TW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(poles)
    for x in range(120, TW, 540):
        d.rectangle((x, 1180 + YO, x + 8, 1440 + YO), fill=(36, 24, 38, 255))
        d.line([(x + 4, 1184 + YO), (x + 60, 1170 + YO)], fill=(36, 24, 38, 255), width=6)
        d.ellipse((x + 50, 1166 + YO, x + 72, 1182 + YO), fill=(255, 220, 150, 255))
    _c["poles"] = poles
    # mobil (siluet, profil samping)
    S = 3; cw, ch = 400, 170
    SC = 1.35
    car = Image.new("RGBA", (cw * S, ch * S), (0, 0, 0, 0)); d = ImageDraw.Draw(car)
    body = [(10, 120), (14, 86), (60, 74), (120, 30), (250, 26), (310, 70), (378, 84), (392, 110), (390, 128), (10, 130)]
    d.polygon([(x * S, y * S) for x, y in body], fill=(26, 18, 28, 255))
    d.polygon([(x * S, y * S) for x, y in [(132, 40), (186, 38), (186, 74), (92, 76)]], fill=(255, 196, 130, 200))
    d.polygon([(x * S, y * S) for x, y in [(196, 38), (246, 38), (292, 74), (196, 74)]], fill=(255, 196, 130, 200))
    d.rectangle((370 * S, 92 * S, 390 * S, 102 * S), fill=(255, 236, 170, 255))
    d.rectangle((10 * S, 96 * S, 22 * S, 106 * S), fill=(230, 70, 60, 255))
    car = car.resize((int(cw * SC), int(ch * SC)), Image.LANCZOS)
    _c["car"] = car
    wh = Image.new("RGBA", (64 * S, 64 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(wh)
    d.ellipse((0, 0, 64 * S - 1, 64 * S - 1), fill=(18, 12, 20, 255))
    d.ellipse((16 * S, 16 * S, 48 * S, 48 * S), fill=(120, 100, 110, 255))
    for k in range(5):
        a = k / 5 * 2 * math.pi
        d.line([(32 * S, 32 * S), ((32 + 15 * math.cos(a)) * S, (32 + 15 * math.sin(a)) * S)], fill=(40, 30, 40, 255), width=3 * S)
    _c["wheel"] = wh.resize((86, 86), Image.LANCZOS)
    _c["beam"] = radial_glow(200, (255, 230, 170, 70), 1.4)
    return _c


def scroll(c, layer, off):
    o = int(off) % TW
    c.alpha_composite(layer.crop((o, 0, min(TW, o + W), H)), (0, 0))
    if o + W > TW:
        c.alpha_composite(layer.crop((0, 0, o + W - TW, H)), (TW - o, 0))


def frame(t):
    A = assets()
    c = A["sky"].copy()
    D = dist(t)
    paste(c, A["sun"], W / 2 + 160, 1060 + YO + 6 * math.sin(t * 0.2))
    scroll(c, A["far"], D * 14)
    scroll(c, A["mid"], D * 40)
    scroll(c, A["near"], D * 120)
    scroll(c, A["poles"], D * 260)
    scroll(c, A["road"], D * 420)
    # mobil
    bob = 2 * math.sin(t * 11) if not FLAGS["cover"] else 0
    cx, cy = W / 2 - 40, 1420 + YO - 30 + bob
    paste(c, A["beam"], cx + 330, cy - 20, 0.8)
    paste(c, A["car"], cx, cy)
    ang = -D * 420 / (math.pi * 86) * 360
    for wx in (cx - 162, cx + 162):
        paste(c, A["wheel"].rotate(ang % 360, resample=Image.BICUBIC), wx, 1474 + YO)
    # gradasi atas untuk teks
    g = np.zeros((900, W, 4), np.uint8); g[..., :3] = (24, 26, 60)
    g[..., 3] = (np.linspace(1, 0, 900) ** 1.3 * 200)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(g))

    card_intro(c, t, 29, "Doa Naik Kendaraan", "Bekal dzikir setiap memulai perjalanan", CREAM, GOLD, y=420)
    if not FLAGS["cover"]:
        a = window(t, SEQ_T[0][0] - 0.8, t0 + 0.2, 0.5, 0.5)
        paste(c, text_img("BERTAKBIR TIGA KALI", "sans", 34, GOLD, weight=700, track=8), W / 2, 200, a)
        for i, (s, e, _) in enumerate(SEQ_T):
            pass
        if a > 0:
            phrase_block(c, *PH_T[:3], 430, a, CREAM, GOLD, ar_font="amiri_b", ar_size=120, shadow=4)
            k = sum(1 for s, e, _ in SEQ_T if t >= s)
            counter_dots(c, k - 1, 3, 720, GOLD, gap=46, r=10)
        a = window(t, SEQ[0][0] - 0.6, t1 + 0.1, 0.5, 0.5)
        paste(c, text_img("LALU MEMBACA", "sans", 34, GOLD, weight=700, track=8), W / 2, 200, a)
        show_seq(c, t, SEQ, PH + PH, 380, CREAM, GOLD, t1 + 0.1, shadow=4)
        paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 280, window(t, SEQ[2][0] - 0.3, SEQ[3][1] + 0.4, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 140, W - 60, 1100), (24, 20, 44), 228)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam apabila telah duduk di atas untanya untuk keluar safar, beliau bertakbir tiga kali, kemudian membaca: “Subhaanalladzii sakhkhara lanaa haadzaa wa maa kunnaa lahu muqriniin, wa innaa ilaa rabbinaa lamunqalibuun …”",
              "HR. MUSLIM NO. 1342 · QS. AZ-ZUKHRUF: 13–14", CREAM, GOLD, y=650, size=42, label="DALIL", says="Ibnu Umar radhiyallahu ‘anhuma berkata:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-380)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 40, 300, seed=291, lfo=0.2, depth=0.2) * 0.05      # dengung mesin & jalan
    tt = np.arange(len(x)) / SR
    ramp = np.clip(tt / 3, 0, 1)
    x *= (0.3 + 0.7 * ramp)[:, None]
    x += noise_bed(DUR, 600, 3000, seed=292, lfo=0.1, depth=0.3) * 0.008
    s = np.zeros_like(x)
    place(s, sfx("thump", 1), 0.4, 0.2)
    for st, e, n in SEQ_T:
        place(s, sfx("sparkle", int(st * 10)), st - 0.1, 0.15)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ_T + SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.2, 0.15), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Naik Kendaraan & Memulai Perjalanan 🚗
Seri Dzikir Harian #29

اللهُ أَكْبَرُ ×3
{PH[0][0]}، {PH[1][0]}

Allaahu akbar (3×). {PH[0][1]}, {PH[1][1]}.

Artinya: "Allah Mahabesar (3×). {PH[0][2]}, {PH[1][2]}."

📖 Dalil
Ibnu Umar radhiyallahu 'anhuma berkata: Rasulullah shallallahu 'alaihi wa sallam apabila telah duduk di atas untanya untuk keluar safar, beliau bertakbir tiga kali, kemudian membaca: "Subhaanalladzii sakhkhara lanaa haadzaa wa maa kunnaa lahu muqriniin, wa innaa ilaa rabbinaa lamunqalibuun…" (HR. Muslim no. 1342; lihat juga QS. Az-Zukhruf: 13–14)

Mobil, motor, kereta, pesawat… semuanya ditundukkan Allah untuk kita. Mulai perjalanan dengan mengingat-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanaikkendaraan #doasafar #doaperjalanan #mudik #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 29", "sans", 32, GOLD, weight=700, track=7), W / 2, 150)
    paste(im, text_img("Doa Naik Kendaraan", "serif", 98, CREAM, weight=600, shadow=6), W / 2, 270)
    paste(im, text_img("سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا", "amiri_b", 80, CREAM, shadow=6), W / 2, 450)
    paste(im, text_img("jangan lupa sebelum berangkat", "sans", 40, GOLD, weight=600), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
