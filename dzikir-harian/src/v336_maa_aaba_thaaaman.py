"""336 · Adab makan Rasulullah: tidak pernah mencela makanan — “Maa ‘aaba tha‘aaman qath” (HR. Bukhari no. 5409; Muslim no. 2064); beliau memuji cuka sebagai lauk: “Ni‘mal idaamul khall” (HR. Muslim no. 2052).
Gaya: ubin keramik azulejo biru-putih — dinding ubin bermotif bunga empat penjuru, di depannya tiga piring keramik biru-putih: roti, kurma, dan semangkuk cuka; isi piring yang disukai berkurang perlahan (dimakan), piring yang tidak diselerai digeser pelan ke samping tanpa celaan. Tanpa sosok manusia."""
from rich3 import *

NAME = "336_maa_aaba_thaaaman"
INK = (24, 50, 110); ACC = (40, 90, 180); BG = (240, 244, 250)
PH = [("مَا عَابَ طَعَامًا قَطُّ", "Maa ‘aaba tha‘aaman qath", "Beliau tidak pernah mencela makanan", 118)]
REPS = 13
E = dict(no=336, title="Tidak Mencela Makanan", sub="Syukur di setiap hidangan",
         story=[("Abu Hurairah radhiyallahu ‘anhu bersaksi: Rasulullah", "shallallahu ‘alaihi wa sallam tidak pernah mencela makanan."),
                ("Jika beliau suka, beliau memakannya.", "Jika tidak suka, beliau meninggalkannya — tanpa komentar buruk."),
                ("Suatu hari lauk di rumah hanya cuka.", "Beliau memakannya sambil bersabda: “Sebaik-baik lauk adalah cuka.”")],
         words=[("مَا عَابَ", "tidak mencela"), ("طَعَامًا", "makanan"), ("قَطُّ", "sama sekali"),
                ("اشْتَهَاهُ", "menyukainya"), ("نِعْمَ الْإِدَامُ", "sebaik-baik lauk")],
         tips=["Ucapkan bismillah dan alhamdulillah", "Jangan mencela rasa atau tampilannya",
               "Tinggalkan dengan diam bila tidak suka", "Hargai yang memasak",
               "Habiskan yang diambil", "Pujilah walau hidangan sederhana"],
         msg=("Lidah yang bersyukur", "tak sempat mencela"),
         dalil="Abu Hurairah radhiyallahu ‘anhu berkata: “Nabi shallallahu ‘alaihi wa sallam tidak pernah sekali pun mencela makanan. Jika beliau menyukainya, beliau memakannya; jika tidak, beliau meninggalkannya.”",
         src="HR. BUKHARI NO. 5409", says="", dsize=42,
         virt=[("Nabi meminta lauk kepada keluarganya, mereka berkata: kami hanya punya cuka. Beliau memakannya dan bersabda: sebaik-baik lauk adalah cuka.", "HR. MUSLIM NO. 2052"),
               ("Sesungguhnya Allah ridha kepada hamba yang makan lalu memuji-Nya, dan minum lalu memuji-Nya.", "HR. MUSLIM NO. 2734")],
         when=[("SEBELUM MAKAN", "Bismillah"),
               ("SAAT MAKAN", "Jaga lisan dari celaan"),
               ("SESUDAH MAKAN", "Alhamdulillah")],
         points=["Nabi tidak pernah mencela makanan.",
                 "Tidak suka cukup ditinggalkan dengan diam.",
                 "Pujian membuat hidangan sederhana terasa berkah."],
         reflect="Pernahkah aku mengeluhkan rasa makanan, sementara orang lain tidak punya apa-apa?",
         panel=(246, 248, 252, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TS = 180


def tile():
    s = TS
    im = Image.new("RGBA", (s, s), (246, 248, 252, 255)); d = ImageDraw.Draw(im)
    b = INK + (255,); lb = (110, 150, 210, 255)
    d.rectangle((0, 0, s - 1, s - 1), outline=(200, 210, 230, 255), width=2)
    c = s / 2
    for k in range(4):
        a = k * math.pi / 2
        x, y = c + math.cos(a) * 54, c + math.sin(a) * 54
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=lb, outline=b, width=3)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        x, y = c + math.cos(a) * 60, c + math.sin(a) * 60
        d.polygon([(c, c), (x + math.cos(a + 1.3) * 16, y + math.sin(a + 1.3) * 16), (x, y), (x + math.cos(a - 1.3) * 16, y + math.sin(a - 1.3) * 16)], fill=b)
    d.ellipse((c - 22, c - 22, c + 22, c + 22), fill=(246, 248, 252, 255), outline=b, width=4)
    d.ellipse((c - 9, c - 9, c + 9, c + 9), fill=b)
    for (x, y) in ((0, 0), (s, 0), (0, s), (s, s)):
        d.pieslice((x - 40, y - 40, x + 40, y + 40), 0, 360, fill=lb, outline=b, width=3)
    return im


def plate(d, cx, cy, r):
    d.ellipse((cx - r + 8, cy - r * 0.45 + 16, cx + r + 8, cy + r * 0.45 + 16), fill=(20, 30, 60, 70))
    d.ellipse((cx - r, cy - r * 0.45, cx + r, cy + r * 0.45), fill=(250, 252, 255), outline=INK, width=4)
    d.ellipse((cx - r * 0.8, cy - r * 0.36, cx + r * 0.8, cy + r * 0.36), outline=ACC, width=5)
    for k in range(16):
        a = k * math.pi / 8
        x = cx + math.cos(a) * r * 0.9; y = cy + math.sin(a) * r * 0.405
        d.ellipse((x - 6, y - 4, x + 6, y + 4), fill=ACC)


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    tl = tile()
    for y in range(820, 1320, TS):
        for x in range(-30, W, TS):
            c.alpha_composite(tl, (x, y))
    d = ImageDraw.Draw(c)
    d.rectangle((0, 1290, W, H), fill=(196, 150, 100))
    d.rectangle((0, 1290, W, 1312), fill=(160, 116, 74))
    for y in range(1330, H, 26): d.line([(0, y), (W, y + 4)], fill=(184, 140, 92), width=2)
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 40 if cov else t
    c = A["bg"].copy()
    cyc = 0.75 if cov else (tt / 36.0) % 1
    l = layer(); d = ImageDraw.Draw(l)
    eat = ease(clamp((cyc - 0.1) / 0.6)) * (1 - ease(clamp((cyc - 0.93) / 0.07)))
    push = ease(clamp((cyc - 0.35) / 0.3)) * (1 - ease(clamp((cyc - 0.93) / 0.07)))
    # piring 1: roti (dimakan perlahan)
    p1 = (230, 1420); plate(d, *p1, 160)
    n_bread = int(round(4 * (1 - eat)))
    for k in range(n_bread):
        x = p1[0] - 75 + k * 50
        d.ellipse((x - 40, p1[1] - 34, x + 40, p1[1] + 14), fill=(220, 170, 100), outline=(150, 100, 50), width=3)
    # piring 2: kurma (dimakan)
    p2 = (540, 1470); plate(d, *p2, 136)
    n_date = int(round(6 * (1 - eat * 0.8)))
    for k in range(n_date):
        x = p2[0] - 70 + (k % 3) * 70; y = p2[1] - 24 + (k // 3) * 26
        d.ellipse((x - 26, y - 14, x + 26, y + 14), fill=(110, 50, 30), outline=(60, 24, 14), width=2)
    # mangkuk cuka di tengah — dipuji
    p3 = (850, 1410)
    d.ellipse((p3[0] - 90, p3[1] - 40, p3[0] + 90, p3[1] + 40), fill=(250, 252, 255), outline=INK, width=4)
    d.ellipse((p3[0] - 70, p3[1] - 26, p3[0] + 70, p3[1] + 22), fill=(200, 160, 90))
    d.arc((p3[0] - 90, p3[1] - 10, p3[0] + 90, p3[1] + 90), 0, 180, fill=INK, width=4)
    # piring ke-4 (tidak diselerai) digeser pelan ke tepi, tetap utuh
    p4 = (860 + 60 * push, 1600)
    plate(d, p4[0], p4[1], 110)
    for k in range(3):
        d.ellipse((p4[0] - 50 + k * 40 - 20, p4[1] - 20, p4[0] - 50 + k * 40 + 20, p4[1] + 6), fill=(140, 170, 90), outline=(80, 110, 50), width=2)
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    def pill(x, y, txt, a, fnt):
        if a <= 0: return
        w = d.textlength(txt, font=fnt) / 2 + 24
        d.rounded_rectangle((x - w, y - 24, x + w, y + 24), 24, fill=(250, 252, 255, int(a * 0.92)), outline=INK + (a,), width=2)
        d.text((x, y), txt, font=fnt, fill=INK + (a,), anchor="mm")
    fh = font("hand", 32)
    pill(p1[0], 1560, "disukai, dimakan", int(255 * clamp((eat - 0.2) * 3)), fh)
    pill(470, 1680, "tidak selera, ditinggal tanpa celaan", int(255 * clamp((push - 0.3) * 3)), fh)
    pill(p3[0], 1325, "“sebaik-baik lauk”", int(255 * clamp((eat - 0.5) * 3)), font("serif", 30, 700))
    top = vgrad(W, 860, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3360, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("bead", "pop"))


CAPTION = make_caption2(E, "🍽️", PH,
    "Beliau tidak pernah mencela makanan.",
    "Abu Hurairah radhiyallahu ‘anhu berkata: \"Nabi shallallahu ‘alaihi wa sallam tidak pernah mencela makanan. Jika suka, beliau memakannya; jika tidak, beliau meninggalkannya.\" (HR. Bukhari no. 5409)",
    "#adabmakan #syukur #akhlaknabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 336, "Tidak Mencela", "Makanan", "maa ‘aaba tha‘aaman qath", INK, ACC, 120, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
