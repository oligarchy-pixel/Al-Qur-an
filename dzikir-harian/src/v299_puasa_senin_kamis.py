"""299 · Amalan Nabi: puasa Senin dan Kamis — “Dzaaka yaumun wulidtu fiih” (HR. Muslim no. 1162) dan “fa uhibbu an yu‘radha ‘amalii wa ana shaa-im” (HR. Tirmidzi no. 747).
Gaya: papan kalender flanel (felt board) — kotak-kotak hari dari kain flanel; setiap Senin dan Kamis ditempeli bulan sabit kecil satu per satu, minggu demi minggu."""
from rich3 import *

NAME = "299_puasa_senin_kamis"
INK = (60, 48, 40); ACC = (200, 90, 70); BG = (238, 226, 206)
PH = [("ذَاكَ يَوْمٌ وُلِدْتُ فِيهِ", "Dzaaka yaumun wulidtu fiih", "Itu adalah hari aku dilahirkan (Senin)", 116),
      ("فَأُحِبُّ أَنْ يُعْرَضَ عَمَلِي وَأَنَا صَائِمٌ", "fa uhibbu an yu‘radha ‘amalii wa ana shaa-im", "maka aku suka amalku diperlihatkan sementara aku berpuasa", 90)]
REPS = 6
E = dict(no=299, title="Puasa Senin dan Kamis", sub="Kebiasaan puasa Rasulullah",
         story=[("Nabi shallallahu ‘alaihi wa sallam ditanya", "tentang puasa pada hari Senin."),
                ("Beliau menjawab: “Itu hari aku dilahirkan,", "dan hari wahyu pertama diturunkan kepadaku.”"),
                ("Beliau juga bersabda: amal-amal diperlihatkan", "pada hari Senin dan Kamis…")],
         words=[("يَوْمٌ", "hari"), ("وُلِدْتُ", "aku dilahirkan"), ("يُعْرَضَ", "diperlihatkan"),
                ("عَمَلِي", "amalku"), ("صَائِمٌ", "berpuasa")],
         tips=["Mulai dengan satu hari: Senin atau Kamis", "Niatkan di malam hari dan bangun sahur",
               "Jaga lisan agar puasa bernilai", "Ajak keluarga atau sahabat berpuasa bersama",
               "Berbuka dengan kurma atau air", "Amal yang terus-menerus walau sedikit"],
         msg=("Minggu demi minggu, Senin dan Kamis", "amal diperlihatkan saat kita berpuasa"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam ditanya tentang puasa hari Senin, beliau menjawab: “Itu adalah hari aku dilahirkan dan hari (wahyu) diturunkan kepadaku.” Beliau juga bersabda: “Amal-amal diperlihatkan pada hari Senin dan Kamis, maka aku suka amalku diperlihatkan sementara aku berpuasa.”",
         src="HR. MUSLIM NO. 1162 · TIRMIDZI NO. 747", says="", dsize=38,
         virt=[("Nabi shallallahu ‘alaihi wa sallam biasa memilih berpuasa pada hari Senin dan Kamis.", "HR. TIRMIDZI NO. 745"),
               ("Barangsiapa berpuasa sehari di jalan Allah, Allah menjauhkan wajahnya dari neraka sejauh tujuh puluh tahun.", "HR. BUKHARI NO. 2840")],
         when=[("SENIN", "Hari kelahiran Nabi dan turunnya wahyu"),
               ("KAMIS", "Hari amal-amal diperlihatkan"),
               ("MALAM SEBELUMNYA", "Berniat dan bangun untuk sahur")],
         points=["Puasa Senin-Kamis adalah kebiasaan Nabi yang mudah diteladani.",
                 "Amal yang diperlihatkan dalam keadaan berpuasa lebih dicintai Nabi.",
                 "Hari Senin juga menjadi pengingat syukur atas diutusnya Nabi."],
         reflect="Senin atau Kamis mana yang akan kumulai minggu ini?",
         panel=(242, 232, 214, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
DAYS = ["Ahad", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"]
GX0, GY0, CW, CHH = 97, 955, 118, 130
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 4, 2, 2991)
    arr = np.array((52, 90, 80))[None, None] * (0.92 + 0.12 * n[..., None])
    _c["felt"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def crescent(c, x, y, r, a):
    l = layer(); d = ImageDraw.Draw(l)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 214, 120, a))
    d.ellipse((x - r * 0.45, y - r * 1.05, x + r * 1.35, y + r * 0.85), fill=(0, 0, 0, 0))
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((x - r, y - r, x + r, y + r), fill=a); dm.ellipse((x - r * 0.45, y - r * 1.05, x + r * 1.35, y + r * 0.85), fill=0)
    c.paste(Image.new("RGBA", (W, H), (250, 214, 120, 255)), (0, 0), m)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.75 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["felt"].copy()
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((60, 860, W - 60, 1730), 30, outline=(150, 110, 70), width=14)
    for i, nm in enumerate(DAYS):
        x = GX0 + i * (CW + 10) + CW / 2
        col = (250, 214, 120) if nm in ("Senin", "Kamis") else (230, 230, 220)
        d.text((x, 920), nm, font=font("sans", 24, 700), fill=col, anchor="mm")
    marks = [(w, dd) for w in range(5) for dd in (1, 4) if w * 7 + dd + 1 <= 31]
    n_on = clamp(P / 0.88) * len(marks)
    for w in range(5):
        for i in range(7):
            x0 = GX0 + i * (CW + 10); y0 = GY0 + w * (CHH + 10)
            fill = (236, 226, 206) if i in (1, 4) else (216, 206, 186)
            d.rounded_rectangle((x0, y0, x0 + CW, y0 + CHH), 12, fill=fill)
            for k in range(0, CW, 9):
                d.point((x0 + k, y0 + 6), fill=(180, 170, 150)); d.point((x0 + k, y0 + CHH - 6), fill=(180, 170, 150))
            if w * 7 + i + 1 <= 31: d.text((x0 + 14, y0 + 10), str(w * 7 + i + 1), font=font("serif", 24, 700), fill=(110, 90, 70))
    for k, (w, i) in enumerate(marks):
        q = clamp(n_on - k)
        if q <= 0: continue
        x = GX0 + i * (CW + 10) + CW / 2; y = GY0 + w * (CHH + 10) + CHH / 2 + 12
        s = 1 + 0.4 * (1 - ease(q))
        crescent(c, x, y - 20 * (1 - ease(q)), 30 * s, int(255 * q))
    d = ImageDraw.Draw(c)
    d.text((W / 2, 1696), f"{int(n_on)} hari puasa sunnah", font=font("sans", 28, 700), fill=(250, 214, 120), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2990, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("pop", "tick"))


CAPTION = make_caption2(E, "🌙", PH,
    "Itu adalah hari aku dilahirkan… maka aku suka amalku diperlihatkan sementara aku berpuasa.",
    "Rasulullah shallallahu 'alaihi wa sallam ditanya tentang puasa Senin, beliau menjawab: \"Dzaaka yaumun wulidtu fiih, wa yaumun bu'itstu au unzila 'alayya fiih.\" (HR. Muslim no. 1162). Beliau juga bersabda: \"Amal-amal diperlihatkan pada hari Senin dan Kamis, fa uhibbu an yu'radha 'amalii wa ana shaa-im.\" (HR. Tirmidzi no. 747)",
    "#puasaseninkamis #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 299, "Puasa Senin", "dan Kamis", "fa uhibbu an yu‘radha ‘amalii wa ana shaa-im", INK, ACC, 132, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
