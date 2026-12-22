"""38 · Allaahumma innii as-alukal hudaa wat tuqaa wal ‘afaafa wal ghinaa (HR. Muslim 2721). Gaya: papan neon — empat ikon menyala satu per satu."""
from common import *
from PIL import ImageChops

NAME = "38_doa_huda_tuqa_afaf_ghina"
WALL = (18, 14, 22); LIGHT = (244, 238, 250); PINKN = (255, 110, 190)
ICONS = [  # (kunci, label, warna, posisi)
    ("compass", "PETUNJUK", (90, 220, 255), (290, 880)),
    ("shield", "TAKWA", (130, 255, 160), (790, 880)),
    ("lily", "KESUCIAN DIRI", (255, 120, 200), (290, 1330)),
    ("wheat", "KECUKUPAN", (255, 200, 90), (790, 1330)),
]
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَىٰ", "Allaahumma innii as-alukal hudaa", "Ya Allah, sungguh aku memohon kepada-Mu petunjuk", 76),
      ("وَالتُّقَىٰ", "wat tuqaa", "dan ketakwaan", 90),
      ("وَالْعَفَافَ", "wal ‘afaafa", "dan kesucian diri", 90),
      ("وَالْغِنَىٰ", "wal ghinaa", "dan kecukupan (tidak bergantung pada manusia)", 90),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَىٰ، وَالتُّقَىٰ، وَالْعَفَافَ، وَالْغِنَىٰ", "Allaahumma innii as-alukal hudaa wat tuqaa wal ‘afaafa wal ghinaa",
       "Ya Allah, aku memohon kepada-Mu petunjuk, ketakwaan, kesucian diri, dan kecukupan", 62)]
SEQ, t1 = seq(["huda1", "huda2", "huda3", "huda4", "huda", "huda"], 5.2, 1.8)
PHS = PH[:4] + [PH[4], PH[4]]
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
IS = 400   # ukuran kanvas ikon


def draw_icon(key):
    S = 3; im = Image.new("L", (IS * S, IS * S), 0); d = ImageDraw.Draw(im)
    c = IS * S / 2; w = 9 * S
    def P(x, y): return (c + x * S, c + y * S)
    if key == "compass":
        d.ellipse((c - 140 * S, c - 140 * S, c + 140 * S, c + 140 * S), outline=255, width=w)
        for a in range(0, 360, 30):
            r0 = 118 if a % 90 else 104
            d.line([P(r0 * math.cos(math.radians(a)), r0 * math.sin(math.radians(a))), P(130 * math.cos(math.radians(a)), 130 * math.sin(math.radians(a)))], fill=255, width=w // 2)
        star = [P(0, -96), P(20, -20), P(96, 0), P(20, 20), P(0, 96), P(-20, 20), P(-96, 0), P(-20, -20)]
        d.line(star + [star[0]], fill=255, width=w, joint="curve")
        d.line([P(0, -96), P(0, 96)], fill=255, width=w // 2)
    elif key == "shield":
        pts = [P(0, -140), P(115, -100), P(110, 10), P(70, 90), P(0, 140), P(-70, 90), P(-110, 10), P(-115, -100), P(0, -140)]
        d.line(pts, fill=255, width=w, joint="curve")
        inner = [P(x * 0.68, y * 0.68 + 4) for x, y in [(0, -140), (115, -100), (110, 10), (70, 90), (0, 140), (-70, 90), (-110, 10), (-115, -100), (0, -140)]]
        d.line(inner, fill=255, width=w // 2, joint="curve")
        d.line([P(-40, 0), P(-8, 32), P(48, -34)], fill=255, width=w, joint="curve")
    elif key == "lily":
        d.line([P(0, 20), P(0, 140)], fill=255, width=w)
        d.arc((c - 90 * S, c + 40 * S, c + 10 * S, c + 140 * S), 270, 360, fill=255, width=w // 2)
        for ang in (-38, 0, 38):
            pts = []
            for k in range(41):
                u = k / 40; th = math.pi * u
                rr = 120 * math.sin(th) ** 0.7
                x = 34 * math.sin(2 * th) * (1 if u < 0.5 else 1)
                lx = (u - 0.5) * 70 * math.sin(th)
                px, py = lx, -rr
                a = math.radians(ang)
                pts.append(P(px * math.cos(a) - py * math.sin(a), (px * math.sin(a) + py * math.cos(a)) + 20))
            d.line(pts, fill=255, width=w, joint="curve")
        d.ellipse((c - 10 * S, c + 6 * S, c + 10 * S, c + 26 * S), fill=255)
    elif key == "wheat":
        d.line([P(0, -130), P(0, 140)], fill=255, width=w)
        for i in range(5):
            y = -100 + i * 42
            for sgn in (-1, 1):
                cx, cy = sgn * 34, y + 10
                g = Image.new("L", im.size, 0); gd = ImageDraw.Draw(g)
                gd.ellipse((c + (cx - 18) * S, c + (cy - 34) * S, c + (cx + 18) * S, c + (cy + 34) * S), outline=255, width=w // 2 + 2)
                g = g.rotate(-sgn * 32, center=(c + cx * S, c + cy * S), resample=Image.BICUBIC)
                im = ImageChops.lighter(im, g); d = ImageDraw.Draw(im)
        d.ellipse((c - 16 * S, c - 166 * S, c + 16 * S, c - 112 * S), outline=255, width=w // 2 + 2)
    return im.resize((IS, IS), Image.LANCZOS)


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 90, 4, seed=38)
    a = np.zeros((H, W, 3), np.float32)
    for ch in range(3): a[..., ch] = WALL[ch] * (0.8 + 0.5 * n)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # bata samar
    bh, bw = 70, 180
    row = (yy // bh).astype(int)
    mort = ((yy % bh) < 4) | (((xx + (row % 2) * bw / 2) % bw) < 4)
    a[mort] *= 0.55
    vig = 1 - 0.6 * (((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2) * 2.2
    a *= np.clip(vig, 0.25, 1)[..., None]
    _c["bg"] = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    _c["icons"] = {}
    for key, lab, col, pos in ICONS:
        m = draw_icon(key)
        _c["icons"][key] = (m, m.filter(ImageFilter.GaussianBlur(6)), m.filter(ImageFilter.GaussianBlur(22)))
    return _c


def neon(m, col, a, white=0.65):
    core, g1, g2 = m
    out = Image.new("RGBA", core.size, (0, 0, 0, 0))
    for msk, cc, k in ((g2, col, 1.4), (g1, col, 1.2), (core, mix(col, (255, 255, 255), white), 1.0)):
        lay = Image.new("RGBA", core.size, cc + (0,))
        lay.putalpha(Image.fromarray((np.minimum(np.asarray(msk, np.float32) * k, 255) * a).astype(np.uint8)))
        out.alpha_composite(lay)
    return out


def flick(t, t0):
    """menyala dengan kedipan khas lampu neon."""
    if FLAGS["cover"]: return 1.0
    if t < t0: return 0.0
    u = t - t0
    if u > 0.9: return 1.0
    pat = [0, 1, 0.2, 1, 0, 0, 1, 0.5, 1]
    return pat[min(int(u / 0.1), len(pat) - 1)]


def frame(t):
    A = assets()
    c = A["bg"].copy()
    for i, (key, lab, col, (x, y)) in enumerate(ICONS):
        on = flick(t, SEQ[i][0] + 0.1)
        hum = 1 - 0.04 * (math.sin(t * 37 + i) > 0.97)
        # versi mati (tabung kaca redup)
        off = neon(A["icons"][key], (70, 64, 80), 0.55, white=0.2)
        c.alpha_composite(off, (x - IS // 2, y - IS // 2))
        if on > 0:
            c.alpha_composite(neon(A["icons"][key], col, on * hum), (x - IS // 2, y - IS // 2))
            # pantulan cahaya pada dinding
            paste(c, radial_glow(330, col + (int(46 * on),), 1.3), x, y, 1)
        lt = text_img(lab, "sans", 30, mix((90, 84, 100), col, on), weight=700, track=6)
        paste(c, lt, x, y + 210, 1)
        # sorot saat diulang bersama
        hl = max(window(t, SEQ[4][0], SEQ[4][1], 0.2, 0.3), window(t, SEQ[5][0], SEQ[5][1], 0.2, 0.3))
        if hl > 0:
            seg = (SEQ[4] if t < SEQ[5][0] else SEQ[5])
            ph = (t - seg[0]) / (seg[1] - seg[0])
            if int(ph * 4.0 + 0.15) == i:
                paste(c, radial_glow(420, col + (90,), 1.2), x, y, hl)
    card_intro(c, t, 38, "Empat Permintaan Terbaik", "Doa harian Rasulullah", LIGHT, PINKN, y=380)
    if not FLAGS["cover"]:
        show_seq(c, t, SEQ, PHS, 330, LIGHT, PINKN, t1 + 0.1)
        counter_dots(c, sum(t >= s for s, e, n in SEQ[4:]), 2, 712, PINKN) if SEQ[4][0] - 0.3 < t < t1 + 0.1 else None
        paste(c, text_img("Ulangi bersama", "hand", 46, PINKN), W / 2, 150, window(t, SEQ[4][0] - 0.3, t1 + 0.1, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Empat hal", "serif", 70, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("yang dirangkum dalam satu doa", "serif", 56, PINKN, weight=600), W / 2, 390, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 220, W - 60, 1580), (10, 8, 14), 246)
    card_text(c, t, *T_FAD, "“Allaahumma innii as-alukal hudaa wat tuqaa wal ‘afaafa wal ghinaa.”  (Ya Allah, sungguh aku memohon kepada-Mu petunjuk, ketakwaan, kesucian diri, dan kecukupan.)",
              "HR. MUSLIM NO. 2721", LIGHT, PINKN, y=880, size=46, label="DALIL",
              says="Dari Abdullah bin Mas‘ud radhiyallahu ‘anhu, Nabi shallallahu ‘alaihi wa sallam biasa berdoa:")
    card_outro(c, t, *T_OUT, LIGHT, PINKN, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    hum = (np.sin(2 * np.pi * 100 * u) * 0.5 + np.sin(2 * np.pi * 200 * u) * 0.25 + np.sin(2 * np.pi * 300 * u) * 0.1) * 0.006
    x = noise_bed(DUR, 120, 900, seed=381, lfo=0.05, depth=0.3) * 0.025 + np.stack([hum, hum], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3), (261.6, 0.2))) * 0.025 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(4):
        t0 = SEQ[i][0] + 0.1
        for j, on in enumerate([0, 1, 0.2, 1, 0, 0, 1, 0.5, 1]):
            if on == 1: place(s, sfx("tick", i * 10 + j), t0 + j * 0.1, 0.12)
        place(s, sfx("thump", i), t0 + 0.6, 0.12)
    place(s, sfx("sparkle", 4), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Empat Permintaan Terbaik dalam Satu Doa 💡
Seri Dzikir Harian #38

{PH[4][0]}

{PH[4][1]}

Artinya: "{PH[4][2]}."

🧭 Al-Hudaa — petunjuk
🛡️ At-Tuqaa — ketakwaan
🌸 Al-'Afaaf — kesucian diri dari yang haram
🌾 Al-Ghinaa — kecukupan, tidak bergantung pada manusia

📖 Dalil
Dari Abdullah bin Mas'ud radhiyallahu 'anhu, Nabi shallallahu 'alaihi wa sallam biasa berdoa: "Allaahumma innii as-alukal hudaa wat tuqaa wal 'afaafa wal ghinaa." (HR. Muslim no. 2721)

Pendek, mudah dihafal, dan mencakup kebaikan agama serta dunia. Amalkan setiap hari 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaharian #doapetunjuk #hudatuqa #doanabi #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 38", "sans", 32, PINKN, weight=700, track=7), W / 2, 230)
    paste(im, text_img("Empat Permintaan", "serif", 108, LIGHT, weight=600), W / 2, 360)
    paste(im, text_img("Terbaik", "serif", 108, LIGHT, weight=600), W / 2, 480)
    paste(im, text_img("petunjuk · takwa · kesucian · kecukupan", "sans", 36, PINKN, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
