"""392 · Setiap huruf Al-Qur'an sepuluh kebaikan — “Man qara'a harfan min kitaabillaahi falahu bihi hasanah, wal hasanatu bi‘asyri amtsaalihaa. Laa aquulu alif laam miim harf, walaakin alifun harf, wa laamun harf, wa miimun harf” (HR. Tirmidzi no. 2910).
Gaya: mesin cetak letterpress — huruf-huruf timah hitam disusun di atas meja komposisi; balok huruf ا، ل، م maju satu per satu, diberi tinta dengan rol, lalu ditekan ke kertas krem; setiap cetakan huruf memercikkan sepuluh titik emas yang terkumpul di penghitung kebaikan. Tanpa sosok manusia."""
from rich3 import *

NAME = "392_harfun_hasanah"
INK = (40, 36, 34); ACC = (170, 50, 40); BG = (232, 224, 208)
PH = [("مَنْ قَرَأَ حَرْفًا مِنْ كِتَابِ اللهِ فَلَهُ حَسَنَةٌ", "Man qara'a harfan min kitaabillaahi falahu hasanah", "Siapa membaca satu huruf dari Kitab Allah, baginya satu kebaikan (dilipatkan sepuluh)", 78)]
REPS = 9
E = dict(no=392, title="Satu Huruf Sepuluh Kebaikan", sub="Setiap huruf yang dibaca tercetak sebagai pahala",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: siapa membaca satu huruf dari Kitab Allah,", "baginya satu kebaikan, dan satu kebaikan dilipatkan sepuluh."),
                ("Aku tidak mengatakan alif laam miim satu huruf,", "tetapi alif satu huruf, laam satu huruf, dan miim satu huruf."),
                ("Maka tiga huruf saja sudah bernilai", "tiga puluh kebaikan.")],
         words=[("قَرَأَ", "membaca"), ("حَرْفًا", "satu huruf"), ("كِتَابِ اللهِ", "Kitab Allah"),
                ("حَسَنَةٌ", "satu kebaikan"), ("أَمْثَالِهَا", "yang semisalnya")],
         tips=["Baca Al-Qur'an walau satu halaman", "Baca perlahan dengan tartil",
               "Manfaatkan waktu tunggu untuk membaca", "Dengarkan murattal sambil mengikuti",
               "Pasang target khatam bulanan", "Ajak keluarga tadarus bersama"],
         msg=("Setiap huruf tercetak", "sebagai sepuluh kebaikan"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya orang-orang yang selalu membaca Kitab Allah, mendirikan shalat, dan menginfakkan sebagian rezeki... mereka mengharapkan perdagangan yang tidak akan rugi.”",
         src="QS. FATHIR: 29", says="", dsize=40,
         virt=[("Bacalah Al-Qur'an, karena ia akan datang pada hari kiamat sebagai pemberi syafaat bagi pembacanya.", "HR. MUSLIM NO. 804"),
               ("Dikatakan kepada pembaca Al-Qur'an: bacalah dan naiklah, karena kedudukanmu ada pada akhir ayat yang engkau baca.", "HR. TIRMIDZI NO. 2914")],
         when=[("SETELAH SUBUH", "Satu halaman"),
               ("WAKTU TUNGGU", "Beberapa ayat"),
               ("SEBELUM TIDUR", "Al-Mulk")],
         points=["Setiap huruf Al-Qur'an bernilai sepuluh kebaikan.",
                 "Al-Qur'an memberi syafaat kepada pembacanya.",
                 "Kedudukan di surga sesuai ayat yang dibaca."],
         reflect="Berapa huruf Al-Qur'an yang sudah kubaca hari ini?",
         panel=(240, 234, 220, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
LET = ["ا", "ل", "م"]
SLOT = [(780, "ا"), (540, "ل"), (300, "م")]   # kanan ke kiri


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.92 if cov else (tt / 36.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # meja komposisi
    d.rectangle((40, 1440, W - 40, 1520), fill=(110, 80, 60))
    for x in range(60, W - 40, 50):
        d.rectangle((x, 1450, x + 40, 1470), fill=(90, 66, 50))
    # kertas
    d.rectangle((120, 960, W - 120, 1220), fill=(250, 244, 230), outline=(200, 190, 170))
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    count = 0
    for k, (x, ch) in enumerate(SLOT):
        s0 = 0.06 + k * 0.27
        u = (cyc - s0) / 0.27
        # balok huruf
        if u < 0:
            by = 1380
        elif u < 0.25:
            by = 1380
        elif u < 0.5:
            by = 1380 - (1380 - 1170) * ease((u - 0.25) / 0.25)
        elif u < 0.65:
            by = 1170
        else:
            by = 1170 + (1380 - 1170) * ease(clamp((u - 0.65) / 0.2))
        d.rectangle((x - 70, by - 60, x + 70, by + 60), fill=(120, 120, 126), outline=(70, 70, 76), width=3)
        d.rectangle((x - 70, by + 60, x + 70, by + 70), fill=(90, 90, 96))
        inked = 0.1 < u
        d.text((x, by - 6), ch, font=font("naskh", 96), fill=(20, 20, 24) if inked else (60, 60, 66), anchor="mm")
        # rol tinta
        if 0.05 < u < 0.25:
            rx = x - 100 + 200 * ((u - 0.05) / 0.2)
            d.rounded_rectangle((rx - 18, by - 90, rx + 18, by + 90), 18, fill=(30, 30, 34))
            d.line([(rx, by - 90), (rx + 60, by - 140)], fill=(100, 80, 60), width=6)
        # cetakan di kertas
        if u >= 0.5 and fade > 0:
            d.text((x, 1090), ch, font=font("naskh", 120), fill=ACC + (int(255 * fade),), anchor="mm")
            count += 10
            # percikan 10 titik emas
            ph = clamp((u - 0.5) / 0.3)
            if ph < 1:
                for j in range(10):
                    a = j * 2 * math.pi / 10
                    rr = 60 + 120 * ph
                    d.ellipse((x + rr * math.cos(a) - 7, 1090 + rr * math.sin(a) - 7, x + rr * math.cos(a) + 7, 1090 + rr * math.sin(a) + 7), fill=(230, 180, 60, int(255 * (1 - ph))))
    d.rounded_rectangle((W / 2 - 220, 1560, W / 2 + 220, 1660), 24, fill=(250, 244, 230), outline=ACC, width=3)
    d.text((W / 2, 1595), "kebaikan", font=font("sans", 26, 600), fill=INK, anchor="mm")
    d.text((W / 2, 1632), f"{count} = {count // 10} huruf × 10", font=font("sans", 34, 800), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3920, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("thump", "sparkle"))


CAPTION = make_caption2(E, "🔤", PH,
    "Satu huruf Al-Qur'an, sepuluh kebaikan.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Siapa membaca satu huruf dari Kitab Allah, baginya satu kebaikan, dan satu kebaikan dilipatkan menjadi sepuluh. Aku tidak mengatakan alif laam miim satu huruf, tetapi alif satu huruf, laam satu huruf, dan miim satu huruf.\" (HR. Tirmidzi no. 2910)",
    "#alquran #tilawah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 392, "Satu Huruf", "Sepuluh Kebaikan", "harfun bi ‘asyri hasanaat", INK, ACC, 124, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
