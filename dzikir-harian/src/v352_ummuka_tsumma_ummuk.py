"""352 · Bakti kepada ibu — “Siapa yang paling berhak aku pergauli dengan baik?” Rasulullah menjawab: “Ummuka, tsumma ummuka, tsumma ummuka, tsumma abuuk” (HR. Bukhari no. 5971). Kepada yang ingin berjihad beliau bertanya: “Apakah kedua orang tuamu masih hidup? Maka pada keduanya berjihadlah” (HR. Bukhari no. 3004).
Gaya: kerajinan kain flanel/felt jahit tangan — batu-batu flanel lembut bertumpuk satu per satu menjadi tumpukan seimbang: tiga batu merah muda besar bertuliskan IBU, lalu satu batu biru AYAH di puncak; jahitan putus-putus di tepinya, hati flanel kecil melayang. Tanpa sosok manusia."""
from rich3 import *

NAME = "352_ummuka_tsumma_ummuk"
INK = (90, 50, 60); ACC = (210, 100, 120); BG = (246, 238, 232)
PH = [("أُمُّكَ ثُمَّ أُمُّكَ ثُمَّ أُمُّكَ ثُمَّ أَبُوكَ", "Ummuka, tsumma ummuka, tsumma ummuka, tsumma abuuk", "Ibumu, kemudian ibumu, kemudian ibumu, kemudian ayahmu", 94)]
REPS = 10
E = dict(no=352, title="Berbakti kepada Ibu", sub="Tiga kali ibumu, baru ayahmu",
         story=[("Seorang lelaki bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam:", "“Siapa yang paling berhak kuperlakukan dengan baik?”"),
                ("Beliau menjawab: “Ibumu.” Ia bertanya lagi, beliau menjawab: “Ibumu.”", "Ketiga kalinya pun: “Ibumu.” Lalu: “Kemudian ayahmu.”"),
                ("Kepada pemuda yang ingin berjihad, beliau bertanya tentang orang tuanya,", "lalu bersabda: “Pada keduanya, berjihadlah.”")],
         words=[("أُمُّكَ", "ibumu"), ("ثُمَّ", "kemudian"), ("أَبُوكَ", "ayahmu"),
                ("بِرّ", "bakti"), ("الْوَالِدَيْنِ", "kedua orang tua")],
         tips=["Telepon atau kunjungi ibu hari ini", "Bantu pekerjaannya tanpa diminta",
               "Bicara dengan lembut, jangan berkata “ah”", "Dahulukan kebutuhan orang tua",
               "Doakan: rabbirhamhumaa kamaa rabbayaanii shaghiiraa", "Jika telah tiada, doakan dan sambung kerabatnya"],
         msg=("Tiga kali disebut", "karena tiga kali lipat pengorbanannya"),
         dalil="Allah Ta'ala berfirman: “Dan Kami perintahkan kepada manusia agar berbuat baik kepada kedua orang tuanya. Ibunya telah mengandungnya dalam keadaan lemah yang bertambah-tambah, dan menyapihnya dalam dua tahun. Bersyukurlah kepada-Ku dan kepada kedua orang tuamu.”",
         src="QS. LUQMAN: 14", says="", dsize=36,
         virt=[("Ridha Allah ada pada ridha orang tua, dan murka Allah ada pada murka orang tua.", "HR. TIRMIDZI NO. 1899"),
               ("Celaka, celaka, celaka orang yang mendapati kedua orang tuanya di masa tua, salah satu atau keduanya, namun tidak masuk surga.", "HR. MUSLIM NO. 2551")],
         when=[("SETIAP HARI", "Sapa dan doakan ibu"),
               ("SAAT BERBEDA PENDAPAT", "Tetap lembut dan hormat"),
               ("SETELAH WAFAT", "Doa, sedekah, sambung kerabatnya")],
         points=["Ibu disebut tiga kali sebelum ayah.",
                 "Bakti kepada orang tua adalah jihad.",
                 "Ridha Allah ada pada ridha orang tua."],
         reflect="Kapan terakhir aku membuat ibuku tersenyum?",
         panel=(250, 244, 240, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
STONES = [(W / 2, 1600, 250, 92, (226, 128, 146), "IBU"), (W / 2 + 10, 1440, 220, 84, (236, 150, 164), "IBU"),
          (W / 2 - 6, 1296, 190, 76, (244, 172, 184), "IBU"), (W / 2 + 4, 1170, 150, 66, (120, 160, 210), "AYAH")]


def felt(rx, ry, col, seed, label):
    w, h = int(rx * 2 + 30), int(ry * 2 + 30)
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    d.ellipse((15, 15, w - 15, h - 15), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2.5))
    n = value_noise(w, h, 6, 3, seed)
    fib = value_noise(w, h, 2, 1, seed + 1)
    base = np.array(col, np.float32)[None, None] * (0.86 + 0.14 * n + 0.08 * fib)[..., None]
    yy = np.linspace(-1, 1, h)[:, None]
    base *= (1.06 - 0.16 * (yy + 1) / 2)[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA"); im.putalpha(m)
    d = ImageDraw.Draw(im)
    for a in np.arange(0, 2 * math.pi, 0.16):
        x0 = w / 2 + (rx - 12) * math.cos(a); y0 = h / 2 + (ry - 12) * math.sin(a)
        x1 = w / 2 + (rx - 12) * math.cos(a + 0.08); y1 = h / 2 + (ry - 12) * math.sin(a + 0.08)
        d.line([(x0, y0), (x1, y1)], fill=(255, 250, 246, 220), width=3)
    d.text((w / 2, h / 2), label, font=font("sans", int(ry * 0.6), 800), fill=(255, 250, 246, 235), anchor="mm")
    sh = Image.new("RGBA", (w + 20, h + 30), (0, 0, 0, 0))
    s = Image.new("RGBA", (w, h), (60, 30, 30, 0)); s.putalpha(m.point(lambda v: v // 3))
    sh.alpha_composite(s.filter(ImageFilter.GaussianBlur(6)), (8, 18)); sh.alpha_composite(im, (0, 0))
    return sh


def heart(col, s):
    im = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((s * 0.2, s * 0.3, s * 1.05, s * 1.15), fill=col); d.ellipse((s * 0.95, s * 0.3, s * 1.8, s * 1.15), fill=col)
    d.polygon([(s * 0.24, s * 0.9), (s * 1.76, s * 0.9), (s, s * 1.8)], fill=col)
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 3, 1, 3521)
    yy = (np.arange(H) % 6 < 3)[:, None] * 0.02 + (np.arange(W) % 6 < 3)[None, :] * 0.02
    _c["bg"] = Image.fromarray(np.clip(np.array([240, 230, 220], np.float32)[None, None] * (0.95 + 0.05 * n + yy)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    _c["st"] = [felt(rx, ry, col, 3522 + i, lab) for i, (x, y, rx, ry, col, lab) in enumerate(STONES)]
    _c["hearts"] = [heart(c, 34) for c in ((236, 120, 140), (250, 190, 200), (220, 90, 110))]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 70 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    d.ellipse((W / 2 - 330, 1660, W / 2 + 330, 1720), fill=(220, 206, 196))
    cyc = 0.8 if cov else (tt / 36.0) % 1
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    for i, (x, y, rx, ry, col, lab) in enumerate(STONES):
        u = clamp((cyc - 0.05 - i * 0.14) / 0.1)
        if u <= 0: continue
        yy = y - (1 - back_out(u)) * 260
        wob = 2 * math.sin(tt * 1.3 + i) if u >= 1 else 0
        paste(c, A["st"][i], x + wob, yy, fade * min(1, u * 2), 1)
    # hati flanel melayang setelah tumpukan selesai
    hh = clamp((cyc - 0.65) / 0.1) * fade
    if hh > 0:
        for k in range(6):
            u = ((tt * 0.08 + k / 6) % 1)
            x = W / 2 + (-300 if k % 2 else 300) + 40 * math.sin(tt * 0.8 + k)
            y = 1500 - u * 560
            paste(c, A["hearts"][k % 3], x, y, hh * math.sin(u * math.pi), 0.7 + 0.3 * (k % 2))
    lab = ["ibumu", "kemudian ibumu", "kemudian ibumu", "kemudian ayahmu"]
    k = min(3, int(max(0, cyc - 0.05) / 0.14))
    if cyc < 0.65:
        d.text((W / 2, 990), lab[k], font=font("hand", 54), fill=ACC, anchor="mm")
    else:
        d.text((W / 2, 990), "birrul waalidain", font=font("hand", 54), fill=ACC + (int(255 * fade),), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3520, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("thump", "pop"))


CAPTION = make_caption2(E, "🤍", PH,
    "Ibumu, kemudian ibumu, kemudian ibumu, kemudian ayahmu.",
    "Seorang lelaki bertanya siapa yang paling berhak diperlakukan dengan baik. Rasulullah shallallahu ‘alaihi wa sallam menjawab: \"Ibumu, kemudian ibumu, kemudian ibumu, kemudian ayahmu.\" (HR. Bukhari no. 5971)",
    "#birrulwalidain #ibu #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 352, "Berbakti", "kepada Ibu", "ummuka, tsumma ummuka", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
