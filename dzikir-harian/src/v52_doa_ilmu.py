"""52 · Doa memohon ilmu (QS. Thaha 114; HR. Ibnu Majah 925). Gaya: perpustakaan — rak terisi buku satu per satu, tiga lencana menyala."""
from common import *

NAME = "52_doa_memohon_ilmu_bermanfaat"
LIGHT = (248, 238, 220); GOLD = (232, 186, 100); WOOD = (92, 58, 36)
PH = [("رَبِّ زِدْنِي عِلْمًا", "Rabbi zidnii ‘ilmaa", "Wahai Rabbku, tambahkanlah ilmu kepadaku", 110),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، وَرِزْقًا طَيِّبًا، وَعَمَلًا مُتَقَبَّلًا",
       "Allaahumma innii as’aluka ‘ilman naafi‘an, wa rizqan thayyiban, wa ‘amalan mutaqabbalaa",
       "Ya Allah, aku memohon kepada-Mu ilmu yang bermanfaat, rezeki yang baik, dan amal yang diterima", 50)]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["ilmu1"] * 3 + ["ilmu2"] * 3, 9.4, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 13.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SX0, SX1 = 120, 960
SHELVES = [1000, 1250, 1500]          # garis dasar tiap rak
BADGE_T = [SEQ[3][0] + 0.5, SEQ[3][0] + 2.4, SEQ[3][0] + 4.0]


def fill(t):
    if FLAGS["cover"]: return 1.0
    v = 0
    for i, (s, e, nm) in enumerate(SEQ):
        v += clamp((t - s) / (e - s + 0.4)) / 6
    return v


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(52)
    pal = [(128, 36, 40), (34, 56, 96), (40, 92, 70), (176, 128, 52), (100, 60, 40), (70, 40, 80), (150, 70, 50), (30, 80, 100)]
    books = []
    for sy in SHELVES:
        x = SX0 + 14
        while True:
            w = int(rng.uniform(26, 50)); h = int(rng.uniform(150, 205))
            if x + w > SX1 - 14: break
            lean = 0
            if rng.random() < 0.06 and x + w + 40 < SX1 - 14: lean = rng.uniform(6, 12)
            books.append((x, sy, w, h, pal[rng.integers(len(pal))], lean, rng.integers(0, 3)))
            x += w + (16 if lean else 2)
    _c["books"] = books
    sprites = []
    for (x, sy, w, h, col, lean, deco) in books:
        S = 2; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 4 * S, fill=col + (255,), outline=tuple(int(v * 0.6) for v in col) + (255,), width=2 * S)
        d.rectangle((2 * S, 0, 6 * S, h * S), fill=tuple(min(255, int(v * 1.25)) for v in col) + (255,))
        g = (226, 186, 110, 255)
        if deco == 0:
            for yy in (18, 26, h - 26, h - 18): d.line([(4 * S, yy * S), (w * S - 4 * S, yy * S)], fill=g, width=2 * S)
            d.rectangle((w * S * 0.25, h * S * 0.35, w * S * 0.75, h * S * 0.55), outline=g, width=S)
        elif deco == 1:
            d.rectangle((0, h * S * 0.12, w * S, h * S * 0.22), fill=(30, 22, 18, 255))
            d.rectangle((0, h * S * 0.78, w * S, h * S * 0.88), fill=(30, 22, 18, 255))
            d.ellipse((w * S * 0.3, h * S * 0.45, w * S * 0.7, h * S * 0.45 + w * S * 0.4), outline=g, width=S * 2)
        else:
            for yy in range(30, h - 30, 12): d.line([(w * S * 0.3, yy * S), (w * S * 0.7, yy * S)], fill=g, width=S)
        sprites.append(im.resize((w, h), Image.LANCZOS))
    _c["spr"] = sprites
    n = value_noise(W // 4, H // 4, 30, 3, 521)
    bg = np.array((48, 30, 20), np.float32)[None, None] * (0.85 + 0.3 * n[..., None])
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    # lemari kayu
    d.rectangle((SX0 - 30, SHELVES[0] - 250, SX1 + 30, SHELVES[-1] + 40), fill=(30, 18, 12, 255))
    d.rectangle((SX0, SHELVES[0] - 230, SX1, SHELVES[-1]), fill=(40, 26, 18, 255))
    for sy in SHELVES:
        d.rectangle((SX0 - 30, sy, SX1 + 30, sy + 22), fill=WOOD + (255,))
        d.line([(SX0 - 30, sy), (SX1 + 30, sy)], fill=(140, 96, 60, 255), width=3)
    for x in (SX0 - 30, SX1):
        d.rectangle((x, SHELVES[0] - 250, x + 30, SHELVES[-1] + 40), fill=WOOD + (255,))
    d.rectangle((SX0 - 50, SHELVES[0] - 270, SX1 + 50, SHELVES[0] - 240), fill=(110, 72, 44, 255))
    _c["bg"] = im
    return _c


def icon(d, kind, x, y, col):
    if kind == 0:
        d.polygon([(x - 34, y - 16), (x, y - 6), (x, y + 26), (x - 34, y + 16)], outline=col, fill=None, width=4)
        d.polygon([(x + 34, y - 16), (x, y - 6), (x, y + 26), (x + 34, y + 16)], outline=col, fill=None, width=4)
    elif kind == 1:
        d.line([(x, y + 30), (x, y - 26)], fill=col, width=4)
        for k in range(4):
            yy = y - 20 + k * 12
            d.ellipse((x - 18, yy - 6, x - 2, yy + 6), fill=col); d.ellipse((x + 2, yy - 6, x + 18, yy + 6), fill=col)
    else:
        pts = [(x + 30 * math.cos(math.radians(-90 + 72 * k)) * (1 if j == 0 else 0.45), y + 30 * math.sin(math.radians(-90 + 72 * k)) * (1 if j == 0 else 0.45)) for k in range(5) for j in (0,)]
        star = []
        for k in range(10):
            r = 30 if k % 2 == 0 else 13
            a = math.radians(-90 + 36 * k); star.append((x + r * math.cos(a), y + r * math.sin(a)))
        d.polygon(star, fill=col)


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    f = fill(t)
    nb = len(A["books"])
    paste(c, radial_glow(700, (255, 200, 120, int(40 + 90 * f)), 1.2), W / 2, 1150, 1)
    for i, (x, sy, w, h, col, lean, deco) in enumerate(A["books"]):
        ti = i / nb
        k = clamp((f - ti) * nb / 1.5)
        if k <= 0: continue
        drop = (1 - back_out(k)) * 120
        spr = A["spr"][i]
        if lean:
            spr = spr.rotate(-lean, Image.BICUBIC, expand=True)
            c.alpha_composite(spr, (int(x), int(sy - spr.height - drop)))
        else:
            c.alpha_composite(spr, (int(x), int(sy - h - drop)))
    # lencana
    d = ImageDraw.Draw(c, "RGBA")
    labs = ["Ilmu yang\nbermanfaat", "Rezeki\nyang baik", "Amal yang\nditerima"]
    for j in range(3):
        bx = 230 + j * 310; by = 1680
        on = 1.0 if cov else ease(lin(t, BADGE_T[j], BADGE_T[j] + 0.6))
        base = mix((90, 70, 54), GOLD, on)
        if on > 0: paste(c, radial_glow(150, (255, 210, 130, int(150 * on)), 1.2), bx, by, 1)
        d.ellipse((bx - 58, by - 58, bx + 58, by + 58), fill=(36, 24, 18, 255), outline=base + (255,), width=4)
        icon(d, j, bx, by, base + (255,))
        paste(c, text_img(labs[j], "sans", 24, mix((150, 130, 110), LIGHT, on), weight=600, gap=1.1), bx, by + 100, 1)
    tdn = np.zeros((720, W, 4), np.uint8); tdn[..., 3] = (np.clip(1 - np.arange(720) / 720, 0, 1) * 110).astype(np.uint8)[:, None]
    c.alpha_composite(Image.fromarray(tdn))
    card_intro(c, t, 52, "Doa Memohon Ilmu", "Dari Al-Qur’an & Sunnah", LIGHT, GOLD, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ilmu adalah cahaya,", "serif", 62, LIGHT, weight=500), W / 2, 300, a)
        paste(c, text_img("mintalah kepada Pemiliknya…", "hand", 64, GOLD), W / 2, 395, a)
        show_seq(c, t, SEQ, [PH[0]] * 3 + [PH[1]] * 3, 320, LIGHT, GOLD, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= SEQ[i][0] for i in range(6))
            counter_dots(c, n if n <= 3 else n - 3, 3, 700, GOLD)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ilmu yang bermanfaat,", "serif", 68, LIGHT, weight=600), W / 2, 300, a)
            paste(c, text_img("amal yang tak terputus", "serif", 68, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 160, W - 50, 1780), (28, 18, 12), 244)
    card_text(c, t, *T_FAD, "Allah Ta‘ala berfirman: “…dan katakanlah: Ya Rabbku, tambahkanlah ilmu kepadaku.” (QS. Thaha: 114)\n\nUmmu Salamah radhiyallahu ‘anha berkata: Nabi shallallahu ‘alaihi wa sallam setelah salam shalat Subuh berdoa: “Allaahumma innii as’aluka ‘ilman naafi‘an, wa rizqan thayyiban, wa ‘amalan mutaqabbalaa.” (HR. Ibnu Majah no. 925)",
              "QS. THAHA: 114 · HR. IBNU MAJAH NO. 925", LIGHT, GOLD, y=920, size=40, label="DALIL", says="")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 1200, seed=521, lfo=0.03, depth=0.2) * 0.02      # ruang perpustakaan
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.35), (220, 0.25), (277.2, 0.12))) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    A = assets(); nb = len(A["books"])
    # bunyi buku diletakkan, mengikuti laju pengisian
    ts = np.linspace(SEQ[0][0], SEQ[-1][1], 1400)
    fv = np.array([fill(tt) for tt in ts])
    last = -1
    for tt, fvv in zip(ts, fv):
        k = int(fvv * nb / 3)
        if k > last:
            last = k
            place(s, sfx("thump", 520 + k), tt + 0.3, 0.06, pan=np.random.default_rng(k).uniform(-0.6, 0.6))
    for j, bt in enumerate(BADGE_T):
        place(s, sfx("sparkle", 530 + j), bt, 0.16)
    place(s, sfx("paper", 539), T_MSG[0], 0.15)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Ilmu yang Bermanfaat 📚
Seri Dzikir Harian #52

1️⃣ {PH[0][0]}
{PH[0][1]}
"{PH[0][2]}" (QS. Thaha: 114)

2️⃣ {PH[1][0]}
{PH[1][1]}
"{PH[1][2]}" (HR. Ibnu Majah no. 925)

📖 Dalil
Allah Ta'ala berfirman: "…dan katakanlah: Ya Rabbku, tambahkanlah ilmu kepadaku." (QS. Thaha: 114)
Ummu Salamah radhiyallahu 'anha berkata: Nabi shallallahu 'alaihi wa sallam setelah salam shalat Subuh berdoa: "Allaahumma innii as'aluka 'ilman naafi'an, wa rizqan thayyiban, wa 'amalan mutaqabbalaa." (HR. Ibnu Majah no. 925)

Cocok dibaca sebelum belajar, ujian, mengaji, dan setiap selesai shalat Subuh 🤍

💾 Simpan · 📤 Bagikan (kirim ke teman yang sedang belajar)
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doabelajar #doamenuntutilmu #rabbizidniilma #ilmubermanfaat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 52", "sans", 32, GOLD, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Doa Memohon", "serif", 128, LIGHT, weight=600), W / 2, 350)
    paste(im, text_img("Ilmu", "serif", 128, LIGHT, weight=600), W / 2, 478)
    paste(im, text_img("rabbi zidnii ‘ilmaa", "sans", 46, GOLD, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
