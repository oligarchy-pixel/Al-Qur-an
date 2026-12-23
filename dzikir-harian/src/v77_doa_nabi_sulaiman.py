"""77 · Doa syukur Nabi Sulaiman (QS. An-Naml: 19). Gaya: ilustrasi alam makro — barisan semut di atas daun, latar bokeh."""
from common import *

NAME = "77_doa_syukur_nabi_sulaiman"
INK = (250, 246, 230); ACC = (250, 214, 110)
PH = [("رَبِّ أَوْزِعْنِي أَنْ أَشْكُرَ نِعْمَتَكَ", "Rabbi auzi‘nii an asykura ni‘matak", "Ya Rabbku, ilhamkanlah aku untuk mensyukuri nikmat-Mu", 88),
      ("الَّتِي أَنْعَمْتَ عَلَيَّ وَعَلَى وَالِدَيَّ وَأَنْ أَعْمَلَ صَالِحًا تَرْضَاهُ", "allatii an‘amta ‘alayya wa ‘alaa waalidayya wa an a‘mala shaalihan tardhaah",
       "yang Engkau anugerahkan kepadaku & orang tuaku, dan agar aku beramal shalih yang Engkau ridhai", 58),
      ("وَأَدْخِلْنِي بِرَحْمَتِكَ فِي عِبَادِكَ الصَّالِحِينَ", "wa adkhilnii bi rahmatika fii ‘ibaadikash shaalihiin", "dan masukkanlah aku dengan rahmat-Mu ke dalam golongan hamba-hamba-Mu yang shalih", 80)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.4) for p in PH] * 2, 10.0, 1.4)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NEST = (860, 1640)


def path_pt(u):
    """lintasan semut menyusuri tulang daun dari kiri atas ke sarang."""
    x = 120 + u * 760
    y = 820 + u * 820 + 120 * math.sin(u * math.pi * 1.4)
    return x, y


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array((40, 70, 50)) * (1 - g) + np.array((90, 120, 60)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    # bokeh
    bk = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bk)
    rng = np.random.default_rng(771)
    for _ in range(40):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(30, 110)
        col = [(250, 240, 170), (180, 230, 140), (255, 210, 150)][int(rng.integers(3))]
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(rng.uniform(30, 80)),))
    im.alpha_composite(bk.filter(ImageFilter.GaussianBlur(10)))
    # daun besar
    leaf = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(leaf)
    pts = []
    for u in np.linspace(0, 1, 60):
        x, y = path_pt(u); w = 330 * math.sin(math.pi * u) ** 0.8
        pts.append((x - w * 0.8, y + w * 0.35))
    pts2 = []
    for u in np.linspace(1, 0, 60):
        x, y = path_pt(u); w = 330 * math.sin(math.pi * u) ** 0.8
        pts2.append((x + w * 0.8, y - w * 0.35))
    d.polygon(pts + pts2, fill=(96, 168, 74, 255))
    leaf = leaf.filter(ImageFilter.GaussianBlur(1))
    a = np.asarray(leaf).astype(np.float32)
    n = value_noise(W // 4, H // 4, 10, 3, 772)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    a[..., :3] *= (0.85 + 0.25 * n[..., None])
    leaf = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(leaf)
    vein = [path_pt(u) for u in np.linspace(0, 1, 60)]
    d.line(vein, fill=(200, 230, 150, 255), width=10, joint="curve")
    for u in np.linspace(0.1, 0.9, 9):
        x, y = path_pt(u); w = 300 * math.sin(math.pi * u) ** 0.8
        for sgn in (-1, 1):
            d.line([(x, y), (x + sgn * w * 0.7, y - sgn * w * 0.32 - 60)], fill=(150, 200, 110, 255), width=4)
    sh = leaf.copy(); sh = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.asarray(leaf)[..., 3] * 0.5).astype(np.uint8)])).filter(ImageFilter.GaussianBlur(20))
    im.alpha_composite(sh, (20, 30)); im.alpha_composite(leaf)
    # sarang semut (gundukan tanah)
    d = ImageDraw.Draw(im)
    d.ellipse((NEST[0] - 190, NEST[1] - 90, NEST[0] + 190, NEST[1] + 110), fill=(150, 104, 66))
    d.ellipse((NEST[0] - 130, NEST[1] - 120, NEST[0] + 130, NEST[1] + 40), fill=(170, 120, 76))
    d.ellipse((NEST[0] - 30, NEST[1] - 70, NEST[0] + 30, NEST[1] - 40), fill=(60, 40, 26))
    _c["bg"] = im
    return _c


def ant(d, x, y, ang, t, ph, carry):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda dx, dy: (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
    col = (40, 22, 16, 255)
    for k, dx in enumerate((-10, 0, 10)):
        sw = 7 * math.sin(t * 18 + ph + k * 2)
        for sgn in (-1, 1):
            d.line([P(dx, 0), P(dx + sw * sgn, 18 * sgn), P(dx + sw * sgn + 6, 26 * sgn)], fill=col, width=3)
    for dx, r in ((-18, 11), (0, 7), (16, 9)):
        cx, cy = P(dx, 0); d.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=col)
    for sgn in (-1, 1):
        d.line([P(22, 0), P(34, 10 * sgn), P(40, 6 * sgn)], fill=col, width=2)
    if carry:
        cx, cy = P(32, 0); d.ellipse((cx - 10, cy - 8, cx + 10, cy + 8), fill=carry + (255,))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # banyak semut seiring bacaan
    prog = 1.0 if cov else clamp((t - SEQ[0][0] + 0.5) / (SEQ[-1][1] + 0.5 - SEQ[0][0]))
    n_ant = int(4 + 8 * prog)
    speed = 0.035
    seeds = [(230, 190, 110), (250, 240, 220), (220, 120, 70)]
    for i in range(n_ant):
        u = (t * speed + (i * 0.6180339) % 1) % 1
        x, y = path_pt(u); x2, y2 = path_pt(min(1, u + 0.01))
        ang = math.atan2(y2 - y, x2 - x)
        ant(d, x, y, ang, t, i * 1.3, seeds[i % 3] if i % 2 == 0 else None)
    # tumpukan biji di sarang bertambah
    pile = int(30 * prog)
    rng = np.random.default_rng(773)
    for j in range(pile):
        a = rng.uniform(math.pi * 1.05, math.pi * 1.95); r = rng.uniform(40, 150)
        x, y = NEST[0] + math.cos(a) * r, NEST[1] + 20 + math.sin(a) * r * 0.25
        d.ellipse((x - 10, y - 7, x + 10, y + 7), fill=seeds[j % 3] + (255,))
    sh = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (np.asarray(lay)[..., 3] * 0.35).astype(np.uint8)])).filter(ImageFilter.GaussianBlur(4))
    c.alpha_composite(sh, (6, 10)); c.alpha_composite(lay)
    # tetes embun berkilau
    for (x, y, r) in ((420, 1060, 22), (640, 1300, 16), (300, 1180, 12)):
        paste(c, radial_glow(r * 3, (255, 255, 255, 60), 1.4), x, y, 1)
        dd = ImageDraw.Draw(c); dd.ellipse((x - r, y - r, x + r, y + r), fill=(220, 250, 220, 120)); dd.ellipse((x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2), fill=(255, 255, 255, 230))
    # gradasi gelap di atas untuk teks
    card_intro(c, t, 77, "Doa Syukur Nabi Sulaiman", "Rabbi auzi‘nii an asykura", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Mendengar ucapan seekor semut,", "serif", 60, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("Nabi Sulaiman tersenyum lalu berdoa…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (n - 1) % 3 + 1, 3, 730, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Raja yang berkuasa,", "serif", 70, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("tetap memohon taufik untuk bersyukur", "serif", 56, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (24, 40, 28), 242)
    card_text(c, t, *T_FAD, "“Maka ia tersenyum tertawa karena (mendengar) perkataan semut itu dan berdoa: Ya Rabbku, ilhamkanlah aku untuk mensyukuri nikmat-Mu yang telah Engkau anugerahkan kepadaku dan kepada kedua orang tuaku, dan agar aku mengerjakan kebajikan yang Engkau ridhai; dan masukkanlah aku dengan rahmat-Mu ke dalam golongan hamba-hamba-Mu yang shalih.”",
              "QS. AN-NAML: 19", INK, ACC, y=880, size=40, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 4000, seed=771, lfo=0.08, depth=0.4) * 0.01
    x += noise_bed(DUR, 3500, 9000, seed=772, lfo=3.0, depth=0.9) * 0.004  # serangga
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.3), (293.7, 0.3), (392, 0.1))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        for k in range(4):
            place(s, sfx("tick", 7700 + i * 10 + k), st + 0.5 + k * 0.35, 0.03, pan=0.4 * math.sin(k + i))
    place(s, sfx("sparkle", 779), SEQ[-1][1] + 0.5, 0.2)
    place(s, sfx("sparkle", 778), T_MSG[0], 0.16)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.3, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Syukur Nabi Sulaiman 🐜🌿
Seri Dzikir Harian #77

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Ketika Nabi Sulaiman 'alaihissalam mendengar seekor semut memperingatkan kaumnya, beliau tersenyum lalu berdoa dengan doa ini (QS. An-Naml: 18–19).

Raja yang diberi kerajaan besar tetap memohon taufik untuk bersyukur. Bagaimana dengan kita? 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasyukur #doanabisulaiman #rabbiauzini #syukur #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 77", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Syukur", "serif", 124, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Nabi Sulaiman", "serif", 116, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("rabbi auzi‘nii an asykura ni‘matak", "hand", 52, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
