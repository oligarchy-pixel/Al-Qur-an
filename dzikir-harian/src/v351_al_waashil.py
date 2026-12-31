"""351 · Silaturahim ala Rasulullah — “Laisal waashilu bil mukaafi', walaakinil waashilul ladzii idzaa qutha‘at rahimuhu washalahaa” (HR. Bukhari no. 5991); “Siapa yang ingin dilapangkan rezekinya dan dipanjangkan umurnya, hendaklah menyambung silaturahim” (HR. Bukhari no. 5986). Beliau berkata kepada Asma': “Sambunglah (hubungan dengan) ibumu” (HR. Bukhari no. 2620).
Gaya: kertas potong berlapis (paper-cut diorama) — dua tebing dengan rumah kecil di kiri dan kanan dipisah jurang; papan-papan kayu dipasang satu per satu dari sisi kiri saja hingga jembatan tersambung, lalu lentera di kedua sisi menyala dan seutas tali berhias bendera kecil membentang. Tanpa sosok manusia."""
from rich3 import *

NAME = "351_al_waashil"
INK = (30, 56, 60); ACC = (210, 120, 70); BG = (232, 242, 238)
PH = [("وَلَكِنِ الْوَاصِلُ الَّذِي إِذَا قُطِعَتْ رَحِمُهُ وَصَلَهَا", "Walaakinil waashilul ladzii idzaa qutha‘at rahimuhu washalahaa", "Penyambung sejati ialah yang menyambung ketika kerabat memutus", 62)]
REPS = 10
E = dict(no=351, title="Menyambung Silaturahim", sub="Menyambung walau diputus",
         story=[("Asma' binti Abu Bakar didatangi ibunya yang belum beriman.", "Ia bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam."),
                ("Beliau menjawab: “Ya, sambunglah hubungan dengan ibumu.”", "Kekerabatan tetap dijaga dengan kebaikan."),
                ("Beliau mengajarkan: penyambung sejati bukan yang membalas kunjungan,", "melainkan yang tetap menyambung ketika diputus.")],
         words=[("الْوَاصِلُ", "penyambung"), ("الْمُكَافِئِ", "yang sekadar membalas"), ("قُطِعَتْ", "diputus"),
                ("رَحِمُهُ", "kerabatnya"), ("وَصَلَهَا", "ia menyambungnya")],
         tips=["Kunjungi kerabat walau sebentar", "Kirim pesan atau telepon orang tua dan saudara",
               "Dahului menyapa yang sedang renggang", "Hadiahkan makanan kepada kerabat",
               "Bantu kerabat yang kesulitan", "Doakan mereka dalam sujud"],
         msg=("Satu papan dari kita", "jembatan pun tersambung"),
         dalil="Allah Ta'ala berfirman: “Dan bertakwalah kepada Allah yang dengan nama-Nya kalian saling meminta, dan (peliharalah) hubungan kekerabatan. Sesungguhnya Allah selalu menjaga dan mengawasi kalian.”",
         src="QS. AN-NISA: 1", says="", dsize=40,
         virt=[("Siapa yang ingin dilapangkan rezekinya dan dipanjangkan umurnya, hendaklah ia menyambung silaturahim.", "HR. BUKHARI NO. 5986"),
               ("Tidak akan masuk surga orang yang memutus hubungan kekerabatan.", "HR. MUSLIM NO. 2556")],
         when=[("PEKAN INI", "Hubungi satu kerabat"),
               ("HARI RAYA", "Kunjungi dan saling memaafkan"),
               ("SAAT RENGGANG", "Dahului menyapa")],
         points=["Silaturahim melapangkan rezeki dan umur.",
                 "Penyambung sejati tidak menunggu balasan.",
                 "Memutus kerabat menghalangi dari surga."],
         reflect="Siapa kerabat yang sudah lama tidak kusapa?",
         panel=(240, 248, 244, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
GL, GR, GY = 360, 720, 1220   # tepi jurang
NP = 9


def shadowed(poly, col, off=10):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    d.polygon([(x + off * 0.6, y + off) for x, y in poly], fill=(0, 0, 0, 70))
    l = l.filter(ImageFilter.GaussianBlur(8))
    ImageDraw.Draw(l).polygon(poly, fill=col)
    return l


def house(d, x, y, col, roof):
    d.rectangle((x - 70, y - 110, x + 70, y), fill=col)
    d.polygon([(x - 90, y - 110), (x + 90, y - 110), (x, y - 190)], fill=roof)
    d.rectangle((x - 20, y - 60, x + 20, y), fill=(80, 60, 50))
    d.rectangle((x + 30, y - 90, x + 56, y - 64), fill=(250, 220, 150))


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (210, 232, 228, 255)), (0.6, (236, 244, 238, 255)), (1, (220, 234, 226, 255))]))
    # lapisan bukit belakang
    c.alpha_composite(shadowed([(0, 1180), (220, 1100), (480, 1160), (760, 1090), (W, 1150), (W, H), (0, H)], (170, 206, 196, 255)))
    c.alpha_composite(shadowed([(0, 1240), (300, 1200), (600, 1250), (W, 1210), (W, H), (0, H)], (140, 186, 176, 255)))
    # jurang gelap
    ImageDraw.Draw(c).polygon([(GL - 40, GY), (GR + 40, GY), (GR - 20, H), (GL + 20, H)], fill=(60, 96, 100))
    # tebing kiri & kanan
    c.alpha_composite(shadowed([(0, GY - 10), (GL, GY), (GL - 30, GY + 120), (GL + 10, GY + 260), (GL - 50, H), (0, H)], (96, 150, 130, 255), 14))
    c.alpha_composite(shadowed([(W, GY - 10), (GR, GY), (GR + 30, GY + 140), (GR - 10, GY + 300), (GR + 50, H), (W, H)], (110, 160, 140, 255), 14))
    d = ImageDraw.Draw(c)
    house(d, 170, GY, (240, 226, 200), (200, 100, 70))
    house(d, 910, GY, (236, 220, 196), (90, 120, 160))
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    cyc = 0.85 if cov else (tt / 40.0) % 1
    n = clamp(cyc / 0.6) * NP
    fade = 1 - ease(clamp((cyc - 0.95) / 0.05))
    pw = (GR - GL) / NP
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    # tali penopang
    done = clamp(n / NP)
    if done > 0:
        ex = GL + (GR - GL) * done
        d.line([(GL, GY - 70), (ex, GY - 70 + 30 * math.sin(math.pi * done) * 0)], fill=(120, 80, 50, int(255 * fade)), width=4)
    for k in range(NP):
        u = clamp(n - k)
        if u <= 0: continue
        x0 = GL + k * pw
        drop = (1 - ease(u)) * -120
        sag = 26 * math.sin(math.pi * (k + 0.5) / NP)
        y = GY + sag + drop
        d.polygon([(x0 + 3, y - 4), (x0 + pw - 3, y - 4), (x0 + pw - 3, y + 16), (x0 + 3, y + 16)], fill=(186, 130, 80, int(255 * fade * min(1, u * 2))))
        d.line([(x0 + 8, y + 2), (x0 + pw - 8, y + 4)], fill=(150, 100, 60, int(200 * fade)), width=2)
        d.line([(x0 + pw / 2, y - 4), (x0 + pw / 2, GY - 70)], fill=(120, 80, 50, int(200 * fade * u)), width=2)
    c.alpha_composite(l)
    d = ImageDraw.Draw(c)
    # palu kecil di ujung pekerjaan (sisi kiri saja)
    if 0 < cyc < 0.6:
        hx = GL + min(n, NP) * pw
        sw = math.sin(tt * 6) * 0.6
        d.line([(hx, GY - 40), (hx + 50 * math.cos(-0.8 + sw), GY - 40 + 50 * math.sin(-0.8 + sw))], fill=(90, 60, 40), width=6)
    # lentera & bendera saat tersambung
    joined = clamp((cyc - 0.62) / 0.1) * fade
    for x in (GL - 20, GR + 20):
        d.line([(x, GY), (x, GY - 150)], fill=(90, 60, 40), width=6)
        d.rectangle((x - 18, GY - 190, x + 18, GY - 150), fill=(250, 220, 150) if joined > 0.5 else (120, 110, 100), outline=(90, 60, 40), width=3)
        if joined > 0: paste(c, radial_glow(70, (255, 220, 140, int(180 * joined)), 1.6), x, GY - 170, 1)
    if joined > 0:
        pts = [(GL - 20 + (GR - GL + 40) * u, GY - 170 + 60 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 30)]
        d.line(pts, fill=(90, 60, 40, int(255 * joined)), width=3)
        for k in range(1, 9):
            px, py = pts[int(k * 29 / 9)]
            col = [(210, 120, 70), (240, 200, 90), (100, 170, 150)][k % 3]
            d.polygon([(px - 12, py), (px + 12, py), (px, py + 26)], fill=col + (int(255 * joined),))
    for k in range(6):
        y = 1560 + k * 34
        xo = (tt * 40 + k * 70) % 200
        wl = GL + 30 + k * 4; wr = GR - 30 - k * 4
        for x in range(int(wl - 200 + xo), int(wr), 120):
            if x > wl: d.line([(x, y), (min(wr, x + 50), y)], fill=(170, 214, 220, 150), width=4)
    lab = "dimulai dari sisi kita…" if cyc < 0.6 else "tersambung"
    d.text((W / 2, 1690), lab, font=font("hand", 44), fill=(250, 246, 236), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3510, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("thump", "paper"))


CAPTION = make_caption2(E, "🌉", PH,
    "Penyambung silaturahim sejati ialah yang menyambung ketika kerabat memutus.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Bukanlah penyambung silaturahim itu orang yang sekadar membalas, tetapi penyambung sejati ialah yang apabila kerabatnya memutus, ia menyambungnya.\" (HR. Bukhari no. 5991)",
    "#silaturahim #keluarga #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 351, "Menyambung", "Silaturahim", "walaakinil waashil", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
