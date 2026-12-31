"""371 · Niat — “Innamal a‘maalu bin niyyaat, wa innamaa li kullimri-in maa nawaa” (HR. Bukhari no. 1; Muslim no. 1907). Hadits ini disabdakan Rasulullah berkenaan dengan hijrah: siapa yang hijrahnya karena Allah dan Rasul-Nya, hijrahnya kepada Allah dan Rasul-Nya; siapa yang hijrahnya karena dunia atau wanita yang ingin dinikahi, hijrahnya kepada apa yang ia tuju.
Gaya: peta laut antik bertinta sepia — mawar angin dan garis-garis rhumb; sebuah kapal layar kecil berlayar, jarum kompas besar bergoyang lalu mantap menunjuk tulisan “lillaah”; jalur kapal yang lurus tergambar putus-putus menuju pelabuhan bercahaya, sedangkan jalur lain memudar ke pusaran. Tanpa sosok manusia."""
from rich3 import *

NAME = "371_innamal_amaalu"
INK = (70, 50, 30); ACC = (170, 60, 40); BG = (240, 226, 196)
PH = [("إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ", "Innamal a‘maalu bin niyyaat", "Sesungguhnya amal itu tergantung niatnya", 108)]
REPS = 14
E = dict(no=371, title="Amal Tergantung Niat", sub="Kompas hati menentukan arah amal",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda tentang hijrah:", "setiap orang mendapat sesuai apa yang ia niatkan."),
                ("Siapa yang hijrahnya karena Allah dan Rasul-Nya,", "hijrahnya kepada Allah dan Rasul-Nya."),
                ("Siapa yang hijrahnya karena dunia yang ingin diraih,", "hijrahnya kepada apa yang ia tuju.")],
         words=[("إِنَّمَا", "sesungguhnya hanya"), ("الْأَعْمَالُ", "amal-amal"), ("بِالنِّيَّاتِ", "dengan niat"),
                ("نَوَى", "ia niatkan"), ("هِجْرَتُهُ", "hijrahnya")],
         tips=["Periksa niat sebelum memulai amal", "Perbarui niat di tengah pekerjaan",
               "Niatkan kebiasaan harian sebagai ibadah", "Sembunyikan amal agar niat terjaga",
               "Jangan berhenti beramal karena takut riya", "Mohon kepada Allah keikhlasan hati"],
         msg=("Kompas yang lurus", "membawa amal sampai tujuan"),
         dalil="Allah Ta'ala berfirman: “Padahal mereka tidak diperintah kecuali agar menyembah Allah dengan ikhlas menaati-Nya semata-mata karena (menjalankan) agama.”",
         src="QS. AL-BAYYINAH: 5", says="", dsize=44,
         virt=[("Sesungguhnya Allah tidak melihat rupa dan harta kalian, tetapi Allah melihat hati dan amal kalian.", "HR. MUSLIM NO. 2564"),
               ("Siapa yang berniat melakukan kebaikan lalu tidak jadi mengerjakannya, Allah tetap mencatatnya sebagai satu kebaikan sempurna.", "HR. BUKHARI NO. 6491")],
         when=[("SEBELUM BERAMAL", "Luruskan niat"),
               ("SAAT BEKERJA", "Niatkan ibadah"),
               ("SETELAH BERAMAL", "Jaga dari riya")],
         points=["Nilai amal ditentukan oleh niatnya.",
                 "Kebiasaan bisa menjadi ibadah dengan niat.",
                 "Allah melihat hati dan amal."],
         reflect="Untuk siapa sebenarnya aku melakukan amal terbesarku hari ini?",
         panel=(246, 236, 212, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, R = 330, 1240, 190
PORT = (900, 1000)


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 3, 3711); m = value_noise(W, H, 10, 2, 3712)
    pap = np.array(BG, np.float32)[None, None] * (0.93 + 0.05 * n + 0.03 * m)[..., None]
    c = Image.fromarray(np.clip(pap, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # garis rhumb
    for k in range(16):
        th = k * math.pi / 8
        d.line([(CX, CY), (CX + 1400 * math.cos(th), CY + 1400 * math.sin(th))], fill=(190, 160, 120), width=1)
    # pantai dan pulau
    coast = [(W, 880), (980, 900), (930, 960), (960, 1040), (1010, 1100), (W, 1120)]
    d.polygon(coast, fill=(214, 196, 156), outline=INK)
    for k in range(5):
        d.line([(x, y + 14 + k * 9) for x, y in coast[1:-1]], fill=(180, 160, 120), width=1)
    d.ellipse((560, 1500, 700, 1560), fill=(214, 196, 156), outline=INK, width=2)
    # mawar angin
    for k in range(32):
        th = k * math.pi / 16
        r0 = R if k % 4 == 0 else (R * 0.7 if k % 2 == 0 else R * 0.5)
        tip = (CX + r0 * math.cos(th), CY + r0 * math.sin(th))
        l = (CX + 18 * math.cos(th + 1.57), CY + 18 * math.sin(th + 1.57))
        rr = (CX + 18 * math.cos(th - 1.57), CY + 18 * math.sin(th - 1.57))
        d.polygon([tip, l, (CX, CY)], fill=(120, 90, 60) if k % 2 == 0 else (220, 200, 160), outline=INK)
        d.polygon([tip, rr, (CX, CY)], fill=(220, 200, 160) if k % 2 == 0 else (120, 90, 60), outline=INK)
    d.ellipse((CX - R - 14, CY - R - 14, CX + R + 14, CY + R + 14), outline=INK, width=2)
    d.ellipse((CX - R - 24, CY - R - 24, CX + R + 24, CY + R + 24), outline=INK, width=1)
    d.text((CX, CY - R - 46), "U", font=font("serif", 34, 700), fill=INK, anchor="mm")
    # pusaran (arah yang salah)
    for k in range(5):
        d.arc((780 - k * 26, 1540 - k * 16, 900 + k * 26, 1620 + k * 16), 20 + k * 40, 300 + k * 40, fill=(150, 120, 90), width=2)
    d.text((840, 1490), "dunia semata", font=font("serif", 28, 500), fill=(140, 110, 80), anchor="mm")
    d.text((PORT[0] - 20, PORT[1] + 150), "lillaah", font=font("hand", 44), fill=ACC, anchor="mm")
    d.text((80, 935), "Carta Niat · Anno Hijrah", font=font("serif", 28, 600), fill=INK, anchor="lm")
    _c["bg"] = c
    return _c


def ship(d, x, y, s, ang):
    hull = [(-40, 0), (40, 0), (28, 16), (-28, 16)]
    rot = lambda p: (x + (p[0] * math.cos(ang) - p[1] * math.sin(ang)) * s, y + (p[0] * math.sin(ang) + p[1] * math.cos(ang)) * s)
    d.polygon([rot(p) for p in hull], fill=(110, 70, 40), outline=INK)
    d.line([rot((0, 0)), rot((0, -70))], fill=INK, width=3)
    d.polygon([rot((2, -66)), rot((34, -14)), rot((2, -10))], fill=(250, 244, 226), outline=INK)
    d.polygon([rot((-2, -60)), rot((-28, -14)), rot((-2, -12))], fill=(246, 238, 216), outline=INK)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.7 if cov else (tt / 40.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # pelabuhan bercahaya
    paste(c, radial_glow(110, (255, 210, 120, int(120 + 60 * math.sin(tt * 1.5))), 1.4), PORT[0], PORT[1] + 60, 1)
    d.polygon([(PORT[0] - 14, PORT[1] + 90), (PORT[0] + 14, PORT[1] + 90), (PORT[0] + 8, PORT[1] + 20), (PORT[0] - 8, PORT[1] + 20)], fill=(230, 220, 200), outline=INK)
    d.ellipse((PORT[0] - 12, PORT[1] + 6, PORT[0] + 12, PORT[1] + 26), fill=(255, 210, 110))
    # jarum kompas: bergoyang lalu mantap menunjuk pelabuhan
    target = math.atan2(PORT[1] + 60 - CY, PORT[0] - CX)
    settle = ease(clamp((cyc - 0.05) / 0.3))
    wob = (1 - settle) * 1.2 * math.sin(tt * 3.1)
    ang = target + wob
    tip = (CX + (R - 30) * math.cos(ang), CY + (R - 30) * math.sin(ang))
    tail = (CX - (R - 60) * math.cos(ang), CY - (R - 60) * math.sin(ang))
    sx, sy = 12 * math.cos(ang + 1.57), 12 * math.sin(ang + 1.57)
    d.polygon([tip, (CX + sx, CY + sy), (CX - sx, CY - sy)], fill=ACC, outline=INK)
    d.polygon([tail, (CX + sx, CY + sy), (CX - sx, CY - sy)], fill=(60, 60, 70), outline=INK)
    d.ellipse((CX - 12, CY - 12, CX + 12, CY + 12), fill=(200, 160, 80), outline=INK)
    # jalur putus-putus dan kapal
    start = (CX + 60, CY + 220)
    u = ease(clamp((cyc - 0.3) / 0.55))
    end = (PORT[0] - 60, PORT[1] + 100)
    nseg = int(30 * u)
    for k in range(nseg):
        a0 = k / 30; a1 = (k + 0.5) / 30
        p0 = (start[0] + (end[0] - start[0]) * a0, start[1] + (end[1] - start[1]) * a0 - 80 * math.sin(math.pi * a0))
        p1 = (start[0] + (end[0] - start[0]) * a1, start[1] + (end[1] - start[1]) * a1 - 80 * math.sin(math.pi * a1))
        d.line([p0, p1], fill=ACC, width=4)
    bx = start[0] + (end[0] - start[0]) * u; by = start[1] + (end[1] - start[1]) * u - 80 * math.sin(math.pi * u)
    if cyc > 0.94: by += 0
    ship(d, bx, by + 4 * math.sin(tt * 2), 1.2, 0.05 * math.sin(tt * 1.3))
    # ombak kecil
    for k in range(12):
        x = (k * 97 + tt * 12) % W; y = 1420 + (k * 53) % 260
        d.arc((x, y, x + 40, y + 16), 200, 340, fill=(150, 120, 90), width=2)
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3710, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("whoosh", "tick"))


CAPTION = make_caption2(E, "🧭", PH,
    "Sesungguhnya amal itu tergantung niatnya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya amal itu tergantung niatnya, dan setiap orang mendapatkan sesuai apa yang ia niatkan.\" (HR. Bukhari no. 1; Muslim no. 1907)",
    "#niat #ikhlas #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 371, "Amal Tergantung", "Niat", "innamal a‘maalu bin niyyaat", INK, ACC, 112, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
