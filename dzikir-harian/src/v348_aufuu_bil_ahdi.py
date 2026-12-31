"""348 · Rasulullah menepati janji — Allah Ta'ala berfirman “Wa aufuu bil ‘ahdi, innal ‘ahda kaana mas'uulaa” (QS. Al-Isra: 34); tanda munafik: jika berjanji mengingkari (HR. Bukhari no. 33). Di Hudaibiyah, beliau tetap memegang perjanjian yang baru ditandatangani walau terasa berat (HR. Bukhari no. 2731).
Gaya: makrame tali rami — dua utas tali berpilin datang dari kiri dan kanan, saling melilit membentuk simpul yang kencang; tali ditarik-tarik namun simpul bertahan; simpul-simpul yang sudah ditepati berderet rapi menjadi hiasan makrame di bawahnya. Tanpa sosok manusia."""
from rich3 import *

NAME = "348_aufuu_bil_ahdi"
INK = (70, 50, 36); ACC = (176, 106, 52); BG = (244, 236, 222)
PH = [("وَأَوْفُوا بِالْعَهْدِ إِنَّ الْعَهْدَ كَانَ مَسْئُولًا", "Wa aufuu bil ‘ahdi, innal ‘ahda kaana mas'uulaa", "Penuhilah janji, sesungguhnya janji itu akan dimintai pertanggungjawaban", 84)]
REPS = 11
E = dict(no=348, title="Menepati Janji", sub="Janji adalah ikatan yang ditanya",
         story=[("Di Hudaibiyah, Rasulullah shallallahu ‘alaihi wa sallam menandatangani perjanjian", "yang di antara isinya terasa berat bagi kaum muslimin."),
                ("Tinta perjanjian belum kering ketika seorang muslim datang meminta perlindungan.", "Beliau tetap menepati isi perjanjian itu."),
                ("Beliau menghibur dan bersabar,", "dan Allah kemudian membuka jalan keluar yang lebih baik.")],
         words=[("أَوْفُوا", "penuhilah"), ("الْعَهْدِ", "janji, perjanjian"), ("مَسْئُولًا", "dimintai pertanggungjawaban"),
                ("وَعَدَ", "berjanji"), ("أَخْلَفَ", "mengingkari")],
         tips=["Jangan mudah berjanji jika ragu mampu", "Ucapkan in syaa Allah dengan sungguh-sungguh",
               "Datang tepat waktu sesuai janji", "Tepati janji kepada anak",
               "Kabari segera jika ada uzur", "Lunasi utang sesuai waktunya"],
         msg=("Simpul yang dijaga", "adalah kepercayaan yang dirawat"),
         dalil="Allah Ta'ala berfirman: “Dan penuhilah janji, sesungguhnya janji itu pasti dimintai pertanggungjawaban.”",
         src="QS. AL-ISRA: 34", says="", dsize=46,
         virt=[("Tanda orang munafik ada tiga: jika berbicara ia berdusta, jika berjanji ia mengingkari, dan jika dipercaya ia berkhianat.", "HR. BUKHARI NO. 33"),
               ("Wahai orang-orang yang beriman, penuhilah akad-akad itu.", "QS. AL-MA'IDAH: 1")],
         when=[("SEBELUM BERJANJI", "Timbang kemampuan"),
               ("SAAT BERJANJI", "Ucapkan in syaa Allah"),
               ("SETELAH BERJANJI", "Tunaikan atau minta maaf")],
         points=["Janji akan ditanya di hadapan Allah.",
                 "Rasulullah menepati janji walau berat.",
                 "Ingkar janji adalah tanda munafik."],
         reflect="Janji apa yang pernah kuucapkan dan belum kutunaikan?",
         panel=(250, 244, 232, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
KY = 1060


def rope(d, pts, w, col):
    dk = tuple(int(v * 0.72) for v in col); lt = tuple(min(255, int(v * 1.12)) for v in col)
    d.line(pts, fill=dk, width=w + 4)
    d.line(pts, fill=col, width=w)
    acc = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1e-3: continue
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L
        tx, ty = (x1 - x0) / L, (y1 - y0) / L
        s = 0
        while s < L:
            if (acc + s) % 18 < 1.5 or s == 0 and acc % 18 < 1.5:
                px, py = x0 + tx * s, y0 + ty * s
                d.line([(px - nx * w * 0.45 - tx * 5, py - ny * w * 0.45 - ty * 5), (px + nx * w * 0.45 + tx * 5, py + ny * w * 0.45 + ty * 5)], fill=lt, width=3)
            s += 1.5
        acc += L


def knot(d, cx, cy, s, col):
    # simpul persegi sederhana: dua lingkaran saling mengunci
    for k, dx in enumerate((-0.35, 0.35)):
        pts = [(cx + dx * s + 0.42 * s * math.cos(a), cy + 0.5 * s * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)]
        rope(d, pts, max(6, int(s * 0.16)), col)


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 3481)
    _c["bg"] = Image.fromarray(np.clip(np.array([238, 228, 210], np.float32)[None, None] * (0.95 + 0.06 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.6 if cov else (tt / 24.0) % 1
    n_done = int((tt / 24.0)) if not cov else 6
    # batang kayu penggantung makrame
    d.rounded_rectangle((120, 1330, W - 120, 1356), 13, fill=(150, 104, 60), outline=(90, 60, 30), width=3)
    # deretan simpul yang sudah ditepati (hiasan)
    shown = min(n_done, 7)
    for k in range(7):
        x = 210 + k * 110
        L = 1356 + 40
        d.line([(x - 14, 1356), (x - 14, 1620 - (k % 2) * 30)], fill=(196, 160, 110), width=6)
        d.line([(x + 14, 1356), (x + 14, 1620 - (k % 2) * 30)], fill=(196, 160, 110), width=6)
        if k < shown:
            knot(d, x, 1450 + (k % 2) * 60, 56, (206, 168, 110))
            for j in range(5):
                d.line([(x - 18 + j * 9, 1620 - (k % 2) * 30), (x - 22 + j * 11, 1660 - (k % 2) * 30)], fill=(196, 160, 110), width=3)
    # dua utas tali bertemu dan membentuk simpul
    meet = ease(clamp(cyc / 0.3))
    tie = ease(clamp((cyc - 0.3) / 0.15))
    pull = clamp((cyc - 0.5) / 0.35)
    tens = 18 * math.sin(tt * 4) * (pull > 0) * (1 - abs(2 * pull - 1)) if pull < 1 else 0
    col = (196, 150, 92)
    xl = -40 + (W / 2 - 80 + 40) * meet
    xr = W + 40 - (W + 40 - W / 2 - 80) * meet
    sag = 50 * (1 - tie) + tens * 0.3
    left = [(-40, KY - 60), ((xl - 40) / 2, KY + sag - 30), (xl, KY)]
    right = [(W + 40, KY - 60), ((xr + W + 40) / 2, KY + sag - 30), (xr, KY)]
    if tie > 0:
        left[-1] = (W / 2 - 60 - tens, KY); right[-1] = (W / 2 + 60 + tens, KY)
    rope(d, left, 16, col); rope(d, right, 16, col)
    if tie > 0:
        s = 150 * tie
        knot(d, W / 2, KY, s, col)
        if pull > 0:
            d.text((W / 2, KY + 125), "ditarik, tetap kencang", font=font("hand", 40), fill=ACC, anchor="mm")
        else:
            d.text((W / 2, KY + 125), "janji diikat", font=font("hand", 40), fill=ACC, anchor="mm")
    else:
        d.text((W / 2, KY + 125), "dua pihak bertemu…", font=font("hand", 40), fill=ACC, anchor="mm")
    d.text((W / 2, 1720), f"janji ditepati: {n_done}", font=font("sans", 24, 700), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3480, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("paper", "thump"))


CAPTION = make_caption2(E, "🪢", PH,
    "Penuhilah janji, sesungguhnya janji itu akan dimintai pertanggungjawaban.",
    "Allah Ta'ala berfirman: \"Dan penuhilah janji, sesungguhnya janji itu pasti dimintai pertanggungjawaban.\" (QS. Al-Isra: 34)",
    "#menepatijanji #amanah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 348, "Menepati", "Janji", "wa aufuu bil ‘ahdi", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
