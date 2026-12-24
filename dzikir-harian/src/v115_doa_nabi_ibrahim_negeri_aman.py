"""115 · Doa Nabi Ibrahim: "Rabbij'al haadzal balada aaminaa…" (QS. Ibrahim: 35). Gaya: relief pahatan batu pasir — kota & lengkung pelindung dipahat perlahan di dinding batu."""
from common import *

NAME = "115_doa_nabi_ibrahim_negeri_yang_aman"
SAND = (212, 168, 118); INK = (60, 36, 22); ACC = (150, 70, 30)
PH = [("رَبِّ اجْعَلْ هَذَا الْبَلَدَ آمِنًا", "Rabbij‘al haadzal balada aaminaa", "Ya Rabbku, jadikanlah negeri ini (Makkah) negeri yang aman", 90),
      ("وَاجْنُبْنِي وَبَنِيَّ أَنْ نَعْبُدَ الْأَصْنَامَ", "wajnubnii wa baniyya an na‘budal ashnaam", "dan jauhkanlah aku beserta anak cucuku dari menyembah berhala", 72)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
RX0, RY0, RW, RH = 90, 780, 900, 1000

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1151)
    # tekstur batu pasir berlapis
    n = value_noise(W // 2, H // 2, 40, 4, 1151)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    yy = np.arange(H)[:, None]
    strata = 0.5 + 0.5 * np.sin(yy / 23 + 4 * n)
    base = np.array(SAND, np.float32)[None, None, :] * (0.9 + 0.05 * strata[..., None] + 0.12 * (n[..., None] - 0.5))
    xx = np.arange(W)[None, :]
    row = (yy // 190)
    mortar = ((yy % 190) < 5) | (((xx + (row % 2) * 170) % 340) < 5)
    base = np.where(mortar[..., None], base * 0.9, base)
    base += rng.normal(0, 5, (H, W, 1))
    _c["stone"] = np.clip(base, 0, 255)
    # masker relief: 0 = kota/pegunungan/Ka'bah (frasa 1), 1 = lengkung & ornamen (frasa 2)
    A = Image.new("L", (RW, RH), 0); da = ImageDraw.Draw(A)
    da.polygon([(0, 760), (140, 560), (260, 680), (400, 500), (560, 700), (700, 540), (900, 760), (900, 820), (0, 820)], fill=150)   # pegunungan
    da.rectangle((360, 600, 540, 790), fill=255)   # Ka'bah
    da.rectangle((360, 640, 540, 664), fill=200)   # kiswah sabuk
    da.rectangle((470, 690, 500, 790), fill=200)
    for q in range(9):   # rumah-rumah kota
        x = 40 + q * 95
        if 330 < x < 560: continue
        h = 70 + (q * 37) % 60
        da.rectangle((x, 800 - h, x + 70, 820), fill=210)
        da.rectangle((x + 24, 800 - h + 20, x + 46, 800 - h + 46), fill=120)
    da.rectangle((0, 820, 900, 860), fill=180)
    B = Image.new("L", (RW, RH), 0); db = ImageDraw.Draw(B)
    db.rectangle((30, 300, 70, 900), fill=230); db.rectangle((830, 300, 870, 900), fill=230)   # tiang
    db.pieslice((30, 30, 870, 570), 180, 360, fill=230); db.pieslice((70, 70, 830, 530), 180, 360, fill=0)
    for k in range(13):   # gigi ornamen di lengkung
        a = math.pi + k * math.pi / 12
        cx, cy = 450 + 400 * math.cos(a), 300 + 250 * math.sin(a)
        db.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=255)
    for k in range(8):   # bintang segi delapan di atas
        cx, cy = 140 + k * 89, 940
        db.regular_polygon((cx, cy, 30), 8, rotation=22.5, fill=230)
        db.regular_polygon((cx, cy, 14), 8, fill=120)
    db.rectangle((30, 900, 870, 980), outline=230, width=10)
    _c["mA"], _c["mB"] = np.asarray(A).astype(np.float32) / 255, np.asarray(B).astype(np.float32) / 255
    _c["dust"] = rng.uniform(0, 1, (60, 4))
    return _c


def carve_mask(m, p, seed):
    """Pahatan maju dari kiri ke kanan dengan tepi kasar."""
    if p >= 1: return m
    if p <= 0: return m * 0
    xs = np.arange(RW)[None, :]
    rng = np.random.default_rng(seed)
    edge = p * (RW + 80) - 40 + 30 * np.sin(np.arange(RH)[:, None] / 17 + seed)
    return m * np.clip((edge - xs) / 30, 0, 1)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    pa = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for k, (s, e, _) in enumerate(SEQ) if k % 2 == 0) / 3
    pb = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for k, (s, e, _) in enumerate(SEQ) if k % 2 == 1) / 3
    h = np.maximum(carve_mask(A["mA"], pa, 1), carve_mask(A["mB"], pb, 2))
    hi = Image.fromarray((h * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
    hf = np.asarray(hi).astype(np.float32) / 255
    # pencahayaan dari kiri atas: turunan arah
    gx = np.roll(hf, -3, 1) - np.roll(hf, 3, 1)
    gy = np.roll(hf, -3, 0) - np.roll(hf, 3, 0)
    light = -(gx + gy) * 2.2
    light[:, :6] = 0; light[:, -6:] = 0; light[:6] = 0; light[-6:] = 0
    st = A["stone"].copy()
    reg = st[RY0:RY0 + RH, RX0:RX0 + RW]
    reg *= (1 + np.clip(light, -0.55, 0.55)[..., None] - 0.05 * hf[..., None])
    st[RY0:RY0 + RH, RX0:RX0 + RW] = reg
    c = Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).convert("RGBA")
    # debu pahatan berjatuhan di tepi pahat
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k, (s, e, _) in enumerate(SEQ):
        if not cov and s <= t < e + 0.4:
            p = lin(t, s, e + 0.4)
            ex = RX0 + p * RW
            for fx, fy, fs, fv in A["dust"]:
                ph = (t * (0.8 + fv) + fx) % 1
                x = ex + (fx - 0.5) * 60 + ph * 30; y = RY0 + fy * RH + ph * 140
                dl.ellipse((x - 2 - 3 * fs, y - 2 - 3 * fs, x + 2 + 3 * fs, y + 2 + 3 * fs), fill=(240, 210, 170, int(200 * (1 - ph))))
            # pahat
            cy = RY0 + RH * (0.5 + 0.4 * math.sin(t * 2.2 + k))
            dl.polygon([(ex, cy), (ex + 16, cy - 10), (ex + 120, cy - 70), (ex + 128, cy - 56), (ex + 22, cy + 6)], fill=(120, 120, 130, 255))
            dl.rectangle((ex + 118, cy - 96, ex + 150, cy - 50), fill=(110, 70, 40, 255))
    c.alpha_composite(lay)
    # cahaya senja hangat
    paste(c, radial_glow(700, (255, 200, 140, 60), 1.8), 200, 700, 1)
    card_intro(c, t, 115, "Doa Nabi Ibrahim", "Untuk negeri yang aman & keturunan bertauhid", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Doa seorang ayah untuk negerinya", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan untuk anak cucunya…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Keamanan & tauhid:", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("warisan terbaik untuk keturunan", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 240, 224), 248)
    card_text(c, t, *T_FAD, "“Dan (ingatlah) ketika Ibrahim berkata: Ya Rabbku, jadikanlah negeri ini (Makkah) negeri yang aman, dan jauhkanlah aku beserta anak cucuku dari menyembah berhala.”",
              "QS. IBRAHIM: 35", INK, ACC, y=900, size=50, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=1151, lfo=0.06, depth=0.5) * 0.008   # angin gurun
    drone = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((73.4, 0.5), (110, 0.35), (146.8, 0.2), (220, 0.08))) * 0.018 * np.clip(u / 6, 0, 1)
    x += np.stack([drone, drone], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        tt = st; k = 0
        while tt < e + 0.3:   # ketukan palu & pahat
            place(s, sfx("tick", 1152 + (i * 13 + k) % 29), tt, 0.07, pan=-0.6 + 1.2 * (tt - st) / (e + 0.3 - st))
            place(s, sfx("thump", 1190 + (k % 7)), tt + 0.01, 0.03)
            tt += 0.55; k += 1
        n = int(2.0 * SR); uu = np.arange(n) / SR
        f = (220, 261.6)[i % 2] * (1 + 0.12 * (i // 2))
        tone = (np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(2 * np.pi * f * 1.5 * uu)) * np.exp(-uu * 1.8) * 0.022
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.3, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Ibrahim untuk Negeri & Keturunan 🏛️
Seri Dzikir Harian #115

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan (ingatlah) ketika Ibrahim berkata: Ya Rabbku, jadikanlah negeri ini (Makkah) negeri yang aman, dan jauhkanlah aku beserta anak cucuku dari menyembah berhala." (QS. Ibrahim: 35)

Nabi Ibrahim, kekasih Allah, tetap memohon dijauhkan dari kesyirikan. Lalu bagaimana dengan kita? Doakan negeri dan keturunan kita 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiibrahim #doaquran #doauntukanak #tauhid #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 115", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Ibrahim", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Negeri yang Aman", "serif", 104, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbij‘al haadzal balada aaminaa", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
