"""334 · Akhlak Rasulullah: kelembutan dalam segala urusan — “Innallaaha rafiiqun yuhibbur rifq” (HR. Muslim no. 2593); “Kelembutan tidak ada pada sesuatu kecuali menghiasinya” (HR. Muslim no. 2594); kisah Arab Badui yang kencing di masjid (HR. Bukhari no. 220).
Gaya: glassmorphism — gumpalan warna lembut (lavender, peach, mint) bergerak perlahan di latar; panel kaca buram berbingkai tipis di tengah; sebuah bentuk bintang bergerigi tajam perlahan melunak menjadi bulatan halus. Tanpa sosok manusia."""
from rich3 import *

NAME = "334_rafiiqun_yuhibbur_rifq"
INK = (54, 50, 80); ACC = (150, 100, 200); BG = (244, 240, 250)
PH = [("إِنَّ اللَّهَ رَفِيقٌ يُحِبُّ الرِّفْقَ", "Innallaaha rafiiqun yuhibbur rifq", "Sesungguhnya Allah Maha Lembut dan mencintai kelembutan", 92)]
REPS = 12
E = dict(no=334, title="Kelembutan dalam Segala Hal", sub="Yang keras melunak, yang retak menyatu",
         story=[("Seorang Arab Badui kencing di dalam masjid.", "Para sahabat bangkit hendak menghardiknya."),
                ("Rasulullah shallallahu ‘alaihi wa sallam bersabda:", "“Biarkan dia. Siramlah bekasnya dengan seember air.”"),
                ("Lalu beliau menasihatinya dengan lembut:", "“Kalian diutus untuk memudahkan, bukan menyulitkan.”")],
         words=[("رَفِيقٌ", "Maha Lembut"), ("يُحِبُّ", "mencintai"), ("الرِّفْقَ", "kelembutan"),
                ("زَانَهُ", "menghiasinya"), ("شَانَهُ", "memperburuknya")],
         tips=["Turunkan nada saat menegur", "Pilih kata yang menenangkan",
               "Beri kesempatan menjelaskan", "Mudahkan, jangan menyulitkan",
               "Lembut kepada anak, pasangan, dan pekerja", "Lembut juga kepada diri sendiri"],
         msg=("Yang tajam melukai", "yang lembut menyembuhkan"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Sesungguhnya Allah Maha Lembut dan mencintai kelembutan. Dia memberikan pada kelembutan apa yang tidak Dia berikan pada kekerasan, dan tidak pula pada selainnya.”",
         src="HR. MUSLIM NO. 2593", says="", dsize=42,
         virt=[("Sesungguhnya kelembutan tidak ada pada sesuatu kecuali menghiasinya, dan tidak dicabut dari sesuatu kecuali memperburuknya.", "HR. MUSLIM NO. 2594"),
               ("Siapa yang terhalang dari kelembutan, ia terhalang dari seluruh kebaikan.", "HR. MUSLIM NO. 2592")],
         when=[("SAAT MENEGUR", "Lembut dan tidak mempermalukan"),
               ("SAAT LELAH", "Tetap menjaga nada bicara"),
               ("SAAT BERBEDA", "Dialog, bukan hardikan")],
         points=["Allah Maha Lembut dan mencintai kelembutan.",
                 "Kelembutan menghiasi setiap urusan.",
                 "Nabi mendidik dengan kelembutan, bukan kemarahan."],
         reflect="Dalam percakapan hari ini, apakah kata-kataku menghias, atau melukai?",
         panel=(250, 248, 254, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
BLOBS = [((200, 170, 255), 330, 0.0), ((255, 190, 170), 300, 2.1), ((160, 230, 210), 280, 4.2), ((255, 220, 150), 240, 1.3)]
PX0, PY0, PX1, PY1 = 140, 1000, W - 140, 1640


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    _c["grid"] = (xx * 4, yy * 4)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((PX0, PY0, PX1, PY1), 48, fill=255)
    _c["pm"] = m
    return _c


def bg(tt):
    xx, yy = _c["grid"]
    col = np.full(xx.shape + (3,), 246, np.float32)
    acc = np.zeros(xx.shape, np.float32)
    for k, (cl, r, ph) in enumerate(BLOBS):
        cx = W / 2 + 330 * math.sin(tt * 0.05 + ph)
        cy = 1320 + 330 * math.cos(tt * 0.04 + ph * 1.3)
        w = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r))
        col = col * (1 - w[..., None] * 0.85) + np.array(cl, np.float32)[None, None] * (w[..., None] * 0.85)
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR).convert("RGBA")
    return im


def shape_pts(cx, cy, r, soft, tt):
    pts = []
    for k in range(120):
        a = k / 120 * 2 * math.pi
        spike = (1 if (k // 6) % 2 == 0 else 0.55)
        rr = r * ((1 - soft) * spike + soft * (1 + 0.04 * math.sin(a * 3 + tt)))
        pts.append((cx + rr * math.cos(a - math.pi / 2), cy + rr * math.sin(a - math.pi / 2)))
    return pts


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = bg(tt)
    # panel kaca buram
    blur = c.filter(ImageFilter.GaussianBlur(30))
    white = Image.new("RGBA", (W, H), (255, 255, 255, 90))
    blur.alpha_composite(white)
    c.paste(blur, (0, 0), A["pm"])
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((PX0, PY0, PX1, PY1), 48, outline=(255, 255, 255, 220), width=3)
    d.line([(PX0 + 50, PY0 + 2), (PX1 - 200, PY0 + 2)], fill=(255, 255, 255), width=3)
    # bentuk tajam → lembut (siklus 24 detik)
    cyc = 0.8 if cov else (tt / 24.0) % 1
    soft = ease(clamp((cyc - 0.1) / 0.5)) * (1 - ease(clamp((cyc - 0.92) / 0.08)))
    cx, cy = W / 2, 1300
    l = layer(); dl = ImageDraw.Draw(l)
    pts = shape_pts(cx, cy, 190, soft, tt)
    col = tuple(int(a + (b - a) * soft) for a, b in zip((120, 110, 140), (190, 150, 240)))
    dl.polygon(pts, fill=col + (200,), outline=(255, 255, 255, 230))
    sh = l.filter(ImageFilter.GaussianBlur(24 * soft + 2))
    c.alpha_composite(sh); c.alpha_composite(l)
    paste(c, radial_glow(220, (255, 255, 255, int(110 * soft)), 1.8), cx - 50, cy - 60, 1)
    f = font("sans", 26, 700)
    d = ImageDraw.Draw(c)
    d.text((PX0 + 50, PY1 - 50), "KERAS", font=f, fill=INK + (int(255 * (1 - soft * 0.7)),), anchor="lm")
    d.text((PX1 - 50, PY1 - 50), "LEMBUT", font=f, fill=INK + (int(80 + 175 * soft),), anchor="rm")
    d.rounded_rectangle((W / 2 - 150, PY1 - 58, W / 2 + 150, PY1 - 42), 8, fill=(255, 255, 255, 140))
    d.rounded_rectangle((W / 2 - 150, PY1 - 58, W / 2 - 150 + 300 * soft, PY1 - 42), 8, fill=ACC + (220,))
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (236,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3340, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "🫧", PH,
    "Sesungguhnya Allah Maha Lembut dan mencintai kelembutan.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya Allah Maha Lembut dan mencintai kelembutan.\" (HR. Muslim no. 2593)",
    "#kelembutan #akhlaknabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 334, "Kelembutan", "dalam Segala Hal", "innallaaha rafiiqun", INK, ACC, 124, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
