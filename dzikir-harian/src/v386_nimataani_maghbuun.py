"""386 · Dua nikmat yang banyak dilalaikan — “Ni‘mataani maghbuunun fiihimaa katsiirun minan naas: ash-shihhatu wal faraagh” (HR. Bukhari no. 6412).
Gaya: pantai senja minimalis — dua jam pasir besar berdiri di atas pasir pantai, berlabel “sehat” dan “waktu luang”; pasir di dalamnya terus mengalir; ombak datang dan pergi perlahan menghapus jejak di pasir; di setiap putaran, butir pasir yang jatuh berubah menjadi bintang kecil (amal) jika dimanfaatkan. Tanpa sosok manusia."""
from rich3 import *

NAME = "386_nimataani_maghbuun"
INK = (50, 40, 60); ACC = (220, 110, 80); BG = (250, 226, 200)
PH = [("نِعْمَتَانِ مَغْبُونٌ فِيهِمَا كَثِيرٌ مِنَ النَّاسِ", "Ni‘mataani maghbuunun fiihimaa katsiirun minan naas", "Dua nikmat yang banyak manusia tertipu padanya: sehat dan waktu luang", 74)]
REPS = 11
E = dict(no=386, title="Sehat & Waktu Luang", sub="Dua nikmat yang sering terlewat",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: ada dua nikmat", "yang banyak manusia tertipu padanya: sehat dan waktu luang."),
                ("Beliau berpesan: manfaatkan lima perkara sebelum lima perkara:", "muda sebelum tua, sehat sebelum sakit, kaya sebelum miskin,"),
                ("luang sebelum sibuk, dan hidup sebelum mati.", "")],
         words=[("نِعْمَتَانِ", "dua nikmat"), ("مَغْبُونٌ", "tertipu, rugi"), ("كَثِيرٌ", "banyak"),
                ("الصِّحَّةُ", "kesehatan"), ("الْفَرَاغُ", "waktu luang")],
         tips=["Isi waktu luang dengan dzikir", "Gunakan tubuh sehat untuk ibadah",
               "Kurangi waktu yang terbuang di layar", "Buat jadwal amal harian",
               "Jaga kesehatan sebagai amanah", "Segerakan kebaikan sebelum sibuk"],
         msg=("Pasir waktu terus mengalir", "isilah dengan amal"),
         dalil="Allah Ta'ala berfirman: “Demi masa. Sungguh, manusia berada dalam kerugian, kecuali orang-orang yang beriman dan mengerjakan kebajikan serta saling menasihati untuk kebenaran dan kesabaran.”",
         src="QS. AL-‘ASHR: 1–3", says="", dsize=38,
         virt=[("Manfaatkan lima perkara sebelum lima perkara: masa mudamu sebelum tuamu, sehatmu sebelum sakitmu, kayamu sebelum miskinmu, waktu luangmu sebelum sibukmu, dan hidupmu sebelum matimu.", "HR. AL-HAKIM NO. 7846"),
               ("Kedua kaki seorang hamba tidak akan bergeser pada hari kiamat hingga ditanya tentang umurnya, untuk apa ia habiskan.", "HR. TIRMIDZI NO. 2417")],
         when=[("SAAT SEHAT", "Perbanyak ibadah"),
               ("SAAT LUANG", "Isi dengan ilmu"),
               ("SETIAP HARI", "Muhasabah waktu")],
         points=["Sehat dan waktu luang adalah nikmat yang sering dilalaikan.",
                 "Setiap umur akan ditanya penggunaannya.",
                 "Manfaatkan sebelum datang penghalang."],
         reflect="Berapa jam waktu luangku hari ini, dan untuk apa kugunakan?",
         panel=(252, 236, 216, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GL = [(320, "sehat"), (760, "waktu luang")]
GY = 1250


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, 600, [(0, (250, 200, 170, 255)), (1, (250, 226, 200, 255))]), (0, 900))
    d = ImageDraw.Draw(c)
    d.ellipse((440, 1010, 640, 1210), fill=(252, 170, 110))
    d.rectangle((0, 1150, W, 1260), fill=(110, 150, 180))
    d.rectangle((0, 1260, W, H), fill=(236, 206, 160))
    _c["bg"] = c
    return _c


def hourglass(d, cx, cy, frac, tt):
    h, w = 200, 110
    # bingkai kayu
    d.rectangle((cx - w - 20, cy - h - 22, cx + w + 20, cy - h), fill=(130, 90, 60))
    d.rectangle((cx - w - 20, cy + h, cx + w + 20, cy + h + 22), fill=(130, 90, 60))
    for s in (-1, 1):
        d.rectangle((cx + s * (w + 10) - 6, cy - h, cx + s * (w + 10) + 6, cy + h), fill=(130, 90, 60))
    # kaca
    top = [(cx - w, cy - h), (cx + w, cy - h), (cx + 12, cy - 6), (cx - 12, cy - 6)]
    bot = [(cx - 12, cy + 6), (cx + 12, cy + 6), (cx + w, cy + h), (cx - w, cy + h)]
    d.polygon(top, fill=(235, 244, 250, 120), outline=(200, 210, 220))
    d.polygon(bot, fill=(235, 244, 250, 120), outline=(200, 210, 220))
    sand = (230, 180, 100)
    # pasir atas (berkurang)
    ht = (h - 10) * (1 - frac)
    if ht > 2:
        yt = cy - 6 - ht
        wt = 12 + (w - 12) * (ht / (h - 6))
        d.polygon([(cx - wt, yt), (cx + wt, yt), (cx + 12, cy - 6), (cx - 12, cy - 6)], fill=sand)
    # pasir bawah (bertambah, menggunung)
    hb = (h - 10) * frac
    if hb > 2:
        d.polygon([(cx - w, cy + h), (cx + w, cy + h), (cx + w * 0.9, cy + h - hb * 0.6), (cx, cy + h - hb), (cx - w * 0.9, cy + h - hb * 0.6)], fill=sand)
    if 0.01 < frac < 0.99:
        d.line([(cx, cy - 4), (cx, cy + h - hb)], fill=sand, width=3)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # ombak
    wv = 0.5 + 0.5 * math.sin(tt * 0.5)
    yw = 1262 + 70 * wv
    pts = [(x, yw + 8 * math.sin(x / 50 + tt)) for x in range(0, W + 20, 20)]
    d.polygon([(0, 1258)] + pts + [(W, 1258)], fill=(140, 180, 200, 200))
    d.line(pts, fill=(250, 250, 250), width=4)
    for k, (cx, lab) in enumerate(GL):
        per = 24.0 + k * 6
        frac = ((tt + k * 7) % per) / per
        hourglass(d, cx, GY + 120, frac, tt)
        d.rounded_rectangle((cx - 110, GY + 380, cx + 110, GY + 430), 20, fill=(255, 246, 232), outline=ACC, width=2)
        d.text((cx, GY + 405), lab, font=font("hand", 36), fill=ACC, anchor="mm")
        # bintang amal muncul di samping
        n = int(frac * 6)
        for j in range(n):
            sx = cx - 150 + (j % 2) * 300; sy = GY + 260 - (j // 2) * 80
            a = int(255 * (0.6 + 0.4 * math.sin(tt * 2 + j)))
            r = 12
            star = [(sx + (r if q % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + q * math.pi / 5), sy + (r if q % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + q * math.pi / 5)) for q in range(10)]
            d.polygon(star, fill=(255, 214, 90, a))
    d.text((W / 2, 1040), "isi setiap butir dengan amal", font=font("hand", 40), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3860, ((51.9, 0.4), (77.8, 0.3), (103.8, 0.15), (155.6, 0.05)), ("whoosh", "tick"))


CAPTION = make_caption2(E, "⏳", PH,
    "Dua nikmat yang banyak manusia tertipu padanya: sehat dan waktu luang.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Dua nikmat yang banyak manusia tertipu padanya: kesehatan dan waktu luang.\" (HR. Bukhari no. 6412)",
    "#waktu #sehat #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 386, "Sehat &", "Waktu Luang", "ash-shihhatu wal faraagh", INK, ACC, 140, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
