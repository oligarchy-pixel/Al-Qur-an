"""390 · Rahmat Allah seratus bagian — “Inna lillaahi mi'ata rahmatin, anzala minhaa rahmatan waahidatan bainal jinni wal insi wal bahaa'imi wal hawaamm, fabihaa yata‘aathafuun ... wa akhkharallaahu tis‘an wa tis‘iina rahmatan yarhamu bihaa ‘ibaadahu yaumal qiyaamah” (HR. Muslim no. 2752; Bukhari no. 6000).
Gaya: infografis minimalis modern — kisi 10×10 titik di atas latar putih bersih; satu titik turun ke bumi dan pecah menjadi riak-riak kecil yang menyentuh ikon-ikon datar (induk burung menaungi telur, kuda mengangkat kaki dari anaknya, keluarga rumah); sembilan puluh sembilan titik lainnya menyala bersama sebagai “disimpan untuk hari kiamat”; angka bergulir 1 → 99. Tanpa sosok manusia."""
from rich3 import *

NAME = "390_miatu_rahmah"
INK = (30, 40, 60); ACC = (20, 150, 140); BG = (248, 248, 246)
PH = [("إِنَّ لِلَّهِ مِائَةَ رَحْمَةٍ", "Inna lillaahi mi'ata rahmah", "Sesungguhnya Allah memiliki seratus rahmat", 112)]
REPS = 13
E = dict(no=390, title="Rahmat Allah Seratus Bagian", sub="Satu di dunia, sembilan puluh sembilan di akhirat",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: Allah memiliki seratus rahmat.", "Satu di antaranya Allah turunkan kepada jin, manusia, hewan, dan serangga."),
                ("Dengan satu rahmat itu mereka saling mengasihi dan menyayangi,", "dan dengannya hewan buas menyayangi anaknya."),
                ("Allah menyimpan sembilan puluh sembilan rahmat", "untuk menyayangi hamba-hamba-Nya pada hari kiamat.")],
         words=[("مِائَةَ", "seratus"), ("رَحْمَةٍ", "rahmat"), ("وَاحِدَةً", "satu"),
                ("يَتَعَاطَفُونَ", "saling mengasihi"), ("تِسْعًا وَتِسْعِينَ", "sembilan puluh sembilan")],
         tips=["Sayangi makhluk agar disayangi Allah", "Jangan berputus asa dari rahmat-Nya",
               "Lembut kepada anak dan hewan", "Perbanyak doa memohon rahmat",
               "Maafkan agar dirahmati", "Ingat rahmat-Nya saat merasa berat"],
         msg=("Satu rahmat memenuhi bumi", "sembilan puluh sembilan menanti"),
         dalil="Allah Ta'ala berfirman: “... dan rahmat-Ku meliputi segala sesuatu.”",
         src="QS. AL-A‘RAF: 156", says="", dsize=48,
         virt=[("Orang-orang yang penyayang akan disayangi oleh Ar-Rahman. Sayangilah yang di bumi, niscaya yang di langit menyayangi kalian.", "HR. TIRMIDZI NO. 1924"),
               ("Ketika Allah menciptakan makhluk, Dia menulis: sesungguhnya rahmat-Ku mendahului murka-Ku.", "HR. BUKHARI NO. 7404")],
         when=[("SAAT TERPURUK", "Ingat 99 rahmat"),
               ("BERSAMA KELUARGA", "Saling menyayangi"),
               ("KEPADA HEWAN", "Berlaku lembut")],
         points=["Seluruh kasih sayang di dunia hanyalah satu bagian rahmat Allah.",
                 "Sembilan puluh sembilan rahmat disimpan untuk hari kiamat.",
                 "Rahmat Allah mendahului murka-Nya."],
         reflect="Jika satu rahmat sudah seluas ini, bagaimana aku bisa berputus asa?",
         panel=(252, 252, 250, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GX, GY, ST = 110, 990, 52


def icon(d, kind, x, y, a):
    col = INK + (a,)
    if kind == 0:   # burung menaungi telur
        d.ellipse((x - 14, y + 6, x + 14, y + 26), fill=(240, 230, 210, a), outline=col, width=2)
        d.chord((x - 46, y - 30, x + 46, y + 30), 180, 360, fill=col)
        d.ellipse((x + 30, y - 30, x + 50, y - 12), fill=col)
    elif kind == 1:  # induk dan anak kuda (bentuk sederhana)
        d.rounded_rectangle((x - 50, y - 30, x + 20, y), 12, fill=col)
        d.line([(x + 14, y - 26), (x + 40, y - 56)], fill=col, width=10)
        for dx in (-44, -30, 0):
            d.line([(x + dx, y), (x + dx, y + 30)], fill=col, width=6)
        d.line([(x + 14, y), (x + 26, y + 16)], fill=col, width=6)
        d.rounded_rectangle((x + 30, y + 6, x + 66, y + 22), 6, fill=ACC + (a,))
        d.line([(x + 34, y + 22), (x + 34, y + 36)], fill=ACC + (a,), width=4); d.line([(x + 60, y + 22), (x + 60, y + 36)], fill=ACC + (a,), width=4)
    else:            # rumah dengan hati
        d.polygon([(x - 44, y - 4), (x, y - 44), (x + 44, y - 4)], fill=col)
        d.rectangle((x - 34, y - 4, x + 34, y + 36), fill=col)
        u, v = x, y + 14
        d.ellipse((u - 12, v - 10, u, v + 2), fill=(240, 90, 100, a)); d.ellipse((u, v - 10, u + 12, v + 2), fill=(240, 90, 100, a))
        d.polygon([(u - 12, v - 3), (u + 12, v - 3), (u, v + 12)], fill=(240, 90, 100, a))


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.8 if cov else (tt / 40.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    drop = ease(clamp((cyc - 0.08) / 0.15))
    keep = ease(clamp((cyc - 0.45) / 0.3)) * fade
    for i in range(10):
        for j in range(10):
            x = GX + 20 + j * ST; y = GY + i * ST
            k = i * 10 + j
            if k == 0:
                if drop < 1 and fade > 0.5:
                    yy = y + drop * (1500 - y)
                    d.ellipse((x - 14, yy - 14, x + 14, yy + 14), fill=ACC)
                else:
                    d.ellipse((x - 14, y - 14, x + 14, y + 14), outline=(200, 205, 210), width=2)
                continue
            on = clamp(keep * 99 - (k - 1) * 0.6 / 0.6 * 0.5) if keep > 0 else 0
            on = clamp((keep * 110 - k))
            if on > 0:
                d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(250, 190, 80, int(255 * on)))
            else:
                d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(222, 226, 230))
    # bumi: garis dan riak
    d.line([(80, 1530), (W - 80, 1530)], fill=(210, 214, 220), width=3)
    if drop >= 1 and fade > 0:
        for r in range(3):
            ph = ((tt * 0.5 + r / 3) % 1)
            R = 40 + ph * 460
            d.ellipse((GX - R, 1530 - R * 0.18, GX + R, 1530 + R * 0.18), outline=ACC + (int(200 * (1 - ph) * fade),), width=3)
    for k, x in enumerate((220, 540, 860)):
        a = int(255 * clamp((cyc - 0.22 - k * 0.05) / 0.06) * fade)
        icon(d, k, x, 1600, max(a, 40))
    n = int(round(keep * 99))
    d.text((840, 1150), f"{n}", font=font("sans", 96, 800), fill=(230, 160, 50), anchor="mm")
    d.text((840, 1240), "disimpan untuk\nhari kiamat", font=font("sans", 26, 600), fill=INK, anchor="mm", align="center")
    d.text((180, 1490), "1 di dunia", font=font("sans", 26, 700), fill=ACC, anchor="lm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3900, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("drop", "tick"))


CAPTION = make_caption2(E, "💠", PH,
    "Allah memiliki seratus rahmat: satu di dunia, sembilan puluh sembilan untuk hari kiamat.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya Allah memiliki seratus rahmat. Dia menurunkan satu rahmat di antara jin, manusia, hewan, dan serangga; dengannya mereka saling mengasihi dan menyayangi... Dan Allah menyimpan sembilan puluh sembilan rahmat untuk menyayangi hamba-hamba-Nya pada hari kiamat.\" (HR. Muslim no. 2752)",
    "#rahmatallah #harapan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 390, "Rahmat Allah", "Seratus Bagian", "inna lillaahi mi'ata rahmah", INK, ACC, 118, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
