"""269 · Doa Rasulullah shallallahu ‘alaihi wa sallam di penutup surah Al-Anbiya: “Rabbihkum bil haqq, wa rabbunar rahmaanul musta‘aanu ‘alaa maa tashifuun” (QS. Al-Anbiya: 112).
Gaya: poster geometris Bauhaus — lingkaran merah, segitiga kuning, persegi biru, dan batang hitam meluncur masuk lalu tersusun dalam komposisi seimbang di atas kertas putih gading; kebenaran yang tegak dan adil."""
from rich3 import *

NAME = "269_rabbihkum_bil_haqq"
INK = (28, 28, 30); ACC = (210, 52, 40); BG = (242, 236, 224)
PH = [("رَبِّ احْكُمْ بِالْحَقِّ", "Rabbihkum bil haqq", "Ya Rabbku, berilah keputusan dengan adil (benar)", 120),
      ("وَرَبُّنَا الرَّحْمَٰنُ الْمُسْتَعَانُ عَلَىٰ مَا تَصِفُونَ", "wa rabbunar rahmaanul musta‘aanu ‘alaa maa tashifuun", "Dan Rabb kami Yang Maha Pengasih, tempat memohon pertolongan atas apa yang kalian katakan", 76)]
REPS = 6
E = dict(no=269, title="Putuskanlah dengan Kebenaran", sub="Doa di penutup surah Al-Anbiya",
         story=[("Surah Al-Anbiya mengisahkan para nabi", "yang didustakan, diejek, dan dimusuhi kaumnya…"),
                ("Di akhir surah, Allah memerintahkan Rasul-Nya berdoa:", "“Ya Rabbku, putuskanlah dengan kebenaran.”"),
                ("Ketika tuduhan dan ucapan buruk datang bertubi,", "seorang mukmin menyerahkan keputusan kepada Rabb Yang Maha Adil.")],
         words=[("احْكُمْ", "berilah keputusan"), ("بِالْحَقِّ", "dengan kebenaran, keadilan"), ("الرَّحْمَٰنُ", "Yang Maha Pengasih"),
                ("الْمُسْتَعَانُ", "tempat memohon pertolongan"), ("تَصِفُونَ", "apa yang kalian katakan")],
         tips=["Saat difitnah, serahkan kepada Allah", "Jangan membalas tuduhan dengan tuduhan",
               "Kebenaran pasti tampak pada waktunya", "Mohon pertolongan hanya kepada-Nya",
               "Tetap tenang, tetap adil", "Allah Maha Mengetahui yang tersembunyi"],
         msg=("Bentuk-bentuk menemukan tempatnya;", "kebenaran pun akan tegak pada waktunya"),
         dalil="Allah Ta’ala berfirman: “(Muhammad) berkata: Ya Rabbku, berilah keputusan dengan adil. Dan Rabb kami ialah Yang Maha Pemurah lagi Yang dimohonkan pertolongan-Nya terhadap apa yang kamu katakan.”",
         src="QS. AL-ANBIYA: 112", says="", dsize=44,
         virt=[("Dan Allah memutuskan dengan kebenaran.", "QS. GHAFIR: 20"),
               ("Maka bersabarlah (Ya‘qub berkata), kesabaran yang baik; dan Allah sajalah tempat memohon pertolongan terhadap apa yang kamu ceritakan.", "QS. YUSUF: 18")],
         when=[("SAAT DIFITNAH", "Menyerahkan keputusan kepada Allah"),
               ("SAAT BERSELISIH", "Memohon keputusan yang benar"),
               ("SAAT DIREMEHKAN", "Bersandar kepada Ar-Rahman")],
         points=["Doa ini adalah penutup surah yang penuh kisah perjuangan para nabi.",
                 "Seorang mukmin tidak sibuk membela diri, tetapi bersandar kepada Allah.",
                 "Al-Musta‘an: hanya Allah tempat memohon pertolongan."],
         reflect="Ucapan siapa yang selama ini menyakitiku — sudahkah kuserahkan urusannya kepada Allah?",
         panel=(246, 242, 232, 246), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.9) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
RED, YEL, BLU, BLK = (210, 52, 40), (240, 190, 40), (30, 70, 150), (28, 28, 30)
# (jenis, warna, posisi akhir, ukuran, arah masuk)
SH = [("circle", RED, (380, 1080), 170, (-900, 0)),
      ("rect", BLU, (690, 1300), (300, 300), (900, 0)),
      ("tri", YEL, (380, 1480), 230, (0, 900)),
      ("bar", BLK, (540, 1640), (840, 26), (0, 600)),
      ("bar", BLK, (190, 1120), (26, 560), (0, -900)),
      ("circle", BLK, (780, 980), 56, (900, -300)),
      ("rect", RED, (830, 1530), (90, 90), (600, 600)),
      ("bar", YEL, (700, 920), (260, 26), (900, 0))]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 2, 2691)
    arr = np.array(BG)[None, None] * (0.96 + 0.05 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    N = len(SH)
    for k, (kind, col, (x, y), sz, (fx, fy)) in enumerate(SH):
        q = clamp(P * N * 1.15 - k)
        if q <= 0: continue
        e = back_out(q) if kind != "bar" else ease(q)
        ox, oy = x + fx * (1 - e), y + fy * (1 - e)
        if kind == "circle":
            r = sz * (1 + 0.015 * math.sin(tt * 1.2 + k))
            d.ellipse((ox - r, oy - r, ox + r, oy + r), fill=col)
        elif kind == "rect":
            w, h = sz
            ang = (1 - e) * 1.2
            pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
            d.polygon([(ox + px * math.cos(ang) - py * math.sin(ang), oy + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts], fill=col)
        elif kind == "tri":
            r = sz
            d.polygon([(ox, oy - r), (ox + r * 0.9, oy + r * 0.55), (ox - r * 0.9, oy + r * 0.55)], fill=col)
        else:
            w, h = sz
            if w > h: d.rectangle((ox - w / 2 * e, oy - h / 2, ox + w / 2 * e, oy + h / 2), fill=col)
            else: d.rectangle((ox - w / 2, oy - h / 2 * e, ox + w / 2, oy + h / 2 * e), fill=col)
    # label tipografi Bauhaus
    if P > 0.5:
        im = text_img("AL-HAQQ", "sans", 64, BLK + (255,), weight=800)
        paste(c, im, 750, 1110, clamp((P - 0.5) / 0.2))
        im2 = text_img("112", "sans", 40, RED + (255,), weight=800)
        paste(c, im2, 900, 1175, clamp((P - 0.6) / 0.2))
    top = vgrad(W, 770, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2690, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), ("thump", "pop", "tick"))


CAPTION = make_caption2(E, "🔺", PH,
    "Ya Rabbku, berilah keputusan dengan adil (benar). Dan Rabb kami Yang Maha Pengasih, tempat memohon pertolongan atas apa yang kalian katakan.",
    "Allah Ta'ala berfirman: \"(Muhammad) berkata: Ya Rabbku, berilah keputusan dengan adil. Dan Rabb kami ialah Yang Maha Pemurah lagi Yang dimohonkan pertolongan-Nya terhadap apa yang kamu katakan.\" (QS. Al-Anbiya: 112)",
    "#alanbiya #keadilan #sabar #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 269, "Putuskanlah dengan", "Kebenaran", "rabbihkum bil haqq", INK, ACC, 116, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
