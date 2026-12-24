"""137 · Doa Nabi Nuh "Annii maghluubun fantashir" (QS. Al-Qamar: 10). Gaya: gambar satu garis (one-line drawing) — satu goresan tinta tanpa putus melukis badai, gelombang, bahtera, lalu mentari pertolongan."""
from common import *
from common import _fft_filter

NAME = "137_doa_nabi_nuh_annii_maghluubun_fantashir"
INK = (34, 32, 36); ACC = (196, 70, 50); BG = (246, 241, 230)
PH = [("أَنِّي مَغْلُوبٌ فَانْتَصِرْ", "Annii maghluubun fantashir", "Sesungguhnya aku telah dikalahkan, maka tolonglah (aku)", 124)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=4.4)] * 5, 10.0, 2.2)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def build():
    P = []; marks = []
    def add(pts): P.extend([tuple(map(float, q)) for q in pts])
    # awan badai (kiri ke kanan)
    for k in range(5):
        cx = 180 + k * 170; cy = 960 + 30 * math.sin(k * 1.7)
        r = 70 + 20 * (k % 2)
        add([(cx + r * math.cos(a), cy - abs(r * math.sin(a)) * 0.9) for a in np.linspace(math.pi, 0, 18)])
    add([(960, 1010), (950, 1030)])
    # hujan zig-zag (kanan ke kiri)
    for k in range(6, -1, -1):
        x = 200 + k * 110
        add([(x + 40, 1040), (x + 20, 1110), (x + 50, 1110), (x + 30, 1180), (x - 30, 1050)])
    add([(70, 1060), (60, 1460)])
    marks.append(len(P))
    # gelombang besar (kiri ke kanan)
    add([(x, 1490 + 34 * math.sin(x / 52)) for x in np.linspace(60, 1020, 90)])
    add([(1020, 1440), (760, 1400)])
    marks.append(len(P))
    # bahtera
    add([(750, 1350), (690, 1430), (390, 1430), (330, 1350), (750, 1350), (650, 1350), (650, 1270), (430, 1270), (430, 1350),
         (540, 1350), (540, 1270), (540, 1170), (620, 1200), (540, 1230)])
    marks.append(len(P))
    # mentari pertolongan
    add([(540, 1170), (760, 890)])
    add([(820 + 70 * math.cos(a), 830 + 70 * math.sin(a)) for a in np.linspace(math.pi * 0.75, math.pi * 0.75 + 2 * math.pi, 30)])
    for k in range(10):
        a = math.pi * 0.75 + k * math.pi / 5
        add([(820 + 80 * math.cos(a), 830 + 80 * math.sin(a)), (820 + 135 * math.cos(a + 0.1), 830 + 135 * math.sin(a + 0.1)), (820 + 82 * math.cos(a + 0.31), 830 + 82 * math.sin(a + 0.31))])
    marks.append(len(P))
    # air tenang
    add([(1010, 900), (1010, 1580)])
    for k in range(3):
        row = [(80 + 920 * u, 1590 + k * 44 + 6 * math.sin(u * 20 + k)) for u in np.linspace(0, 1, 30)]
        add(row[::-1] if k % 2 == 0 else row)
    marks.append(len(P))
    arr = np.array(P, np.float32)
    seg = np.sqrt(((arr[1:] - arr[:-1]) ** 2).sum(1))
    cum = np.concatenate([[0], np.cumsum(seg)]); cum /= cum[-1]
    stops = [0.0] + [float(cum[min(m, len(cum) - 1)]) for m in marks[:-1]] + [1.0]
    return arr, cum, stops, marks


ARR, CUM, STOPS, MARKS = build()


def drawn(t):
    if FLAGS["cover"]: return 1.0
    v = 0.0
    for i, (s, e, _) in enumerate(SEQ):
        if t < s: break
        k = ease(clamp((t - s) / (e - s + 1.0)))
        v = max(v, STOPS[i] + (STOPS[i + 1] - STOPS[i]) * k)
    return v


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # tekstur kertas: garis halus
    for y in range(830, 1780, 6):
        pass
    f = drawn(t)
    n = int(np.searchsorted(CUM, f))
    pts = [tuple(p) for p in ARR[: max(2, n + 1)]]
    if n < len(ARR) - 1 and n > 0:
        a = (f - CUM[n - 1]) / max(1e-6, CUM[n] - CUM[n - 1]) if n > 0 else 0
    # garis dibagi: bagian mentari berwarna aksen
    sun0 = MARKS[2]; sun1 = MARKS[3]
    if len(pts) > 1:
        d.line(pts[: min(len(pts), sun0 + 1)], fill=INK, width=7, joint="curve")
        if len(pts) > sun0:
            d.line(pts[sun0: min(len(pts), sun1 + 1)], fill=ACC, width=7, joint="curve")
        if len(pts) > sun1:
            d.line(pts[sun1:], fill=INK, width=7, joint="curve")
        x, y = pts[-1]
        if not cov and 0 < f < 1:
            d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=ACC)
            d.line([(x, y), (x + 40, y - 90)], fill=(120, 110, 100), width=10)   # gagang pena
    if not cov:
        a = window(t, T_MSG[0] - 3, T_FAD[0], 1.5, 0.6)
        if a > 0: paste(c, radial_glow(260, (255, 200, 140, int(110 * a)), 1.5), 820, 830)
    card_intro(c, t, 137, "Doa Nabi Nuh\nKetika Terdesak", "QS. Al-Qamar: 10", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setelah 950 tahun berdakwah,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("doa beliau hanya beberapa kata…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 5, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, 5, 640, ACC, gap=42, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Maka Kami bukakan", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("pintu-pintu langit…", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 238), 250)
    card_text(c, t, *T_FAD, "“Maka dia (Nuh) mengadu kepada Rabbnya: ‘Sesungguhnya aku telah dikalahkan, maka tolonglah (aku).’ Lalu Kami bukakan pintu-pintu langit dengan (menurunkan) air yang tercurah.”",
              "QS. AL-QAMAR: 10–11", INK, ACC, y=900, size=50, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1371, lfo=0.05, depth=0.4) * 0.006
    rng = np.random.default_rng(1372)
    # goresan pena mengikuti kecepatan menggambar
    fs = np.array([drawn(tt) for tt in np.arange(0, DUR, 0.05)])
    vel = np.interp(u, np.arange(len(fs)) * 0.05, np.abs(np.gradient(fs)) * 20 * 30)
    pen = _fft_filter(rng.standard_normal(m), 2500, 9000) * np.clip(vel, 0, 1) * 0.02
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (130.8, 0.3), (164.8, 0.25), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    rain = noise_bed(DUR, 2000, 8000, seed=1373, lfo=0.1, depth=0.3) * (0.012 * np.clip((u - SEQ[0][0]) / 4, 0, 1) * np.clip((SEQ[2][0] - u) / 4, 0, 1))[:, None]
    x += np.stack([pen + pad, pen * 0.9 + pad], 1).astype(np.float32) + rain.astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("thump", 1374), SEQ[0][0] + 1.0, 0.25)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("pen", 1375 + i), st, 0.04)
    place(s, sfx("sparkle", 1380), SEQ[3][0] + 1.5, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Nuh: Annii Maghluubun Fantashir ✒️🌊
Seri Dzikir Harian #137

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Maka dia (Nuh) mengadu kepada Rabbnya: 'Sesungguhnya aku telah dikalahkan, maka tolonglah (aku).' Lalu Kami bukakan pintu-pintu langit dengan (menurunkan) air yang tercurah." (QS. Al-Qamar: 10–11)

Ketika merasa kalah dan tak berdaya, adukan kepada Allah dengan kalimat yang singkat namun jujur. Dalam video diulang 5 kali 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabinuh #doaquran #alqamar #pertolonganallah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 137", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Nuh", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Ketika Terdesak", "serif", 104, ACC, weight=600), W / 2, 460)
    paste(im, text_img("أَنِّي مَغْلُوبٌ فَانْتَصِرْ", "amiri", 90, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
