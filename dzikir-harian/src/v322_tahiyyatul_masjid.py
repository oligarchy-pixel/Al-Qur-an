"""322 · Amalan Rasulullah: dua rakaat tahiyyatul masjid sebelum duduk — “Falyarka‘ rak‘ataini qabla an yajlis” (HR. Bukhari no. 444; Muslim no. 714); kisah Sulaik al-Ghathafani yang disuruh shalat dua rakaat saat khutbah (HR. Muslim no. 875).
Gaya: gambar arsitektur tinta sepia di atas kertas kalkir — tampak depan (elevasi) dinding kiblat dengan dua lengkung mihrab, garis ukur dan anotasi; dua lengkung terisi cahaya hangat satu per satu (rakaat pertama, rakaat kedua). Tanpa sosok manusia."""
from rich3 import *

NAME = "322_tahiyyatul_masjid"
INK = (70, 50, 34); ACC = (176, 96, 40); BG = (246, 240, 226)
PH = [("فَلْيَرْكَعْ رَكْعَتَيْنِ قَبْلَ أَنْ يَجْلِسَ", "Falyarka‘ rak‘ataini qabla an yajlis", "Shalatlah dua rakaat sebelum duduk", 86)]
REPS = 12
E = dict(no=322, title="Tahiyyatul Masjid", sub="Salam penghormatan untuk rumah Allah",
         story=[("Suatu Jumat, seorang sahabat masuk masjid", "saat Rasulullah shallallahu ‘alaihi wa sallam berkhutbah."),
                ("Ia langsung duduk. Beliau bertanya:", "“Apakah engkau sudah shalat dua rakaat?” Ia menjawab: belum."),
                ("Beliau bersabda: “Berdirilah, shalatlah dua rakaat,", "dan ringankanlah keduanya.”")],
         words=[("فَلْيَرْكَعْ", "maka shalatlah"), ("رَكْعَتَيْنِ", "dua rakaat"), ("قَبْلَ", "sebelum"),
                ("يَجْلِسَ", "ia duduk"), ("الْمَسْجِدَ", "masjid")],
         tips=["Masuk dengan kaki kanan dan berdoa", "Shalat dua rakaat sebelum duduk",
               "Tetap dikerjakan walau sedang khutbah", "Ringankan bila khatib sudah berbicara",
               "Bisa dengan shalat sunnah lain", "Muliakan masjid dengan adabnya"],
         msg=("Sebelum duduk di rumah Allah", "sapa Dia dengan dua rakaat"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam bersabda: “Jika salah seorang dari kalian masuk masjid, maka hendaklah ia shalat dua rakaat sebelum duduk.”",
         src="HR. BUKHARI NO. 444", says="", dsize=44,
         virt=[("Jika salah seorang dari kalian datang pada hari Jumat saat imam berkhutbah, hendaklah ia shalat dua rakaat dan meringankannya.", "HR. MUSLIM NO. 875"),
               ("Tempat yang paling dicintai Allah di suatu negeri adalah masjid-masjidnya.", "HR. MUSLIM NO. 671")],
         when=[("MASUK MASJID", "Kapan pun, sebelum duduk"),
               ("HARI JUMAT", "Walau khatib sedang berkhutbah"),
               ("CARANYA", "Dua rakaat ringan dan khusyuk")],
         points=["Tahiyyatul masjid adalah adab kepada rumah Allah.",
                 "Rasulullah menyuruhnya walau saat khutbah.",
                 "Dua rakaat ringan, pahala besar."],
         reflect="Saat masuk masjid, apakah aku langsung duduk, atau menyapa Allah terlebih dahulu?",
         panel=(250, 245, 232, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
ARCH = [(330, 1660), (750, 1660)]   # pusat bawah lengkung


def arch_poly(cx, base, w=300, h=560):
    r = w * 0.8; sy = base - h + w * 0.55
    cxl = cx - w / 2 + r; cxr = cx + w / 2 - r
    amax = math.acos((cx - cxl) / r)          # sudut saat busur kiri mencapai x = cx
    pts = [(cx - w / 2, base), (cx - w / 2, sy)]
    for k in range(31):
        a = math.pi - (math.pi - amax) * k / 30
        pts.append((cxl + r * math.cos(a), sy - r * math.sin(a)))
    for k in range(30, -1, -1):
        a = math.pi - (math.pi - amax) * k / 30
        pts.append((cxr - r * math.cos(a), sy - r * math.sin(a)))
    pts += [(cx + w / 2, sy), (cx + w / 2, base)]
    return pts


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 3221)
    base = np.array([240, 232, 214], np.float32)
    paper = Image.fromarray(np.clip(base[None, None] * (0.95 + 0.07 * n)[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(paper)
    for x in range(0, W, 60): d.line([(x, 780), (x, H)], fill=(222, 212, 192), width=1)
    for y in range(780, H, 60): d.line([(0, y), (W, y)], fill=(222, 212, 192), width=1)
    lc = INK + (255,)
    # dinding & lantai
    d.line([(60, 1700), (W - 60, 1700)], fill=lc, width=4)
    d.line([(60, 1712), (W - 60, 1712)], fill=lc, width=1)
    d.rectangle((90, 1000, W - 90, 1700), outline=lc, width=2)
    for k in range(10): d.line([(90 + k * 90, 1000), (90 + k * 90, 1022)], fill=lc, width=1)
    d.line([(90, 1022), (W - 90, 1022)], fill=lc, width=1)
    for cx, b in ARCH:
        P = arch_poly(cx, b)
        d.line(P + [P[0]], fill=lc, width=3, joint="curve")
        P2 = arch_poly(cx, b, 260, 520)
        d.line(P2, fill=INK + (180,), width=1)
        d.line([(cx - 150, b - 300), (cx - 190, b - 300)], fill=lc, width=1)
    # garis ukur
    f = font("sans", 22, 600)
    d.line([(180, 1760), (480, 1760)], fill=ACC + (255,), width=2)
    for x in (180, 480): d.line([(x, 1748), (x, 1772)], fill=ACC + (255,), width=2)
    d.text((330, 1786), "RAKAAT 1", font=f, fill=ACC + (255,), anchor="mm")
    d.line([(600, 1760), (900, 1760)], fill=ACC + (255,), width=2)
    for x in (600, 900): d.line([(x, 1748), (x, 1772)], fill=ACC + (255,), width=2)
    d.text((750, 1786), "RAKAAT 2", font=f, fill=ACC + (255,), anchor="mm")
    d.text((W - 110, 1040), "ELEVASI · DINDING KIBLAT", font=font("sans", 18, 700), fill=INK + (200,), anchor="rm")
    d.text((110, 1670), "skala 1 : 50", font=font("hand", 30), fill=INK + (200,), anchor="lm")
    _c["paper"] = paper
    # sajadah tampak depan + lampu gantung
    r = layer(); dr = ImageDraw.Draw(r)
    dr.polygon([(420, 1700), (660, 1700), (700, 1740), (380, 1740)], fill=(160, 70, 50, 220), outline=lc)
    _c["rug"] = r
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 40 if cov else t
    c = A["paper"].copy()
    # dua lengkung terisi cahaya bergantian, siklus 20 detik (atau P)
    cyc = 0.8 if cov else (tt / 20.0) % 1
    fills = [clamp(cyc * 2), clamp(cyc * 2 - 1)]
    for (cx, b), f in zip(ARCH, fills):
        if f <= 0: continue
        m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
        dm.polygon(arch_poly(cx, b, 286, 546), fill=255)
        top_y = b - 560 * ease(f)
        dm.rectangle((0, 0, W, top_y), fill=0)
        m = m.filter(ImageFilter.GaussianBlur(3))
        g = Image.new("RGBA", (W, H), (240, 190, 110, 0)); g.putalpha(m.point(lambda v: v * 150 // 255))
        c.alpha_composite(g)
        paste(c, radial_glow(150, (255, 210, 140, int(70 * f)), 1.5), cx, b - 260, 1)
    c.alpha_composite(A["rug"])
    d = ImageDraw.Draw(c)
    # pena penggaris kecil bergerak di garis ukur
    px = 180 + 720 * cyc
    d.polygon([(px, 1752), (px - 8, 1730), (px + 8, 1730)], fill=ACC)
    # lampu gantung tengah (berayun halus)
    sw = 6 * math.sin(tt * 0.6)
    d.line([(W / 2, 1022), (W / 2 + sw, 1180)], fill=INK, width=2)
    d.ellipse((W / 2 + sw - 22, 1176, W / 2 + sw + 22, 1214), outline=INK, width=2, fill=(250, 220, 160))
    paste(c, radial_glow(60, (255, 220, 150, 90), 1.6), W / 2 + sw, 1196, 1)
    top = vgrad(W, 900, [(0, BG + (255,)), (0.78, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3220, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("pen", "tick"))


CAPTION = make_caption2(E, "🕌", PH,
    "Shalatlah dua rakaat sebelum duduk.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Jika salah seorang dari kalian masuk masjid, hendaklah ia shalat dua rakaat sebelum duduk.\" (HR. Bukhari no. 444)",
    "#tahiyyatulmasjid #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 322, "Tahiyyatul", "Masjid", "dua rakaat sebelum duduk", INK, ACC, 124, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
