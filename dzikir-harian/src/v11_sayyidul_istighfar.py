"""11 · Sayyidul Istighfar (HR. Bukhari 6306). Gaya: jendela kaca patri (stained glass) yang menyala dari bawah ke atas per kalimat."""
from common import *

NAME = "11_sayyidul_istighfar"
GOLD = (246, 214, 140); CREAM = (252, 244, 228); STONE = (34, 26, 24)
PH = [
    ("اللَّهُمَّ أَنْتَ رَبِّي، لَا إِلَٰهَ إِلَّا أَنْتَ", "Allaahumma anta rabbii, laa ilaaha illaa anta", "Ya Allah, Engkau Tuhanku, tidak ada tuhan selain Engkau"),
    ("خَلَقْتَنِي وَأَنَا عَبْدُكَ", "Khalaqtanii wa ana ‘abduka", "Engkau yang menciptakanku, dan aku adalah hamba-Mu"),
    ("وَأَنَا عَلَىٰ عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ", "Wa ana ‘alaa ‘ahdika wa wa‘dika mastatha‘tu", "Aku berada di atas perjanjian dan janji-Mu semampuku"),
    ("أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ", "A‘uudzu bika min syarri maa shana‘tu", "Aku berlindung kepada-Mu dari keburukan perbuatanku"),
    ("أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ بِذَنْبِي", "Abuu-u laka bini‘matika ‘alayya, wa abuu-u bidzanbii", "Aku mengakui nikmat-Mu kepadaku, dan aku mengakui dosaku"),
    ("فَاغْفِرْ لِي، فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ", "Faghfir lii, fa innahu laa yaghfirudz dzunuuba illaa anta", "Maka ampunilah aku, sungguh tidak ada yang mengampuni dosa selain Engkau"),
]
SEQ, TE = seq([f"sayyid{i + 1}" for i in range(6)], 4.4, 2.9)
NB = len(PH)
T_MSG = (TE + 0.2, TE + 4.6)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 11.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3

# geometri jendela (lengkung runcing)
WX0, WX1, WS, WB = 180, 900, 640, 1130
WW = WX1 - WX0
R = 0.75 * WW
TOP = int(WS - math.sqrt(R * R - (0.25 * WW) ** 2)) - 2
PAL = [(196, 32, 54), (32, 74, 190), (22, 146, 96), (242, 164, 34), (30, 172, 186), (116, 52, 156), (250, 212, 92), (210, 80, 40)]

_c = {}
def assets():
    if _c: return _c
    h, w = WB - TOP, WW
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = xx + WX0, yy + TOP
    cx = W / 2
    inside = (Y >= WS) | ((np.hypot(X - (cx + 0.25 * WW), Y - WS) <= R) & (np.hypot(X - (cx - 0.25 * WW), Y - WS) <= R))
    # benih Voronoi simetris + roset tengah
    rng = np.random.default_rng(11)
    seeds = []
    for gy in np.arange(TOP + 20, WB, 74):
        for gx in np.arange(cx, WX1 + 40, 74):
            sx, sy = gx + rng.normal(0, 16), gy + rng.normal(0, 16)
            seeds.append((sx, sy)); seeds.append((2 * cx - sx, sy))
    RC = (cx, 430)
    for k in range(16):
        a = k / 16 * 2 * math.pi
        for rr in (70, 150):
            seeds.append((RC[0] + rr * math.cos(a + (rr == 150) * 0.2), RC[1] + rr * math.sin(a + (rr == 150) * 0.2)))
    seeds.append(RC)
    S = np.array(seeds, np.float32)
    best = np.full((h, w), 1e9, np.float32); lab = np.zeros((h, w), np.int32)
    for i, (sx, sy) in enumerate(S):
        d = (X - sx) ** 2 + (Y - sy) ** 2
        m = d < best; best[m] = d[m]; lab[m] = i
    edge = np.zeros((h, w), bool)
    edge[:, 1:] |= lab[:, 1:] != lab[:, :-1]; edge[1:, :] |= lab[1:, :] != lab[:-1, :]
    ed = Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    edge = np.asarray(ed) > 0
    # warna simetris
    cols = np.zeros((len(S), 3), np.float32)
    for i, (sx, sy) in enumerate(S):
        key = (round(abs(sx - cx) / 30), round(sy / 30))
        cols[i] = PAL[(key[0] * 7 + key[1] * 3 + (key[0] * key[1]) % 5) % len(PAL)]
    # pita (dari bawah ke atas) per kalimat
    band = np.clip(((WB - S[:, 1]) / (WB - TOP) * NB).astype(int), 0, NB - 1)
    tex = 0.82 + 0.36 * value_noise(w, h, 60, 3, seed=4)
    shade = 1.0 - 0.25 * (np.hypot(X - S[lab][..., 0], Y - S[lab][..., 1]) / 60).clip(0, 1)
    _c.update(lab=lab, edge=edge, cols=cols, band=band, tex=(tex * shade).astype(np.float32), inside=inside)
    # dinding batu
    bg = vgrad(W, H, [(0, (40, 30, 28)), (0.6, (28, 21, 20)), (1, (16, 12, 12))])
    n = value_noise(W, H, 140, 4, seed=8)
    arr = np.asarray(bg, np.float32); arr[..., :3] *= (0.85 + 0.3 * n)[..., None]
    bg = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    # bingkai lengkung
    m = Image.fromarray((inside * 255).astype(np.uint8))
    big = Image.new("L", (W, H), 0); big.paste(m, (WX0, TOP))
    fr = big.filter(ImageFilter.MaxFilter(41))
    frame_col = Image.new("RGBA", (W, H), (120, 88, 52, 255))
    bg.paste(frame_col, (0, 0), fr)
    inner = big.filter(ImageFilter.MaxFilter(13))
    bg.paste(Image.new("RGBA", (W, H), (72, 52, 32, 255)), (0, 0), inner)
    d = ImageDraw.Draw(bg)
    d.rectangle((WX0 - 50, WB + 14, WX1 + 50, WB + 40), fill=(110, 80, 48))
    d.rectangle((WX0 - 40, WB + 40, WX1 + 40, WB + 52), fill=(60, 44, 30))
    _c["bg"] = bg
    _c["mask"] = Image.fromarray((inside * 255).astype(np.uint8))
    return _c


def glass(bc, t):
    A = assets()
    lab = A["lab"]
    b = bc[A["band"]]
    flick = 1 + 0.04 * np.sin(t * 2.3 + np.arange(len(b)) * 1.7)
    bp = (b * flick)[lab]
    rgb = A["cols"][lab] * A["tex"][..., None] * (0.12 + 0.82 * bp)[..., None]
    rgb += (bp ** 3 * 28)[..., None]
    rgb[A["edge"]] = (26, 20, 16)
    im = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert("RGBA")
    im.putalpha(A["mask"])
    return im


def soft(g, k, blur, pad, w, h):
    sm = g.resize((g.width // k, g.height // k))
    big = Image.new("RGBA", (sm.width + 2 * pad, sm.height + 2 * pad), (0, 0, 0, 0)); big.alpha_composite(sm, (pad, pad))
    big = big.filter(ImageFilter.GaussianBlur(blur))
    return big.resize((int(w * big.width / sm.width), int(h * big.height / sm.height)), Image.BILINEAR)


def band_levels(t):
    out = np.zeros(NB, np.float32)
    for i, (s, e, _) in enumerate(SEQ):
        out[i] = ease(lin(t, s - 0.2, s + 1.4))
    if FLAGS["cover"]:
        out[:] = 1
    return out


rng = np.random.default_rng(2)
DUST = [(rng.random() * W, rng.random() * H, rng.random() * 6, 1 + rng.random() * 2.5) for _ in range(70)]


def frame(t):
    A = assets()
    c = A["bg"].copy()
    bc = band_levels(t)
    dimf = 1 - 0.55 * window(t, T_FAD[0], T_OUT[1] + 2, 0.8, 0.8)
    g = glass(bc * dimf, t)
    lvl = float(bc.mean()) * dimf
    if lvl > 0.01:
        glow = soft(g, 8, 6, 30, WW + 480, WB - TOP + 480)
        paste(c, glow, W / 2, (TOP + WB) / 2, 0.6 * lvl)
        ray = soft(g, 10, 5, 20, W + 300, 1500).transpose(Image.FLIP_TOP_BOTTOM)
        paste(c, ray, W / 2, WB + 620, 0.16 * lvl)
    c.alpha_composite(g, (WX0, TOP))
    dl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(dl)
    for x0, y0, ph, s in DUST:     # debu di cahaya
        y = (y0 + t * 12) % H; x = x0 + 20 * math.sin(t * 0.4 + ph)
        if y > WB:
            a = int(110 * lvl * (0.5 + 0.5 * math.sin(t * 1.3 + ph * 3)))
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 240, 200, a))
    c.alpha_composite(dl)

    card_intro(c, t, 11, "Sayyidul Istighfar", "Penghulu istighfar · dibaca pagi dan petang", CREAM, GOLD, y=1460)
    if not FLAGS["cover"]:
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < NB else TE + 0.1
            a = window(t, s - 0.3, nxt - 0.05, 0.45, 0.45)
            ar, la, me = PH[i]
            phrase_block(c, ar, la, me, 1330, a, CREAM, GOLD, ar_size=66, shadow=4)
            if a > 0:
                paste(c, text_img(f"{i + 1} / {NB}", "sans", 28, GOLD, weight=600, track=4), W / 2, 1760, a * 0.8)
    a = window(t, *T_MSG, 0.6, 0.6)
    if a > 0:
        paste(c, text_img("سَيِّدُ الِاسْتِغْفَارِ", "amiri_b", 92, GOLD, shadow=6), W / 2, 1330, a)
        paste(c, text_img("Istighfar yang paling utama", "serif", 54, CREAM, weight=600, shadow=4), W / 2, 1460, a)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((70, 590, W - 70, 1380), 40, fill=(18, 12, 10, int(205 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Barang siapa mengucapkannya di siang hari dengan yakin, lalu meninggal pada hari itu sebelum petang, ia termasuk penghuni surga. Dan barang siapa mengucapkannya di malam hari dengan yakin, lalu meninggal sebelum pagi, ia termasuk penghuni surga.”",
              "HR. BUKHARI NO. 6306", CREAM, GOLD, y=1000, size=44)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=100)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 120, 900, seed=111, lfo=0.05, depth=0.3) * 0.05 + noise_bed(DUR, 2000, 7000, seed=112, lfo=0.2) * 0.012
    s = np.zeros_like(x)
    for i, (st, e, _) in enumerate(SEQ):
        place(s, sfx("sparkle", i), st - 0.2, 0.3)
        place(s, sfx("thump", i), st - 0.2, 0.12)
    place(s, sfx("sparkle", 50), T_MSG[0], 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, n) for st, e, n in SEQ]
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 2.2, 0.3), np.zeros_like(x), ev)))


AR_ALL = " ".join(p[0] for p in PH)
LA_ALL = " ".join(p[1] for p in PH)
ME_ALL = ". ".join(p[2] for p in PH)
CAPTION = f"""
Sayyidul Istighfar — Penghulu Istighfar 🌙
Seri Dzikir Harian #11

{AR_ALL}

{LA_ALL}

Artinya: "{ME_ALL}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa mengucapkannya di siang hari dengan yakin, lalu meninggal pada hari itu sebelum petang, ia termasuk penghuni surga. Dan barang siapa mengucapkannya di malam hari dengan yakin, lalu meninggal sebelum pagi, ia termasuk penghuni surga." (HR. Bukhari no. 6306)

Baca sekali di pagi hari dan sekali di petang hari, dengan hati yang yakin 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#sayyidulistighfar #istighfar #dzikirpagi #dzikirpetang #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #taubat
"""


def cover(im):
    a = np.zeros((560, W, 4), np.uint8); a[..., :3] = (20, 14, 12)
    a[..., 3] = np.linspace(0, 250, 560)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a), (0, H - 560 - 330))
    im.alpha_composite(Image.new("RGBA", (W, 330), (20, 14, 12, 250)), (0, H - 330))
    paste(im, text_img("DZIKIR HARIAN · 11", "sans", 32, GOLD, weight=700, track=7), W / 2, 1270)
    paste(im, text_img("Sayyidul Istighfar", "serif", 110, CREAM, weight=600, shadow=6), W / 2, 1400)
    paste(im, text_img("Penghulu istighfar · pagi & petang", "sans", 40, GOLD, weight=500), W / 2, 1520)
    paste(im, text_img("اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَٰهَ إِلَّا أَنْتَ", "amiri", 66, CREAM, shadow=4), W / 2, 1650)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE, cover, DUR)
