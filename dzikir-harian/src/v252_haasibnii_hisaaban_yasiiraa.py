"""252 · Doa Rasulullah shallallahu ‘alaihi wa sallam dalam shalat: “Allaahumma haasibnii hisaaban yasiiraa” (HR. Ahmad no. 24215 — dari ‘Aisyah).
Gaya: buku besar (ledger) bergaris hijau pucat di atas meja kayu gelap — baris-baris catatan tertulis, lalu satu per satu diselimuti cahaya lembut dan cap emas “dimaafkan”; hisab yang mudah adalah catatan dilihat lalu dimaafkan."""
from rich3 import *

NAME = "252_haasibnii_hisaaban_yasiiraa"
INK = (244, 234, 214); ACC = (226, 180, 92); BG = (44, 30, 24)
PH = [("اللَّهُمَّ حَاسِبْنِي حِسَابًا يَسِيرًا", "Allaahumma haasibnii hisaaban yasiiraa", "Ya Allah, hisablah aku dengan hisab yang mudah", 104)]
REPS = 11
E = dict(no=252, title="Hisab yang Mudah", sub="Doa Rasulullah dalam sebagian shalatnya",
         story=[("‘Aisyah mendengar Rasulullah shallallahu ‘alaihi wa sallam", "berdoa dalam shalatnya: “Hisablah aku dengan hisab yang mudah.”"),
                ("Setelah selesai, ‘Aisyah bertanya:", "“Wahai Rasulullah, apakah hisab yang mudah itu?”"),
                ("Beliau menjawab: “Allah melihat catatannya,", "lalu memaafkannya.”")],
         words=[("حَاسِبْنِي", "hisablah aku"), ("حِسَابًا", "perhitungan"), ("يَسِيرًا", "yang mudah"),
                ("اللَّهُمَّ", "Ya Allah"), ("نُوقِشَ", "diperiksa dengan detail (dalam hadits lain)")],
         tips=["Hisablah dirimu sebelum dihisab", "Perbanyak amal yang tersembunyi",
               "Mudahkan urusan orang, Allah mudahkan urusanmu", "Tutup aib saudaramu",
               "Catat dan perbaiki kesalahan harian", "Maafkan orang lain agar dimaafkan",
               "Berdoalah dengan penuh harap", "Jangan remehkan dosa kecil"],
         msg=("Bukan karena catatan kita bersih,", "tetapi karena maaf-Nya lebih luas"),
         dalil="Dari ‘Aisyah radhiyallahu ‘anha: Aku mendengar Nabi shallallahu ‘alaihi wa sallam berdoa dalam sebagian shalatnya: “Allaahumma haasibnii hisaaban yasiiraa.” Ketika beliau selesai, aku bertanya: “Wahai Nabi Allah, apakah hisab yang mudah itu?” Beliau menjawab: “Allah melihat kitab (catatan amal)nya lalu memaafkannya.”",
         src="HR. AHMAD NO. 24215", says="", dsize=38,
         virt=[("Adapun orang yang diberikan kitabnya dari sebelah kanannya, maka ia akan diperiksa dengan pemeriksaan yang mudah.", "QS. AL-INSYIQAQ: 7–8"),
               ("Barang siapa diperiksa (didebat) hisabnya, ia akan binasa.", "HR. AL-BUKHARI NO. 103 · MUSLIM NO. 2876")],
         when=[("DALAM SUJUD", "Saat paling dekat dengan Allah"),
               ("SEBELUM SALAM", "Sebagai doa penutup shalat"),
               ("SAAT MUHASABAH MALAM", "Mengevaluasi diri sebelum tidur")],
         points=["Hisab yang mudah: catatan diperlihatkan, lalu dimaafkan.",
                 "Diperiksa secara detail adalah kebinasaan, kecuali dengan rahmat-Nya.",
                 "Doa ini menumbuhkan semangat muhasabah setiap hari."],
         reflect="Jika catatan hari ini dibuka sekarang, baris mana yang paling ingin kumintakan maaf?",
         panel=(40, 28, 22, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
NL = 16
BX0, BY0, BX1, BY1 = 110, 820, W - 110, 1700
rng = np.random.default_rng(2521)
LW = [rng.uniform(0.45, 0.92) for _ in range(NL)]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 2522)
    wood = np.array(BG)[None, None] * (0.85 + 0.3 * n[..., None])
    yy = np.mgrid[0:H, 0:W][0]
    wood *= (0.95 + 0.05 * np.sin(yy / 9 + n * 6))[..., None]
    bg = Image.fromarray(np.clip(wood, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    sh = blur_shape((W, H), lambda m: m.rectangle((BX0 + 14, BY0 + 20, BX1 + 14, BY1 + 24), fill=255), 18, (0, 0, 0), 160)
    bg.alpha_composite(sh)
    d = ImageDraw.Draw(bg)
    d.rectangle((BX0, BY0, BX1, BY1), fill=(238, 240, 222))
    d.line([(W / 2, BY0), (W / 2, BY1)], fill=(190, 186, 160), width=4)
    lh = (BY1 - BY0 - 80) / NL
    for i in range(NL + 1):
        y = BY0 + 60 + i * lh
        d.line([(BX0 + 20, y), (BX1 - 20, y)], fill=(170, 206, 180), width=2)
    d.line([(BX0 + 90, BY0), (BX0 + 90, BY1)], fill=(220, 150, 140), width=2)
    d.line([(W / 2 + 70, BY0), (W / 2 + 70, BY1)], fill=(220, 150, 140), width=2)
    _c["bg"] = bg; _c["lh"] = lh
    st = Image.new("RGBA", (190, 70), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((4, 4, 186, 66), 10, outline=ACC + (255,), width=5)
    im = text_img("DIMAAFKAN", "sans", 26, ACC + (255,), weight=800); st.alpha_composite(im, ((190 - im.width) // 2, (70 - im.height) // 2))
    _c["stamp"] = st.rotate(-8, expand=True, resample=Image.BICUBIC)
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.6 if cov else prog(t, SEQ)
    lh = A["lh"]
    d = ImageDraw.Draw(c)
    # tulisan "catatan" sebagai goresan tinta (dua halaman, 8 baris per halaman)
    for i in range(NL):
        page = i // (NL // 2); row = i % (NL // 2)
        x0 = (BX0 + 110) if page == 0 else (W / 2 + 90)
        wmax = (W / 2 - 40) - x0 if page == 0 else (BX1 - 30) - x0
        y = BY0 + 60 + (row * 2 + 1) * lh - 10
        L = wmax * LW[i]
        pts = [(x0 + L * u, y + 4 * math.sin(u * 40 + i) * (0.6 + 0.4 * math.sin(u * 7))) for u in np.linspace(0, 1, 60)]
        d.line(pts, fill=(60, 60, 90), width=3)
        f = clamp(P * NL * 1.05 - i)
        if f > 0:
            hl = layer(); dh = ImageDraw.Draw(hl)
            dh.rectangle((x0 - 10, y - lh * 0.6, x0 - 10 + (L + 20) * ease(f), y + lh * 0.5), fill=(255, 226, 150, int(110 * ease(f))))
            c.alpha_composite(hl); d = ImageDraw.Draw(c)
            if f >= 1 and i % 4 == 3:
                paste(c, A["stamp"], x0 + L * 0.6, y - 6, 0.9); d = ImageDraw.Draw(c)
    # pena bulu
    if not cov and P < 1:
        i = min(NL - 1, int(P * NL * 1.05)); page = i // (NL // 2); row = i % (NL // 2)
        x0 = (BX0 + 110) if page == 0 else (W / 2 + 90)
        px = x0 + 200 * (P * NL * 1.05 - i); py = BY0 + 60 + (row * 2 + 1) * lh - 14
        paste(c, radial_glow(70, (255, 230, 160, 200), 1.6), px, py, 0.8)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2520, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.2), (185, 0.05)), ("paper", "pen"))


CAPTION = make_caption2(E, "📖", PH,
    "Ya Allah, hisablah aku dengan hisab yang mudah.",
    "Dari 'Aisyah radhiyallahu 'anha: Aku mendengar Nabi shallallahu 'alaihi wa sallam berdoa dalam sebagian shalatnya: \"Allaahumma haasibnii hisaaban yasiiraa.\" Aku bertanya: \"Wahai Nabi Allah, apakah hisab yang mudah itu?\" Beliau menjawab: \"Allah melihat kitab (catatan amal)nya lalu memaafkannya.\" (HR. Ahmad no. 24215)",
    "#hisab #hariakhir #doanabi #muhasabah #dzikirharian")


def cover(im):
    std_cover(im, BG, 252, "Hisab yang", "Mudah", "allaahumma haasibnii hisaaban yasiiraa", INK, ACC, 140, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
