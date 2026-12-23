"""45 · Doa saat kesulitan berat / al-karb (HR. Bukhari 6346, Muslim 2730). Gaya: gua low-poly — tiga lentera menyala, mulut gua terang."""
from common import *

NAME = "45_doa_ketika_kesulitan_berat"
LIGHT = (250, 240, 226); WARM = (255, 178, 92); GOLD = (255, 214, 140); DARK = (14, 16, 26)
PH = [("لَا إِلَٰهَ إِلَّا اللهُ الْعَظِيمُ الْحَلِيمُ", "Laa ilaaha illallaahul ‘azhiimul haliim", "Tiada tuhan selain Allah Yang Mahaagung lagi Maha Penyantun", 80),
      ("لَا إِلَٰهَ إِلَّا اللهُ رَبُّ الْعَرْشِ الْعَظِيمِ", "Laa ilaaha illallaahu rabbul ‘arsyil ‘azhiim", "Tiada tuhan selain Allah, Rabb ‘Arsy yang agung", 80),
      ("لَا إِلَٰهَ إِلَّا اللهُ رَبُّ السَّمَاوَاتِ وَرَبُّ الْأَرْضِ وَرَبُّ الْعَرْشِ الْكَرِيمِ", "Laa ilaaha illallaahu rabbus samaawaati wa rabbul ardhi wa rabbul ‘arsyil kariim",
       "Tiada tuhan selain Allah, Rabb langit, Rabb bumi, dan Rabb ‘Arsy yang mulia", 70)]
KEYS = ["karb1", "karb2", "karb3"]
T_CUE = (4.6, 9.2)
SEQ, t1 = seq(KEYS * 3, 9.6, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LANT = [(250, 1560), (830, 1330), (330, 1060)]
EXIT = (W / 2 + 120, 760)


def lit(i, t):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[i][0] + 0.2, SEQ[i][0] + 1.4))


def exit_k(t):
    if FLAGS["cover"]: return 0.7
    return ease(lin(t, SEQ[3][0], T_MSG[0] + 1.0))


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(45)
    nx, ny = 12, 22
    gx = np.linspace(-60, W + 60, nx + 1); gy = np.linspace(-60, H + 60, ny + 1)
    P = np.zeros((ny + 1, nx + 1, 2), np.float32)
    for j in range(ny + 1):
        for i in range(nx + 1):
            jx = 0 if i in (0, nx) else rng.uniform(-35, 35)
            jy = 0 if j in (0, ny) else rng.uniform(-30, 30)
            P[j, i] = (gx[i] + jx, gy[j] + jy)
    tris = []
    for j in range(ny):
        for i in range(nx):
            a, b, c2, d = P[j, i], P[j, i + 1], P[j + 1, i + 1], P[j + 1, i]
            if rng.random() < 0.5: tris += [(a, b, c2), (a, c2, d)]
            else: tris += [(a, b, d), (b, c2, d)]
    T = np.array(tris, np.float32)
    _c["tris"] = T
    _c["cent"] = T.mean(axis=1)
    # bayangan bawaan: gelap di tepi, sedikit lebih terang di tengah (lorong)
    cx = (_c["cent"][:, 0] - W / 2) / W; cy = (_c["cent"][:, 1] - H * 0.55) / H
    _c["base"] = 0.6 + 0.4 * np.exp(-(cx ** 2 * 3 + cy ** 2 * 2)) + rng.uniform(-0.12, 0.12, len(T))
    # normal semu per segitiga untuk variasi faset
    _c["facet"] = rng.uniform(0.75, 1.15, len(T))
    return _c


def lantern(c, x, y, k, t, i):
    d = ImageDraw.Draw(c, "RGBA")
    d.line([(x, y - 140), (x, y - 70)], fill=(70, 60, 50, 255), width=3)
    body = mix((50, 44, 40), (255, 210, 130), k)
    fl = 0.85 + 0.15 * math.sin(t * 13 + i * 2) * math.sin(t * 7.3 + i)
    if k > 0:
        paste(c, radial_glow(int(220 + 60 * k), WARM + (int(150 * k * fl),), 1.6), x, y, 1)
    d.polygon([(x - 34, y - 70), (x + 34, y - 70), (x + 24, y - 82), (x - 24, y - 82)], fill=(60, 50, 44, 255))
    d.rounded_rectangle((x - 30, y - 70, x + 30, y + 30), 8, fill=body + (255,), outline=(70, 56, 44, 255), width=4)
    for xx in (x - 10, x + 10):
        d.line([(xx, y - 66), (xx, y + 26)], fill=(70, 56, 44, 200), width=3)
    d.rectangle((x - 36, y + 30, x + 36, y + 42), fill=(60, 50, 44, 255))
    if k > 0:
        d.ellipse((x - 9, y - 30 - 8 * fl, x + 9, y + 4), fill=(255, 250, 220, int(255 * k)))


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    ks = [lit(i, t) for i in range(3)]
    ek = exit_k(t)
    cent = A["cent"]
    col = np.tile(np.array(DARK, np.float32), (len(cent), 1)) * A["base"][:, None] * A["facet"][:, None] * 1.4
    for i, (lx, ly) in enumerate(LANT):
        if ks[i] <= 0: continue
        d2 = ((cent[:, 0] - lx) ** 2 + (cent[:, 1] - ly) ** 2) / (330 ** 2)
        col += np.array(WARM, np.float32)[None] * (ks[i] * 0.75 / (1 + d2 * 2.2))[:, None] * A["facet"][:, None]
    d2 = ((cent[:, 0] - EXIT[0]) ** 2 + ((cent[:, 1] - EXIT[1]) * 1.3) ** 2) / (420 ** 2)
    col += np.array((200, 220, 255), np.float32)[None] * (ek * 0.9 / (1 + d2 * 3))[:, None] * A["facet"][:, None]
    col = col.clip(0, 255).astype(np.uint8)
    S = 1
    c = Image.new("RGBA", (W, H), DARK + (255,)); d = ImageDraw.Draw(c)
    for tri, cc in zip(A["tris"], col):
        d.polygon([tuple(p) for p in tri], fill=tuple(int(v) for v in cc) + (255,), outline=tuple(int(v * 0.88) for v in cc) + (255,))
    # mulut gua bercahaya
    if ek > 0:
        paste(c, radial_glow(int(260 + 200 * ek), (230, 240, 255, int(200 * ek)), 1.4), EXIT[0], EXIT[1], 1)
        m = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
        rx, ry = 120 * ek + 20, 160 * ek + 30
        md.polygon([(EXIT[0] - rx, EXIT[1] + ry), (EXIT[0] - rx * 0.7, EXIT[1] - ry * 0.6), (EXIT[0], EXIT[1] - ry), (EXIT[0] + rx * 0.8, EXIT[1] - ry * 0.5), (EXIT[0] + rx, EXIT[1] + ry)],
                   fill=(250, 250, 255, int(230 * ek)))
        c.alpha_composite(m.filter(ImageFilter.GaussianBlur(26)))
    for i, (lx, ly) in enumerate(LANT):
        lantern(c, lx, ly, ks[i], t, i)
    # debu melayang di cahaya
    dd = ImageDraw.Draw(c, "RGBA")
    lvl = max(ks + [ek])
    for j in range(50):
        px = (j * 211.3 + t * (6 + j % 5)) % W; py = (j * 389.7 - t * 9) % H
        dd.ellipse((px - 1.5, py - 1.5, px + 1.5, py + 1.5), fill=(255, 230, 190, int(90 * lvl)))
    # gelapkan bagian atas untuk teks
    td = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
    tdn = np.zeros((700, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(700) / 700, 0, 1) * 150).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 45, "Saat Kesulitan Menghimpit", "Doa al-karb dari Rasulullah", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat kesulitan terasa menghimpit,", "serif", 56, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("seperti terjebak dalam gelap…", "hand", 62, GOLD), W / 2, 390, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 3, 6))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 620, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Selalu ada jalan keluar", "serif", 64, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("bersama Laa ilaaha illallaah", "serif", 62, GOLD, weight=700), W / 2, 395, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 200, W - 60, 1560), (12, 12, 20), 240)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam ketika ditimpa kesulitan berat biasa berdoa: “Laa ilaaha illallaahul ‘azhiimul haliim, laa ilaaha illallaahu rabbul ‘arsyil ‘azhiim, laa ilaaha illallaahu rabbus samaawaati wa rabbul ardhi wa rabbul ‘arsyil kariim.”",
              "HR. BUKHARI NO. 6346 · MUSLIM NO. 2730", LIGHT, GOLD, y=860, size=44, label="DALIL", says="Ibnu ‘Abbas radhiyallahu ‘anhuma berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 40, 300, seed=451, lfo=0.04, depth=0.5) * 0.07       # gema gua
    drone = (np.sin(2 * np.pi * 55 * u) * 0.5 + np.sin(2 * np.pi * 82.4 * u) * 0.3) * 0.03
    x += np.stack([drone, drone], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(45)
    for j in range(26):
        place(s, sfx("drop", j), rng.uniform(1, DUR - 4), 0.05, pan=rng.uniform(-0.8, 0.8))
    for i in range(3):
        place(s, sfx("thump", 90 + i), SEQ[i][0] + 0.2, 0.12)
        place(s, sfx("sparkle", 90 + i), SEQ[i][0] + 0.4, 0.12)
    ek = np.clip((u - SEQ[3][0]) / (T_MSG[0] + 1 - SEQ[3][0]), 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((220, 0.5), (277.2, 0.3), (329.6, 0.25))) * 0.025 * ek
    x += np.stack([pad, pad], 1).astype(np.float32)
    place(s, sfx("sparkle", 99), T_MSG[0], 0.25)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.6, 0.35), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Kesulitan Berat Menghimpit 🏮
Seri Dzikir Harian #45

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}. {PH[1][1]}. {PH[2][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}. {PH[2][2]}."

📖 Dalil
Ibnu 'Abbas radhiyallahu 'anhuma berkata: Nabi shallallahu 'alaihi wa sallam ketika ditimpa kesulitan berat biasa berdoa: "Laa ilaaha illallaahul 'azhiimul haliim, laa ilaaha illallaahu rabbul 'arsyil 'azhiim, laa ilaaha illallaahu rabbus samaawaati wa rabbul ardhi wa rabbul 'arsyil kariim." (HR. Bukhari no. 6346, Muslim no. 2730)

Seberat apa pun, Allah Rabb langit dan bumi lebih besar dari semua masalahmu 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doakesulitan #doaalkarb #laailahaillallah #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 45", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Saat Kesulitan", "serif", 120, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Menghimpit", "serif", 120, LIGHT, weight=600), W / 2, 475)
    paste(im, text_img("doa al-karb dari Rasulullah", "sans", 42, GOLD, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
