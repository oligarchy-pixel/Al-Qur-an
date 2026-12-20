"""09 · Ayat Kursi setelah shalat fardhu (HR. An-Nasa'i, Al-Kubra 9928). Gaya: tulisan tangan di kertas bergaris."""
from common import *
from common import _wrap

NAME = "09_ayat_kursi"
INK = (26, 44, 98); PENCIL = (92, 92, 104); PAPER = (250, 246, 234); RED = (210, 90, 90); LINE = (150, 185, 220)
SEG = [
    ("ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ٱلۡحَيُّ ٱلۡقَيُّومُۚ", "Allah, tidak ada tuhan selain Dia, Yang Mahahidup, Yang terus-menerus mengurus makhluk-Nya."),
    ("لَا تَأۡخُذُهُۥ سِنَةٞ وَلَا نَوۡمٞۚ", "Dia tidak dilanda kantuk dan tidak pula tidur."),
    ("لَّهُۥ مَا فِي ٱلسَّمَٰوَٰتِ وَمَا فِي ٱلۡأَرۡضِۗ", "Milik-Nya apa yang ada di langit dan apa yang ada di bumi."),
    ("مَن ذَا ٱلَّذِي يَشۡفَعُ عِندَهُۥٓ إِلَّا بِإِذۡنِهِۦۚ", "Tidak ada yang dapat memberi syafaat di sisi-Nya tanpa izin-Nya."),
    ("يَعۡلَمُ مَا بَيۡنَ أَيۡدِيهِمۡ وَمَا خَلۡفَهُمۡۖ", "Dia mengetahui apa yang di hadapan mereka dan apa yang di belakang mereka,"),
    ("وَلَا يُحِيطُونَ بِشَيۡءٖ مِّنۡ عِلۡمِهِۦٓ إِلَّا بِمَا شَآءَۚ", "dan mereka tidak mengetahui sesuatu apa pun tentang ilmu-Nya melainkan apa yang Dia kehendaki."),
    ("وَسِعَ كُرۡسِيُّهُ ٱلسَّمَٰوَٰتِ وَٱلۡأَرۡضَۖ", "Kursi-Nya meliputi langit dan bumi."),
    ("وَلَا يَـُٔودُهُۥ حِفۡظُهُمَاۚ", "Dan Dia tidak merasa berat memelihara keduanya."),
    ("وَهُوَ ٱلۡعَلِيُّ ٱلۡعَظِيمُ", "Dan Dia Mahatinggi, Mahabesar."),
]
FULL = " ".join(s[0] for s in SEG)
T0, WR, TRN = 3.6, 3.0, 1.1
BOUND = [0.0, 8.0, 13.75, 18.2, 25.8, 31.45, 40.0, 44.45, 47.8, 51.96]   # jeda tilawah Alafasy
wr = lambda i: (BOUND[i + 1] - BOUND[i]) * 0.8
BLK = WR + TRN
TE = T0 + BOUND[-1]
T_MSG = (TE + 0.3, TE + 4.3)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 7.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.4
LH = 104          # jarak garis kertas
TOP = 380        # garis pertama
MARGIN_R = W - 70

_c = {}
def assets():
    if _c: return _c
    blocks, y = [], TOP + LH * 2
    f = font("quran", 74)
    for ar, idn in SEG:
        ar = ar.replace("\u065e", "\u08f1").replace("\u0656", "\u08f2")
        lines = _wrap(ar, f, 900, "rtl")
        ims = [text_img(l, "quran", 74, INK) for l in lines]
        tr = text_img(idn, "hand", 46, PENCIL, max_w=900, gap=1.0, weight=500)
        ys = []
        for im in ims:
            ys.append(y); y += LH + (LH if im.height > LH * 1.25 else 0)
        ty = y; y += LH * max(1, round(tr.height / LH + 0.2)) + LH * 0.4
        y = TOP + math.ceil((y - TOP) / LH) * LH
        blocks.append((ims, ys, tr, ty))
    _c["blocks"] = blocks
    ph = y + 1200
    page = Image.new("RGBA", (W, ph), PAPER + (255,)); d = ImageDraw.Draw(page)
    g = (np.random.default_rng(3).random((ph // 4, W // 4)) * 255).astype(np.uint8)
    grain = Image.fromarray(g).resize((W, ph), Image.BICUBIC)
    gl = Image.new("RGBA", (W, ph), (120, 100, 60, 0)); gl.putalpha(grain.point(lambda v: int(abs(v - 128) * 0.09)))
    page.alpha_composite(gl)
    for yy in range(TOP, ph, LH):
        d.line([(0, yy + 34), (W, yy + 34)], fill=LINE + (255,), width=2)
    d.line([(MARGIN_R, 0), (MARGIN_R, ph)], fill=RED + (255,), width=3)
    for hy in range(200, ph, 600):   # lubang ring binder kiri
        for dy in (0, 90, 180):
            d.ellipse((24, hy + dy - 14, 52, hy + dy + 14), fill=(220, 214, 200, 255))
    page.alpha_composite(text_img("Ayat Kursi", "hand", 96, INK, weight=700), (W // 2 - 190, TOP - 200))
    hd = text_img("QS. Al-Baqarah : 255", "hand", 44, RED, weight=600)
    page.alpha_composite(hd, (W // 2 - hd.width // 2, TOP - 70))
    _c["page"] = page
    # pena
    pen = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); pd = ImageDraw.Draw(pen)
    pd.polygon([(10, 250), (40, 180), (230, 10), (250, 30), (70, 210)], fill=(40, 40, 50, 255))
    pd.polygon([(10, 250), (40, 180), (70, 210)], fill=(200, 170, 90, 255))
    pd.line([(10, 250), (55, 195)], fill=(30, 30, 30, 255), width=2)
    _c["pen"] = pen
    return _c


def block_time(i):
    return T0 + BOUND[i]


def scroll_for(t):
    B = assets()["blocks"]
    target = 0.0
    for i, (ims, ys, tr, ty) in enumerate(B):
        tb = block_time(i)
        need = max(0, ty + 140 - 1680)
        target = need if t >= tb - 0.6 else target
        if t < tb - 0.6: break
    return target


_sc = {}
def scroll(t):
    # gulir halus: rata-rata eksponensial yang deterministik terhadap t
    key = round(t * FPS)
    s, v = 0.0, 0.0
    tt = 0.0
    step = 1 / FPS
    # integrasi cepat dari awal (cukup murah: <2000 langkah)
    n = int(t / step)
    for k in range(0, n + 1, 3):
        s += (scroll_for(k * step) - s) * (1 - math.exp(-3 * step * 3 * 1.2))
    return s


def frame(t):
    A = assets()
    back = ease(lin(t, T_OUT[1] - 0.2, DUR))
    sc = scroll(t) * (1 - back)
    c = A["page"].crop((0, int(sc), W, int(sc) + H)).copy()
    pen_at = None
    for i, (ims, ys, tr, ty) in enumerate(A["blocks"]):
        tb = block_time(i)
        if t < tb: break
        f = lin(t, tb, tb + wr(i))
        tot = sum(im.width for im in ims); acc = 0
        for im, y in zip(ims, ys):
            lf = clamp((f * tot - acc) / im.width); acc += im.width
            if lf <= 0: break
            cut = int(im.width * (1 - lf))
            part = im.crop((cut, 0, im.width, im.height))
            x0 = MARGIN_R - 30 - im.width
            paste(c, part, x0 + cut, y - sc + 6, 1 - back, anchor="l")
            if 0 < lf < 1: pen_at = (x0 + cut, y - sc + 6)
        ta = ease(lin(t, tb + wr(i) - 0.2, tb + wr(i) + 0.6)) * (1 - back)
        paste(c, tr, W / 2, ty - sc + 8, ta, anchor="t")
    if pen_at and not FLAGS["cover"]:
        wob = 6 * math.sin(t * 40)
        paste(c, A["pen"], pen_at[0] + 70, pen_at[1] - 70 + wob, 1, 0.55)

    dim = max(window(t, T_FAD[0] - 0.3, T_OUT[1], 0.6, 0.6), window(t, 0, 3.3, 0.01, 0.6) if t < 3.3 else 0)
    if dim > 0:
        ov = Image.new("RGBA", (W, H), PAPER + (int(242 * dim),)); c.alpha_composite(ov)
    card_intro(c, t, 9, "Ayat Kursi\nSetelah Shalat", "Bacaan agung setiap selesai shalat fardhu", INK, RED, y=860)
    a = window(t, *T_MSG, 0.6, 0.6)
    if a > 0:
        tag = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); ImageDraw.Draw(tag).rounded_rectangle((0, 0, 899, 199), 30, fill=(255, 236, 150, 235))
        paste(c, tag.rotate(-2, expand=True, resample=Image.BICUBIC), W / 2, 1640, a)
        paste(c, text_img("Baca setiap selesai shalat fardhu", "hand", 62, INK, weight=700).rotate(-2, expand=True, resample=Image.BICUBIC), W / 2, 1640, a)
    card_text(c, t, *T_FAD, "“Barang siapa membaca Ayat Kursi setiap selesai shalat wajib, tidak ada yang menghalanginya masuk surga kecuali kematian.”",
              "HR. AN-NASA'I (AL-KUBRA 9928) · SHAHIH", INK, RED, y=860, size=56)
    card_outro(c, t, *T_OUT, INK, RED)
    watermark(c, col=PENCIL)
    return c


def audio():
    x = noise_bed(DUR, 80, 900, seed=55, lfo=0.05) * 0.04
    s = np.zeros_like(x)
    for i in range(len(SEG)):
        tb = block_time(i)
        for k in range(3):
            place(s, sfx("pen", i * 3 + k), tb + k * 1.0, 0.08)
        place(s, sfx("paper", i), tb - 0.4, 0.12)
    place(s, sfx("paper", 77), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.15)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 0.9, 0.12), np.zeros_like(x), [(T0, 'ayat_kursi_alafasy')])))


CAPTION = """
Ayat Kursi — Bacaan Setiap Selesai Shalat Fardhu 📖
Seri Dzikir Harian #09

{FULL}
(QS. Al-Baqarah: 255)

Artinya:
{TR}

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa membaca Ayat Kursi setiap selesai shalat wajib, tidak ada yang menghalanginya masuk surga kecuali kematian." (HR. An-Nasa'i dalam As-Sunan Al-Kubra no. 9928, dishahihkan Syaikh Al-Albani)

Juga dianjurkan dibaca sebelum tidur — Allah akan menjaganya hingga pagi (HR. Bukhari no. 2311) 🤍
Teks ayat: Rasm Utsmani (Tanzil). Tilawah: Syaikh Mishary Rashid Alafasy.

💾 Simpan · 📤 Bagikan, semoga jadi amal jariyah
👉 Follow {H} untuk dzikir harian berikutnya

#ayatkursi #ayatulkursi #albaqarah255 #dzikirsetelahshalat #alquran #tadabbur #dzikir #dzikirharian #amalanharian #muslim #islam #reelsislami #pengingatdiri
""".replace("{FULL}", FULL).replace("{TR}", " ".join(s[1] for s in SEG)).replace("{H}", HANDLE)


def cover(im):
    ov = Image.new("RGBA", (W, H), PAPER + (150,)); im.alpha_composite(ov)
    tag = Image.new("RGBA", (980, 560), (0, 0, 0, 0)); ImageDraw.Draw(tag).rounded_rectangle((0, 0, 979, 559), 36, fill=(255, 252, 240, 250))
    sh = Image.new("RGBA", (1020, 600), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 30, 1000, 590), 36, fill=(40, 30, 20, 70))
    paste(im, sh.filter(ImageFilter.GaussianBlur(14)).rotate(-2, expand=True), W / 2, 1290)
    paste(im, tag.rotate(-2, expand=True, resample=Image.BICUBIC), W / 2, 1280)
    paste(im, text_img("DZIKIR HARIAN · 09", "sans", 30, RED, weight=700, track=7), W / 2, 1080)
    paste(im, text_img("Ayat Kursi", "hand", 170, INK, weight=700), W / 2, 1220)
    paste(im, text_img("setiap selesai shalat fardhu", "hand", 72, RED, weight=600), W / 2, 1380)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE - 0.2, cover, DUR)
