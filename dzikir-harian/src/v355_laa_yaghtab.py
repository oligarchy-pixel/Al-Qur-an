"""355 · Rasulullah melarang ghibah — Allah Ta'ala berfirman “Wa laa yaghtab ba‘dhukum ba‘dhaa” (QS. Al-Hujurat: 12); “Tahukah kalian apa itu ghibah? Engkau menyebut saudaramu dengan sesuatu yang ia benci” (HR. Muslim no. 2589); kepada Aisyah beliau bersabda: “Engkau telah mengucapkan satu kalimat yang seandainya dicampur dengan air laut, niscaya akan mengeruhkannya” (HR. Abu Dawud no. 4875).
Gaya: pixel art 8-bit — laut biru dari piksel besar dengan ombak berkedip; satu gelembung ucapan buruk meneteskan setitik tinta yang menyebar piksel demi piksel hingga mengeruhkan seluruh laut. Lalu gelembung baru berisi doa dan kebaikan muncul, dan laut berangsur jernih kembali dari tepi. Tanpa sosok manusia."""
from rich3 import *

NAME = "355_laa_yaghtab"
INK = (230, 240, 250); ACC = (110, 220, 250); BG = (16, 20, 40)
PH = [("وَلَا يَغْتَبْ بَعْضُكُمْ بَعْضًا", "Wa laa yaghtab ba‘dhukum ba‘dhaa", "Dan janganlah sebagian kalian menggunjing sebagian yang lain", 104)]
REPS = 13
E = dict(no=355, title="Menjauhi Ghibah", sub="Satu kalimat dapat mengeruhkan lautan",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bertanya: “Tahukah kalian apa itu ghibah?”", "Beliau menjelaskan: menyebut saudaramu dengan sesuatu yang ia benci."),
                ("Seorang bertanya: “Bagaimana jika yang kukatakan memang benar?”", "Beliau menjawab: “Itulah ghibah. Jika tidak benar, itu dusta.”"),
                ("Saat Aisyah menyebut kekurangan seseorang, beliau bersabda:", "“Kalimat itu, jika dicampur dengan air laut, niscaya mengeruhkannya.”")],
         words=[("يَغْتَبْ", "menggunjing"), ("بَعْضُكُمْ", "sebagian kalian"), ("الْغِيبَةُ", "ghibah"),
                ("يَكْرَهُ", "ia benci"), ("بُهْتَانٌ", "dusta, fitnah")],
         tips=["Alihkan pembicaraan saat ghibah dimulai", "Bela kehormatan saudara yang tidak hadir",
               "Ingat aib sendiri sebelum aib orang lain", "Jangan menyebarkan pesan berantai tentang orang",
               "Mohonkan ampun untuk yang pernah digunjing", "Ganti dengan menyebut kebaikannya"],
         msg=("Jaga lisan", "jagalah jernihnya hati"),
         dalil="Allah Ta'ala berfirman: “Dan janganlah sebagian kalian menggunjing sebagian yang lain. Sukakah salah seorang dari kalian memakan daging saudaranya yang sudah mati? Tentu kalian merasa jijik. Dan bertakwalah kepada Allah, sesungguhnya Allah Maha Penerima taubat, Maha Penyayang.”",
         src="QS. AL-HUJURAT: 12", says="", dsize=34,
         virt=[("Siapa yang membela kehormatan saudaranya, Allah akan menolak api neraka dari wajahnya pada hari kiamat.", "HR. TIRMIDZI NO. 1931"),
               ("Seorang muslim adalah orang yang kaum muslimin selamat dari gangguan lisan dan tangannya.", "HR. BUKHARI NO. 10")],
         when=[("SAAT BERKUMPUL", "Pilih topik yang baik"),
               ("SAAT MENDENGAR", "Bela atau alihkan"),
               ("DI GRUP PESAN", "Jangan ikut meneruskan")],
         points=["Ghibah adalah menyebut yang dibenci saudara.",
                 "Satu kalimat buruk dapat mengeruhkan lautan.",
                 "Membela saudara dijauhkan dari neraka."],
         reflect="Siapa yang pernah kugunjing, dan sudahkah aku mendoakannya?",
         panel=(24, 30, 58, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
PX = 30
GX, GY0, GY1 = W // PX, 1180 // PX, 1700 // PX


def assets():
    if _c: return _c
    rng = np.random.default_rng(3551)
    gy = np.arange(GY0, GY1)[:, None]; gx = np.arange(GX)[None, :]
    cx, cy = GX // 2, GY0 + 2
    dist = np.hypot(gx - cx, (gy - cy) * 1.3) + rng.uniform(0, 4, (GY1 - GY0, GX))
    _c["dist"] = dist / dist.max()
    edge = np.minimum.reduce([gx + 0 * gy, GX - 1 - gx + 0 * gy, GY1 - 1 - gy + 0 * gx]).astype(np.float32)
    _c["edge"] = (edge + rng.uniform(0, 3, edge.shape)) / (edge.max() + 3)
    _c["ph"] = rng.uniform(0, 6.28, (GY1 - GY0, GX))
    return _c


def pix_text(d, x, y, s, col, size=26):
    d.text((x, y), s, font=font("mono", size), fill=col, anchor="mm")


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    cyc = 0.55 if cov else (tt / 40.0) % 1
    # langit piksel: bintang
    for k in range(40):
        x = (k * 97) % GX; y = 28 + (k * 53) % 10
        if math.sin(tt * 2 + k) > 0.3:
            d.rectangle((x * PX + 12, y * PX + 12, x * PX + 18, y * PX + 18), fill=(200, 210, 255))
    for (mx, my) in ((30, 30), (31, 30), (30, 31), (31, 31), (29, 30), (30, 29)):
        d.rectangle((mx * PX, my * PX, mx * PX + PX - 1, my * PX + PX - 1), fill=(250, 240, 200))
    murk = ease(clamp((cyc - 0.18) / 0.32))
    clear = ease(clamp((cyc - 0.6) / 0.3))
    dist, edge, ph = A["dist"], A["edge"], A["ph"]
    inked = (dist < murk * 1.05) & ~(edge < clear * 1.1)
    jj, ii = np.mgrid[0:dist.shape[0], 0:dist.shape[1]]
    wave = np.sin(ii * 0.45 + jj * 1.3 - tt * 1.2 + ph * 0.25) > 0.82
    rows, cols = dist.shape
    for j in range(rows):
        y = (GY0 + j) * PX
        for i in range(cols):
            x = i * PX
            if inked[j, i]:
                col = (40, 36, 50) if not wave[j, i] else (60, 54, 70)
            else:
                base = (30, 90, 170) if j % 2 == 0 else (26, 80, 156)
                col = (90, 170, 230) if wave[j, i] else base
            d.rectangle((x, y, x + PX - 1, y + PX - 1), fill=col)
    # gelembung ucapan
    if cyc < 0.55:
        a = int(255 * min(1, cyc / 0.05) * min(1, (0.55 - cyc) / 0.05))
        bx, by = W // 2, 980
        d.rectangle((bx - 240, by - 60, bx + 240, by + 60), fill=(240, 240, 250, a))
        d.rectangle((bx - 30, by + 60, bx, by + 90), fill=(240, 240, 250, a))
        pix_text(d, bx, by, "si fulan itu... !@#", (60, 50, 70, a), 30)
        if cyc > 0.1:
            u = clamp((cyc - 0.1) / 0.08)
            dy = by + 90 + u * (GY0 * PX + 30 - by - 90)
            if u < 1: d.rectangle((bx - 15, dy, bx + 15, dy + 30), fill=(30, 26, 40))
    else:
        a = int(255 * min(1, (cyc - 0.55) / 0.05) * min(1, (1 - cyc) / 0.05))
        bx, by = W // 2, 980
        d.rectangle((bx - 270, by - 60, bx + 270, by + 60), fill=(250, 240, 200, a))
        d.rectangle((bx, by + 60, bx + 30, by + 90), fill=(250, 240, 200, a))
        pix_text(d, bx, by, "semoga Allah merahmatinya", (60, 70, 40, a), 28)
    lab = "laut jernih" if cyc < 0.15 else ("satu kalimat mengeruhkan laut" if cyc < 0.6 else "dijernihkan dengan doa dan kebaikan")
    pix_text(d, W // 2, 1740 - 30, lab, ACC, 24)
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3550, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("tick", "drop"))


CAPTION = make_caption2(E, "🌊", PH,
    "Dan janganlah sebagian kalian menggunjing sebagian yang lain.",
    "Allah Ta'ala berfirman: \"Dan janganlah sebagian kalian menggunjing sebagian yang lain.\" (QS. Al-Hujurat: 12)",
    "#ghibah #jagalisan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 355, "Menjauhi", "Ghibah", "wa laa yaghtab ba‘dhukum ba‘dhaa", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
