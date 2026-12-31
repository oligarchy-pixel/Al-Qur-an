"""359 · Tangan di atas — “Al-yadul ‘ulyaa khairun minal yadis suflaa” (HR. Bukhari no. 1429; Muslim no. 1033). Hakim bin Hizam meminta kepada Rasulullah berulang kali dan selalu diberi, lalu beliau menasihatinya; sejak itu Hakim tidak pernah meminta kepada siapa pun hingga wafat (HR. Bukhari no. 1472).
Gaya: claymation plastisin — mangkuk-mangkuk tanah liat berwarna cerah tersusun bertingkat seperti air mancur; butir-butir kurma dan gandum plastisin dituang dari mangkuk paling atas, memenuhi mangkuk di bawahnya, lalu mangkuk yang penuh itu ikut menuang ke bawah: yang menerima menjadi pemberi. Tekstur sidik jari dan bayangan lembut. Tanpa sosok manusia."""
from rich3 import *

NAME = "359_al_yadul_ulyaa"
INK = (70, 46, 40); ACC = (220, 110, 60); BG = (250, 238, 220)
PH = [("الْيَدُ الْعُلْيَا خَيْرٌ مِنَ الْيَدِ السُّفْلَى", "Al-yadul ‘ulyaa khairun minal yadis suflaa", "Tangan di atas lebih baik daripada tangan di bawah", 96)]
REPS = 11
E = dict(no=359, title="Tangan di Atas", sub="Yang menerima, kelak menjadi pemberi",
         story=[("Hakim bin Hizam meminta kepada Rasulullah shallallahu ‘alaihi wa sallam, beliau memberinya.", "Ia meminta lagi dan lagi, dan beliau tetap memberi."),
                ("Lalu beliau bersabda: “Harta ini hijau dan manis. Siapa mengambilnya dengan jiwa lapang, diberkahi.", "Tangan di atas lebih baik daripada tangan di bawah.”"),
                ("Hakim berjanji tidak akan meminta kepada siapa pun lagi,", "dan ia memegang janji itu sampai wafatnya.")],
         words=[("الْيَدُ", "tangan"), ("الْعُلْيَا", "yang di atas (memberi)"), ("خَيْرٌ", "lebih baik"),
                ("السُّفْلَى", "yang di bawah (meminta)"), ("ابْدَأْ", "mulailah")],
         tips=["Biasakan memberi walau sedikit", "Mulai dari keluarga yang ditanggung",
               "Bekerja agar tidak bergantung pada orang", "Jaga kehormatan diri dari meminta-minta",
               "Ajari anak berbagi sejak kecil", "Terima pemberian tanpa meminta-minta"],
         msg=("Yang diberi, kelak memberi", "berkah mengalir ke bawah"),
         dalil="Allah Ta'ala berfirman: “Orang yang tidak tahu menyangka mereka orang kaya karena memelihara diri dari meminta-minta. Engkau mengenal mereka dari tanda-tandanya; mereka tidak meminta kepada orang lain secara mendesak.”",
         src="QS. AL-BAQARAH: 273", says="", dsize=38,
         virt=[("Seseorang mengambil talinya lalu membawa seikat kayu bakar di punggungnya dan menjualnya, lebih baik baginya daripada meminta-minta kepada orang.", "HR. BUKHARI NO. 1471"),
               ("Tangan di atas lebih baik daripada tangan di bawah. Mulailah dari orang yang engkau tanggung.", "HR. BUKHARI NO. 1427")],
         when=[("SETIAP HARI", "Sisihkan untuk sedekah"),
               ("SAAT MENERIMA", "Syukuri, lalu teruskan"),
               ("SAAT BUTUH", "Berusaha dulu, jaga kehormatan")],
         points=["Memberi lebih mulia daripada meminta.",
                 "Mulai sedekah dari keluarga sendiri.",
                 "Menjaga diri dari meminta-minta adalah kehormatan."],
         reflect="Dalam hal apa aku bisa menjadi tangan di atas hari ini?",
         panel=(252, 244, 232, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
BOWLS = [(W / 2, 1010, 120, (230, 110, 70)), (W / 2 - 220, 1230, 120, (90, 170, 150)), (W / 2 + 220, 1230, 120, (240, 190, 80)),
         (W / 2 - 360, 1460, 110, (150, 120, 200)), (W / 2, 1460, 110, (236, 130, 150)), (W / 2 + 360, 1460, 110, (110, 160, 220))]
LINKS = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5)]
LEVEL = [0, 1, 1, 2, 2, 2]


def clay_tex(w, h, col, seed):
    n = value_noise(w, h, 3, 2, seed); f = value_noise(w, h, 1, 1, seed + 7)
    yy, xx = np.mgrid[0:n.shape[0], 0:n.shape[1]]
    rings = 0.03 * np.sin(np.hypot(yy - n.shape[0] / 2, xx - n.shape[1] / 2) / 2.2 + n * 6)
    a = np.array(col, np.float32)[None, None] * (0.9 + 0.12 * n + 0.04 * f + rings)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def bowl_img(r, col, seed):
    w, h = int(r * 2 + 40), int(r * 1.3 + 40)
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    d.chord((20, -r * 0.55 + 20, w - 20, r * 1.25 + 20), 0, 180, fill=255)
    d.ellipse((20, 20 - 2, w - 20, 20 + r * 0.5), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.5))
    im = clay_tex(w, h, col, seed); im.putalpha(m)
    d = ImageDraw.Draw(im)
    d.ellipse((30, 26, w - 30, 14 + r * 0.5), fill=tuple(int(v * 0.6) for v in col))
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
    hd.ellipse((w * 0.2, h * 0.45, w * 0.45, h * 0.62), fill=(255, 255, 255, 70))
    im.alpha_composite(hl.filter(ImageFilter.GaussianBlur(8)))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 2, 3591)
    _c["bg"] = Image.fromarray(np.clip(np.stack([244 + 6 * n, 228 + 8 * n, 206 + 8 * n], -1), 0, 255).astype(np.uint8)).convert("RGBA")
    _c["b"] = [bowl_img(r, col, 3592 + i) for i, (x, y, r, col) in enumerate(BOWLS)]
    rng = np.random.default_rng(3599)
    _c["seeds"] = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.integers(2)) for _ in range(160)]
    return _c


def grain(d, x, y, kind, s=1.0):
    if kind == 0:
        d.ellipse((x - 9 * s, y - 14 * s, x + 9 * s, y + 14 * s), fill=(120, 60, 40), outline=(80, 36, 24))
        d.line([(x - 2 * s, y - 8 * s), (x - 2 * s, y + 6 * s)], fill=(160, 90, 60), width=2)
    else:
        d.ellipse((x - 7 * s, y - 9 * s, x + 7 * s, y + 9 * s), fill=(236, 200, 120), outline=(180, 140, 70))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.85 if cov else (tt / 36.0) % 1
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    fills = [1.0, 0, 0, 0, 0, 0]
    fills[1] = fills[2] = ease(clamp((cyc - 0.1) / 0.25))
    for k in (3, 4, 5): fills[k] = ease(clamp((cyc - 0.4) / 0.3))
    fills = [f * fade if i else f for i, f in enumerate(fills)]
    d = ImageDraw.Draw(c)
    # bayangan
    for (x, y, r, col) in BOWLS:
        d.ellipse((x - r * 0.9, y + r * 0.55, x + r * 0.9, y + r * 0.75), fill=(220, 200, 176))
    # aliran butir
    for (a, b) in LINKS:
        start = 0.08 if LEVEL[a] == 0 else 0.38
        end = 0.4 if LEVEL[a] == 0 else 0.72
        if not (start < cyc < end): continue
        x0, y0 = BOWLS[a][0] + (60 if BOWLS[b][0] > BOWLS[a][0] else -60), BOWLS[a][1] + 10
        x1, y1 = BOWLS[b][0], BOWLS[b][1] - 10
        for k in range(10):
            u = ((tt * 0.8 + k * 0.1) % 1)
            gx = x0 + (x1 - x0) * u; gy = y0 + (y1 - y0) * u - 120 * math.sin(math.pi * u) * 0.6 + 80 * u * u
            grain(d, gx, gy, k % 2, 0.9)
    for i, (x, y, r, col) in enumerate(BOWLS):
        tilt = 0
        if LEVEL[i] == 0 and 0.08 < cyc < 0.4: tilt = 6 * math.sin(tt * 1.5)
        if LEVEL[i] == 1 and 0.38 < cyc < 0.72: tilt = 6 * math.sin(tt * 1.5 + i)
        im = A["b"][i].rotate(tilt, resample=Image.BICUBIC, expand=True)
        paste(c, im, x, y + r * 0.2, 1)
        f = fills[i]
        if f > 0:
            for k, (sx, sy, kind) in enumerate(A["seeds"][:int(28 * f)]):
                gx = x + sx * r * 0.7 * (0.6 + 0.4 * sy); gy = y - 6 - sy * 30 * f + 10
                grain(d, gx, gy, kind, 0.9)
    lab = "memberi" if cyc < 0.4 else ("yang menerima, ikut memberi" if cyc < 0.94 else "")
    d.text((W / 2, 1690), lab, font=font("hand", 46), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3590, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("bead", "pop"))


CAPTION = make_caption2(E, "🤲", PH,
    "Tangan di atas lebih baik daripada tangan di bawah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Tangan di atas lebih baik daripada tangan di bawah.\" (HR. Bukhari no. 1429; Muslim no. 1033)",
    "#sedekah #tangandiatas #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 359, "Tangan", "di Atas", "al-yadul ‘ulyaa", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
