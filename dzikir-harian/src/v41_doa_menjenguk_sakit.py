"""41 · Doa menjenguk orang sakit (HR. Bukhari 3616; Abu Dawud 3106, Tirmidzi 2083). Gaya: cat air — tujuh bunga mekar di vas, satu per bacaan."""
from common import *
from PIL import ImageChops

NAME = "41_doa_menjenguk_orang_sakit"
PAPER = (246, 240, 230); INK = (62, 52, 60); ROSE = (186, 74, 98); SAGE = (96, 140, 110)
PH = [("لَا بَأْسَ، طَهُورٌ إِنْ شَاءَ اللهُ", "Laa ba’sa, thahuurun in syaa’allaah", "Tidak mengapa, (sakit ini) pembersih (dosa), insya Allah", 84),
      ("أَسْأَلُ اللهَ الْعَظِيمَ، رَبَّ الْعَرْشِ الْعَظِيمِ، أَنْ يَشْفِيَكَ", "As’alullaahal ‘azhiim, rabbal ‘arsyil ‘azhiim, an yasyfiyak",
       "Aku memohon kepada Allah Yang Mahaagung, Rabb ‘Arsy yang agung, agar menyembuhkanmu", 70)]
T_CUE1 = (4.6, 8.4)
SEQ1, ta = seq(["sakit1", "sakit1"], 8.8, 1.6)
T_CUE2 = (ta + 0.1, ta + 3.6)
SEQ2, t1 = seq(["sakit2"] * 7, ta + 3.9, 1.4)
SEQ = SEQ1 + SEQ2
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 10.5)
T_FAD2 = (T_FAD[1] + 0.1, T_FAD[1] + 10.5)
T_OUT = (T_FAD2[1] + 0.1, T_FAD2[1] + 4.8)
DUR = T_OUT[1] + 1.3
VX, VY = W / 2, 1640
COLS = [(232, 120, 140), (244, 170, 110), (170, 140, 220), (236, 100, 110), (250, 200, 120), (130, 170, 230), (240, 150, 190)]
POS = [(-150, 1050), (150, 1010), (-30, 930), (-260, 1180), (260, 1160), (-110, 1230), (110, 1220)]


def wc_layer(mask, col, gran_seed=0, edge=1.3, body=0.5):
    """Ubah topeng (L) menjadi sapuan cat air berlatar putih untuk di-multiply."""
    m = np.asarray(mask, np.float32) / 255
    b = np.asarray(mask.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255
    g = value_noise(mask.width, mask.height, 9, 2, seed=gran_seed)
    a = np.clip(m * body * (0.8 + 0.4 * g) + np.clip(m - b, 0, 1) * edge, 0, 0.95)
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    out = np.empty(m.shape + (3,), np.float32)
    for ch in range(3): out[..., ch] = 255 * (1 - a) + col[ch] * a
    return Image.fromarray(out.astype(np.uint8))


def flower_sprite(col, seed):
    rng = np.random.default_rng(seed)
    S = 220; c = S / 2; sp = Image.new("RGB", (S, S), (255, 255, 255))
    n = int(rng.integers(5, 8))
    for k in range(n):
        m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
        a0 = k * 2 * math.pi / n + rng.uniform(-0.2, 0.2)
        pts = []
        L = 86 * rng.uniform(0.9, 1.1); Wd = 40 * rng.uniform(0.85, 1.15)
        for j in range(40):
            q = j / 40 * 2 * math.pi
            px = 12 + L * (0.5 - 0.5 * math.cos(q))
            py = Wd * math.sin(q) * (0.35 + 0.65 * (0.5 - 0.5 * math.cos(q))) * 0.9
            pts.append((c + px * math.cos(a0) - py * math.sin(a0), c + px * math.sin(a0) + py * math.cos(a0)))
        d.polygon(pts, fill=255)
        m = m.filter(ImageFilter.GaussianBlur(2))
        cc = mix(col, (255, 255, 255), rng.uniform(0, 0.3))
        sp = ImageChops.multiply(sp, wc_layer(m, cc, seed * 10 + k, body=0.45))
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((c - 22, c - 22, c + 22, c + 22), fill=255)
    sp = ImageChops.multiply(sp, wc_layer(m.filter(ImageFilter.GaussianBlur(2)), (210, 150, 60), seed, body=0.8))
    return sp


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 3, seed=41); n2 = value_noise(W, H, 90, 3, seed=42)
    a = np.zeros((H, W, 3), np.float32)
    for ch in range(3): a[..., ch] = PAPER[ch] * (0.95 + 0.035 * n + 0.04 * n2)
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    # jendela: sapuan biru lembut + bingkai pensil
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((170, 660, W - 170, 1420), 40, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(10))
    bg = ImageChops.multiply(bg, wc_layer(m, (170, 200, 230), 7, edge=0.9, body=0.32))
    d = ImageDraw.Draw(bg)
    for x0, y0, x1, y1 in ((170, 660, W - 170, 1420),):
        d.rounded_rectangle((x0, y0, x1, y1), 40, outline=(150, 140, 140), width=3)
    d.line([(W / 2, 660), (W / 2, 1420)], fill=(160, 150, 150), width=3)
    d.line([(170, 1040), (W - 170, 1040)], fill=(160, 150, 150), width=3)
    # meja
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 1720, W, H), fill=255)
    bg = ImageChops.multiply(bg, wc_layer(m.filter(ImageFilter.GaussianBlur(6)), (214, 180, 150), 8, body=0.45))
    # vas
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    vp = []
    for k in range(41):
        u = k / 40; y = 1450 + u * 290
        r = 48 + 92 * math.sin(math.pi * min(1, (u - 0.08) / 0.92)) ** 0.9 if u > 0.08 else 52
        vp.append((VX + r, y))
    vp = vp + [(2 * VX - x, y) for x, y in vp[::-1]]
    d.polygon(vp, fill=255)
    bg = ImageChops.multiply(bg, wc_layer(m.filter(ImageFilter.GaussianBlur(2)), (110, 160, 180), 9, body=0.55))
    _c["bg"] = bg.convert("RGBA")
    _c["fl"] = [flower_sprite(COLS[i], 100 + i) for i in range(7)]
    lf = Image.new("L", (90, 40), 0); ImageDraw.Draw(lf).ellipse((0, 0, 89, 39), fill=255)
    _c["leaf"] = wc_layer(lf.filter(ImageFilter.GaussianBlur(1.5)), SAGE, 3, body=0.6)
    return _c


def mpaste(c, sp, cx, cy, a=1.0, s=1.0, rot=0.0):
    """multiply-paste sprite cat air (latar putih) ke kanvas."""
    if a <= 0.01 or s <= 0.02: return
    w, h = max(2, int(sp.width * s)), max(2, int(sp.height * s))
    im = sp.resize((w, h), Image.BILINEAR)
    if rot: im = im.rotate(rot, expand=True, fillcolor=(255, 255, 255), resample=Image.BICUBIC)
    if a < 1: im = Image.blend(Image.new("RGB", im.size, (255, 255, 255)), im, a)
    x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
    box = (max(0, x0), max(0, y0), min(W, x0 + im.width), min(H, y0 + im.height))
    if box[2] <= box[0] or box[3] <= box[1]: return
    reg = c.crop(box).convert("RGB")
    sub = im.crop((box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0))
    c.paste(ImageChops.multiply(reg, sub), box)


def frame(t):
    A = assets()
    c = A["bg"].copy()
    cov = FLAGS["cover"]
    # tangkai & bunga
    for i in range(7):
        g = 1.0 if cov else ease(lin(t, SEQ2[i][0], SEQ2[i][0] + 2.2))
        if g <= 0: continue
        fx, fy = POS[i]; fx += VX
        sway = math.sin(t * 0.7 + i * 1.3) * 6
        top = (fx + sway, VY - 140 + (fy - (VY - 140)) * g)
        st = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(st)
        pts = [(VX + (top[0] - VX) * u ** 1.3, VY - 120 + (top[1] - (VY - 120)) * u) for u in np.linspace(0, 1, 14)]
        sd.line(pts, fill=255, width=7, joint="curve")
        bb = (int(min(p[0] for p in pts)) - 10, int(min(p[1] for p in pts)) - 10, int(max(p[0] for p in pts)) + 10, int(max(p[1] for p in pts)) + 10)
        stc = st.crop(bb)
        mpaste(c, wc_layer(stc, SAGE, i, body=0.7, edge=0.6), (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
        if g > 0.4:
            mx, my = pts[7]
            mpaste(c, A["leaf"], mx + 34 * (1 if i % 2 else -1), my, ease(lin(g, 0.4, 0.8)), 1.0, rot=(30 if i % 2 else -30))
        bloom = ease(lin(g, 0.55, 1.0))
        mpaste(c, A["fl"][i], top[0], top[1], bloom, 0.25 + 0.75 * back_out(bloom), rot=i * 40 + t * 3)
    card_intro(c, t, 41, "Menjenguk Orang Sakit", "Doa yang dibacakan untuk yang sakit", INK, ROSE, y=330)
    if not cov:
        a = window(t, *T_CUE1, 0.5, 0.5)
        paste(c, text_img("Saat menjenguk saudara yang sakit,", "serif", 54, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("hiburlah dengan doa:", "hand", 60, ROSE), W / 2, 390, a)
        show_seq(c, t, SEQ1, [PH[0]] * 2, 300, INK, ROSE, ta + 0.1)
        a = window(t, *T_CUE2, 0.5, 0.5)
        paste(c, text_img("lalu doakan kesembuhannya", "serif", 56, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("tujuh kali:", "hand", 66, ROSE), W / 2, 390, a)
        show_seq(c, t, SEQ2, [PH[1]] * 7, 290, INK, ROSE, t1 + 0.1)
        if SEQ2[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= s for s, e, n in SEQ2), 7, 520, ROSE)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Semoga Allah", "serif", 66, INK, weight=600), W / 2, 280, a)
            paste(c, text_img("menyembuhkan saudaramu", "hand", 72, ROSE), W / 2, 380, a)
    pa = max(window(t, *T_FAD, 0.7, 0.3), window(t, *T_FAD2, 0.3, 0.6))
    dark_panel(c, pa, (60, 200, W - 60, 1440), PAPER, 246)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam menjenguk seorang Arab badui yang sakit. Beliau biasa berkata kepada orang sakit yang beliau jenguk: “Laa ba’sa, thahuurun in syaa’allaah.”",
              "HR. BUKHARI NO. 3616", INK, ROSE, y=800, size=46, label="DALIL", says="Ibnu ‘Abbas radhiyallahu ‘anhuma berkata:")
    card_text(c, t, *T_FAD2, "“Tidaklah seorang muslim menjenguk orang sakit yang belum tiba ajalnya, lalu ia membaca tujuh kali: As’alullaahal ‘azhiim, rabbal ‘arsyil ‘azhiim, an yasyfiyak, melainkan ia akan disembuhkan.”",
              "HR. ABU DAWUD NO. 3106 · TIRMIDZI NO. 2083", INK, ROSE, y=800, size=44)
    card_outro(c, t, *T_OUT, INK, ROSE, dy=-420)
    watermark(c, col=INK)
    return c


def audio():
    x = noise_bed(DUR, 200, 2500, seed=411, lfo=0.06, depth=0.3) * 0.015
    m = int(DUR * SR); u = np.arange(m) / SR
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.3), (293.7, 0.25), (392, 0.1))) * 0.022 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(41)
    for k in range(10):   # kicau burung di luar jendela
        tt = rng.uniform(1, DUR - 6); n = int(0.14 * SR); w = np.arange(n) / SR
        f = rng.uniform(2800, 4300) * (1 + 0.25 * np.sin(2 * np.pi * 16 * w))
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * w / w[-1]) ** 2
        place(s, np.stack([ch, ch], 1).astype(np.float32), tt, 0.02, pan=rng.uniform(-0.8, 0.8))
    for i in range(7):
        place(s, sfx("sparkle", 40 + i), SEQ2[i][0] + 1.4, 0.12)
    place(s, sfx("sparkle", 50), T_MSG[0], 0.25)
    place(s, sfx("paper", 1), T_FAD[0] - 0.2, 0.15)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Menjenguk Orang Sakit 🌷
Seri Dzikir Harian #41

1️⃣ Hiburlah yang sakit:
{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

2️⃣ Doakan kesembuhannya 7 kali:
{PH[1][0]}
{PH[1][1]}
"{PH[1][2]}"

📖 Dalil
Ibnu 'Abbas radhiyallahu 'anhuma berkata: Nabi shallallahu 'alaihi wa sallam menjenguk seorang Arab badui yang sakit. Beliau biasa berkata kepada orang sakit yang beliau jenguk: "Laa ba'sa, thahuurun in syaa'allaah." (HR. Bukhari no. 3616)

Rasulullah shallallahu 'alaihi wa sallam bersabda: "Tidaklah seorang muslim menjenguk orang sakit yang belum tiba ajalnya, lalu ia membaca tujuh kali: As'alullaahal 'azhiim, rabbal 'arsyil 'azhiim, an yasyfiyak, melainkan ia akan disembuhkan." (HR. Abu Dawud no. 3106, Tirmidzi no. 2083)

Bagikan kepada keluarga dan teman yang sedang menjenguk orang tercinta 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamenjenguk #doaorangsakit #doakesembuhan #syafakallah #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 41", "sans", 32, ROSE, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Menjenguk", "serif", 116, INK, weight=600), W / 2, 330)
    paste(im, text_img("Orang Sakit", "serif", 116, INK, weight=600), W / 2, 450)
    paste(im, text_img("dibaca 7 kali untuk kesembuhannya", "hand", 54, ROSE), W / 2, 560)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
