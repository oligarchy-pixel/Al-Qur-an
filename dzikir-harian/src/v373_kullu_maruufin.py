"""373 · Setiap kebaikan adalah sedekah — “Kullu ma‘ruufin shadaqah” (HR. Bukhari no. 6021; Muslim no. 1005). Rasulullah merinci: mendamaikan dua orang, membantu orang naik kendaraan atau mengangkat barangnya, kalimat yang baik, setiap langkah menuju shalat, dan menyingkirkan gangguan dari jalan adalah sedekah (HR. Bukhari no. 2989; Muslim no. 1009).
Gaya: mozaik Romawi dari kepingan batu kecil — kepingan-kepingan berwarna jatuh satu per satu dan menyusun gambar: sebuah pohon rindang di atas pola gelombang; setiap kepingan diberi label kebaikan kecil. Tanpa sosok manusia."""
from rich3 import *

NAME = "373_kullu_maruufin"
INK = (60, 44, 32); ACC = (176, 84, 44); BG = (236, 226, 206)
PH = [("كُلُّ مَعْرُوفٍ صَدَقَةٌ", "Kullu ma‘ruufin shadaqah", "Setiap kebaikan adalah sedekah", 116)]
REPS = 14
E = dict(no=373, title="Setiap Kebaikan Sedekah", sub="Kepingan kecil menyusun gambar indah",
         story=[("Para sahabat yang miskin bertanya: orang kaya bersedekah dengan hartanya,", "bagaimana dengan kami?"),
                ("Rasulullah shallallahu ‘alaihi wa sallam bersabda: setiap tasbih sedekah,", "setiap takbir sedekah, setiap tahmid dan tahlil sedekah."),
                ("Mengajak kebaikan sedekah, mencegah kemungkaran sedekah,", "bahkan setiap kebaikan adalah sedekah.")],
         words=[("كُلُّ", "setiap"), ("مَعْرُوفٍ", "kebaikan"), ("صَدَقَةٌ", "sedekah"),
                ("تُعِينُ", "engkau membantu"), ("الطَّيِّبَةُ", "yang baik")],
         tips=["Bantu orang mengangkat barangnya", "Tunjukkan jalan kepada yang tersesat",
               "Ucapkan kata yang menenangkan", "Damaikan dua orang yang berselisih",
               "Singkirkan gangguan di jalan", "Berjalan ke masjid dengan niat ibadah"],
         msg=("Kepingan kecil kebaikan", "menyusun gambar yang indah"),
         dalil="Allah Ta'ala berfirman: “Maka siapa yang mengerjakan kebaikan seberat zarrah pun, niscaya dia akan melihat (balasan)nya.”",
         src="QS. AZ-ZALZALAH: 7", says="", dsize=46,
         virt=[("Setiap persendian manusia wajib disedekahi setiap hari matahari terbit: mendamaikan dua orang adalah sedekah, membantu orang naik kendaraan adalah sedekah.", "HR. BUKHARI NO. 2989"),
               ("Janganlah meremehkan kebaikan sedikit pun, walaupun hanya bertemu saudaramu dengan wajah ceria.", "HR. MUSLIM NO. 2626")],
         when=[("DI JALAN", "Singkirkan gangguan"),
               ("DI RUMAH", "Bantu pekerjaan"),
               ("SETIAP SAAT", "Kata yang baik")],
         points=["Kebaikan sekecil apa pun bernilai sedekah.",
                 "Orang yang tak berharta pun bisa bersedekah.",
                 "Jangan meremehkan kebaikan kecil."],
         reflect="Kepingan kebaikan kecil apa yang bisa kutambahkan hari ini?",
         panel=(242, 234, 218, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TS = 34
GX0, GY0, GC, GR = 64, 940, 28, 21
LABELS = ["senyum", "salam", "menolong", "tasbih", "sabar", "berbagi", "jujur", "menghibur"]


def target_col(i, j):
    x = GX0 + i * TS + TS / 2; y = GY0 + j * TS + TS / 2
    # langit dan pola gelombang
    if j >= 17:
        return (60, 110, 140) if (i + j) % 2 == 0 else (90, 140, 160)
    if j >= 15:
        return (60, 110, 140) if ((i + int(2 * math.sin(i / 2))) % 4 < 2) else (220, 210, 190)
    # batang kurma
    if 13 <= i <= 14 and 7 <= j < 15:
        return (130, 84, 50)
    # daun
    cx, cy = 13.5, 6.5
    dx, dy = i - cx, j - cy
    r = math.hypot(dx, dy)
    for a in range(7):
        th = -math.pi + a * math.pi / 6
        px, py = math.cos(th), math.sin(th) * 0.6
        proj = dx * px + dy * py
        perp = abs(-dx * py + dy * px)
        if 0 < proj < 8 and perp < 0.7 + 1.4 * math.sin(math.pi * proj / 8):
            return (70, 130, 70) if (i + j) % 2 else (90, 150, 80)
    if r < 1.8 and dy > 0:
        return (200, 110, 50)
    return (232, 222, 200) if (i * 7 + j * 3) % 5 else (224, 212, 190)


def assets():
    if _c: return _c
    _c["cols"] = [[target_col(i, j) for j in range(GR)] for i in range(GC)]
    rng = np.random.default_rng(3731)
    _c["order"] = sorted([(i, j) for i in range(GC) for j in range(GR)], key=lambda p: (GR - p[1]) * 3 + rng.uniform(0, 30))
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle((GX0 - 16, GY0 - 16, GX0 + GC * TS + 16, GY0 + GR * TS + 16), fill=(190, 176, 150), outline=INK, width=3)
    d.rectangle((GX0 - 4, GY0 - 4, GX0 + GC * TS + 4, GY0 + GR * TS + 4), fill=(206, 194, 170))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.85 if cov else (tt / 44.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    N = len(A["order"])
    fade = 1 - ease(clamp((cyc - 0.95) / 0.05))
    shown = int(N * ease(clamp(cyc / 0.8)) * fade) if fade > 0.01 else 0
    for k in range(shown):
        i, j = A["order"][k]
        col = A["cols"][i][j]
        x = GX0 + i * TS; y = GY0 + j * TS
        jit = ((i * 13 + j * 7) % 5) - 2
        d.rounded_rectangle((x + 2 + jit * 0.3, y + 2, x + TS - 2, y + TS - 2 + jit * 0.3), 4, fill=col)
    # kepingan yang sedang jatuh
    for m in range(3):
        k = shown + m
        if k < N and fade > 0.5:
            i, j = A["order"][k]
            x = GX0 + i * TS; y = GY0 + j * TS
            ph = (tt * 2 + m * 0.33) % 1
            yy = y - 120 * (1 - ph)
            d.rounded_rectangle((x + 2, yy + 2, x + TS - 2, yy + TS - 2), 4, fill=A["cols"][i][j], outline=(255, 250, 230))
    lab = LABELS[int(tt / 3) % len(LABELS)]
    d.rounded_rectangle((W / 2 - 150, 1682, W / 2 + 150, 1742), 20, fill=(250, 244, 230), outline=ACC, width=2)
    d.text((W / 2, 1712), f"+1 keping: {lab}", font=font("hand", 38), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3730, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "🧩", PH,
    "Setiap kebaikan adalah sedekah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Setiap kebaikan adalah sedekah.\" (HR. Bukhari no. 6021; Muslim no. 1005)",
    "#sedekah #kebaikan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 373, "Setiap Kebaikan", "adalah Sedekah", "kullu ma‘ruufin shadaqah", INK, ACC, 112, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
