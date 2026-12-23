"""89 · Doa ziarah kubur (HR. Muslim no. 975). Gaya: litografi senja dua-tiga warna — pohon kamboja, nisan sederhana, bunga gugur."""
from common import *

NAME = "89_doa_ziarah_kubur"
INK = (54, 36, 60); ACC = (150, 46, 70); PAPER = (244, 226, 208)
PH = [("السَّلَامُ عَلَيْكُمْ أَهْلَ الدِّيَارِ", "Assalaamu ‘alaikum ahlad diyaari", "Salam sejahtera atas kalian, wahai penghuni kubur", 100),
      ("مِنَ الْمُؤْمِنِينَ وَالْمُسْلِمِينَ", "minal mu’miniina wal muslimiin", "dari kalangan orang beriman dan kaum muslimin", 100),
      ("وَإِنَّا إِنْ شَاءَ اللهُ بِكُمْ لَاحِقُونَ", "wa innaa in syaa-allaahu bikum laahiquun", "dan sungguh kami, insya Allah, akan menyusul kalian", 94),
      ("أَسْأَلُ اللهَ لَنَا وَلَكُمُ الْعَافِيَةَ", "as-alullaaha lanaa wa lakumul ‘aafiyah", "aku memohon kepada Allah keselamatan bagi kami dan kalian", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.5) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GROUND = 1500
GRAVES = [(250, 1560, 0.9), (560, 1610, 1.1), (850, 1550, 0.85), (400, 1470, 0.7), (720, 1460, 0.65)]


def litho(im, seed, amount=0.25):
    """tekstur litografi: grain batu + sedikit pergeseran registrasi."""
    a = np.asarray(im).astype(np.float32)
    n = value_noise(im.width, im.height, 2, 2, seed)
    a[..., :3] *= (1 - amount / 2 + amount * n[..., None])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    sky = np.where(g < 0.62, np.array((140, 120, 170)) * (1 - g / 0.62) + np.array((250, 186, 150)) * (g / 0.62), np.array((250, 186, 150)))
    im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((620, 1020, 860, 1260), fill=(255, 220, 170))  # matahari terbenam
    for k, (yb, col) in enumerate(((1280, (170, 120, 140)), (1380, (120, 90, 120)))):
        pts = [(x, yb - 50 * math.sin(x * 0.005 + k * 2) - 20 * math.sin(x * 0.02)) for x in range(-20, W + 40, 20)]
        d.polygon(pts + [(W, H), (0, H)], fill=col)
    d.rectangle((0, GROUND, W, H), fill=(90, 70, 90))
    # nisan sederhana (batu tegak tanpa hiasan)
    for x, y, s in GRAVES:
        w, h = 46 * s, 110 * s
        d.ellipse((x - 120 * s, y - 14 * s, x + 120 * s, y + 30 * s), fill=(76, 58, 78))
        d.rounded_rectangle((x - w / 2, y - h, x + w / 2, y), 10, fill=(200, 180, 180))
        d.line([(x + w / 2 - 6, y - h + 10), (x + w / 2 - 6, y - 4)], fill=(150, 130, 140), width=4)
    # pohon kamboja (cabang meliuk)
    def branch(x, y, a, L, wd, depth, rng):
        if depth == 0 or L < 20:
            for _ in range(6):
                fx, fy = x + rng.uniform(-40, 40), y + rng.uniform(-30, 30)
                d.ellipse((fx - 30, fy - 12, fx + 30, fy + 12), fill=(80, 120, 80))
            return
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
        d.line([(x, y), (x2, y2)], fill=(70, 54, 66), width=int(wd))
        d.ellipse((x2 - wd / 2, y2 - wd / 2, x2 + wd / 2, y2 + wd / 2), fill=(70, 54, 66))
        for da in (-0.5, 0.45):
            branch(x2, y2, a + da + rng.uniform(-0.15, 0.15), L * 0.72, wd * 0.68, depth - 1, rng)
    branch(150, GROUND + 20, -1.35, 300, 46, 5, np.random.default_rng(891))
    im = litho(im, 892)
    _c["bg"] = im
    # bunga kamboja
    fl = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); df = ImageDraw.Draw(fl)
    for q in range(5):
        a = q * 2 * math.pi / 5
        df.ellipse((32 + 14 * math.cos(a) - 12, 32 + 14 * math.sin(a) - 12, 32 + 14 * math.cos(a) + 12, 32 + 14 * math.sin(a) + 12), fill=(255, 250, 240, 255))
    df.ellipse((24, 24, 40, 40), fill=(250, 210, 90, 255))
    _c["fl"] = fl
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    # bunga kamboja di dahan
    rng = np.random.default_rng(893)
    spots = [(rng.uniform(20, 600), rng.uniform(700, 960)) for _ in range(18)]
    for i, (x, y) in enumerate(spots):
        s = 0.7 + 0.3 * math.sin(i)
        paste(c, A["fl"].rotate(i * 37).resize((int(64 * s), int(64 * s))), x, y, 0.95)
    # bunga gugur ke tanah, tiap bacaan menambah satu di dekat nisan
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / len(SEQ)
    for j in range(10):
        ph = (t * 0.06 + j * 0.13) % 1
        x0, y0 = spots[j]
        x = x0 + ph * 260 + 30 * math.sin(t * 1.4 + j); y = y0 + ph * (GROUND + 60 - y0)
        paste(c, A["fl"].rotate(t * 80 + j * 40).resize((40, 40)), x, y, math.sin(ph * math.pi) * 0.9)
    nf = int(k * 14)
    for j in range(nf):
        gx, gy, s = GRAVES[j % len(GRAVES)]
        x = gx + (j * 37 % 120 - 60) * s; y = gy + 6 + (j * 13 % 18)
        paste(c, A["fl"].resize((34, 34)), x, y, 1)
    # burung pulang ke sarang
    d = ImageDraw.Draw(c, "RGBA")
    for j in range(5):
        bx = (W + 60) - ((t * 40 + j * 150) % (W + 120)); by = 760 + 40 * j + 12 * math.sin(t * 2 + j)
        w = 14 * (1 + 0.5 * math.sin(t * 7 + j))
        d.line([(bx - 16, by - w / 2), (bx, by), (bx + 16, by - w / 2)], fill=INK + (200,), width=3)
    card_intro(c, t, 89, "Doa Ziarah Kubur", "Salam untuk penghuni kubur", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ziarahilah kubur,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("karena ia mengingatkan akhirat", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (n - 1) % 4 + 1, 4, 700, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Kita pun akan menyusul,", "serif", 68, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("siapkan bekal terbaik", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 236, 224), 250)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam mengajarkan para sahabat jika keluar ke pekuburan untuk mengucapkan: “Assalaamu ‘alaikum ahlad diyaari minal mu’miniina wal muslimiin, wa innaa in syaa-allaahu bikum laahiquun, as-alullaaha lanaa wa lakumul ‘aafiyah.”",
              "HR. MUSLIM NO. 975", INK, ACC, y=880, size=46, label="DALIL", says="Dari Buraidah radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=PAPER)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=891, lfo=0.08, depth=0.5) * 0.01
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (130.8, 0.3), (164.8, 0.3), (220, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(894)
    for k in range(int(DUR / 4)):  # kicau burung senja jauh
        tt = 2 + k * 4 + rng.uniform(-1, 1); n = int(0.25 * SR); uu = np.arange(n) / SR
        f = 2400 + 600 * np.sin(uu * 40)
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-uu * 12) * 0.012
        place(s, np.stack([ch, ch], 1).astype(np.float32), tt, 1.0, pan=rng.uniform(-0.7, 0.7))
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("paper", 895 + i), e + 0.2, 0.05)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.26), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ziarah Kubur — Salam untuk Penghuni Kubur 🌸
Seri Dzikir Harian #89

{PH[0][0]} {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]} {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}, {PH[2][2]}. {PH[3][2].capitalize()}."

📖 Dalil
Dari Buraidah radhiyallahu 'anhu, Rasulullah shallallahu 'alaihi wa sallam mengajarkan para sahabat apabila keluar ke pekuburan untuk mengucapkan doa di atas. (HR. Muslim no. 975)

Ziarah kubur melembutkan hati dan mengingatkan kita pada akhirat. Doakan juga keluarga yang telah mendahului kita 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaziarahkubur #ziarahkubur #mengingatmati #assalamualaikumahladdiyar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 89", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Ziarah", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Kubur", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("assalaamu ‘alaikum ahlad diyaar", "hand", 54, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
