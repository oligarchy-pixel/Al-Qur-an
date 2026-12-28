"""250 · Dzikir rukuk: “Allaahumma laka raka‘tu, wa bika aamantu, wa laka aslamtu, khasya‘a laka sam‘ii wa basharii wa mukhkhii wa ‘azhmii wa ‘ashabii” (HR. Muslim no. 771 — dari ‘Ali bin Abi Thalib).
Gaya: cetak biru (blueprint) — garis-garis putih teknis di atas kertas biru: lima ikon (telinga, mata, otak, tulang, saraf) tergambar garis demi garis dan menyala, seluruh diri tunduk kepada Allah."""
from rich3 import *

NAME = "250_allaahumma_laka_rakatu"
INK = (236, 244, 255); ACC = (255, 214, 120); BG = (22, 62, 120)
PH = [("اللَّهُمَّ لَكَ رَكَعْتُ وَبِكَ آمَنْتُ", "Allaahumma laka raka‘tu wa bika aamantu", "Ya Allah, kepada-Mu aku rukuk, kepada-Mu aku beriman", 90),
      ("وَلَكَ أَسْلَمْتُ", "wa laka aslamtu", "dan kepada-Mu aku berserah diri", 110),
      ("خَشَعَ لَكَ سَمْعِي وَبَصَرِي وَمُخِّي وَعَظْمِي وَعَصَبِي", "khasya‘a laka sam‘ii wa basharii wa mukhkhii wa ‘azhmii wa ‘ashabii", "Tunduk kepada-Mu pendengaranku, penglihatanku, otakku, tulangku, dan urat sarafku", 62)]
REPS = 4
E = dict(no=250, title="Seluruh Diriku Tunduk", sub="Dzikir rukuk Rasulullah dalam shalat malam",
         story=[("‘Ali bin Abi Thalib meriwayatkan doa-doa", "yang dibaca Rasulullah shallallahu ‘alaihi wa sallam ketika shalat malam."),
                ("Saat rukuk, beliau tidak hanya membungkuk,", "tetapi menyebut satu per satu anggota dirinya…"),
                ("Pendengaran, penglihatan, otak, tulang, dan saraf —", "semuanya dinyatakan tunduk kepada Allah.")],
         words=[("رَكَعْتُ", "aku rukuk"), ("أَسْلَمْتُ", "aku berserah diri"), ("خَشَعَ", "tunduk, khusyuk"),
                ("سَمْعِي", "pendengaranku"), ("مُخِّي", "otakku"), ("عَصَبِي", "urat sarafku")],
         tips=["Rukuk dengan tenang, punggung lurus", "Hayati: telinga dan mata ikut tunduk",
               "Pikiran pun diajak khusyuk", "Tulang yang membungkuk adalah ibadah",
               "Jaga pendengaran dan penglihatan di luar shalat", "Khusyuk dimulai dari hati, tampak pada badan",
               "Baca dengan perlahan, resapi"],
         msg=("Bukan hanya punggung yang membungkuk —", "seluruh diri bersaksi: aku milik-Mu"),
         dalil="Dari ‘Ali bin Abi Thalib radhiyallahu ‘anhu: Apabila Rasulullah shallallahu ‘alaihi wa sallam rukuk, beliau mengucapkan: “Allaahumma laka raka‘tu, wa bika aamantu, wa laka aslamtu, khasya‘a laka sam‘ii wa basharii wa mukhkhii wa ‘azhmii wa ‘ashabii.”",
         src="HR. MUSLIM NO. 771", says="", dsize=42,
         virt=[("Sungguh beruntung orang-orang beriman, (yaitu) orang-orang yang khusyuk dalam shalatnya.", "QS. AL-MU’MINUN: 1–2"),
               ("Sesungguhnya pendengaran, penglihatan dan hati, semuanya itu akan dimintai pertanggungjawaban.", "QS. AL-ISRA: 36")],
         when=[("SAAT RUKUK", "Terutama dalam shalat malam & sunnah"),
               ("SETELAH TASBIH RUKUK", "Sebagai tambahan dzikir yang diajarkan"),
               ("SAAT MERENUNG", "Menyadari amanah setiap anggota badan")],
         points=["Rukuk adalah simbol ketundukan seluruh diri.",
                 "Menyebut anggota badan menghadirkan kesadaran akan amanah.",
                 "Anggota badan yang tunduk di shalat dijaga di luar shalat."],
         reflect="Apakah telingaku, mataku, dan pikiranku hari ini benar-benar tunduk kepada Allah?",
         panel=(18, 52, 104, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
LAB = ["SAM‘ (PENDENGARAN)", "BASHAR (PENGLIHATAN)", "MUKHKH (OTAK)", "‘AZHM (TULANG)", "‘ASHAB (SARAF)"]
POS = [(270, 980), (810, 980), (540, 1210), (270, 1450), (810, 1450)]
_c = {}


def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 30):
        d.line([(x, 0), (x, H)], fill=(40, 84, 146) if x % 150 else (60, 106, 170), width=1)
    for y in range(0, H, 30):
        d.line([(0, y), (W, y)], fill=(40, 84, 146) if y % 150 else (60, 106, 170), width=1)
    n = value_noise(W, H, 120, 2, 2501)
    arr = np.array(bg).astype(float); arr[..., :3] *= (0.93 + 0.1 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return _c


def icon_paths(k, cx, cy):
    """kembalikan daftar polyline untuk ikon k"""
    P = []
    if k == 0:  # telinga
        pts = [(cx + 40 * math.cos(a), cy - 10 + 70 * math.sin(a)) for a in np.linspace(-2.6, 1.9, 30)]
        P.append(pts)
        P.append([(cx + 18 * math.cos(a), cy - 8 + 36 * math.sin(a)) for a in np.linspace(-2.4, 1.4, 20)])
        for i in range(3):
            r = 70 + i * 22
            P.append([(cx - 70 + r * math.cos(a) * 0.5, cy + r * math.sin(a) * 0.6) for a in np.linspace(2.4, 3.9, 10)])
    elif k == 1:  # mata
        P.append([(cx + 90 * math.cos(a), cy + 40 * math.sin(a) * abs(math.sin(a)) ** 0.2 * (1 if a < math.pi else 1)) for a in np.linspace(0, math.tau, 40)])
        P.append([(cx + 30 * math.cos(a), cy + 30 * math.sin(a)) for a in np.linspace(0, math.tau, 26)])
        P.append([(cx + 12 * math.cos(a), cy + 12 * math.sin(a)) for a in np.linspace(0, math.tau, 16)])
    elif k == 2:  # otak
        P.append([(cx + 110 * math.cos(a), cy + 76 * math.sin(a)) for a in np.linspace(math.pi, math.tau + 0.2, 30)] + [(cx + 100, cy + 40), (cx - 100, cy + 40), (cx - 110, cy)])
        P.append([(cx, cy - 76), (cx, cy + 40)])
        for s in (-1, 1):
            P.append([(cx + s * (20 + 70 * u), cy - 40 + 26 * math.sin(u * 9)) for u in np.linspace(0, 1, 14)])
            P.append([(cx + s * (20 + 70 * u), cy + 6 + 20 * math.sin(u * 8 + 1)) for u in np.linspace(0, 1, 14)])
    elif k == 3:  # tulang
        P.append([(cx - 70, cy - 12), (cx + 70, cy - 12)]); P.append([(cx - 70, cy + 12), (cx + 70, cy + 12)])
        for s in (-1, 1):
            for v in (-1, 1):
                P.append([(cx + s * 82 + 18 * math.cos(a), cy + v * 18 + 18 * math.sin(a)) for a in np.linspace(0, math.tau, 18)])
    else:  # saraf
        P.append([(cx - 100 + 200 * u, cy + 30 * math.sin(u * 6)) for u in np.linspace(0, 1, 30)])
        for u in (0.2, 0.45, 0.7, 0.9):
            x0, y0 = cx - 100 + 200 * u, cy + 30 * math.sin(u * 6)
            P.append([(x0, y0), (x0 + 24, y0 - 50), (x0 + 50, y0 - 64)])
            P.append([(x0, y0), (x0 - 10, y0 + 54)])
    return P


def draw_partial(d, paths, q, col, w):
    tot = sum(max(1, len(p) - 1) for p in paths)
    left = q * tot
    for p in paths:
        n = len(p) - 1
        if left <= 0: break
        if left >= n: d.line(p, fill=col, width=w, joint="curve"); left -= n; continue
        i = int(left); f = left - i
        pp = p[:i + 1] + [(p[i][0] + (p[i + 1][0] - p[i][0]) * f, p[i][1] + (p[i + 1][1] - p[i][1]) * f)]
        if len(pp) > 1: d.line(pp, fill=col, width=w, joint="curve")
        left = 0


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.85 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # bingkai judul gambar teknik
    d.rectangle((60, 800, W - 60, 1640), outline=(200, 220, 250), width=3)
    d.rectangle((W - 420, 1640, W - 60, 1720), outline=(200, 220, 250), width=3)
    d.text((W - 400, 1660), "LEMBAR 250 · KHUSYUK", font=font("mono", 22), fill=(220, 232, 252))
    for k in range(5):
        cx, cy = POS[k]
        q = clamp(P * 5.4 - k * 1.0)
        lit = clamp(P * 5.4 - k * 1.0 - 1.0)
        if lit > 0: paste(c, radial_glow(150, ACC + (120,), 1.6), cx, cy, lit * 0.8); d = ImageDraw.Draw(c)
        d.ellipse((cx - 120, cy - 120, cx + 120, cy + 120), outline=(120, 160, 220), width=2)
        d.line([(cx - 132, cy), (cx - 112, cy)], fill=(160, 190, 236), width=2); d.line([(cx + 112, cy), (cx + 132, cy)], fill=(160, 190, 236), width=2)
        draw_partial(d, icon_paths(k, cx, cy), q, mix((236, 244, 255), ACC, lit), 4)
        if q > 0:
            im = text_img(LAB[k], "mono", 22, (220, 232, 252), weight=700)
            paste(c, im, cx, cy + 150, q); d = ImageDraw.Draw(c)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2500, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.2), (174.6, 0.05)), ("pen", "tick", "bead"))


CAPTION = make_caption2(E, "📐", PH,
    "Ya Allah, kepada-Mu aku rukuk, kepada-Mu aku beriman, dan kepada-Mu aku berserah diri. Tunduk kepada-Mu pendengaranku, penglihatanku, otakku, tulangku, dan urat sarafku.",
    "Dari 'Ali bin Abi Thalib radhiyallahu 'anhu: Apabila Rasulullah shallallahu ‘alaihi wa sallam rukuk, beliau mengucapkan: \"Allaahumma laka raka'tu, wa bika aamantu, wa laka aslamtu, khasya'a laka sam'ii wa basharii wa mukhkhii wa 'azhmii wa 'ashabii.\" (HR. Muslim no. 771)",
    "#dzikirrukuk #khusyuk #shalat #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 250, "Seluruh Diriku", "Tunduk", "allaahumma laka raka‘tu", INK, ACC, 130, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
