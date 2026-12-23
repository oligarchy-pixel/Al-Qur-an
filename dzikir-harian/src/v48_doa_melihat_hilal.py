"""48 · Doa melihat hilal (HR. Tirmidzi 3451). Gaya: peta astronomi — bagan bintang, hilal tumbuh perlahan."""
from common import *

NAME = "48_doa_melihat_hilal"
LIGHT = (232, 238, 246); CYAN = (150, 200, 230); GOLD = (244, 214, 146); NAVY = (12, 22, 44)
PH = [("اللَّهُمَّ أَهْلِلْهُ عَلَيْنَا بِالْيُمْنِ وَالْإِيمَانِ", "Allaahumma ahlilhu ‘alainaa bil yumni wal iimaan",
       "Ya Allah, terbitkanlah hilal ini atas kami dengan keberkahan dan keimanan", 76),
      ("وَالسَّلَامَةِ وَالْإِسْلَامِ", "was salaamati wal islaam", "dengan keselamatan dan Islam", 94),
      ("رَبِّي وَرَبُّكَ اللهُ", "rabbii wa rabbukallaah", "Rabbku dan Rabbmu (wahai hilal) adalah Allah", 98)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["hilal1", "hilal2", "hilal3"] * 3, 9.4, 1.3)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CC = (540, 1170); RR = 390; MR = 150


def phase(t):
    if FLAGS["cover"]: return 0.8
    return 0.04 + 0.96 * ease(lin(t, SEQ[0][0], SEQ[-1][1] + 0.5))


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(48)
    n = value_noise(W // 4, H // 4, 40, 3, 481)
    bg = np.array(NAVY, np.float32)[None, None] * (0.85 + 0.3 * n[..., None])
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    stars = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.5, 2.6)) for _ in range(380)]
    for x, y, s in stars:
        d.ellipse((x - s, y - s, x + s, y + s), fill=(230, 236, 255, int(80 + 60 * s)))
    # rasi bintang
    for cons in ([(120, 760), (200, 700), (260, 740), (330, 690), (380, 600)], [(820, 1640), (900, 1700), (960, 1620), (1010, 1700)], [(90, 1640), (170, 1700), (150, 1780)]):
        d.line(cons, fill=CYAN + (90,), width=2)
        for x, y in cons: d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=LIGHT + (230,))
    # kisi koordinat (garis lintang lengkung)
    for k in range(-3, 4):
        d.arc((-600, 300 + k * 260, W + 600, 2400 + k * 260), 230, 310, fill=CYAN + (12,), width=1)
    _c["bg"] = im
    # cincin bagan (diputar per frame)
    S = 2; sz = (RR + 60) * 2
    ring = Image.new("RGBA", (sz * S, sz * S), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
    o = sz * S / 2
    for r, a in ((RR, 150), (RR - 34, 90), (RR - 120, 50)):
        rd.ellipse((o - r * S, o - r * S, o + r * S, o + r * S), outline=CYAN + (a,), width=2 * S)
    for deg in range(0, 360, 5):
        ang = math.radians(deg); L = 22 if deg % 30 == 0 else (14 if deg % 10 == 0 else 8)
        x0 = o + math.cos(ang) * RR * S; y0 = o + math.sin(ang) * RR * S
        x1 = o + math.cos(ang) * (RR - L) * S; y1 = o + math.sin(ang) * (RR - L) * S
        rd.line([(x0, y0), (x1, y1)], fill=CYAN + (170,), width=2 * S)
    for deg in range(0, 360, 30):
        ang = math.radians(deg)
        rd.line([(o + math.cos(ang) * (MR + 30) * S, o + math.sin(ang) * (MR + 30) * S), (o + math.cos(ang) * (RR - 120) * S, o + math.sin(ang) * (RR - 120) * S)], fill=CYAN + (40,), width=S)
    ring = ring.resize((sz, sz), Image.LANCZOS)
    for deg in range(0, 360, 30):
        ang = math.radians(deg - 90)
        lab = text_img(f"{deg}°", "sans", 20, CYAN + (220,), weight=600)
        lab = lab.rotate(-deg, Image.BICUBIC, expand=True)
        ring.alpha_composite(lab, (int(sz / 2 + math.cos(ang) * (RR + 30) - lab.width / 2), int(sz / 2 + math.sin(ang) * (RR + 30) - lab.height / 2)))
    _c["ring"] = ring
    # tekstur bulan
    mn = value_noise(MR * 2, MR * 2, 18, 4, 482)
    _c["mtex"] = mn
    return _c


def moon(p, t):
    A = assets()
    S = 2; sz = MR * 2 + 120
    P = 6; N = MR * 2 + P * 2
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    dx = xx - MR - P; dy = yy - MR - P
    disc = (dx ** 2 + dy ** 2) <= MR * MR
    s = p * MR * 0.40
    cut = ((dx + s) ** 2 + dy ** 2) <= MR * MR       # cakram bayangan bergeser ke kiri
    lit = disc & ~cut
    tex = np.pad(0.82 + 0.25 * A["mtex"], P, mode="edge")
    rgb = np.zeros((N, N, 3), np.float32)
    rgb[:] = np.array((38, 50, 78), np.float32) * tex[..., None]          # cahaya bumi
    litc = np.array((255, 244, 214), np.float32) * tex[..., None]
    lm = lit.astype(np.float32)
    lm = np.asarray(Image.fromarray((lm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    rgb = rgb * (1 - lm[..., None]) + litc * lm[..., None]
    al = np.asarray(Image.fromarray((disc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)))
    im = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), al]))
    return im, s


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    p = phase(t)
    rot = (t * 3) % 360
    ring = A["ring"].rotate(rot, Image.BICUBIC)
    paste(c, ring, CC[0], CC[1], 1)
    # cincin dalam: garis putus orbit
    d = ImageDraw.Draw(c, "RGBA")
    for k in range(72):
        a0 = math.radians(k * 5 - rot * 0.6)
        if k % 2: continue
        r = RR - 70
        d.arc((CC[0] - r, CC[1] - r, CC[0] + r, CC[1] + r), math.degrees(a0), math.degrees(a0) + 3, fill=GOLD + (120,), width=2)
    paste(c, radial_glow(int(260 + 160 * p), (255, 236, 190, int(40 + 120 * p)), 1.4), CC[0] + MR * 0.6, CC[1], 1)
    mim, s = moon(p, t)
    paste(c, mim, CC[0], CC[1], 1)
    # anotasi bagan
    il = p * 4.5
    lx, ly = CC[0] + MR * 0.92, CC[1] - MR * 0.42
    d.line([(lx, ly), (lx + 90, ly - 110), (lx + 210, ly - 110)], fill=GOLD + (220,), width=2)
    d.ellipse((lx - 6, ly - 6, lx + 6, ly + 6), outline=GOLD + (255,), width=2)
    paste(c, text_img("HILAL", "sans", 26, GOLD, weight=700, track=5), lx + 150, ly - 136, 1)
    paste(c, text_img(f"iluminasi {il:0.1f}%", "sans", 22, LIGHT, weight=500), lx + 150, ly - 86, 0.9)
    tx, ty = 110, 1630
    for j, (k, v) in enumerate((("FASE", "BULAN SABIT MUDA"), ("WAKTU", "SETELAH MAGHRIB"), ("ARAH", "UFUK BARAT"))):
        paste(c, text_img(k, "sans", 20, CYAN, weight=700, track=4), tx, ty + j * 52, 1, anchor="l")
        paste(c, text_img(v, "sans", 24, LIGHT, weight=500, track=1), tx + 120, ty + j * 52, 1, anchor="l")
    paste(c, text_img("BAGAN HILAL · AWAL BULAN HIJRIAH", "sans", 22, CYAN, weight=700, track=4), W / 2, CC[1] - RR - 70, 0.9)
    card_intro(c, t, 48, "Doa Melihat Hilal", "Menyambut bulan baru Hijriah", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat hilal tampak di ufuk barat,", "serif", 56, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("sambut bulan baru dengan doa…", "hand", 62, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 330, LIGHT, GOLD, t1 + 0.1, shadow=1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 3, 6))
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, rnd, 3, 610, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bulan baru, iman baru", "serif", 70, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("Rabbku dan Rabbmu adalah Allah", "serif", 56, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 190, W - 50, 1720), (10, 18, 36), 244)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam apabila melihat hilal, beliau berdoa: “Allaahumma ahlilhu ‘alainaa bil yumni wal iimaan, was salaamati wal islaam, rabbii wa rabbukallaah.”",
              "HR. TIRMIDZI NO. 3451 · HASAN", LIGHT, GOLD, y=860, size=46, label="DALIL", says="Thalhah bin ‘Ubaidillah radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=481, lfo=0.04, depth=0.3) * 0.012
    k = np.clip((u - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0]), 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u + ph) * a for f, a, ph in ((130.8, 0.5, 0), (196, 0.35, 1), (261.6, 0.25, 2), (329.6, 0.2 * k.mean(), 3))) * 0.026 * np.clip(u / 5, 0, 1)
    shimmer = np.sin(2 * np.pi * 1046.5 * u) * np.sin(2 * np.pi * 0.3 * u) ** 2 * 0.004 * k
    x += np.stack([pad + shimmer, pad * 0.96 - shimmer], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 480 + i), e + 0.1, 0.08, pan=math.sin(i) * 0.6)
    place(s, sfx("sparkle", 499), T_MSG[0], 0.24)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.28), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Melihat Hilal (Awal Bulan Hijriah) 🌙
Seri Dzikir Harian #48

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "Ya Allah, terbitkanlah hilal ini atas kami dengan keberkahan dan keimanan, dengan keselamatan dan Islam. Rabbku dan Rabbmu (wahai hilal) adalah Allah."

📖 Dalil
Thalhah bin 'Ubaidillah radhiyallahu 'anhu berkata: Nabi shallallahu 'alaihi wa sallam apabila melihat hilal, beliau berdoa: "Allaahumma ahlilhu 'alainaa bil yumni wal iimaan, was salaamati wal islaam, rabbii wa rabbukallaah." (HR. Tirmidzi no. 3451, hasan)

Amalkan setiap awal bulan Hijriah — terutama menyambut Ramadhan, Syawal dan Dzulhijjah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamelihathilal #hilal #bulanhijriah #ramadhan #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 48", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Melihat", "serif", 128, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Hilal", "serif", 128, LIGHT, weight=600), W / 2, 478)
    paste(im, text_img("menyambut bulan baru Hijriah", "sans", 42, GOLD, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
