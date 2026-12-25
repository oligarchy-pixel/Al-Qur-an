"""154 · Doa Nabi Zakariya "Rabbi innii wahanal 'azhmu minnii wasyta'alar ra'su syaibaa, wa lam akum bidu'aa-ika rabbi syaqiyyaa" (QS. Maryam: 4). Gaya: lukisan ubin biru-putih (azulejo) — mihrab, pohon zaitun tua, dan lampu dilukis kuas kobalt perlahan di atas ubin keramik berglasir."""
from common import *

NAME = "154_doa_nabi_zakariya_lam_akun_syaqiyya"
INK = (20, 44, 110); ACC = (40, 90, 190); BG = (244, 244, 240)
PH = [("رَبِّ إِنِّي وَهَنَ الْعَظْمُ مِنِّي", "Rabbi innii wahanal ‘azhmu minnii", "Ya Rabbku, sungguh tulangku telah lemah", 104),
      ("وَاشْتَعَلَ الرَّأْسُ شَيْبًا", "wasyta‘alar ra’su syaibaa", "dan kepalaku telah dipenuhi uban", 112),
      ("وَلَمْ أَكُنْ بِدُعَائِكَ رَبِّ شَقِيًّا", "wa lam akum bidu‘aa-ika rabbi syaqiyyaa", "dan aku belum pernah kecewa dalam berdoa kepada-Mu, ya Rabbku", 98)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.3) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
TS = 135; TX0 = (W - 7 * TS) / 2 + 0; TY0 = 790; TC, TR = 7, 7


def scene():
    """lukisan dalam skala 0..1 (gelap = kobalt pekat)"""
    w, h = TC * TS, TR * TS
    im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    # mihrab berlengkung
    d.rectangle((150, 300, w - 150, h), fill=250)
    d.ellipse((150, 60, w - 150, 540), fill=250)
    d.rectangle((190, 330, w - 190, h), fill=110); d.ellipse((190, 100, w - 190, 560), fill=110)
    for k in range(12):
        a = math.pi * k / 11
        d.ellipse((w / 2 + math.cos(a) * 350 - 10, 300 - math.sin(a) * 222 - 10, w / 2 + math.cos(a) * 350 + 10, 300 - math.sin(a) * 222 + 10), fill=0)
    # lampu gantung
    cx = w / 2
    d.line([(cx, 100), (cx, 250)], fill=250, width=4)
    d.polygon([(cx - 40, 250), (cx + 40, 250), (cx + 26, 320), (cx - 26, 320)], fill=0)
    d.polygon([(cx - 40, 250), (cx + 40, 250), (cx + 26, 320), (cx - 26, 320)], outline=250)
    d.ellipse((cx - 14, 316, cx + 14, 344), fill=250)
    # pohon zaitun tua di dalam mihrab
    rng = np.random.default_rng(1541)
    base = (cx + 40, h - 40)
    def branch(x, y, ang, L, wd, dep):
        x2, y2 = x + math.cos(ang) * L, y - math.sin(ang) * L
        d.line([(x, y), (x2, y2)], fill=240, width=int(wd))
        if dep == 0 or L < 20:
            for k in range(5):
                lx, ly = x2 + rng.normal(0, 22), y2 + rng.normal(0, 16)
                a = rng.uniform(0, math.pi)
                d.ellipse((lx - 18, ly - 7, lx + 18, ly + 7), fill=170 + int(rng.integers(0, 60)))
            return
        for da in (-0.5, 0.35):
            branch(x2, y2, ang + da + rng.normal(0, 0.15), L * 0.72, wd * 0.68, dep - 1)
    d.line([(base[0], base[1]), (base[0] - 30, base[1] - 180)], fill=240, width=40)
    branch(base[0] - 30, base[1] - 180, math.pi / 2 + 0.15, 140, 28, 5)
    # lantai & burung
    d.rectangle((0, h - 40, w, h), fill=250)
    for bx, by in ((260, 220), (720, 200), (680, 260)):
        d.arc((bx - 20, by - 10, bx, by + 10), 200, 340, fill=220, width=4); d.arc((bx, by - 10, bx + 20, by + 10), 200, 340, fill=220, width=4)
    return np.asarray(im).astype(np.float32) / 255


_c = {}
def assets():
    if _c: return _c
    sc = scene()
    w, h = TC * TS, TR * TS
    rng = np.random.default_rng(154)
    # urutan goresan kuas: blok kecil dengan noise, dari bawah ke atas berselang-seling
    n = value_noise(w // 4, h // 4, 6, 3, 1542)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    yy = np.mgrid[0:h, 0:w][0] / h
    order = 0.65 * (1 - yy) + 0.35 * n
    order = (order - order.min()) / (order.max() - order.min())
    _c["sc"] = sc; _c["order"] = order
    # ubin dasar: putih berglasir + motif sudut
    tile = Image.new("RGB", (TS, TS), (246, 246, 242)); td = ImageDraw.Draw(tile)
    for (x, y) in ((0, 0), (TS, 0), (0, TS), (TS, TS)):
        td.pieslice((x - 16, y - 16, x + 16, y + 16), 0, 360, fill=(120, 150, 210))
        td.pieslice((x - 8, y - 8, x + 8, y + 8), 0, 360, fill=(246, 246, 242))
    td.rectangle((0, 0, TS - 1, TS - 1), outline=(210, 210, 204), width=2)
    base = Image.new("RGB", (w, h))
    for r in range(TR):
        for cc in range(TC): base.paste(tile, (cc * TS, r * TS))
    _c["base"] = np.asarray(base).astype(np.float32)
    yy2, xx2 = np.mgrid[0:TS, 0:TS].astype(np.float32) / TS
    gl = np.exp(-(((xx2 - 0.3) ** 2 + (yy2 - 0.25) ** 2) / 0.02)) * 20
    _c["glaze"] = np.tile(gl, (TR, TC))[..., None]
    bg = vgrad(W, H, [(0, (246, 246, 242)), (1, (226, 230, 236))])
    d = ImageDraw.Draw(bg)
    d.rectangle((TX0 - 16, TY0 - 16, TX0 + w + 16, TY0 + h + 16), fill=(30, 60, 140))
    _c["bg"] = bg
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0
    return clamp((t - SEQ[0][0] + 0.3) / (SEQ[-1][1] - SEQ[0][0]))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = progress(t)
    rev = np.clip((P * 1.15 - A["order"]) / 0.08, 0, 1)
    paint = A["sc"] * rev
    cob = np.array((26, 58, 150), np.float32)
    img = A["base"] * (1 - paint[..., None] * 0.92) + cob * paint[..., None] * 0.92
    img = np.clip(img + A["glaze"], 0, 255)
    paste(c, Image.fromarray(img.astype(np.uint8)).convert("RGBA"), TX0 + TC * TS / 2, TY0 + TR * TS / 2)
    # nyala lampu ketika bacaan "lam akun ... syaqiyya"
    if not cov:
        g = max([window(t, SEQ[i][0], SEQ[i][1] + 1, 0.4, 0.8) for i in (2, 5)] + [0]) * clamp(P * 2)
        if g > 0: paste(c, radial_glow(180, (255, 220, 140, int(110 * g)), 2.0), W / 2, TY0 + 330)
    card_intro(c, t, 154, "Tak Pernah Kecewa\nBerdoa kepada-Mu", "Doa Nabi Zakariya · QS. Maryam: 4", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Tulang telah rapuh, rambut telah memutih,", "serif", 54, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi harapan kepada Allah tetap utuh…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Terus berdoa,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Allah tak pernah mengecewakan", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 248, 246), 250)
    card_text(c, t, *T_FAD, "“(Ingatlah) ketika dia (Zakariya) berdoa kepada Rabbnya dengan suara yang lembut. Dia (Zakariya) berkata: ‘Ya Rabbku, sungguh tulangku telah lemah dan kepalaku telah dipenuhi uban, dan aku belum pernah kecewa dalam berdoa kepada-Mu, ya Rabbku.’”",
              "QS. MARYAM: 3–4", INK, ACC, y=920, size=46, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 500, seed=1543, lfo=0.05, depth=0.4) * 0.006
    brush = noise_bed(DUR, 1500, 6000, seed=1544, lfo=1.2, depth=0.8)
    pv = np.array([progress(tt) for tt in np.arange(0, DUR, 0.1)]); act = np.interp(u, np.arange(len(pv)) * 0.1, ((pv > 0) & (pv < 1)).astype(float))
    brush = brush * (0.004 * act)[:, None]
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (116.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x = x + brush + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("paper", 1545 + i), st, 0.1)
        if i % 3 == 2: place(s, sfx("sparkle", 1555 + i), st + 0.4, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Zakariya: Tak Pernah Kecewa Berdoa kepada-Mu 🤲
Seri Dzikir Harian #154

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "(Ingatlah) ketika dia (Zakariya) berdoa kepada Rabbnya dengan suara yang lembut." (QS. Maryam: 3–4)

Di usia senja, Nabi Zakariya tetap yakin. Pengalamannya bersama Allah: setiap doa tidak pernah sia-sia. Jangan berhenti berdoa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabizakariya #maryam #doaquran #yakinkepadaallah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 154", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tak Pernah Kecewa", "serif", 104, INK, weight=600), W / 2, 340)
    paste(im, text_img("Berdoa kepada-Mu", "serif", 100, ACC, weight=600), W / 2, 460)
    paste(im, text_img("wa lam akum bidu‘aa-ika rabbi syaqiyyaa", "hand", 48, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
