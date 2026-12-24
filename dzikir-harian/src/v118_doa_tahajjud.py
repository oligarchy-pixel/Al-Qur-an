"""118 · Doa pembuka shalat tahajjud: "Allaahumma lakal hamdu anta qayyimus samaawaati wal ardh…" (HR. Bukhari 1120). Gaya: partikel cahaya generatif — ribuan titik mengalir mengikuti medan aliran, makin terang tiap pujian."""
from common import *

NAME = "118_doa_tahajjud_lakal_hamdu"
BG = (4, 6, 16); INK = (240, 244, 255); ACC = (150, 210, 255)
PH = [("اللَّهُمَّ لَكَ الْحَمْدُ أَنْتَ قَيِّمُ السَّمَاوَاتِ وَالْأَرْضِ", "Allaahumma lakal hamdu, anta qayyimus samaawaati wal ardh", "Ya Allah, bagi-Mu segala puji, Engkaulah yang mengurus langit dan bumi", 60),
      ("وَمَنْ فِيهِنَّ", "wa man fiihinn", "beserta seluruh isinya", 120),
      ("وَلَكَ الْحَمْدُ لَكَ مُلْكُ السَّمَاوَاتِ وَالْأَرْضِ", "wa lakal hamdu, laka mulkus samaawaati wal ardh", "bagi-Mu segala puji, milik-Mu kerajaan langit dan bumi", 64),
      ("وَمَنْ فِيهِنَّ", "wa man fiihinn", "beserta seluruh isinya", 120),
      ("وَلَكَ الْحَمْدُ أَنْتَ نُورُ السَّمَاوَاتِ وَالْأَرْضِ", "wa lakal hamdu, anta nuurus samaawaati wal ardh", "bagi-Mu segala puji, Engkaulah cahaya langit dan bumi", 64),
      ("وَمَنْ فِيهِنَّ", "wa man fiihinn", "beserta seluruh isinya", 120)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.8) for p in PH], 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NP = 4200
CX, CY = 540, 1290
COLS = np.array([(120, 170, 255), (180, 140, 255), (255, 210, 140)], np.float32)

_c = {}
def init():
    if _c: return _c
    rng = np.random.default_rng(1181)
    _c["seed"] = rng.uniform(0, 1, (NP, 4)).astype(np.float32)
    return _c


def positions(t, k):
    """Posisi analitik partikel: orbit berlapis (langit) + aliran sinus; k menyatukan jadi cincin cahaya."""
    S = init()["seed"]
    r0 = 80 + 420 * np.sqrt(S[:, 0])
    a0 = S[:, 1] * 2 * np.pi
    sp = (0.05 + 0.25 * (1 - S[:, 0])) * (1 + 0.6 * k)
    a = a0 + t * sp
    # aliran bebas: mengalir naik seperti asap halus
    fx = CX + (S[:, 2] - 0.5) * 1000 + 60 * np.sin(t * 0.3 + S[:, 3] * 9 + S[:, 1] * 4)
    fy = 1780 - ((S[:, 3] * 1000 + t * (20 + 40 * S[:, 0])) % 1000)
    # bentuk: tujuh lapis orbit (langit berlapis) yang rapi
    layer = np.floor(S[:, 0] * 7)
    rr = 120 + layer * 60 + 8 * np.sin(a * 3 + t)
    ox = CX + rr * np.cos(a); oy = CY + rr * np.sin(a) * 0.86
    w = np.clip(k * 1.2, 0, 1)
    return fx * (1 - w) + ox * w, fy * (1 - w) + oy * w, layer


def frame(t):
    cov = FLAGS["cover"]
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.8)) for s, e, _ in SEQ) / len(SEQ)
    x, y, layer = positions(t if not cov else 30.0, k)
    S = init()["seed"]
    # jumlah partikel aktif bertambah tiap frasa
    nact = int(NP * (0.25 + 0.75 * k))
    bright = 1.3 + 0.9 * k
    acc = np.zeros((H // 2, W // 2, 3), np.float32)
    xi = (x[:nact] / 2).astype(int); yi = (y[:nact] / 2).astype(int)
    ok = (xi >= 0) & (xi < W // 2) & (yi >= 0) & (yi < H // 2)
    ci = np.clip((layer[:nact] / 3).astype(int), 0, 2)
    tw = 0.6 + 0.4 * np.sin(t * 3 + S[:nact, 2] * 20)
    np.add.at(acc, (yi[ok], xi[ok]), COLS[ci[ok]] * (tw[ok, None] * bright))
    im = Image.fromarray(np.clip(acc, 0, 255).astype(np.uint8))
    g1 = im.filter(ImageFilter.GaussianBlur(2)); g2 = im.filter(ImageFilter.GaussianBlur(10))
    arr = np.asarray(im).astype(np.float32) * 1.0 + np.asarray(g1).astype(np.float32) * 2.5 + np.asarray(g2).astype(np.float32) * 3.0
    arr = np.asarray(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)
    base = np.asarray(vgrad(W, H, [(0, BG), (0.7, (10, 14, 34)), (1, BG)]).convert("RGB")).astype(np.float32)
    # inti cahaya di tengah (nuur) muncul pada frasa ke-5
    kn = 1.0 if cov else ease(lin(t, SEQ[4][0], SEQ[5][1] + 1))
    if kn > 0:
        if "g" not in _c:
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            _c["g"] = np.exp(-(((xx - CX) / 150) ** 2 + ((yy - CY) / 130) ** 2))[..., None] * np.array((255, 220, 160), np.float32)
        arr = arr + _c["g"] * 0.75 * kn
    c = Image.fromarray(np.clip(base + arr, 0, 255).astype(np.uint8)).convert("RGBA")
    card_intro(c, t, 118, "Doa Tahajjud", "Pujian Nabi saat bangun shalat malam", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di sepertiga malam terakhir…", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("Nabi memulai dengan pujian ini", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 720, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Pengurus, Pemilik,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan Cahaya langit & bumi", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (6, 8, 20), 245)
    card_text(c, t, *T_FAD, "Apabila Nabi shallallahu ‘alaihi wa sallam bangun di malam hari untuk tahajjud, beliau berdoa: “Allaahumma lakal hamdu, anta qayyimus samaawaati wal ardhi wa man fiihinn, wa lakal hamdu, laka mulkus samaawaati… anta nuurus samaawaati wal ardhi wa man fiihinn…”",
              "HR. BUKHARI NO. 1120", INK, ACC, y=900, size=44, label="DALIL", says="Dari Ibnu ‘Abbas radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    k = np.zeros(m)
    for st, e, _ in SEQ: k += np.clip((u - st) / (e + 0.8 - st), 0, 1)
    k /= len(SEQ)
    x = noise_bed(DUR, 60, 500, seed=1181, lfo=0.04, depth=0.3) * 0.006
    pad = np.zeros(m)
    for f, a in ((98, 0.5), (146.8, 0.35), (196, 0.25), (246.9, 0.18), (293.7, 0.12), (392, 0.06)):
        pad += np.sin(2 * np.pi * f * u + 0.3 * np.sin(2 * np.pi * 0.05 * u)) * a
    pad *= 0.014 * np.clip(u / 6, 0, 1) * (0.5 + 0.5 * k)
    x += np.stack([pad, pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1182)
    for q in range(int(DUR * 2)):   # kilau partikel acak
        tt = rng.uniform(4, T_FAD[0])
        place(s, sfx("sparkle", 1183 + q % 37), tt, 0.015 + 0.03 * float(np.interp(tt, u[::SR // 10], k[::SR // 10])), pan=rng.uniform(-0.7, 0.7))
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(2.2 * SR); uu = np.arange(n) / SR
        f = (293.7, 392, 329.6, 440, 392, 587.3)[i]
        tone = (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 2 * uu)) * np.exp(-uu * 1.8) * 0.024
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.2, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.6, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Pembuka Shalat Tahajjud 🌌
Seri Dzikir Harian #118

{PH[0][0]} {PH[1][0]}، {PH[2][0]} {PH[3][0]}، {PH[4][0]} {PH[5][0]}

{PH[0][1]} {PH[1][1]}, {PH[2][1]} {PH[3][1]}, {PH[4][1]} {PH[5][1]}…

Artinya: "{PH[0][2]} {PH[1][2]}; {PH[2][2]} {PH[3][2]}; {PH[4][2]} {PH[5][2]}…"

📖 Dalil
Dari Ibnu 'Abbas radhiyallahu 'anhuma: Apabila Nabi shallallahu 'alaihi wa sallam bangun di malam hari untuk tahajjud, beliau berdoa dengan doa ini. (HR. Bukhari no. 1120)

Video ini memuat bagian awal doa. Doa lengkapnya masih berlanjut dengan pujian dan permohonan ampun.

Mulailah qiyamul lail dengan memuji Allah, Pengurus, Pemilik, dan Cahaya langit dan bumi 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doatahajjud #qiyamullail #shalatmalam #lakalhamdu #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 118", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Pembuka", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Tahajjud", "serif", 132, ACC, weight=600), W / 2, 470)
    paste(im, text_img("allaahumma lakal hamdu…", "hand", 62, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
