"""262 · Doa Rasulullah shallallahu ‘alaihi wa sallam untuk Anas bin Malik: “Allaahumma aktsir maalahu wa waladahu, wa baarik lahu fiimaa a‘thaitah” (HR. Al-Bukhari no. 6334, 6378 · Muslim no. 2480).
Gaya: seni rakyat (folk art) Skandinavia — pohon simetris bergaya ornamen di atas kain merah tua, cabang-cabang tumbuh, daun berbentuk hati dan bunga tulip bermekaran, buah-buah bulat bertambah, burung-burung kecil hinggap."""
from rich3 import *

NAME = "262_aktsir_maalahu_wa_waladahu"
INK = (250, 240, 222); ACC = (246, 200, 96); BG = (120, 30, 36)
PH = [("اللَّهُمَّ أَكْثِرْ مَالَهُ وَوَلَدَهُ", "Allaahumma aktsir maalahu wa waladahu", "Ya Allah, perbanyaklah hartanya dan anaknya", 104),
      ("وَبَارِكْ لَهُ فِيمَا أَعْطَيْتَهُ", "wa baarik lahu fiimaa a‘thaitah", "dan berkahilah dia pada apa yang Engkau berikan kepadanya", 100)]
REPS = 6
E = dict(no=262, title="Banyak dan Berkah", sub="Doa Rasulullah untuk pelayannya, Anas bin Malik",
         story=[("Ummu Sulaim membawa putranya, Anas, kepada Rasulullah:", "“Wahai Rasulullah, ini pelayan kecilmu, doakanlah ia.”"),
                ("Rasulullah shallallahu ‘alaihi wa sallam berdoa:", "“Ya Allah, perbanyaklah harta dan anaknya, dan berkahilah.”"),
                ("Anas kemudian berkata: “Demi Allah, hartaku sangat banyak,", "dan anak serta cucuku kini lebih dari seratus orang.”")],
         words=[("أَكْثِرْ", "perbanyaklah"), ("مَالَهُ", "hartanya"), ("وَلَدَهُ", "anaknya, keturunannya"),
                ("بَارِكْ", "berkahilah"), ("أَعْطَيْتَهُ", "yang Engkau berikan kepadanya")],
         tips=["Doakan orang yang melayanimu", "Mintalah keberkahan, bukan sekadar banyak",
               "Banyak tanpa berkah hanya membebani", "Doakan pengantin dan keluarga baru",
               "Anak shalih adalah harta terbaik", "Syukuri yang ada, berkah akan bertambah", "Ganti “hu” menjadi “haa” untuk perempuan"],
         msg=("Pohon yang diberkahi tak hanya lebat;", "buahnya manis dan naungannya luas"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu: Ummu Sulaim berkata: “Wahai Rasulullah, Anas adalah pelayanmu, doakanlah kebaikan untuknya.” Beliau berdoa: “Allaahumma aktsir maalahu wa waladahu, wa baarik lahu fiimaa a‘thaitah.”",
         src="HR. AL-BUKHARI NO. 6334 · MUSLIM NO. 2480", says="", dsize=42,
         virt=[("Demi Allah, sungguh hartaku banyak, dan anak serta cucuku pada hari ini berjumlah sekitar seratus orang.", "PERKATAAN ANAS · HR. MUSLIM NO. 2481"),
               ("Harta dan anak-anak adalah perhiasan kehidupan dunia, tetapi amalan yang kekal lagi shalih lebih baik pahalanya di sisi Rabbmu.", "QS. AL-KAHFI: 46")],
         when=[("UNTUK ORANG YANG MEMBANTU", "Membalas jasa dengan doa"),
               ("UNTUK PENGANTIN BARU", "Mendoakan keturunan yang berkah"),
               ("UNTUK ANAK & KELUARGA", "Memohon rezeki yang melimpah dan berkah")],
         points=["Rasulullah menggabungkan banyaknya nikmat dengan keberkahan.",
                 "Doa ini terkabul nyata pada kehidupan Anas bin Malik.",
                 "Membalas pelayanan seseorang dengan doa adalah akhlak Nabi."],
         reflect="Siapa yang selama ini melayaniku — dan sudahkah aku mendoakannya?",
         panel=(110, 28, 34, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.1, 2, 3, 3)
DUR = T["DUR"]
TX, TY = W / 2, 1700
_c = {}


def branches():
    out = []  # (x0,y0,x1,y1, order)
    def rec(x, y, ang, L, depth, order):
        x1, y1 = x + math.cos(ang) * L, y + math.sin(ang) * L
        out.append((x, y, x1, y1, order, depth))
        if depth < 4:
            for s in (-1, 1):
                rec(x1, y1, ang + s * (0.5 + 0.08 * depth), L * 0.72, depth + 1, order + 1)
    rec(TX, TY, -math.pi / 2, 255, 0, 0)
    return out


BR = branches()
TIPS = [(b[2], b[3], b[4]) for b in BR if b[5] >= 3]


def assets():
    if _c: return _c
    n = value_noise(W, H, 25, 3, 2621)
    yy, xx = np.mgrid[0:H, 0:W]
    weave = 0.97 + 0.03 * np.sin(xx * 1.1) * np.sin(yy * 1.1)
    arr = np.array(BG)[None, None] * (0.9 + 0.15 * n[..., None]) * weave[..., None]
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # bingkai ornamen titik
    for x in range(70, W - 60, 40):
        for y in (800, 1820):
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(246, 210, 140))
    d.polygon([(TX - 140, 1760), (TX + 140, 1760), (TX + 90, 1700), (TX - 90, 1700)], fill=(246, 210, 140))
    _c["bg"] = bg
    return _c


def heart(d, x, y, r, col, ang=0):
    pts = []
    for u in np.linspace(0, math.tau, 30):
        hx = 16 * math.sin(u) ** 3
        hy = -(13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u))
        rx, ry = hx * math.cos(ang) - hy * math.sin(ang), hx * math.sin(ang) + hy * math.cos(ang)
        pts.append((x + rx * r / 16, y + ry * r / 16))
    d.polygon(pts, fill=col)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    grow = clamp(P * 1.8)
    for (x0, y0, x1, y1, order, depth) in BR:
        q = clamp(grow * 5 - order)
        if q <= 0: continue
        d.line([(x0, y0), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q)], fill=(246, 222, 180), width=max(4, 22 - depth * 4))
        if q >= 1 and depth >= 1:
            for f in (0.45, 0.8):
                hx, hy = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
                lq = clamp(grow * 5 - order - 0.5)
                ang = math.atan2(y1 - y0, x1 - x0)
                for s in (-1, 1):
                    heart(d, hx + math.cos(ang + s * 1.3) * 26, hy + math.sin(ang + s * 1.3) * 26, 18 * lq, (110, 170, 110), ang + s * 1.3 + math.pi / 2)
    # buah & tulip bertambah sesuai progres kedua
    fr = clamp((P - 0.45) / 0.5)
    for i, (x, y, order) in enumerate(TIPS):
        q = clamp(fr * len(TIPS) * 1.1 - i)
        if q <= 0: continue
        r = 22 * back_out(q)
        if i % 3 == 0:
            d.polygon([(x - r, y), (x - r * 0.6, y - r * 1.4), (x, y - r * 0.6), (x + r * 0.6, y - r * 1.4), (x + r, y), (x, y + r * 0.8)], fill=(240, 196, 80))
        else:
            d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 120, 80) if i % 2 else (246, 210, 140))
            d.ellipse((x - r * 0.4, y - r * 0.6, x - r * 0.05, y - r * 0.25), fill=(255, 240, 220))
    # burung kecil
    if P > 0.6:
        for k, (bx, by) in enumerate(((TX - 330, 1380), (TX + 340, 1420))):
            q = clamp((P - 0.6 - k * 0.1) / 0.15)
            yy = by - (1 - q) * 200 + 4 * math.sin(tt * 2 + k)
            d.ellipse((bx - 26, yy - 16, bx + 26, yy + 16), fill=(246, 222, 180))
            d.ellipse((bx + (16 if k else -40), yy - 26, bx + (40 if k else -16), yy - 2), fill=(246, 222, 180))
            d.polygon([(bx + (40 if k else -40), yy - 16), (bx + (54 if k else -54), yy - 12), (bx + (40 if k else -40), yy - 8)], fill=ACC)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2620, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), ("pop", "sparkle"))


CAPTION = make_caption2(E, "🌳", PH,
    "Ya Allah, perbanyaklah hartanya dan anaknya, dan berkahilah dia pada apa yang Engkau berikan kepadanya.",
    "Dari Anas bin Malik radhiyallahu 'anhu: Ummu Sulaim berkata: \"Wahai Rasulullah, Anas adalah pelayanmu, doakanlah kebaikan untuknya.\" Beliau berdoa: \"Allaahumma aktsir maalahu wa waladahu, wa baarik lahu fiimaa a'thaitah.\" (HR. Al-Bukhari no. 6334, Muslim no. 2480)",
    "#doaberkah #anasbinmalik #rezeki #keluarga #dzikirharian")


def cover(im):
    std_cover(im, BG, 262, "Banyak dan", "Berkah", "allaahumma aktsir maalahu wa waladahu", INK, ACC, 150, 160)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
