"""356 · Persaudaraan tanpa hasad — “Laa tahaasaduu, wa laa tabaaghadhuu, wa laa tadaabaruu, wa kuunuu ‘ibaadallaahi ikhwaanaa” (HR. Bukhari no. 6065; Muslim no. 2563). Rasulullah mempersaudarakan Muhajirin dan Anshar, seperti Abdurrahman bin ‘Auf dengan Sa‘d bin Ar-Rabi‘ (HR. Bukhari no. 2049).
Gaya: alat tenun songket — benang lungsin tegak berwarna-warni terpasang di bingkai kayu; teropong (shuttle) bergerak kiri-kanan menenun benang pakan baris demi baris, perlahan muncul motif belah ketupat dan bunga bertabur benang emas: benang berbeda warna, terjalin menjadi satu kain yang kuat. Tanpa sosok manusia."""
from rich3 import *

NAME = "356_ibaadallaahi_ikhwaanaa"
INK = (60, 30, 40); ACC = (200, 150, 50); BG = (246, 236, 224)
PH = [("وَكُونُوا عِبَادَ اللَّهِ إِخْوَانًا", "Wa kuunuu ‘ibaadallaahi ikhwaanaa", "Dan jadilah kalian hamba-hamba Allah yang bersaudara", 104)]
REPS = 13
E = dict(no=356, title="Bersaudara Tanpa Hasad", sub="Benang berbeda, satu kain yang kuat",
         story=[("Setibanya di Madinah, Rasulullah shallallahu ‘alaihi wa sallam", "mempersaudarakan kaum Muhajirin dengan kaum Anshar."),
                ("Sa‘d bin Ar-Rabi‘ menawarkan separuh hartanya kepada Abdurrahman bin ‘Auf.", "Abdurrahman berterima kasih dan meminta ditunjukkan pasar."),
                ("Beliau berpesan: jangan saling hasad, jangan saling benci,", "jangan saling membelakangi; jadilah hamba Allah yang bersaudara.")],
         words=[("تَحَاسَدُوا", "saling hasad"), ("تَبَاغَضُوا", "saling membenci"), ("تَدَابَرُوا", "saling membelakangi"),
                ("عِبَادَ اللَّهِ", "hamba-hamba Allah"), ("إِخْوَانًا", "bersaudara")],
         tips=["Ikut bahagia atas nikmat saudara", "Doakan keberkahan untuk yang kau iri",
               "Jangan memutus sapaan lebih dari tiga hari", "Berikan hadiah agar saling mencintai",
               "Bantu saudara tanpa diminta", "Cintai untuk saudaramu apa yang kau cintai untuk dirimu"],
         msg=("Benang yang berbeda", "terjalin menjadi kain yang indah"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya orang-orang mukmin itu bersaudara, karena itu damaikanlah antara kedua saudara kalian, dan bertakwalah kepada Allah agar kalian mendapat rahmat.”",
         src="QS. AL-HUJURAT: 10", says="", dsize=40,
         virt=[("Tidak sempurna iman salah seorang dari kalian hingga ia mencintai untuk saudaranya apa yang ia cintai untuk dirinya sendiri.", "HR. BUKHARI NO. 13"),
               ("Perumpamaan orang-orang mukmin dalam saling mencintai dan menyayangi seperti satu tubuh.", "HR. MUSLIM NO. 2586")],
         when=[("SAAT SAUDARA BERHASIL", "Ucapkan baarakallaah"),
               ("SAAT BERSELISIH", "Damaikan dan maafkan"),
               ("SETIAP HARI", "Doakan saudara diam-diam")],
         points=["Hasad merusak persaudaraan.",
                 "Rasulullah mempersaudarakan Muhajirin dan Anshar.",
                 "Mukmin seperti satu tubuh."],
         reflect="Nikmat siapa yang membuatku iri, dan sudahkah aku mendoakan keberkahannya?",
         panel=(250, 244, 236, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
FX0, FX1, FY0, FY1 = 140, 940, 1000, 1660
NW = 40
ROW = 18
NR = (FY1 - FY0 - 40) // ROW
WARP = [(170, 40, 60), (40, 70, 120), (30, 110, 80), (220, 160, 50)]


def motif(r, c):
    cx = (c % 10) - 4.5; cy = (r % 12) - 5.5
    m = abs(cx) / 4.5 + abs(cy) / 5.5
    if m < 0.35: return 3
    if 0.7 < m < 0.95: return 2
    if (r + c) % 7 == 0: return 1
    return 0


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 3, 3561)
    _c["bg"] = Image.fromarray(np.clip(np.array([238, 226, 210], np.float32)[None, None] * (0.95 + 0.05 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 120 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # bingkai kayu
    d.rectangle((FX0 - 40, FY0 - 50, FX1 + 40, FY0 - 20), fill=(130, 84, 46), outline=(70, 40, 20), width=3)
    d.rectangle((FX0 - 40, FY1, FX1 + 40, FY1 + 30), fill=(130, 84, 46), outline=(70, 40, 20), width=3)
    for x in (FX0 - 40, FX1 + 10):
        d.rectangle((x, FY0 - 50, x + 30, FY1 + 30), fill=(150, 98, 56), outline=(70, 40, 20), width=3)
    sw = (FX1 - FX0) / NW
    per = 160.0
    prog_rows = NR * clamp((tt % per) / (per * 0.85)) if not cov else NR * 0.75
    done = int(prog_rows); frac = prog_rows - done
    # benang lungsin
    for i in range(NW):
        x = FX0 + (i + 0.5) * sw
        col = WARP[i % 4]
        d.line([(x, FY0 - 20), (x, FY1)], fill=col, width=int(sw * 0.55))
    # benang pakan dari bawah ke atas
    for r in range(done + 1):
        y = FY1 - 20 - (r + 1) * ROW
        if y < FY0: break
        lim = NW if r < done else int(NW * frac)
        for i in range(lim):
            m = motif(r, i)
            col = [(110, 30, 50), (170, 60, 80), (40, 90, 130), (236, 190, 70)][m]
            over = (i + r) % 2 == 0 or m >= 2
            x = FX0 + i * sw
            if over:
                d.rectangle((x, y, x + sw, y + ROW - 2), fill=col)
                if m == 3: d.line([(x + 2, y + 3), (x + sw - 2, y + 3)], fill=(255, 236, 160), width=2)
            else:
                d.rectangle((x, y + 3, x + sw, y + ROW - 5), fill=tuple(int(v * 0.7) for v in col))
    # teropong (shuttle)
    if done < NR:
        y = FY1 - 20 - (done + 1) * ROW + ROW / 2
        dirn = 1 if done % 2 == 0 else -1
        sx = FX0 + (NW * frac * sw if dirn > 0 else NW * frac * sw)
        d.polygon([(sx - 60, y), (sx - 30, y - 16), (sx + 30, y - 16), (sx + 60, y), (sx + 30, y + 16), (sx - 30, y + 16)], fill=(190, 140, 80), outline=(80, 50, 20))
        d.ellipse((sx - 10, y - 8, sx + 10, y + 8), fill=(236, 190, 70))
    d.text((W / 2, 1715), "berbeda warna, satu kain", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3560, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("tick", "paper"))


CAPTION = make_caption2(E, "🧵", PH,
    "Dan jadilah kalian hamba-hamba Allah yang bersaudara.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Janganlah kalian saling hasad, saling membenci, dan saling membelakangi. Jadilah kalian hamba-hamba Allah yang bersaudara.\" (HR. Bukhari no. 6065)",
    "#ukhuwah #persaudaraan #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 356, "Bersaudara", "Tanpa Hasad", "wa kuunuu ‘ibaadallaahi ikhwaanaa", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
