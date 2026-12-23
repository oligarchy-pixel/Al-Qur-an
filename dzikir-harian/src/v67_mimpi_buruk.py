"""67 · Saat bermimpi buruk (HR. Muslim 2261–2262). Gaya: lukisan gouache — kamar malam, bayangan gelap memudar."""
from common import *

NAME = "67_adab_saat_mimpi_buruk"
INK = (238, 232, 246); ACC = (246, 196, 120); NIGHT = (34, 36, 74)
PH = [("أَعُوذُ بِاللهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", "A‘uudzu billaahi minasy syaithaanir rajiim", "Aku berlindung kepada Allah dari setan yang terkutuk", 84)]
STEPS = ["Meniup ringan ke kiri 3×", "Berlindung kepada Allah 3×", "Berpindah posisi tidur", "Tidak menceritakannya"]
T_CUE = (4.6, 9.6)
SEQ, t1 = seq(["taawudz"] * 3, 10.6, 2.6)
T_STEP = (t1 + 0.2, t1 + 6.5)
T_MSG = (T_STEP[1] + 0.1, T_STEP[1] + 4.6)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def calm(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.8)) for s, e, n in SEQ) / 3


def gouache(size, seed, col, shape_fn, rough=0.18):
    """bentuk berlapis cat: tepi kuas sedikit kasar & tekstur sapuan."""
    w, h = size
    m = Image.new("L", size, 0); dr = ImageDraw.Draw(m)
    class FD:
        def __getattr__(self, k):
            f = getattr(dr, k)
            def g(*a, **kw):
                kw.setdefault("fill", 255); return f(*a, **kw)
            return g
    shape_fn(FD())
    m = m.filter(ImageFilter.GaussianBlur(3))
    n = value_noise(w // 4 + 1, h // 4 + 1, 8, 3, seed)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize(size, Image.BICUBIC)) / 255.0
    a = np.clip((np.asarray(m) / 255.0 - 0.5 + (n - 0.5) * rough) * 6 + 0.5, 0, 1)
    rgb = np.array(col, np.float32)[None, None] * (0.9 + 0.2 * n[..., None])
    out = np.dstack([rgb.clip(0, 255), a * 255]).astype(np.uint8)
    return Image.fromarray(out)


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array((26, 26, 58))[None, None] * (1 - g) + np.array((52, 46, 92))[None, None] * g
    n = value_noise(W // 4, H // 4, 10, 3, 671)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    bg = bg * (0.92 + 0.14 * n[..., None])
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    # jendela melengkung
    win = gouache((W, H), 672, (58, 70, 130), lambda d: (d.rectangle((620, 860, 960, 1260)), d.ellipse((620, 690, 960, 1030))))
    im.alpha_composite(win)
    _c["win_in"] = gouache((W, H), 673, (20, 24, 56), lambda d: (d.rectangle((650, 880, 930, 1240)), d.ellipse((650, 720, 930, 1000))))
    im.alpha_composite(_c["win_in"])
    # tempat tidur
    im.alpha_composite(gouache((W, H), 674, (92, 62, 70), lambda d: d.rounded_rectangle((40, 1360, 1040, 1720), 40)))
    im.alpha_composite(gouache((W, H), 675, (240, 228, 214), lambda d: d.rounded_rectangle((80, 1330, 380, 1450), 60)))  # bantal
    im.alpha_composite(gouache((W, H), 676, (110, 140, 200), lambda d: d.polygon([(330, 1380), (1000, 1360), (1020, 1600), (300, 1620)])))  # selimut
    im.alpha_composite(gouache((W, H), 677, (78, 110, 170), lambda d: [d.line([(380 + k * 110, 1380), (360 + k * 110, 1610)], fill=255, width=14) for k in range(6)], 0.3))
    im.alpha_composite(gouache((W, H), 678, (70, 48, 52), lambda d: d.rectangle((0, 1720, W, H))))  # lantai
    # lampu meja
    im.alpha_composite(gouache((W, H), 679, (180, 120, 90), lambda d: (d.rectangle((70, 1180, 100, 1340)), d.polygon([(20, 1180), (150, 1180), (120, 1100), (50, 1100)]))))
    _c["bg"] = im
    # awan bayangan mimpi buruk (dipakai dengan transparansi)
    _c["shadow"] = gouache((W, H), 680, (46, 26, 66), lambda d: [d.ellipse((x - r, y - r, x + r, y + r)) for x, y, r in ((260, 1090, 140), (420, 1010, 170), (580, 1100, 150), (360, 1180, 130), (520, 1200, 110))], 0.5)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = calm(t)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # bintang & bulan di jendela makin terang
    rng = np.random.default_rng(681)
    for j in range(16):
        x, y = rng.uniform(665, 915), rng.uniform(760, 1220)
        tw = 0.5 + 0.5 * math.sin(t * 2 + j)
        a = int((60 + 180 * k) * tw)
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 250, 220, a))
    mx, my = 820, 870
    paste(c, radial_glow(150, (255, 230, 160, int(40 + 90 * k)), 1.6), mx, my, 1)
    d.ellipse((mx - 50, my - 50, mx + 50, my + 50), fill=(250, 236, 190, 255))
    d.ellipse((mx - 30, my - 62, mx + 66, my + 34), fill=(22, 26, 58, 255))
    # cahaya lampu hangat muncul setelah tenang
    paste(c, radial_glow(320, (255, 200, 120, int(90 * k)), 1.5), 85, 1210, 1)
    # kepala yang tidur di bantal (sederhana, tanpa wajah)
    d.ellipse((150, 1280, 290, 1400), fill=(60, 44, 40, 255))
    c.alpha_composite(ov)
    # bayangan mimpi buruk — memudar & menyusut tiap ta'awudz
    if k < 1:
        sh = A["shadow"]
        wob = int(10 * math.sin(t * 1.7))
        sc = 1 - 0.5 * k
        s2 = sh.resize((int(W * sc), int(H * sc)), Image.BICUBIC)
        a = np.asarray(s2).copy(); a[..., 3] = (a[..., 3] * (0.72 * (1 - k))).astype(np.uint8)
        cx, cy = 420, 1100
        c.alpha_composite(Image.fromarray(a), (int(cx - cx * sc + wob), int(cy - cy * sc - 40 * k)))
        # coretan duri gelap
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov2)
        for j in range(14):
            ang = j * 2 * math.pi / 14 + t * 0.4
            r0 = 150 * sc; r1 = (230 + 30 * math.sin(t * 3 + j)) * sc
            dd.line([(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang) * 0.6), (cx + r1 * math.cos(ang), cy + r1 * math.sin(ang) * 0.6)], fill=(10, 6, 16, int(160 * (1 - k))), width=6)
        c.alpha_composite(ov2)
    # Zzz tenang
    if k > 0.6:
        for j in range(3):
            ph = (t * 0.5 + j / 3) % 1
            paste(c, text_img("z", "serif", 40 + j * 12, ACC, weight=600), 330 + ph * 120 + j * 20, 1260 - ph * 200 - j * 30, (k - 0.6) / 0.4 * (1 - ph))
    card_intro(c, t, 67, "Saat Bermimpi Buruk", "Adab dari Rasulullah", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Terbangun karena mimpi buruk?", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("mimpi buruk datang dari setan…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= s for s, e, n in SEQ), 3, 620, ACC)
        a = window(t, *T_STEP, 0.5, 0.5)
        if a > 0:
            paste(c, text_img("YANG DIAJARKAN NABI", "sans", 28, ACC, weight=800, track=8), W / 2, 210, a)
            for j, stp in enumerate(STEPS):
                aj = a * ease(lin(t, T_STEP[0] + j * 0.5, T_STEP[0] + j * 0.5 + 0.6))
                paste(c, text_img(f"{j + 1}.  {stp}", "sans", 40, INK, weight=600), W / 2, 300 + j * 80, aj)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mimpi buruk itu", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tidak akan membahayakanmu", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (20, 20, 44), 246)
    card_text(c, t, *T_FAD, "“Mimpi yang baik dari Allah, dan mimpi buruk dari setan. Apabila salah seorang dari kalian melihat sesuatu yang tidak ia sukai, hendaklah ia meniup (meludah ringan) ke kiri tiga kali dan berlindung kepada Allah dari setan tiga kali, serta berpindah dari sisi tidurnya. Sungguh mimpi itu tidak akan membahayakannya.”",
              "HR. MUSLIM NO. 2261–2262", INK, ACC, y=880, size=42)
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.clip(sum(np.clip((u - s) / (e + 0.8 - s), 0, 1) for s, e, n in SEQ) / 3, 0, 1)
    x = noise_bed(DUR, 60, 600, seed=671, lfo=0.3, depth=0.6) * 0.03 * (1 - 0.8 * k)[:, None]
    x += noise_bed(DUR, 1500, 6000, seed=672, lfo=0.1, depth=0.3) * 0.006 * k[:, None]  # jangkrik/malam tenang
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (138.6, 0.3 * (1 - k)), (164.8, 0.3), (220, 0.15 * k))) * 0.022 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("whoosh", 670 + i), st - 0.3, 0.1, pan=-0.6)
        place(s, sfx("sparkle", 673 + i), e + 0.4, 0.12)
    place(s, sfx("pop", 679), T_STEP[0], 0.1)
    place(s, sfx("sparkle", 678), T_MSG[0], 0.18)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Adab Saat Bermimpi Buruk 🌙
Seri Dzikir Harian #67

{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}" (3×)

Yang diajarkan Nabi shallallahu 'alaihi wa sallam:
1. Meniup ringan (meludah tanpa air) ke kiri 3×
2. Berlindung kepada Allah dari setan 3×
3. Berpindah dari posisi tidur semula
4. Tidak menceritakan mimpi buruk itu kepada siapa pun
(dalam riwayat lain: bangun lalu shalat)

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Mimpi yang baik dari Allah, dan mimpi buruk dari setan. Apabila salah seorang dari kalian melihat sesuatu yang tidak ia sukai, hendaklah ia meniup ke kiri tiga kali dan berlindung kepada Allah dari setan tiga kali, serta berpindah dari sisi tidurnya. Sungguh mimpi itu tidak akan membahayakannya." (HR. Muslim no. 2261–2262)

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#mimpiburuk #adabtidur #taawudz #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 67", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Bermimpi", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("Buruk", "serif", 120, INK, weight=600), W / 2, 460)
    paste(im, text_img("4 adab dari Rasulullah", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
