"""286 · Menghafal sepuluh ayat pertama surat Al-Kahfi — perlindungan dari fitnah Dajjal (HR. Muslim no. 809).
Gaya: gulungan perkamen dan segel lilin — gulungan terbuka perlahan, sepuluh baris ayat bernomor muncul satu per satu, lalu segel lilin merah dicap sebagai tanda terjaga."""
from rich3 import *

NAME = "286_sepuluh_ayat_alkahfi"
INK = (60, 40, 30); ACC = (170, 40, 40); BG = (236, 220, 190)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي أَنْزَلَ عَلَىٰ عَبْدِهِ الْكِتَابَ", "Al-hamdu lillaahil ladzii anzala ‘alaa ‘abdihil kitaab", "Segala puji bagi Allah yang telah menurunkan Kitab kepada hamba-Nya", 80),
      ("وَلَمْ يَجْعَلْ لَهُ عِوَجًا", "wa lam yaj‘al lahuu ‘iwajaa", "dan Dia tidak menjadikan padanya sedikit pun kebengkokan", 104)]
REPS = 6
E = dict(no=286, title="Sepuluh Ayat Pertama Al-Kahfi", sub="Benteng dari fitnah Dajjal",
         story=[("Nabi shallallahu ‘alaihi wa sallam memperingatkan", "fitnah terbesar sejak Adam hingga hari kiamat: Dajjal."),
                ("Fitnah itu datang dengan tipuan yang memukau,", "hingga banyak manusia tergelincir."),
                ("Beliau memberikan bekal yang ringan dihafal:", "sepuluh ayat pertama surat Al-Kahfi…")],
         words=[("الْحَمْدُ", "segala puji"), ("أَنْزَلَ", "menurunkan"), ("عَبْدِهِ", "hamba-Nya"),
                ("الْكِتَابَ", "Kitab (Al-Qur’an)"), ("عِوَجًا", "kebengkokan")],
         tips=["Hafalkan satu ayat setiap hari", "Ulangi sepuluh ayat itu setiap Jumat",
               "Pahami kisah Ashabul Kahfi di dalamnya", "Ajarkan kepada anak sejak kecil",
               "Baca seluruh surat Al-Kahfi pada hari Jumat", "Perbanyak berlindung dari fitnah Dajjal dalam shalat"],
         msg=("Sepuluh baris dihafal dan dijaga", "menjadi segel perlindungan dari fitnah"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Barangsiapa menghafal sepuluh ayat pertama dari surat Al-Kahfi, ia akan dilindungi dari (fitnah) Dajjal.”",
         src="HR. MUSLIM NO. 809", says="", dsize=46,
         virt=[("Barangsiapa di antara kalian menjumpainya (Dajjal), hendaklah ia membacakan kepadanya ayat-ayat pembuka surat Al-Kahfi.", "HR. MUSLIM NO. 2937"),
               ("Barangsiapa membaca surat Al-Kahfi pada hari Jumat, ia akan diterangi cahaya di antara dua Jumat.", "HR. AL-HAKIM NO. 3392")],
         when=[("HARI JUMAT", "Membaca surat Al-Kahfi dan mengulang hafalan"),
               ("SETIAP HARI", "Menambah hafalan sedikit demi sedikit"),
               ("SAAT FITNAH MERAJALELA", "Berpegang pada Al-Qur’an sebagai pelurus")],
         points=["Sepuluh ayat pertama Al-Kahfi berisi pujian, peringatan, dan kisah pemuda yang teguh.",
                 "Para pemuda gua berdoa: “Rabbanaa aatinaa min ladunka rahmah” — teladan keteguhan.",
                 "Hafalan yang dipahami menjadi tameng dari tipu daya yang memukau."],
         reflect="Berapa ayat dari sepuluh ayat pertama Al-Kahfi yang sudah kuhafal?",
         panel=(240, 228, 204, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
SX0, SX1, SY0 = 150, 930, 870
_c = {}
AR = "۱۲۳۴۵۶۷۸۹"


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 3, 2861)
    arr = np.array((60, 44, 40))[None, None] * (0.85 + 0.3 * n[..., None])
    _c["table"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    n2 = value_noise(SX1 - SX0, 900, 30, 3, 2862)
    a2 = np.array((240, 224, 190))[None, None] * (0.9 + 0.14 * n2[..., None])
    _c["paper"] = Image.fromarray(np.clip(a2, 0, 255).astype(np.uint8)).convert("RGBA")
    rng = np.random.default_rng(2863)
    _c["lens"] = [rng.uniform(0.55, 0.92) for _ in range(10)]
    return _c


def roller(d, y):
    d.rounded_rectangle((SX0 - 40, y - 26, SX1 + 40, y + 26), 26, fill=(196, 160, 110), outline=(130, 96, 60), width=3)
    for x in (SX0 - 56, SX1 + 56):
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(120, 80, 50))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.95 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["table"].copy()
    open_q = ease(clamp(P * 3))
    SY1 = SY0 + 60 + 780 * open_q
    pap = A["paper"].crop((0, 0, SX1 - SX0, int(SY1 - SY0)))
    sh = blur_shape((SX1 - SX0 + 60, int(SY1 - SY0) + 60), lambda dd: dd.rectangle((30, 30, SX1 - SX0 + 30, SY1 - SY0 + 30), fill=255), 14, (0, 0, 0), 120)
    c.alpha_composite(sh, (SX0 - 22, SY0 - 16))
    c.alpha_composite(pap, (SX0, SY0))
    d = ImageDraw.Draw(c)
    d.rectangle((SX0 + 30, SY0 + 20, SX1 - 30, SY1 - 20), outline=(170, 130, 80), width=2)
    # sepuluh baris ayat
    n_lines = clamp((P - 0.1) / 0.65) * 10
    for k in range(10):
        y = SY0 + 70 + k * 68
        if y > SY1 - 40: break
        q = clamp(n_lines - k)
        if q <= 0: continue
        L = (SX1 - SX0 - 180) * A["lens"][k] * ease(q)
        x1 = SX1 - 110
        d.line([(x1 - L, y + 10), (x1, y + 10)], fill=(90, 64, 44), width=5)
        d.line([(x1 - L * 0.7, y + 26), (x1, y + 26)], fill=(120, 90, 60), width=3)
        # nomor ayat dalam bulatan
        cx = SX1 - 70
        d.ellipse((cx - 20, y - 2, cx + 20, y + 38), outline=(150, 100, 50), width=3)
        d.text((cx, y + 18), str(k + 1), font=font("serif", 22, 700), fill=(110, 70, 40), anchor="mm")
    roller(d, SY0); roller(d, SY1)
    # segel lilin
    sq = clamp((P - 0.8) / 0.08)
    if sq > 0:
        s = 1.6 - 0.6 * ease(sq)
        cx, cy = SX0 + 150, SY1 - 120
        R = 70 * s
        seal = layer(); ds = ImageDraw.Draw(seal)
        pts = [(cx + (R + 8 * math.sin(i * 1.7)) * math.cos(i * 0.4), cy + (R + 8 * math.sin(i * 1.7)) * math.sin(i * 0.4)) for i in range(16)]
        ds.polygon(pts, fill=(170, 34, 40, int(255 * sq)))
        ds.ellipse((cx - R * 0.7, cy - R * 0.7, cx + R * 0.7, cy + R * 0.7), outline=(120, 20, 26, int(255 * sq)), width=4)
        ds.text((cx, cy), "١٠", font=font("amiri", int(56 * s), 700), fill=(240, 200, 180, int(230 * sq)), anchor="mm")
        c.alpha_composite(seal)
        if sq >= 1:
            paste(c, radial_glow(140, (255, 200, 150, 60), 1.4), cx, cy, 0.5 + 0.5 * math.sin(tt * 1.5))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2860, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("paper", "pen"))


CAPTION = make_caption2(E, "📜", PH,
    "Segala puji bagi Allah yang telah menurunkan Kitab (Al-Qur'an) kepada hamba-Nya, dan Dia tidak menjadikan padanya sedikit pun kebengkokan. (QS. Al-Kahfi: 1)",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Barangsiapa menghafal sepuluh ayat pertama dari surat Al-Kahfi, ia akan dilindungi dari (fitnah) Dajjal.\" (HR. Muslim no. 809)",
    "#alkahfi #hafalanquran #fitnahdajjal #amalanjumat #dzikirharian")


def cover(im):
    std_cover(im, BG, 286, "Sepuluh Ayat", "Al-Kahfi", "al-hamdu lillaahil ladzii anzala…", INK, ACC, 128, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
