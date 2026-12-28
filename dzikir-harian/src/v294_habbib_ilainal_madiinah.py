"""294 · Doa agar mencintai kota tempat tinggal: “Allaahumma habbib ilainal madiinata kahubbinaa makkata au asyadd…” (HR. Bukhari no. 1889).
Gaya: kota balok kayu mainan dari depan — balok-balok bercat (persegi, lengkung, segitiga, kubah, menara) jatuh satu per satu dan tersusun menjadi kota kecil yang hangat."""
from rich3 import *

NAME = "294_habbib_ilainal_madiinah"
INK = (60, 44, 32); ACC = (60, 140, 100); BG = (246, 236, 216)
PH = [("اللَّهُمَّ حَبِّبْ إِلَيْنَا الْمَدِينَةَ كَحُبِّنَا مَكَّةَ أَوْ أَشَدَّ", "Allaahumma habbib ilainal madiinata kahubbinaa makkata au asyadd", "Ya Allah, jadikanlah kami mencintai Madinah seperti kami mencintai Makkah, atau lebih", 66),
      ("وَصَحِّحْهَا وَبَارِكْ لَنَا فِي صَاعِهَا وَمُدِّهَا", "wa shahhih-haa, wa baarik lanaa fii shaa‘ihaa wa muddihaa", "sehatkanlah ia, dan berkahilah kami pada takaran sha‘ dan mudnya", 78)]
REPS = 5
E = dict(no=294, title="Cintakanlah Kami pada Kota Ini", sub="Doa di negeri yang baru",
         story=[("Ketika kaum Muhajirin tiba di Madinah,", "banyak dari mereka jatuh sakit dan rindu pada Makkah."),
                ("Abu Bakar dan Bilal demam,", "dan melantunkan syair kerinduan pada kampung halaman."),
                ("Nabi shallallahu ‘alaihi wa sallam pun berdoa", "agar Allah menanamkan cinta pada kota yang baru…")],
         words=[("حَبِّبْ", "jadikanlah cinta"), ("الْمَدِينَةَ", "Madinah"), ("أَشَدَّ", "lebih kuat"),
                ("صَحِّحْ", "sehatkanlah"), ("صَاعِ", "takaran sha‘")],
         tips=["Doakan kota tempat tinggalmu", "Cintai tempat hijrahmu demi kebaikan",
               "Rindu kampung halaman itu wajar, tetap bersyukur", "Mohon kesehatan bagi negeri yang kau tempati",
               "Berkah takaran: rezeki yang cukup dan menenangkan", "Jadilah warga yang membawa kebaikan"],
         msg=("Balok demi balok menjadi kota", "semoga Allah menanamkan cinta di dalamnya"),
         dalil="Nabi shallallahu ‘alaihi wa sallam berdoa: “Ya Allah, jadikanlah kami mencintai Madinah sebagaimana kami mencintai Makkah, atau lebih. Sehatkanlah ia, berkahilah kami pada takaran sha‘ dan mudnya, dan pindahkanlah demamnya ke Juhfah.”",
         src="HR. BUKHARI NO. 1889", says="", dsize=42,
         virt=[("Ya Allah, jadikanlah di Madinah dua kali lipat keberkahan yang Engkau jadikan di Makkah.", "HR. BUKHARI NO. 1885"),
               ("Barangsiapa berhijrah di jalan Allah, niscaya mereka mendapati di bumi ini tempat hijrah yang luas dan rezeki yang banyak.", "QS. AN-NISA’: 100")],
         when=[("SAAT PINDAH KE KOTA BARU", "Memohon cinta dan ketenangan di tempat baru"),
               ("SAAT RINDU KAMPUNG HALAMAN", "Menenangkan hati dengan doa"),
               ("SAAT NEGERI DILANDA WABAH", "Memohon kesehatan bagi negeri")],
         points=["Cinta kepada tempat tinggal bisa dimohonkan kepada Allah.",
                 "Nabi mendoakan kesehatan dan keberkahan rezeki bagi negerinya.",
                 "Rasa betah adalah nikmat yang menguatkan ibadah dan perjuangan."],
         reflect="Sudahkah aku mendoakan kebaikan untuk kota tempat aku tinggal?",
         panel=(248, 240, 224, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
FLOOR = 1660
# (jenis, x, lebar, tinggi, warna)
BLOCKS = [("rect", 150, 180, 180, (214, 120, 80)), ("rect", 330, 180, 120, (230, 200, 120)), ("rect", 510, 260, 200, (240, 230, 210)),
          ("rect", 770, 160, 160, (110, 160, 200)), ("rect", 930, 120, 220, (214, 120, 80)),
          ("arch", 150, 180, 110, (110, 160, 200)), ("tri", 330, 180, 110, (200, 80, 70)), ("dome", 510, 260, 150, (60, 140, 100)),
          ("arch", 770, 160, 110, (230, 200, 120)), ("tower", 930, 120, 260, (200, 170, 120)),
          ("rect", 60, 90, 140, (230, 200, 120)), ("tri", 60, 90, 70, (60, 140, 100))]
_c = {}


def grain(w, h, col, seed):
    n = value_noise(max(w, 2), max(h, 2), 40, 2, seed)
    n2 = np.sin(np.linspace(0, 30, max(h, 2)))[:, None] * 0.03
    arr = np.array(col)[None, None] * (0.95 + 0.06 * n[..., None] + n2[..., None] * 1.5)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")


def shape_img(kind, w, h, col, seed):
    img = grain(w, h, col, seed)
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    if kind == "rect": d.rounded_rectangle((0, 0, w - 1, h - 1), 8, fill=255)
    elif kind == "arch":
        d.rounded_rectangle((0, 0, w - 1, h - 1), 8, fill=255)
        d.ellipse((w * 0.25, h * 0.25, w * 0.75, h * 1.2), fill=0); d.rectangle((w * 0.25, h * 0.72, w * 0.75, h), fill=0)
    elif kind == "tri": d.polygon([(0, h - 1), (w / 2, 0), (w - 1, h - 1)], fill=255)
    elif kind == "dome":
        d.pieslice((0, 0, w - 1, h * 2), 180, 360, fill=255)
        d.polygon([(w / 2 - 8, 0), (w / 2, -40), (w / 2 + 8, 0)], fill=255)
    elif kind == "tower":
        d.rounded_rectangle((w * 0.2, h * 0.12, w * 0.8, h - 1), 6, fill=255)
        d.polygon([(w * 0.1, h * 0.14), (w / 2, 0), (w * 0.9, h * 0.14)], fill=255)
        d.rectangle((w * 0.1, h * 0.4, w * 0.9, h * 0.46), fill=255)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.paste(img, (0, 0), m)
    dd = ImageDraw.Draw(out)
    if kind == "rect" and h >= 140:
        for k in range(2):
            x0 = w * (0.2 + 0.4 * k); dd.rounded_rectangle((x0, h * 0.3, x0 + w * 0.2, h * 0.6), 4, fill=(80, 60, 50, 200))
    return out


def assets():
    if _c: return _c
    stack = {}
    items = []
    for k, (kind, x, w, h, col) in enumerate(BLOCKS):
        h = int(h * 1.35)
        base = stack.get(x, FLOOR)
        y = base - h
        stack[x] = y
        items.append((shape_img(kind, w, h, col, 2940 + k), x, y))
    _c["items"] = items
    n = value_noise(W, 200, 30, 2, 2949)
    arr = np.array((190, 150, 110))[None, None] * (0.9 + 0.15 * n[..., None])
    _c["floor"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (1, (240, 222, 196, 255))])
    paste(c, radial_glow(400, (255, 230, 180, 120), 1.3), W / 2, 1200, 1)
    c.alpha_composite(A["floor"], (0, FLOOR))
    d = ImageDraw.Draw(c)
    d.line([(0, FLOOR), (W, FLOOR)], fill=(150, 110, 80), width=3)
    n = len(A["items"])
    drop = clamp(P / 0.85) * n
    for k, (im, x, y) in enumerate(A["items"]):
        q = clamp(drop - k)
        if q <= 0: continue
        e = q * q if q < 1 else 1
        bounce = 0 if q >= 1 else 0
        yy = y - (1 - e) * 500
        sh = blur_shape((im.width + 30, 30), lambda dd: dd.ellipse((10, 5, im.width + 20, 25), fill=255), 6, (60, 40, 20), int(90 * q))
        c.alpha_composite(sh, (int(x - 15), int(FLOOR - 15 if y + im.height >= FLOOR - 2 else y + im.height - 15)))
        c.alpha_composite(im, (int(x), int(yy)))
    # hati kecil di atas kubah saat lengkap
    if P > 0.88:
        q = clamp((P - 0.88) * 8)
        hx, hy = 640, 900 - 20 * math.sin(tt * 1.5)
        l = layer(); dl = ImageDraw.Draw(l)
        r = 22 * q
        dl.ellipse((hx - r * 2, hy - r, hx, hy + r), fill=(220, 90, 90, 230)); dl.ellipse((hx, hy - r, hx + r * 2, hy + r), fill=(220, 90, 90, 230))
        dl.polygon([(hx - r * 2, hy + 2), (hx + r * 2, hy + 2), (hx, hy + r * 2.6)], fill=(220, 90, 90, 230))
        c.alpha_composite(l)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2940, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("thump", "tick"))


CAPTION = make_caption2(E, "🏘️", PH,
    "Ya Allah, jadikanlah kami mencintai Madinah seperti kami mencintai Makkah, atau lebih; sehatkanlah ia, dan berkahilah kami pada takaran sha' dan mudnya.",
    "Nabi shallallahu 'alaihi wa sallam berdoa: \"Allaahumma habbib ilainal madiinata kahubbinaa makkata au asyadd, wa shahhih-haa, wa baarik lanaa fii shaa'ihaa wa muddihaa, wanqul hummaahaa faj'alhaa bil juhfah.\" (HR. Bukhari no. 1889)",
    "#doamadinah #cintatanahair #hijrah #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 294, "Cintakanlah Kami", "pada Kota Ini", "habbib ilainal madiinah", INK, ACC, 112, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
