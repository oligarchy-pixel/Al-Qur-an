"""258 · Doa Rasulullah shallallahu ‘alaihi wa sallam pada perang Ahzab: “Allaahumma munzilal kitaab, sarii‘al hisaab, ihzimil ahzaab, allaahummahzimhum wa zalzilhum” (HR. Al-Bukhari no. 2933, Muslim no. 1742).
Gaya: cetak kayu ala ukiyo-e — pusaran angin bergaris melengkung bergulung di atas padang pasir malam, parit panjang membelah tanah, tenda-tenda pasukan sekutu goyah dan tercerabut diterpa angin dingin."""
from rich3 import *

NAME = "258_munzilal_kitaab_ihzimil_ahzaab"
INK = (38, 34, 40); ACC = (178, 54, 44); BG = (238, 226, 200)
PH = [("اللَّهُمَّ مُنْزِلَ الْكِتَابِ سَرِيعَ الْحِسَابِ", "Allaahumma munzilal kitaab, sarii‘al hisaab", "Ya Allah, Yang menurunkan Kitab, Yang cepat hisab-Nya", 92),
      ("اهْزِمِ الْأَحْزَابَ", "ihzimil ahzaab", "kalahkanlah pasukan sekutu itu", 116),
      ("اللَّهُمَّ اهْزِمْهُمْ وَزَلْزِلْهُمْ", "allaahummahzimhum wa zalzilhum", "Ya Allah, kalahkanlah mereka dan guncangkanlah mereka", 100)]
REPS = 5
E = dict(no=258, title="Saat Semua Bersekutu Melawan", sub="Doa Rasulullah pada hari perang Ahzab",
         story=[("Madinah dikepung pasukan sekutu yang sangat besar.", "Kaum muslimin menggali parit, lapar, dan kedinginan…"),
                ("Di tengah ketakutan itu, Rasulullah shallallahu ‘alaihi wa sallam", "mengangkat tangan dan berdoa kepada Allah."),
                ("Allah mengirim angin dingin yang kencang di malam hari.", "Tenda-tenda tercabut, pasukan sekutu pun bubar.")],
         words=[("مُنْزِلَ", "Yang menurunkan"), ("سَرِيعَ الْحِسَابِ", "Yang cepat perhitungan-Nya"), ("اهْزِمْ", "kalahkanlah"),
                ("الْأَحْزَابَ", "golongan-golongan yang bersekutu"), ("زَلْزِلْهُمْ", "guncangkanlah mereka")],
         tips=["Usaha dulu, seperti menggali parit", "Berdoa saat merasa terkepung masalah",
               "Pertolongan Allah datang dari arah tak terduga", "Kesabaran adalah separuh kemenangan",
               "Jangan takut pada jumlah, takutlah pada dosa", "Tawasul dengan nama dan sifat Allah"],
         msg=("Angin pun tentara Allah;", "tak ada kepungan yang tak bisa Dia buyarkan"),
         dalil="Dari ‘Abdullah bin Abi Aufa radhiyallahu ‘anhu: Rasulullah shallallahu ‘alaihi wa sallam berdoa atas pasukan sekutu (Ahzab): “Allaahumma munzilal kitaab, sarii‘al hisaab, ihzimil ahzaab. Allaahummahzimhum wa zalzilhum.”",
         src="HR. AL-BUKHARI NO. 2933 · MUSLIM NO. 1742", says="", dsize=42,
         virt=[("Lalu Kami kirimkan kepada mereka angin topan dan tentara yang tidak dapat kamu melihatnya.", "QS. AL-AHZAB: 9"),
               ("Dan Allah menghalau orang-orang kafir itu dalam keadaan mereka penuh kejengkelan… dan Allah menghindarkan orang-orang mukmin dari peperangan.", "QS. AL-AHZAB: 25")],
         when=[("SAAT TERDESAK", "Menghadapi tekanan yang datang bertubi"),
               ("SAAT MEMBELA KEBENARAN", "Memohon pertolongan atas kezaliman"),
               ("SAAT UMAT DIZALIMI", "Mendoakan pertolongan bagi kaum muslimin")],
         points=["Doa dibuka dengan sifat Allah yang sesuai: penurun Kitab, cepat hisab.",
                 "Rasulullah berdoa setelah berikhtiar maksimal menggali parit.",
                 "Pertolongan Allah bisa berupa angin, rasa takut di hati musuh, atau perpecahan mereka."],
         reflect="“Kepungan” apa yang sedang kuhadapi — dan sudahkah aku menggali parit sambil mengangkat tangan?",
         panel=(242, 232, 210, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 0.9, 2, 3, 3)
DUR = T["DUR"]
TENTS = [(150, 1180, 1.0), (330, 1150, 0.85), (520, 1170, 0.95), (720, 1140, 0.8), (900, 1175, 1.0), (240, 1260, 1.15), (620, 1250, 1.1), (840, 1270, 1.2)]
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 3, 2581)
    arr = np.array(BG)[None, None] * (0.93 + 0.1 * n[..., None])
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 760, W, 1100), fill=(52, 60, 92))
    d.ellipse((800, 820, 900, 920), fill=(238, 226, 200))
    d.polygon([(0, 1100), (W, 1080), (W, H), (0, H)], fill=(206, 170, 120))
    for i in range(0, H - 1100, 26):
        d.line([(0, 1110 + i), (W, 1095 + i)], fill=(190, 152, 104), width=2)
    # parit
    d.polygon([(0, 1400), (W, 1370), (W, 1430), (0, 1462)], fill=(70, 52, 40))
    d.line([(0, 1400), (W, 1370)], fill=(40, 30, 24), width=4)
    # sisi Madinah (terlindungi): rumah atap datar & pohon kurma
    for i, (x, w_, h_) in enumerate(((120, 150, 120), (300, 120, 150), (470, 170, 110), (680, 130, 140), (880, 160, 120))):
        y = 1660
        d.rectangle((x - w_ / 2, y - h_, x + w_ / 2, y), fill=(224, 200, 160), outline=INK, width=3)
        d.rectangle((x - 14, y - 50, x + 14, y), fill=(120, 80, 50))
        d.rectangle((x + w_ / 4 - 12, y - h_ + 26, x + w_ / 4 + 12, y - h_ + 50), fill=(60, 50, 60))
    for x in (210, 590, 790, 1000):
        d.line([(x, 1680), (x + 10, 1500)], fill=(110, 76, 50), width=10)
    d.rectangle((0, 1660, W, 1700), fill=(196, 160, 112))
    _c["bg"] = bg
    return _c


def swirl(d, cx, cy, r, rot, col, w):
    pts = []
    for j in range(60):
        u = j / 59
        a = rot + u * math.tau * 1.4
        rr = r * (1 - u * 0.75)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.6))
    d.line(pts, fill=col, width=w, joint="curve")


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.75 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    wind = clamp((P - 0.15) / 0.6)
    d = ImageDraw.Draw(c)
    # garis angin & pusaran
    for k in range(7):
        y = 800 + k * 52
        off = (tt * (40 + 140 * wind) + k * 160) % (W + 600) - 300
        pts = [(off + u * 520, y + 18 * math.sin(u * 6 + k)) for u in np.linspace(0, 1, 30)]
        d.line(pts, fill=(238, 226, 200), width=4)
        if wind > 0.2:
            swirl(d, off + 540, y, 40 + 20 * wind, tt * 0.8 + k, (238, 226, 200), 4)
    # tenda: goyah lalu terbang
    for k, (x, y, s) in enumerate(TENTS):
        lift = clamp(wind * 1.6 - k * 0.09)
        sway = math.sin(tt * (2 + 4 * wind) + k) * (4 + 14 * wind) * (1 - lift)
        dx = lift ** 2 * 900; dy = -lift * 240 + math.sin(lift * 6) * 30
        ang = lift * 2.4 + math.radians(sway)
        if dx > W: continue
        w_, h_ = 80 * s, 70 * s
        pts = [(-w_, 0), (w_, 0), (0, -h_)]
        rp = [(x + dx + px * math.cos(ang) - py * math.sin(ang), y + dy + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
        d.polygon(rp, fill=(150, 52, 44) if k % 2 else (230, 214, 180), outline=INK)
        d.line([rp[2], ((rp[0][0] + rp[1][0]) / 2, (rp[0][1] + rp[1][1]) / 2)], fill=INK, width=2)
    for x in (210, 590, 790, 1000):
        for j in range(6):
            a = -math.pi / 2 + (j - 2.5) * 0.55 + 0.04 * math.sin(tt * 0.8 + x)
            d.line([(x + 10, 1500), (x + 10 + math.cos(a) * 70, 1500 + math.sin(a) * 40 + 30)], fill=(70, 110, 70), width=8)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2580, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("whoosh", "thump"), noise=(200, 900, 0.006))


CAPTION = make_caption2(E, "🌪️", PH,
    "Ya Allah, Yang menurunkan Kitab, Yang cepat hisab-Nya, kalahkanlah pasukan sekutu itu. Ya Allah, kalahkanlah mereka dan guncangkanlah mereka.",
    "Dari 'Abdullah bin Abi Aufa radhiyallahu 'anhu: Rasulullah shallallahu 'alaihi wa sallam berdoa atas pasukan sekutu (Ahzab): \"Allaahumma munzilal kitaab, sarii'al hisaab, ihzimil ahzaab. Allaahummahzimhum wa zalzilhum.\" (HR. Al-Bukhari no. 2933, Muslim no. 1742)",
    "#perangahzab #sirahnabi #doanabi #pertolonganallah #dzikirharian")


def cover(im):
    std_cover(im, BG, 258, "Saat Semua", "Bersekutu", "allaahumma munzilal kitaab", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
