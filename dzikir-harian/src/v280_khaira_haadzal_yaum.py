"""280 · Doa pagi: “Allaahumma innii as’aluka khaira haadzal yaum: fathahu wa nashrahu wa nuurahu wa barakatahu wa hudaahu, wa a‘uudzu bika min syarri maa fiihi wa syarri maa ba‘dah” (HR. Abu Dawud no. 5084).
Gaya: kalender sobek harian di dinding pagi — lembar demi lembar tersobek dan melayang, menampilkan lima kebaikan hari ini: pembukaan, pertolongan, cahaya, berkah, petunjuk; bayangan jendela bergeser di dinding."""
from rich3 import *

NAME = "280_khaira_haadzal_yaum"
INK = (52, 44, 40); ACC = (210, 70, 60); BG = (244, 232, 210)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ خَيْرَ هَٰذَا الْيَوْمِ", "Allaahumma innii as’aluka khaira haadzal yaum", "Ya Allah, aku memohon kepada-Mu kebaikan hari ini", 84),
      ("فَتْحَهُ وَنَصْرَهُ وَنُورَهُ وَبَرَكَتَهُ وَهُدَاهُ", "fathahu wa nashrahu wa nuurahu wa barakatahu wa hudaahu", "pembukaannya, pertolongannya, cahayanya, keberkahannya, dan petunjuknya", 76),
      ("وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِيهِ وَشَرِّ مَا بَعْدَهُ", "wa a‘uudzu bika min syarri maa fiihi wa syarri maa ba‘dah", "dan aku berlindung kepada-Mu dari keburukan yang ada padanya dan keburukan sesudahnya", 76)]
REPS = 3
E = dict(no=280, title="Kebaikan Hari Ini", sub="Lima permintaan di awal hari",
         story=[("Setiap pagi, selembar hari baru dibuka.", "Kita tidak tahu apa yang tertulis di dalamnya."),
                ("Ada pintu yang akan terbuka, ada ujian,", "ada cahaya, dan ada persimpangan jalan."),
                ("Nabi shallallahu ‘alaihi wa sallam mengajarkan", "cara menyambut lembar hari itu…")],
         words=[("خَيْرَ", "kebaikan"), ("فَتْحَهُ", "pembukaannya"), ("نَصْرَهُ", "pertolongannya"),
                ("بَرَكَتَهُ", "keberkahannya"), ("هُدَاهُ", "petunjuknya")],
         tips=["Mulai hari dengan meminta, bukan mengeluh", "Rinci kebaikan yang kau harapkan",
               "Mohon perlindungan dari keburukan yang belum terlihat", "Baca juga di sore hari: “haadzihil lailah”",
               "Hari yang diberkahi bukan hari tanpa ujian", "Sambut setiap pagi sebagai lembar baru"],
         msg=("Lembar demi lembar hari dibuka", "semoga isinya pembukaan, cahaya, dan petunjuk"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Apabila salah seorang dari kalian memasuki pagi, hendaklah ia mengucapkan: … Ya Allah, aku memohon kepada-Mu kebaikan hari ini: pembukaannya, pertolongannya, cahayanya, keberkahannya, dan petunjuknya…”",
         src="HR. ABU DAWUD NO. 5084", says="", dsize=42,
         virt=[("Ya Allah, berkahilah umatku pada waktu paginya.", "HR. TIRMIDZI NO. 1212"),
               ("Maka bertasbihlah kepada Allah ketika kamu berada di petang hari dan ketika kamu berada di waktu pagi.", "QS. AR-RUM: 17")],
         when=[("PAGI HARI", "Setelah Subuh, sebelum memulai aktivitas"),
               ("SORE HARI", "Ganti “haadzal yaum” dengan “haadzihil lailah”"),
               ("SEBELUM HARI PENTING", "Ujian, perjalanan, atau pertemuan")],
         points=["Lima kebaikan: fath (pintu dibuka), nashr (pertolongan), nuur, barakah, dan huda.",
                 "Perlindungan diminta dari keburukan hari ini dan yang sesudahnya.",
                 "Doa ini menjadikan hari kita bermakna sejak lembar pertamanya."],
         reflect="Kebaikan apa yang paling kuharapkan dari hari ini, dan sudahkah kuminta kepada Allah?",
         panel=(248, 238, 220, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
WORDS = ["PEMBUKAAN", "PERTOLONGAN", "CAHAYA", "BERKAH", "PETUNJUK"]
CX, CY, PW, PHH = W / 2, 1240, 540, 580
_c = {}


def page_img(k):
    im = Image.new("RGBA", (PW, PHH), (252, 250, 244, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, PW, 110), fill=(214, 66, 56))
    d.text((PW / 2, 56), "HARI INI", font=font("sans", 40, 800), fill=(255, 255, 255), anchor="mm")
    d.text((PW / 2, 250), str(k + 1), font=font("serif", 200, 700), fill=(50, 44, 40), anchor="mm")
    d.text((PW / 2, 410), WORDS[k % 5], font=font("sans", 40, 800), fill=(214, 66, 56), anchor="mm")
    d.line([(60, 460), (PW - 60, 460)], fill=(220, 210, 196), width=2)
    for x in range(20, PW, 34): d.ellipse((x - 5, -5, x + 5, 5), fill=(200, 190, 176))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 60, 3, 2801)
    arr = np.array(BG)[None, None] * (0.94 + 0.08 * n[..., None])
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["pages"] = [page_img(k) for k in range(5)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.45 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    # bayangan jendela bergeser
    sh = layer(); ds = ImageDraw.Draw(sh)
    off = -200 + 500 * P
    for i in range(2):
        for j in range(2):
            x0 = 120 + off + i * 200; y0 = 860 + j * 230
            ds.polygon([(x0, y0), (x0 + 180, y0 + 40), (x0 + 180, y0 + 250), (x0, y0 + 210)], fill=(255, 230, 170, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); c.alpha_composite(sh)
    d = ImageDraw.Draw(c)
    # paku & papan belakang
    d.ellipse((CX - 10, CY - PHH / 2 - 90, CX + 10, CY - PHH / 2 - 70), fill=(120, 110, 100))
    d.line([(CX, CY - PHH / 2 - 80), (CX - 120, CY - PHH / 2 - 10)], fill=(150, 140, 120), width=3)
    d.line([(CX, CY - PHH / 2 - 80), (CX + 120, CY - PHH / 2 - 10)], fill=(150, 140, 120), width=3)
    shadow = blur_shape((PW + 80, PHH + 80), lambda dd: dd.rectangle((40, 40, PW + 40, PHH + 40), fill=255), 16, (60, 40, 20), 90)
    c.alpha_composite(shadow, (int(CX - PW / 2 - 30), int(CY - PHH / 2 - 26)))
    d.rectangle((CX - PW / 2 - 14, CY - PHH / 2 - 30, CX + PW / 2 + 14, CY - PHH / 2 + 20), fill=(60, 50, 44))
    nflip = P * 5 * 1.02
    cur = min(4, int(nflip))
    # tumpukan: halaman berikutnya di bawah
    nxt = A["pages"][min(4, cur + 1)] if cur < 4 else A["pages"][4]
    c.alpha_composite(nxt if (nflip - cur) > 0.55 and cur < 4 else A["pages"][cur], (int(CX - PW / 2), int(CY - PHH / 2)))
    # halaman yang sedang tersobek & melayang
    q = nflip - cur
    if cur < 4 and q > 0.55 and not cov:
        u = (q - 0.55) / 0.45
        pg = A["pages"][cur].rotate(-25 * u, expand=True, resample=Image.BICUBIC)
        pg.putalpha(pg.getchannel("A").point(lambda v: int(v * (1 - u))))
        c.alpha_composite(pg, (int(CX - pg.width / 2 + 380 * u), int(CY - pg.height / 2 + 300 * u * u)))
    d = ImageDraw.Draw(c)
    d.rectangle((CX - PW / 2 - 14, CY - PHH / 2 - 30, CX + PW / 2 + 14, CY - PHH / 2 + 4), fill=(60, 50, 44))
    # lima ikon kebaikan yang terkumpul di bawah
    for k in range(5):
        on = k < (cur + (1 if q > 0.55 else 0)) or cov and k < 3
        x = CX - 360 + k * 180; y = 1650
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=ACC if on else (226, 214, 196))
        d.text((x, y + 50), WORDS[k].title(), font=font("sans", 20, 600), fill=INK if on else (190, 176, 160), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2800, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("paper", "tick"))


CAPTION = make_caption2(E, "📅", PH,
    "Ya Allah, aku memohon kepada-Mu kebaikan hari ini: pembukaannya, pertolongannya, cahayanya, keberkahannya, dan petunjuknya; dan aku berlindung kepada-Mu dari keburukan yang ada padanya dan keburukan sesudahnya.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Apabila salah seorang dari kalian memasuki pagi, hendaklah ia mengucapkan: ... Allaahumma innii as-aluka khaira haadzal yaum, fathahu wa nashrahu wa nuurahu wa barakatahu wa hudaahu, wa a'uudzu bika min syarri maa fiihi wa syarri maa ba'dah.\" (HR. Abu Dawud no. 5084)",
    "#dzikirpagi #doapagi #berkah #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 280, "Kebaikan", "Hari Ini", "khaira haadzal yaum", INK, ACC, 130, 136)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
