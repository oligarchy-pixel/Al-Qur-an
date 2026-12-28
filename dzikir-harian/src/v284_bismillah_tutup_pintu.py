"""284 · Adab malam: menutup pintu, menutup wadah, mengikat kantong air, dan memadamkan lampu sambil menyebut “Bismillaah” (HR. Bukhari no. 3280, Muslim no. 2012).
Gaya: fasad apartemen di malam hari — jendela-jendela menyala hangat lalu padam satu per satu, pintu-pintu tertutup, bulan dan bintang muncul di langit yang menggelap."""
from rich3 import *

NAME = "284_bismillah_tutup_pintu"
INK = (240, 236, 222); ACC = (250, 200, 110); BG = (20, 26, 48)
PH = [("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah (saat menutup pintu)", 130),
      ("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah (saat menutup wadah makanan)", 130),
      ("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah (saat mengikat tempat air)", 130),
      ("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah (saat memadamkan lampu)", 130)]
REPS = 3
E = dict(no=284, title="Bismillah Sebelum Malam Tiba", sub="Empat adab menutup hari",
         story=[("Ketika malam mulai gelap, Nabi shallallahu ‘alaihi wa sallam berpesan:", "“Tahanlah anak-anak kalian (di dalam rumah).”"),
                ("“Karena setan-setan berkeliaran pada saat itu.”", "Lalu beliau mengajarkan beberapa adab sederhana."),
                ("Tutup pintu, tutup wadah, ikat tempat air, padamkan lampu,", "dan sebutlah nama Allah pada setiap perbuatan itu…")],
         words=[("بِسْمِ", "dengan nama"), ("اللهِ", "Allah"), ("أَغْلِقْ", "tutuplah (pintu)"),
                ("خَمِّرْ", "tutuplah (wadah)"), ("أَطْفِئْ", "padamkanlah")],
         tips=["Sebut nama Allah saat menutup pintu", "Tutup wadah makanan walau dengan sebatang kayu",
               "Matikan api dan lampu sebelum tidur", "Ajak anak masuk rumah saat maghrib",
               "Adab kecil adalah benteng yang besar", "Setan tidak membuka pintu yang tertutup dengan bismillah"],
         msg=("Lampu demi lampu dipadamkan", "rumah dijaga dengan nama Allah"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Tutuplah pintu dan sebutlah nama Allah, karena setan tidak membuka pintu yang tertutup. Padamkanlah lampu dan sebutlah nama Allah. Tutuplah wadah walau dengan sebatang kayu yang kau letakkan melintang dan sebutlah nama Allah. Ikatlah tempat airmu dan sebutlah nama Allah.”",
         src="HR. BUKHARI NO. 3280 · MUSLIM NO. 2012", says="", dsize=40,
         virt=[("Apabila malam mulai gelap, tahanlah anak-anak kalian, karena setan berkeliaran pada saat itu.", "HR. BUKHARI NO. 3280"),
               ("Sesungguhnya api ini adalah musuh bagi kalian, maka apabila kalian tidur, padamkanlah.", "HR. BUKHARI NO. 6294")],
         when=[("SAAT MAGHRIB", "Menahan anak-anak di dalam rumah"),
               ("SEBELUM TIDUR", "Menutup pintu, wadah, dan memadamkan api/lampu"),
               ("SETIAP MENUTUP SESUATU", "Membiasakan bismillah dalam setiap gerakan")],
         points=["Islam memadukan perlindungan ruhani (bismillah) dan tindakan nyata (menutup).",
                 "Adab ini juga menjaga dari bahaya kebakaran, serangga, dan kotoran.",
                 "Nama Allah menjadi kunci terbaik bagi rumah seorang muslim."],
         reflect="Sudahkah rumahku ditutup dengan bismillah malam ini?",
         panel=(24, 30, 54, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
COLS, ROWS = 5, 6
BX0, BY0, BW, BH = 150, 900, 780, 830
_c = {}


def assets():
    if _c: return _c
    rng = np.random.default_rng(2841)
    _c["order"] = rng.permutation(COLS * ROWS)
    _c["stars"] = [(rng.uniform(0, W), rng.uniform(800, 1250), rng.uniform(1, 3), rng.uniform(0, 6)) for _ in range(60)]
    _c["curt"] = [rng.integers(0, 3) for _ in range(COLS * ROWS)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.6 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    q = ease(P)
    top_c = tuple(int(a + (b - a) * q) for a, b in zip((70, 80, 130), (10, 14, 34)))
    bot_c = tuple(int(a + (b - a) * q) for a, b in zip((200, 130, 120), (30, 34, 70)))
    c = vgrad(W, H, [(0, top_c + (255,)), (1, bot_c + (255,))])
    d = ImageDraw.Draw(c)
    for (x, y, r, ph) in A["stars"]:
        a = int(255 * clamp(q * 1.4 - 0.2) * (0.6 + 0.4 * math.sin(tt * 2 + ph)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, a))
    paste(c, radial_glow(140, (255, 240, 200, 120), 1.6), 880, 960, q)
    d.ellipse((880 - 40, 960 - 40, 880 + 40, 960 + 40), fill=(250, 244, 220, int(255 * q)))
    # bangunan
    d.rectangle((BX0 - 40, BY0 - 60, BX0 + BW + 40, H), fill=(52, 50, 64))
    d.rectangle((BX0 - 60, BY0 - 80, BX0 + BW + 60, BY0 - 50), fill=(70, 66, 80))
    ww, wh = BW / COLS, (BH - 160) / ROWS
    off_n = q * COLS * ROWS * 0.96
    for idx in range(COLS * ROWS):
        i, j = idx % COLS, idx // COLS
        rank = list(A["order"]).index(idx)
        lit = rank >= off_n
        x0 = BX0 + i * ww + 22; y0 = BY0 + j * wh + 18
        x1 = x0 + ww - 44; y1 = y0 + wh - 36
        if lit:
            paste(c, radial_glow(90, (255, 200, 110, 60), 1.4), (x0 + x1) / 2, (y0 + y1) / 2, 1)
            d = ImageDraw.Draw(c)
            d.rectangle((x0, y0, x1, y1), fill=(255, 210, 130))
            cu = A["curt"][idx]
            if cu == 1: d.rectangle((x0, y0, x0 + (x1 - x0) * 0.35, y1), fill=(230, 150, 110))
            if cu == 2: d.rectangle((x0, y0, x1, y0 + (y1 - y0) * 0.3), fill=(220, 170, 120))
        else:
            d.rectangle((x0, y0, x1, y1), fill=(34, 38, 60))
        d.rectangle((x0, y0, x1, y1), outline=(90, 86, 100), width=4)
        d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(90, 86, 100), width=3)
    # pintu utama yang menutup
    dx, dy = W / 2, BY0 + BH - 150
    d.rectangle((dx - 90, dy, dx + 90, dy + 190), fill=(255, 210, 130) if q < 0.3 else (40, 30, 30))
    close = clamp(q / 0.3)
    d.rectangle((dx - 90, dy, dx - 90 + 180 * close, dy + 190), fill=(120, 74, 50))
    d.rectangle((dx - 100, dy - 10, dx + 100, dy), fill=(80, 72, 90))
    if close >= 1: d.ellipse((dx + 60, dy + 90, dx + 72, dy + 102), fill=(220, 180, 90))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2840, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("thump", "tick"))


CAPTION = make_caption2(E, "🌙", PH,
    "Dengan nama Allah: saat menutup pintu, menutup wadah, mengikat tempat air, dan memadamkan lampu.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Tutuplah pintu dan sebutlah nama Allah, karena setan tidak membuka pintu yang tertutup. Padamkanlah lampu dan sebutlah nama Allah. Tutuplah wadah walau dengan sebatang kayu dan sebutlah nama Allah. Ikatlah tempat airmu dan sebutlah nama Allah.\" (HR. Bukhari no. 3280, Muslim no. 2012)",
    "#adabmalam #bismillah #sunnahnabi #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 284, "Bismillah Sebelum", "Malam Tiba", "bismillaah", INK, ACC, 112, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
