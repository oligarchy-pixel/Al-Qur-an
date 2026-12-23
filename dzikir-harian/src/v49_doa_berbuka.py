"""49 · Doa berbuka puasa (HR. Abu Dawud 2357). Gaya: tanah retak kering dialiri air saat maghrib, tunas tumbuh."""
from common import *

NAME = "49_doa_berbuka_puasa"
LIGHT = (252, 244, 232); GOLD = (255, 206, 130); TEAL = (140, 214, 220)
PH = [("ذَهَبَ الظَّمَأُ، وَابْتَلَّتِ الْعُرُوقُ، وَثَبَتَ الْأَجْرُ إِنْ شَاءَ اللهُ",
       "Dzahabazh zhama’u wabtallatil ‘uruuqu wa tsabatal ajru in syaa’allaah",
       "Telah hilang rasa haus, urat-urat telah basah, dan pahala telah tetap, insya Allah", 54)]
T_CUE = (4.6, 9.2)
SEQ, t1 = seq(["ifthar"] * 3, 9.6, 2.0)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
HY = 760                     # garis cakrawala
GW, GH = W // 2, (H - HY) // 2
ORG = (GW * 0.5, GH * 0.45)


def front(t):
    if FLAGS["cover"]: return 1.0
    v = 0.0
    for i, (s, e, nm) in enumerate(SEQ):
        v += ease(lin(t, s + 0.3, e + 1.2)) / 3
    return v


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(49)
    yy, xx = np.mgrid[0:GH, 0:GW].astype(np.float32)
    # perspektif: sel lebih kecil ke arah cakrawala
    py = (yy / GH) ** 1.0
    seeds = []
    for k in range(260):
        v = rng.random() ** 1.6
        seeds.append((rng.uniform(-20, GW + 20), v * GH))
    seeds = np.array(seeds, np.float32)
    sx = 1.0
    d1 = np.full((GH, GW), 1e9, np.float32); d2 = np.full((GH, GW), 1e9, np.float32); idx = np.zeros((GH, GW), np.int32)
    warp = value_noise(GW, GH, 20, 2, 491) * 10
    for k, (x, y) in enumerate(seeds):
        sc = 0.45 + 1.4 * (y / GH)      # jarak tampak menyusut ke atas
        d = ((xx + warp - x) ** 2 + ((yy + warp - y) * 1.6 / sc * sc) ** 2) / (sc * sc)
        m = d < d1
        d2 = np.where(m, d1, np.minimum(d2, d)); idx = np.where(m, k, idx); d1 = np.where(m, d, d1)
    edge = np.sqrt(d2) - np.sqrt(d1)
    scale = 0.5 + 1.2 * py
    crack = np.clip(1 - edge / (2.2 * scale), 0, 1)
    rim = np.clip(1 - edge / (9 * scale), 0, 1)
    cellv = rng.uniform(0.9, 1.08, len(seeds))[idx]
    n = value_noise(GW, GH, 6, 3, 492)
    dry = np.array((214, 184, 140), np.float32)[None, None] * (cellv * (0.9 + 0.15 * n))[..., None]
    dry = dry * (1 - 0.25 * rim[..., None])
    dry = dry * (1 - crack[..., None]) + np.array((84, 60, 42), np.float32) * crack[..., None]
    wet = np.array((112, 74, 46), np.float32)[None, None] * (cellv * (0.88 + 0.2 * n))[..., None]
    wet = wet * (1 - 0.2 * rim[..., None])
    water = np.array((92, 150, 170), np.float32)[None, None] * (0.9 + 0.3 * n[..., None])
    wet = wet * (1 - crack[..., None]) + water * crack[..., None]
    # gelap ke arah cakrawala (kabut senja)
    fog = (1 - py) ** 3
    haze = np.array((190, 120, 110), np.float32)
    dry = dry * (1 - fog[..., None] * 0.5) + haze * fog[..., None] * 0.5
    wet = wet * (1 - fog[..., None] * 0.5) + haze * fog[..., None] * 0.5
    _c["dry"] = dry; _c["wet"] = wet; _c["crack"] = crack
    dist = np.sqrt((xx - ORG[0]) ** 2 + ((yy - ORG[1]) * 1.7) ** 2)
    _c["dist"] = dist + value_noise(GW, GH, 14, 3, 493) * 60
    _c["dmax"] = float(_c["dist"].max())
    # tunas di tepi retakan
    sp = []
    tries = 0
    while len(sp) < 26 and tries < 4000:
        tries += 1
        x, y = rng.integers(10, GW - 10), rng.integers(int(GH * 0.25), GH - 10)
        if crack[y, x] > 0.6: sp.append((x * 2, HY + y * 2, 0.5 + y / GH, rng.uniform(0, 1)))
    _c["sprouts"] = sp
    glints = np.argwhere(crack > 0.8)
    _c["glints"] = glints[rng.choice(len(glints), 140, replace=False)]
    return _c


def sky(c, t, k):
    v = np.linspace(0, 1, HY)[:, None, None]
    top = np.array(mix((70, 60, 120), (30, 30, 70), k), np.float32)
    bot = np.array(mix((255, 150, 90), (230, 110, 100), k), np.float32)
    col = top * (1 - v ** 1.4) + bot * v ** 1.4
    c.paste(Image.fromarray(np.repeat(col, W, axis=1).clip(0, 255).astype(np.uint8)), (0, 0))


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    dusk = 0.7 if cov else ease(lin(t, 3.0, SEQ[0][0] + 1))
    sky(c, t, dusk)
    sun_y = HY - 60 + 140 * dusk
    paste(c, radial_glow(420, (255, 170, 100, int(180 - 60 * dusk)), 1.3), W * 0.5, HY, 1)
    sm = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sm).ellipse((W / 2 - 95, sun_y - 95, W / 2 + 95, sun_y + 95), fill=(255, 214, 150, 255))
    sm = sm.crop((0, 0, W, HY)); c.alpha_composite(sm, (0, 0))
    # bintang & bulan sabit tipis setelah maghrib
    if dusk > 0.5:
        d = ImageDraw.Draw(c, "RGBA")
        for j in range(60):
            x = (j * 197.3) % W; y = (j * 61.7) % 520
            d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=(255, 255, 255, int(200 * (dusk - 0.5) * 2 * (0.6 + 0.4 * math.sin(t * 2 + j)))))
    # tanah
    f = front(t)
    R = f * (A["dmax"] + 80)
    m = np.clip((R - A["dist"]) / 28, 0, 1)
    g = A["dry"] * (1 - m[..., None]) + A["wet"] * m[..., None]
    gi = Image.fromarray(g.clip(0, 255).astype(np.uint8)).resize((W, H - HY), Image.BICUBIC).convert("RGBA")
    c.alpha_composite(gi, (0, HY))
    d = ImageDraw.Draw(c, "RGBA")
    # kilau air di retakan yang sudah basah
    for j, (y, x) in enumerate(A["glints"]):
        if m[y, x] < 0.9: continue
        tw = max(0, math.sin(t * 2.4 + j * 1.7)) ** 8
        if tw < 0.05: continue
        X, Y = x * 2, HY + y * 2; r = 2 + 4 * tw * (0.5 + y / GH)
        d.line([(X - r * 2, Y), (X + r * 2, Y)], fill=(230, 250, 255, int(230 * tw)), width=2)
        d.line([(X, Y - r), (X, Y + r)], fill=(230, 250, 255, int(230 * tw)), width=2)
    # tunas
    gr = 1.0 if cov else ease(lin(t, SEQ[2][0], t1 + 1.5))
    for x, y, s, ph in A["sprouts"]:
        k = clamp(gr * 1.6 - ph * 0.6)
        if k <= 0: continue
        h = 46 * s * k; sw = math.sin(t * 1.5 + ph * 6) * 4 * k
        d.line([(x, y), (x + sw, y - h)], fill=(70, 140, 60, 255), width=max(2, int(4 * s)))
        lw = 22 * s * k
        tx, ty = x + sw, y - h
        d.ellipse((tx, ty - lw * 0.32, tx + lw * 1.1, ty + lw * 0.32), fill=(110, 186, 84, 255))
        d.ellipse((tx - lw * 1.1, ty - lw * 0.32 - 4 * s, tx, ty + lw * 0.32 - 4 * s), fill=(96, 170, 74, 255))
    # aliran air dari sumber
    if not cov and SEQ[0][0] < t < t1 + 2:
        ox, oy = ORG[0] * 2, HY + ORG[1] * 2
        paste(c, radial_glow(140, (200, 240, 255, 90), 1.2), ox, oy, 1)
        for j in range(5):
            ph = (t * 0.7 + j / 5) % 1
            r = 20 + ph * 160
            d.ellipse((ox - r, oy - r * 0.55, ox + r, oy + r * 0.55), outline=(220, 245, 255, int(70 * (1 - ph))), width=2)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 120).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 49, "Doa Berbuka Puasa", "Saat adzan maghrib berkumandang", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Seharian menahan lapar dan dahaga…", "serif", 54, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("lalu tibalah waktu berbuka", "hand", 64, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= s for s, e, nm in SEQ)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 670, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dahaga telah sirna,", "serif", 70, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("pahala tetap, insya Allah", "serif", 66, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1720), (30, 22, 30), 242)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam apabila berbuka puasa, beliau mengucapkan: “Dzahabazh zhama’u wabtallatil ‘uruuqu wa tsabatal ajru in syaa’allaah.”",
              "HR. ABU DAWUD NO. 2357 · HASAN", LIGHT, GOLD, y=860, size=48, label="DALIL", says="‘Abdullah bin ‘Umar radhiyallahu ‘anhuma berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.clip((u - SEQ[0][0]) / (t1 - SEQ[0][0]), 0, 1)
    wind = noise_bed(DUR, 120, 1200, seed=491, lfo=0.07, depth=0.6) * 0.05
    wind *= np.stack([1 - 0.7 * k, 1 - 0.7 * k], 1).astype(np.float32)
    trickle = noise_bed(DUR, 1800, 6000, seed=492, lfo=1.7, depth=0.9) * 0.03
    trickle *= np.stack([k, k * 0.9], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.3), (261.6, 0.3), (349.2, 0.1))) * 0.022 * np.clip(u / 5, 0, 1)
    x = wind + trickle + np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(49)
    for j in range(30):
        tt = rng.uniform(SEQ[0][0], t1 + 2)
        place(s, sfx("drop", j), tt, 0.06, pan=rng.uniform(-0.7, 0.7))
    place(s, sfx("sparkle", 498), SEQ[2][0] + 0.5, 0.18)
    place(s, sfx("sparkle", 499), T_MSG[0], 0.24)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berbuka Puasa 🌅💧
Seri Dzikir Harian #49

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
'Abdullah bin 'Umar radhiyallahu 'anhuma berkata: Rasulullah shallallahu 'alaihi wa sallam apabila berbuka puasa, beliau mengucapkan: "Dzahabazh zhama'u wabtallatil 'uruuqu wa tsabatal ajru in syaa'allaah." (HR. Abu Dawud no. 2357, hasan)

Dibaca setelah berbuka (setelah minum/makan kurma), diawali dengan bismillah. Cocok untuk puasa Ramadhan maupun puasa sunnah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaberbuka #doabukapuasa #ramadhan #puasasunnah #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 49", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Berbuka", "serif", 128, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Puasa", "serif", 128, LIGHT, weight=600), W / 2, 478)
    paste(im, text_img("dzahabazh zhama’u…", "sans", 44, GOLD, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
