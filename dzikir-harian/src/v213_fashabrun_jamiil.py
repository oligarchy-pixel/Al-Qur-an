"""213 · “Fashabrun jamiil, wallaahul musta‘aan ‘alaa maa tashifuun” — ucapan Nabi Ya‘qub ‘alaihissalam (QS. Yusuf: 18, 83).
Gaya: jam pasir besar bergaya kaca antik di malam gurun — pasir mengalir perlahan dan berubah menjadi butir cahaya di bagian bawah: sabar yang indah."""
from common import *
from rich2 import *

NAME = "213_fashabrun_jamiil"
INK = (244, 234, 214); ACC = (232, 178, 96); BG = (40, 28, 30)
PH = [("فَصَبْرٌ جَمِيلٌ", "Fashabrun jamiil", "Maka kesabaran yang baik itulah (yang terbaik bagiku)", 116),
      ("وَاللهُ الْمُسْتَعَانُ عَلَىٰ مَا تَصِفُونَ", "wallaahul musta‘aan ‘alaa maa tashifuun", "dan Allah sajalah tempat memohon pertolongan atas apa yang kalian ceritakan", 84)]
REPS = 5
E = dict(no=213, title="Sabar yang Indah", sub="Ucapan Nabi Ya‘qub saat kehilangan Yusuf",
         story=[("Saudara-saudara Yusuf pulang membawa baju berlumur darah palsu:", "“Yusuf dimakan serigala, Ayah.”"),
                ("Ya‘qub tahu mereka berdusta, hatinya hancur,", "namun lisannya tetap terjaga…"),
                ("“Fashabrun jamiil.” Puluhan tahun ia menanti,", "hingga Allah mempertemukannya kembali dengan Yusuf")],
         words=[("صَبْرٌ", "kesabaran"), ("جَمِيلٌ", "yang indah"), ("الْمُسْتَعَانُ", "tempat memohon pertolongan"),
                ("تَصِفُونَ", "kalian ceritakan")],
         tips=["Sabar yang indah: tanpa keluh kesah kepada manusia", "Mengadu hanya kepada Allah, bukan kepada makhluk",
               "Waktu terus berjalan; Allah tidak pernah lupa", "Yang kucari bukan hilangnya ujian, tetapi pertolongan-Nya",
               "Setiap butir sabar akan menjadi cahaya"],
         msg=("Sabar yang indah adalah sabar", "tanpa keluhan kepada sesama"),
         dalil="Allah Ta’ala berfirman: “Dan mereka datang membawa bajunya (yang berlumuran) darah palsu. Ya‘qub berkata: ‘Sebenarnya hanya dirimu sendirilah yang memandang baik urusan yang buruk itu; maka kesabaran yang baik itulah (kesabaranku). Dan Allah sajalah yang dimohon pertolongan-Nya terhadap apa yang kamu ceritakan.’”",
         src="QS. YUSUF: 18", says="", dsize=40,
         virt=[("Allah menyertai orang-orang yang sabar.", "QS. AL-BAQARAH: 153"),
               ("Orang yang sabar diberi pahala tanpa batas.", "QS. AZ-ZUMAR: 10")],
         when=[("SAAT KABAR BURUK", "Ketika mendengar berita yang menyakitkan"),
               ("SAAT DIFITNAH", "Ketika orang lain menyampaikan cerita yang tidak benar"),
               ("SAAT MENANTI", "Ketika doa terasa lama dikabulkan")],
         how="Ya‘qub mengulanginya lagi saat kehilangan putra keduanya (QS. Yusuf: 83)",
         points=["Sabar bukan diam tanpa rasa, tetapi menjaga lisan dan hati.",
                 "Mengadu kepada Allah tidak mengurangi kesabaran.",
                 "Pertolongan Allah datang pada waktu yang terbaik."],
         reflect="Kepada siapa aku paling sering mengeluhkan ujianku: kepada Allah atau kepada manusia?",
         panel=(34, 24, 26, 244), dot_y=660, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 4, [rlen(p[0], base=3.8) for p in PH] * REPS, 1.5, 2, 3, 3)
DUR = T["DUR"]
HX, HY, HW, HH = 540, 1280, 300, 640

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (30, 22, 30)), (0.6, (60, 36, 40)), (0.72, (110, 60, 50)), (1, (50, 30, 30))])
    d = ImageDraw.Draw(bg); rng = np.random.default_rng(213)
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(0, 1000); r = rng.uniform(0.6, 1.8)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 220, int(rng.uniform(60, 180))))
    d.polygon([(0, 1500)] + [(x, 1480 - 40 * math.sin(x / 180)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(80, 44, 38))
    d.polygon([(0, 1650)] + [(x, 1630 - 30 * math.sin(x / 120 + 2)) for x in range(0, W + 1, 20)] + [(W, H), (0, H)], fill=(60, 34, 30))
    _c["bg"] = bg
    # bingkai jam pasir
    fr = Image.new("RGBA", (HW + 160, HH + 120), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    ox, oy = 80, 60
    for y in (oy - 40, oy + HH):
        fd.rounded_rectangle((20, y, HW + 140, y + 40), 14, fill=(120, 76, 46))
        fd.rounded_rectangle((30, y + 6, HW + 130, y + 14), 4, fill=(160, 110, 70))
    for x in (34, HW + 112):
        fd.rounded_rectangle((x, oy, x + 14, oy + HH), 6, fill=(120, 76, 46))
    _c["frame"] = fr
    return _c


def glass_poly(top_frac):
    """Kontur jam pasir (setengah atas/bawah)."""
    x0 = HX - HW / 2
    left = []; right = []
    for k in range(41):
        u = k / 40; y = HY - HH / 2 + HH * u
        w = HW / 2 * (0.12 + 0.88 * abs(math.cos(u * math.pi)) ** 0.8)
        left.append((HX - w, y)); right.append((HX + w, y))
    return left, right


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.55 if cov else prog(t, SEQ)
    L, Rr = glass_poly(0)
    d = ImageDraw.Draw(c)
    top0, mid, bot = HY - HH / 2, HY, HY + HH / 2
    # pasir atas (berkurang)
    ht = (HH / 2 - 40) * (1 - P)
    if ht > 2:
        ys = mid - 20 - ht
        pts = [p for p in L if ys <= p[1] <= mid - 10] ; pts2 = [p for p in Rr if ys <= p[1] <= mid - 10]
        if len(pts) > 1:
            d.polygon(pts + pts2[::-1], fill=(220, 160, 90))
    # pasir bawah (bertambah) — berubah menjadi cahaya
    hb = (HH / 2 - 40) * P
    if hb > 2:
        ys = bot - 10 - hb
        pts = [p for p in L if ys <= p[1] <= bot - 6]; pts2 = [p for p in Rr if ys <= p[1] <= bot - 6]
        if len(pts) > 1:
            d.polygon(pts + pts2[::-1], fill=(236, 190, 110))
            pk = [(HX - 60, ys + 6), (HX, ys - 26), (HX + 60, ys + 6)]
            d.polygon(pk, fill=(236, 190, 110))
            paste(c, radial_glow(220, (255, 220, 150, 120), 2), HX, bot - hb / 2, 0.4 + 0.6 * P)
    # aliran pasir
    if 0 < P < 1 and not cov:
        for k in range(14):
            y = mid + ((t * 260 + k * 37) % (HH / 2 - hb - 10))
            d.ellipse((HX - 3, y - 3, HX + 3, y + 3), fill=(255, 220, 150))
        d.line([(HX, mid - 10), (HX, bot - hb - 10)], fill=(230, 176, 100), width=3)
    # kaca
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    gd.line(L, fill=(220, 236, 240, 200), width=5); gd.line(Rr, fill=(220, 236, 240, 200), width=5)
    gd.line([(p[0] + 26, p[1]) for p in L[4:16]], fill=(255, 255, 255, 90), width=8)
    c.alpha_composite(G)
    c.alpha_composite(A["frame"], (int(HX - HW / 2 - 80), int(HY - HH / 2 - 60)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (3000, 8000, 0.003), 2131)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 2132 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2150)
    return finish(x, s, SEQ, rv=(2.0, 0.26))


CAPTION = make_caption2(E, "⏳", PH,
    "Maka kesabaran yang baik itulah (yang terbaik bagiku). Dan Allah sajalah tempat memohon pertolongan atas apa yang kalian ceritakan.",
    "Allah Ta'ala berfirman: \"Dan mereka datang membawa bajunya (yang berlumuran) darah palsu. Ya'qub berkata: 'Sebenarnya hanya dirimu sendirilah yang memandang baik urusan yang buruk itu; maka kesabaran yang baik itulah (kesabaranku). Dan Allah sajalah yang dimohon pertolongan-Nya terhadap apa yang kamu ceritakan.'\" (QS. Yusuf: 18)",
    "#sabar #shabrunjamil #nabiyaqub #kisahnabiyusuf #ujianhidup")


def cover(im):
    std_cover(im, BG, 213, "Sabar", "yang Indah", "fashabrun jamiil", INK, ACC, 140, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
