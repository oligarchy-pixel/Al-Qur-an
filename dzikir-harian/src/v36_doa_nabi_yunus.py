"""36 · Doa Nabi Yunus (QS Al-Anbiya 87; HR. Tirmidzi 3505). Gaya: laut dalam bergradasi, siluet paus, sinar cahaya menembus dari permukaan."""
from common import *

NAME = "36_doa_nabi_yunus"
DEEP = (4, 10, 24); MID = (10, 46, 78); SURF = (60, 150, 170); LIGHT = (220, 240, 230); GOLD = (240, 210, 140)
PH = [("لَا إِلَٰهَ إِلَّا أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ مِنَ الظَّالِمِينَ", "Laa ilaaha illaa anta, subhaanaka innii kuntu minazh zhaalimiin",
       "Tiada tuhan selain Engkau, Mahasuci Engkau, sungguh aku termasuk orang-orang yang zalim", 76)]
T_STORY = (4.6, 14.0)
SEQ, t1 = seq(["yunus"] * 5, 14.6, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.5)
T_FAD2 = (T_FAD[1] + 0.1, T_FAD[1] + 9.0)
T_OUT = (T_FAD2[1] + 0.1, T_FAD2[1] + 4.8)
DUR = T_OUT[1] + 1.3
STORY = ["Di dalam kegelapan berlapis:", "gelapnya malam, gelapnya laut,", "dan gelapnya perut ikan,", "Nabi Yunus ‘alaihissalam berdoa:"]


def rise(t):
    """0 = dasar laut gelap, 1 = cahaya permukaan (naik seiring doa diulang)."""
    if FLAGS["cover"]: return 0.55
    return ease(lin(t, SEQ[0][0], T_MSG[0] + 1.5)) * 0.85


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    _c["yy"], _c["xx"] = yy, xx
    _c["n"] = value_noise(W, H, 120, 4, seed=36)
    # paus (siluet)
    S = 2; wl, wh = 980, 360
    m = Image.new("L", (wl * S, wh * S), 0); d = ImageDraw.Draw(m)
    body = []
    for k in range(61):
        u = k / 60; x = 40 + u * 820
        th = 150 * math.sin(math.pi * min(1, u * 1.15) ** 0.7) * (1 - 0.75 * u ** 2.2)
        body.append((x, 190 - th * 0.95))
    for k in range(60, -1, -1):
        u = k / 60; x = 40 + u * 820
        th = 150 * math.sin(math.pi * min(1, u * 1.15) ** 0.7) * (1 - 0.75 * u ** 2.2)
        body.append((x, 190 + th * 0.75))
    d.polygon([(x * S, y * S) for x, y in body], fill=255)
    d.polygon([(840 * S, 190 * S), (960 * S, 80 * S), (930 * S, 190 * S), (970 * S, 300 * S)], fill=255)   # ekor
    d.polygon([(380 * S, 270 * S), (470 * S, 350 * S), (470 * S, 270 * S)], fill=255)                    # sirip
    whale = m.resize((wl, wh), Image.LANCZOS)
    _c["whale"] = whale
    # gelembung
    rng = np.random.default_rng(36)
    _c["bub"] = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(3, 10), rng.uniform(0.04, 0.1)) for _ in range(32)]
    _c["mote"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 2.5), rng.uniform(0, 6.28)) for _ in range(160)]
    return _c


def frame(t):
    A = assets()
    yy, xx = A["yy"], A["xx"]
    r = rise(t)
    # gradien laut: gelap naik ke terang sesuai r
    v = yy / H
    top = np.array(mix(MID, SURF, r), np.float32); mid = np.array(mix(DEEP, MID, r), np.float32); bot = np.array(DEEP, np.float32) * (0.6 + 0.6 * r)
    k1 = np.clip(v / 0.55, 0, 1)[..., None]; k2 = np.clip((v - 0.55) / 0.45, 0, 1)[..., None]
    col = np.where(v[..., None] < 0.55, top * (1 - k1) + mid * k1, mid * (1 - k2) + bot * k2)
    col = col * (0.94 + 0.1 * A["n"][..., None])
    # sinar cahaya (god rays) dari atas
    ray = np.zeros((H, W), np.float32)
    for i in range(7):
        cx = W * (0.15 + i * 0.13) + 60 * math.sin(t * 0.25 + i)
        ang = 0.18 + 0.05 * math.sin(i * 1.7)
        dx = xx - (cx + (yy * ang))
        wdt = 40 + 30 * math.sin(i * 2.1 + t * 0.4) ** 2
        ray += np.exp(-(dx / wdt) ** 2) * (0.5 + 0.5 * math.sin(t * 0.6 + i * 1.3))
    ray *= np.clip(1 - yy / (H * (0.35 + 0.65 * r)), 0, 1) ** 1.6 * (0.12 + 0.55 * r)
    col += ray[..., None] * np.array(LIGHT, np.float32) * 0.5
    c = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    # paus berenang pelan, bergeser keluar saat cahaya datang
    wh_a = 1.0 - 0.6 * r
    wx = W / 2 + 60 + 60 * math.sin(t * 0.18) - r * 200
    wy = 1450 + 14 * math.sin(t * 0.5) + r * 120
    wm = A["whale"]
    shade = Image.new("RGBA", wm.size, (6, 16, 30, 255))
    al = np.asarray(wm, np.float32) * (0.9 * wh_a)
    shade.putalpha(Image.fromarray(al.astype(np.uint8)))
    c.alpha_composite(shade, (int(wx - wm.width / 2), int(wy - wm.height / 2)))
    # partikel & gelembung
    d = ImageDraw.Draw(c, "RGBA")
    for x, y, rr, ph in A["mote"]:
        yy2 = (y - t * 6) % H
        a = int(60 + 60 * math.sin(t + ph))
        d.ellipse((x - rr, yy2 - rr, x + rr, yy2 + rr), fill=LIGHT + (int(a * (0.4 + 0.6 * r)),))
    for x, p, rr, sp in A["bub"]:
        y = H - ((p + t * sp) % 1.0) * (H + 100)
        x2 = x + 10 * math.sin(t * 2 + p * 30)
        d.ellipse((x2 - rr, y - rr, x2 + rr, y + rr), outline=LIGHT + (70,), width=2)
        d.ellipse((x2 - rr * 0.4, y - rr * 0.6, x2 - rr * 0.1, y - rr * 0.3), fill=LIGHT + (140,))
    card_intro(c, t, 36, "Doa Nabi Yunus", "Doa dari dalam tiga kegelapan", LIGHT, GOLD, y=760)
    if not FLAGS["cover"]:
        for i, ln in enumerate(STORY):
            a = window(t, T_STORY[0] + i * 1.8, T_STORY[1], 0.7, 0.6)
            paste(c, text_img(ln, "serif", 60, GOLD if i == 3 else LIGHT, weight=600 if i == 3 else 400), W / 2, 640 + i * 100, a)
        show_seq(c, t, SEQ, PH * 5, 660, LIGHT, GOLD, t1 + 0.1)
        counter_dots(c, sum(t >= s for s, e, n in SEQ), 5, 1140, GOLD) if SEQ[0][0] - 0.3 < t < t1 + 0.1 else None
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tidaklah seorang muslim berdoa dengannya", "serif", 50, LIGHT), W / 2, 560, a)
            paste(c, text_img("dalam urusan apa pun,", "serif", 50, LIGHT), W / 2, 640, a)
            paste(c, text_img("melainkan Allah mengabulkannya", "serif", 66, GOLD, weight=700), W / 2, 740, a)
    dark_panel(c, max(window(t, *T_FAD, 0.7, 0.3), window(t, *T_FAD2, 0.3, 0.6)), (60, 220, W - 60, 1260), DEEP, 220)
    card_text(c, t, *T_FAD, "“Maka dia berdoa dalam keadaan yang sangat gelap: Laa ilaaha illaa anta, subhaanaka innii kuntu minazh zhaalimiin. Maka Kami kabulkan doanya dan Kami selamatkan dia dari kedukaan. Dan demikianlah Kami menyelamatkan orang-orang yang beriman.”",
              "QS. AL-ANBIYA: 87–88", LIGHT, GOLD, y=740, size=44, label="FIRMAN ALLAH", says="Allah Ta‘ala berfirman:")
    card_text(c, t, *T_FAD2, "“Doa Dzun Nun (Nabi Yunus) ketika berada di dalam perut ikan… Sesungguhnya tidaklah seorang muslim berdoa dengannya dalam suatu urusan, melainkan Allah mengabulkan doanya.”",
              "HR. TIRMIDZI NO. 3505", LIGHT, GOLD, y=740, size=46)
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-200)
    watermark(c)
    return c


def audio():
    x = ocean(DUR, seed=36) * 0.25 if False else noise_bed(DUR, 60, 500, seed=361, lfo=0.04, depth=0.5) * 0.06
    m = int(DUR * SR); u = np.arange(m) / SR
    drone = (np.sin(2 * np.pi * 55 * u) * 0.5 + np.sin(2 * np.pi * 82.5 * u) * 0.3 + np.sin(2 * np.pi * 110 * u + np.sin(u * 0.3)) * 0.2) * 0.04
    x += np.stack([drone, drone], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(36)
    for k in range(40):
        place(s, sfx("drop", k), rng.uniform(1, DUR - 3), 0.04, pan=rng.uniform(-0.7, 0.7))
    # nyanyian paus
    m2 = int(3.5 * SR); u2 = np.arange(m2) / SR
    f = 220 + 140 * np.sin(np.pi * u2 / 3.5) ** 2
    song = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u2 / 3.5) ** 2
    song = np.stack([song, song], 1).astype(np.float32)
    place(s, reverb(song, 3.0, 0.5), 3.0, 0.08)
    place(s, reverb(song, 3.0, 0.5), 10.0, 0.06)
    place(s, sfx("sparkle", 8), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.5, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Yunus — Doa dari Dalam Tiga Kegelapan 🐋
Seri Dzikir Harian #36

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Maka dia berdoa dalam keadaan yang sangat gelap: Laa ilaaha illaa anta, subhaanaka innii kuntu minazh zhaalimiin. Maka Kami kabulkan doanya dan Kami selamatkan dia dari kedukaan. Dan demikianlah Kami menyelamatkan orang-orang yang beriman." (QS. Al-Anbiya: 87–88)

Rasulullah shallallahu 'alaihi wa sallam bersabda: "Doa Dzun Nun ketika berada di dalam perut ikan: Laa ilaaha illaa anta, subhaanaka innii kuntu minazh zhaalimiin. Sesungguhnya tidaklah seorang muslim berdoa dengannya dalam suatu urusan, melainkan Allah mengabulkan doanya." (HR. Tirmidzi no. 3505)

Segelap apa pun keadaanmu, cahaya selalu dekat bagi yang kembali kepada-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiyunus #laailahaillaanta #doaketikasulit #tobat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 36", "sans", 32, GOLD, weight=700, track=7), W / 2, 330)
    paste(im, text_img("Doa Nabi Yunus", "serif", 120, LIGHT, weight=600), W / 2, 460)
    paste(im, text_img("cahaya dari dalam tiga kegelapan", "sans", 40, GOLD, weight=600), W / 2, 570)
    paste(im, text_img(PH[0][0], "amiri_b", 68, LIGHT, max_w=920, gap=1.5), W / 2, 820)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
