"""353 · Tutur kata Rasulullah — “Wal kalimatuth thayyibatu shadaqah” (HR. Bukhari no. 2989; Muslim no. 1009); “Jagalah diri dari neraka walau dengan separuh kurma; jika tidak ada, maka dengan kata-kata yang baik” (HR. Bukhari no. 6023). Anas melayani beliau sepuluh tahun dan tidak pernah sekali pun dikatakan “ah” (HR. Muslim no. 2309).
Gaya: cetak risograf dua tinta (merah muda fluoresen + biru teal) dengan sedikit pergeseran cetak dan butiran — gelembung-gelembung kata baik melayang naik, lalu masing-masing berubah menjadi benih yang jatuh dan tumbuh menjadi tanaman berbunga: kalimat yang baik seperti pohon yang baik. Tanpa sosok manusia."""
from rich3 import *

NAME = "353_al_kalimatuth_thayyibah"
INK = (40, 60, 90); ACC = (236, 80, 130); BG = (248, 244, 236)
PH = [("وَالْكَلِمَةُ الطَّيِّبَةُ صَدَقَةٌ", "Wal kalimatuth thayyibatu shadaqah", "Dan kata-kata yang baik adalah sedekah", 108)]
REPS = 14
E = dict(no=353, title="Kata yang Baik adalah Sedekah", sub="Sedekah yang tidak butuh harta",
         story=[("Anas bin Malik melayani Rasulullah shallallahu ‘alaihi wa sallam sepuluh tahun.", "Tidak sekali pun beliau berkata “ah” kepadanya."),
                ("Beliau tidak pernah bertanya “mengapa kau lakukan ini?”", "atau “mengapa tidak kau lakukan itu?”"),
                ("Beliau bersabda: jagalah diri dari neraka walau dengan separuh kurma,", "dan jika tidak punya, dengan kata-kata yang baik.")],
         words=[("الْكَلِمَةُ", "kata, ucapan"), ("الطَّيِّبَةُ", "yang baik"), ("صَدَقَةٌ", "sedekah"),
                ("شَجَرَةٍ", "pohon"), ("أُكُلَهَا", "buahnya")],
         tips=["Ucapkan terima kasih dan jazaakallaahu khairan", "Puji kebaikan orang dengan tulus",
               "Hibur yang sedang sedih", "Tegur dengan lembut, bukan dengan cela",
               "Sapa dengan salam dan senyum", "Jika tidak bisa berkata baik, diam"],
         msg=("Satu kata baik ditanam", "tumbuh menjadi pohon pahala"),
         dalil="Allah Ta'ala berfirman: “Tidakkah engkau perhatikan bagaimana Allah membuat perumpamaan kalimat yang baik seperti pohon yang baik, akarnya kuat dan cabangnya menjulang ke langit, memberikan buahnya setiap waktu dengan izin Rabbnya.”",
         src="QS. IBRAHIM: 24–25", says="", dsize=36,
         virt=[("Jagalah diri kalian dari neraka walau dengan separuh kurma. Jika tidak mendapatkannya, maka dengan kata-kata yang baik.", "HR. BUKHARI NO. 6023"),
               ("Dan katakanlah kepada hamba-hamba-Ku, hendaklah mereka mengucapkan perkataan yang lebih baik.", "QS. AL-ISRA: 53")],
         when=[("DI RUMAH", "Lembut kepada keluarga"),
               ("DI MEDIA SOSIAL", "Komentar yang menyejukkan"),
               ("SAAT MENEGUR", "Pilih kata terbaik")],
         points=["Kata yang baik bernilai sedekah.",
                 "Rasulullah tidak pernah berkata kasar kepada pelayannya.",
                 "Kalimat baik seperti pohon yang terus berbuah."],
         reflect="Kata baik apa yang bisa kuucapkan kepada seseorang hari ini?",
         panel=(252, 250, 244, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
PINK = np.array([255, 72, 150], np.float32); TEAL = np.array([0, 130, 160], np.float32)
WORDS = ["terima kasih", "jazaakallaahu khairan", "maaf ya", "baarakallaahu fiik", "kamu bisa!", "assalaamu ‘alaikum"]
SLOTS = [150, 330, 520, 700, 880, 1000]


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 2, 3531)
    _c["paper"] = (np.array([248, 244, 234], np.float32)[None, None] * (0.97 + 0.03 * n)[..., None])
    rng = np.random.default_rng(3532)
    _g = Image.fromarray((rng.uniform(0, 1, (H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))
    _c["grain"] = (0.78 + 0.22 * np.array(_g, np.float32) / 255).astype(np.float32)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 80 if cov else t
    mp = Image.new("L", (W, H), 0); mt = Image.new("L", (W, H), 0)
    dp = ImageDraw.Draw(mp); dt = ImageDraw.Draw(mt)
    # tanah
    dt.rectangle((0, 1640, W, H), fill=150)
    dp.rectangle((0, 1660, W, H), fill=60)
    labels = []
    for k, x in enumerate(SLOTS):
        per = 34.0
        u = ((tt + k * 5.7) % per) / per if not cov else (0.85 if k % 2 else 0.62)
        cyc_i = int((tt + k * 5.7) // per)
        word = WORDS[(k + cyc_i) % len(WORDS)]
        # fase 1: gelembung naik (0-0.35), fase 2: benih jatuh (0.35-0.5), fase 3: tumbuh (0.5-1)
        if u < 0.25:
            v = u / 0.25
            by = 1560 - v * 560
            bx = x + 30 * math.sin(tt * 0.8 + k)
            fw = font("hand", 34)
            tw = fw.getlength(word) + 40
            dt.rounded_rectangle((bx - tw / 2, by - 36, bx + tw / 2, by + 36), 36, fill=220)
            dt.polygon([(bx - 14, by + 30), (bx + 6, by + 30), (bx - 20, by + 60)], fill=220)
            labels.append((bx, by, word, v))
        elif u < 0.33:
            v = (u - 0.25) / 0.08
            sy = 1000 + ease_in(v) * 640
            dp.ellipse((x - 10, sy - 14, x + 10, sy + 14), fill=255)
            if v < 0.3:
                r = 40 + v * 200
                dp.ellipse((x - r, 1000 - r, x + r, 1000 + r), outline=int(255 * (1 - v / 0.3)), width=4)
        else:
            v = ease(clamp((u - 0.33) / 0.35))
            fade = 1 - clamp((u - 0.94) / 0.06)
            h = 360 * v
            dt.line([(x, 1640), (x + 10 * math.sin(tt * 0.5 + k), 1640 - h)], fill=int(255 * fade), width=8)
            for j in range(int(v * 4)):
                ly = 1640 - (j + 1) * h / 5
                s = 1 if j % 2 else -1
                dt.ellipse((x + s * 10 - (40 if s < 0 else 0), ly - 18, x + s * 10 + (40 if s > 0 else 0), ly + 18), fill=int(230 * fade))
            if v > 0.6:
                fr = 54 * clamp((v - 0.6) / 0.4)
                fx, fy = x + 10 * math.sin(tt * 0.5 + k), 1640 - h
                for p in range(6):
                    a = p * math.pi / 3 + tt * 0.2
                    px, py = fx + fr * 0.7 * math.cos(a), fy + fr * 0.7 * math.sin(a)
                    dp.ellipse((px - fr * 0.45, py - fr * 0.45, px + fr * 0.45, py + fr * 0.45), fill=int(240 * fade))
                dt.ellipse((fx - fr * 0.3, fy - fr * 0.3, fx + fr * 0.3, fy + fr * 0.3), fill=int(255 * fade))
    # komposisi risograf (multiply), dengan geser cetak
    P = A["paper"].copy()
    ap = np.array(mp, np.float32) / 255 * A["grain"]
    at = np.roll(np.array(mt, np.float32) / 255, (3, -4), (0, 1)) * A["grain"][::-1]
    P *= (1 - ap[..., None] * (1 - PINK / 255) * 0.95)
    P *= (1 - at[..., None] * (1 - TEAL / 255) * 0.9)
    c = Image.fromarray(np.clip(P, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    for bx, by, word, v in labels:
        a = int(255 * min(1, v * 5) * min(1, (1 - v) * 6))
        d.text((bx, by), word, font=font("hand", 34), fill=(255, 255, 255, a), anchor="mm")
    d.text((W / 2, 960), "kalimat yang baik  =  pohon yang baik", font=font("sans", 26, 800), fill=(0, 110, 140), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3530, ((73.4, 0.35), (110, 0.3), (146.8, 0.15), (220, 0.05)), ("pop", "sparkle"))


CAPTION = make_caption2(E, "🌸", PH,
    "Dan kata-kata yang baik adalah sedekah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Dan kata-kata yang baik adalah sedekah.\" (HR. Bukhari no. 2989; Muslim no. 1009)",
    "#katabaik #sedekah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 353, "Kata yang Baik", "adalah Sedekah", "wal kalimatuth thayyibatu shadaqah", INK, ACC, 116, 120)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
