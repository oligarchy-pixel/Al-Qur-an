"""333 · Kasih sayang Rasulullah kepada anak-anak — beliau mencium cucunya, Al-Hasan, lalu bersabda: “Man laa yarham laa yurham” (HR. Bukhari no. 5997; Muslim no. 2318); beliau memendekkan shalat saat mendengar tangis bayi (HR. Bukhari no. 707).
Gaya: sulam silang (cross-stitch) di atas kain aida dalam bingkai ram kayu — jahitan “X” merah dan merah muda terisi baris demi baris membentuk dua hati (besar dan kecil) yang berdampingan, benang menjuntai dari jarum. Tanpa sosok manusia."""
from rich3 import *

NAME = "333_man_laa_yarham"
INK = (70, 40, 44); ACC = (210, 70, 90); BG = (250, 240, 236)
PH = [("مَنْ لَا يَرْحَمُ لَا يُرْحَمُ", "Man laa yarham laa yurham", "Siapa yang tidak menyayangi, tidak akan disayangi", 108)]
REPS = 12
E = dict(no=333, title="Menyayangi Anak-Anak", sub="Ciuman Rasulullah untuk cucunya",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam mencium cucunya,", "Al-Hasan bin Ali, di hadapan para sahabat."),
                ("Al-Aqra‘ bin Habis berkata: “Aku punya sepuluh anak,", "tidak seorang pun pernah kucium.”"),
                ("Beliau memandangnya lalu bersabda:", "“Siapa yang tidak menyayangi, tidak akan disayangi.”")],
         words=[("مَنْ", "siapa"), ("لَا يَرْحَمُ", "tidak menyayangi"), ("لَا يُرْحَمُ", "tidak disayangi"),
                ("قَبَّلَ", "mencium"), ("الرَّحْمَةُ", "kasih sayang")],
         tips=["Peluk dan cium anak setiap hari", "Ucapkan salam kepada anak-anak",
               "Dengarkan cerita mereka dengan sabar", "Bermain bersama tanpa gawai",
               "Lembut saat menegur kesalahan", "Doakan mereka di setiap sujud"],
         msg=("Kasih sayang yang kita jahit hari ini", "akan dibalas rahmat Allah"),
         dalil="Abu Hurairah radhiyallahu ‘anhu berkata: Rasulullah shallallahu ‘alaihi wa sallam mencium Al-Hasan bin Ali. Al-Aqra‘ bin Habis berkata: “Aku punya sepuluh anak, tak seorang pun pernah kucium.” Beliau bersabda: “Siapa yang tidak menyayangi, tidak akan disayangi.”",
         src="HR. BUKHARI NO. 5997", says="", dsize=38,
         virt=[("Aku memulai shalat dan ingin memanjangkannya, lalu kudengar tangis bayi, maka aku ringankan shalatku karena tahu betapa cemas ibunya.", "HR. BUKHARI NO. 707"),
               ("Orang-orang yang penyayang akan disayangi Ar-Rahman. Sayangilah yang di bumi, niscaya yang di langit menyayangimu.", "HR. TIRMIDZI NO. 1924")],
         when=[("PAGI HARI", "Peluk sebelum berangkat"),
               ("SAAT BERMAIN", "Hadir sepenuh hati"),
               ("SEBELUM TIDUR", "Cium dan doakan")],
         points=["Rasulullah tidak malu menunjukkan kasih sayang.",
                 "Kasih sayang kepada anak adalah sebab rahmat.",
                 "Kelembutan lebih membekas daripada kekerasan."],
         reflect="Kapan terakhir kali aku memeluk anakku tanpa alasan?",
         panel=(252, 244, 240, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, RH = W / 2, 1370, 420
G = 26     # ukuran satu kotak aida


def heart_mask(cx, cy, s):
    yy, xx = np.mgrid[-20:21, -20:21].astype(np.float32)
    x = xx / s; y = -yy / s
    return ((x ** 2 + y ** 2 - 1) ** 3 - x ** 2 * y ** 3) < 0


def pattern():
    cells = []
    nx = int(2 * RH / G)
    gx0 = CX - nx * G / 2; gy0 = CY - nx * G / 2
    for j in range(nx):
        for i in range(nx):
            x = (i - nx / 2 + 0.5) * G; y = (j - nx / 2 + 0.5) * G
            if x * x + y * y > (RH - 50) ** 2: continue
            # hati besar (kiri) dan hati kecil (kanan bawah)
            def inh(px, py, s):
                u = px / s; v = -py / s
                return (u * u + v * v - 1) ** 3 - u * u * v ** 3 < 0
            col = None
            if inh(x + 90, y + 20, 200): col = (200, 50, 70)
            elif inh(x - 190, y - 150, 110): col = (240, 130, 160)
            if col: cells.append((gx0 + i * G, gy0 + j * G, col))
    cells.sort(key=lambda c: (c[1], c[0]))
    return cells


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = value_noise(W, H, 50, 3, 3331)
    wood = np.array([200, 168, 130], np.float32)
    c = Image.fromarray(np.clip(wood[None, None] * (0.88 + 0.1 * np.sin(xx / 14 + 5 * n))[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    # kain aida di dalam ram
    r = np.hypot(xx - CX, yy - CY)
    cloth = r < RH
    gridl = ((xx - CX) % G < 2) | ((yy - CY) % G < 2)
    hole = (((xx - CX) % G - G / 2) ** 2 + ((yy - CY) % G - G / 2) ** 2) < 4
    cl = np.full((H, W, 3), 246, np.float32)
    cl[gridl] = 232; cl[hole] = 214
    img = np.array(c).astype(np.float32)
    img[..., :3] = np.where(cloth[..., None], cl, img[..., :3])
    base = Image.fromarray(img.astype(np.uint8))
    d = ImageDraw.Draw(base)
    for k, w in ((0, 30), (1, 6)):
        rr = RH + 6 + k * 8
        d.ellipse((CX - rr - 14, CY - rr - 14, CX + rr + 14, CY + rr + 14), outline=(170, 120, 70), width=w)
    d.rounded_rectangle((CX - 30, CY - RH - 70, CX + 30, CY - RH - 10), 8, fill=(170, 130, 70), outline=INK, width=3)
    d.ellipse((CX - 14, CY - RH - 56, CX + 14, CY - RH - 28), fill=(220, 200, 150), outline=INK, width=2)
    _c["bg"] = base
    _c["cells"] = pattern()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cells = A["cells"]
    cyc = 1.0 if cov else min(1, ((tt - 4) / 120.0)) if tt < 124 else 1.0
    nd = int(len(cells) * clamp(cyc))
    l = layer(); d = ImageDraw.Draw(l)
    for k in range(nd):
        x, y, col = cells[k]
        dk = tuple(int(v * 0.72) for v in col)
        d.line([(x + 4, y + 4), (x + G - 4, y + G - 4)], fill=dk + (255,), width=6)
        d.line([(x + G - 4, y + 4), (x + 4, y + G - 4)], fill=col + (255,), width=6)
        d.line([(x + G - 6, y + 6), (x + 8, y + G - 8)], fill=(255, 220, 230, 110), width=2)
    sh = l.copy(); sh = Image.fromarray(np.zeros((H, W, 4), np.uint8)) if False else sh
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    # jarum dan benang di jahitan terakhir
    if 0 < nd < len(cells):
        x, y, col = cells[nd - 1]
        nx, ny = x + G + 20 + 10 * math.sin(tt * 2), y - 60
        d.line([(x + G / 2, y + G / 2), (nx, ny), (nx + 60, ny - 120), (CX + 400, CY - RH - 40)], fill=col, width=3, joint="curve")
        d.line([(nx - 6, ny + 40), (nx + 6, ny - 60)], fill=(190, 190, 200), width=5)
        d.ellipse((nx + 1, ny - 56, nx + 7, ny - 46), fill=(250, 250, 255))
    elif nd >= len(cells):
        a = 0.5 + 0.5 * math.sin(tt * 1.2)
        paste(c, radial_glow(320, (255, 180, 200, int(60 + 40 * a)), 1.6), CX - 90, CY - 20, 1)
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3330, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "❤️", PH,
    "Siapa yang tidak menyayangi, tidak akan disayangi.",
    "Rasulullah shallallahu ‘alaihi wa sallam mencium Al-Hasan bin Ali, lalu bersabda: \"Man laa yarham laa yurham — siapa yang tidak menyayangi, tidak akan disayangi.\" (HR. Bukhari no. 5997)",
    "#sayanganak #parenting #akhlaknabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 333, "Menyayangi", "Anak-Anak", "man laa yarham laa yurham", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
