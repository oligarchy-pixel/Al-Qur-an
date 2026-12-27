"""226 · “Allaahummaghfir lii khathii-atii wa jahlii, wa israafii fii amrii, wa maa anta a‘lamu bihi minnii…” (HR. Al-Bukhari no. 6398, Muslim no. 2719).
Gaya: papan tulis kapur hijau tua — kata-kata kesalahan ditulis berserakan, lalu penghapus menyapu satu per satu hingga papan kembali bersih."""
from common import *
from rich2 import *

NAME = "226_ighfir_lii_khathii_atii_wa_jahlii"
INK = (240, 240, 230); ACC = (246, 214, 120); BG = (36, 66, 54)
PH = [("اللَّهُمَّ اغْفِرْ لِي خَطِيئَتِي وَجَهْلِي", "Allaahummaghfir lii khathii-atii wa jahlii", "Ya Allah, ampunilah kesalahanku dan kebodohanku", 84),
      ("وَإِسْرَافِي فِي أَمْرِي، وَمَا أَنْتَ أَعْلَمُ بِهِ مِنِّي", "wa israafii fii amrii, wa maa anta a‘lamu bihi minnii", "sikap melampaui batas dalam urusanku, dan apa yang Engkau lebih mengetahuinya daripada aku", 66),
      ("اللَّهُمَّ اغْفِرْ لِي جِدِّي وَهَزْلِي، وَخَطَئِي وَعَمْدِي", "Allaahummaghfir lii jiddii wa hazlii, wa khatha-ii wa ‘amdii", "Ya Allah, ampunilah (dosaku) saat serius dan bercanda, yang tak sengaja dan yang sengaja", 66),
      ("وَكُلُّ ذَٰلِكَ عِنْدِي", "wa kullu dzaalika ‘indii", "dan semua itu ada pada diriku", 104)]
REPS = 2
E = dict(no=226, title="Papan yang Dihapus Bersih", sub="Doa ampunan yang merinci semua jenis kesalahan",
         story=[("Rasulullah, yang telah diampuni dosanya,", "tetap berdoa memohon ampun dengan sangat rinci…"),
                ("Kesalahan karena bodoh, karena berlebihan,", "saat serius, saat bercanda, sengaja maupun tidak"),
                ("Lalu beliau menutup dengan jujur:", "“Dan semua itu ada pada diriku”")],
         words=[("خَطِيئَتِي", "kesalahanku"), ("جَهْلِي", "kebodohanku"), ("إِسْرَافِي", "sikap melampaui batasku"),
                ("جِدِّي", "saat seriusku"), ("هَزْلِي", "saat candaku"), ("عَمْدِي", "kesengajaanku")],
         tips=["Akui: semua itu ada padaku", "Dosa yang tak kusadari pun Engkau ketahui",
               "Bercanda pun bisa menjadi dosa", "Rinci kesalahan, rinci pula permohonan ampun",
               "Allah menghapus yang tak sanggup kuhapus", "Ampunan-Nya lebih luas dari kesalahanku",
               "Mulai lagi dengan papan yang bersih", "Rasulullah pun memohon ampun setiap hari"],
         msg=("Berani mengakui kesalahan", "adalah awal dihapusnya kesalahan"),
         dalil="Dari Abu Musa Al-Asy‘ari radhiyallahu ‘anhu, bahwa Nabi shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahummaghfir lii khathii-atii wa jahlii, wa israafii fii amrii, wa maa anta a‘lamu bihi minnii. Allaahummaghfir lii jiddii wa hazlii, wa khatha-ii wa ‘amdii, wa kullu dzaalika ‘indii.”",
         src="HR. AL-BUKHARI NO. 6398 · MUSLIM NO. 2719", says="", dsize=40,
         virt=[("Rasulullah beristighfar lebih dari tujuh puluh kali sehari.", "HR. AL-BUKHARI NO. 6307"),
               ("Allah mengampuni dosa-dosa semuanya bagi yang kembali kepada-Nya.", "QS. AZ-ZUMAR: 53")],
         when=[("PENUTUP SHALAT", "Dalam doa sebelum salam"),
               ("MALAM HARI", "Muhasabah sebelum tidur"),
               ("SETELAH BERCANDA", "Saat khawatir lisan tergelincir")],
         points=["Istighfar yang rinci melatih kejujuran pada diri sendiri.",
                 "Ada dosa yang tidak kita sadari; mohonkan ampun juga.",
                 "Canda pun perlu dijaga dari dusta dan menyakiti."],
         reflect="Kesalahan jenis apa yang paling sering kulakukan tanpa sadar?",
         panel=(30, 56, 46, 244), dot_y=740, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
WORDS = [("salah", 0, 220, 900, -6), ("bodoh", 0, 720, 960, 5), ("berlebihan", 1, 330, 1090, 3), ("yang tak kusadari", 1, 640, 1210, -4),
         ("serius", 2, 200, 1330, 4), ("bercanda", 2, 760, 1380, -5), ("tak sengaja", 2, 300, 1500, -3), ("sengaja", 2, 780, 1560, 6),
         ("semua itu ada padaku", 3, 540, 1680, 0)]

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 140, 3, 2261)
    arr = np.clip(np.array(BG)[None, None] * (0.94 + 0.1 * n[..., None]), 0, 255).astype(np.uint8)
    bg = Image.fromarray(arr).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 1800, W, H), fill=(120, 80, 50)); d.rectangle((0, 1790, W, 1806), fill=(150, 104, 66))
    d.rounded_rectangle((120, 1760, 220, 1790), 6, fill=(240, 240, 232))
    _c["bg"] = bg
    hf = font("hand", 74)
    ims = []
    for txt, ph, x, y, rot in WORDS:
        tw = int(ImageDraw.Draw(bg).textlength(txt, font=hf)) + 40
        im = Image.new("RGBA", (tw, 120), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, 10), txt, font=hf, fill=(236, 236, 226, 230))
        if ph < 3: ImageDraw.Draw(im).line([(20, 100), (tw - 20, 96)], fill=(236, 236, 226, 120), width=3)
        ims.append(im.rotate(rot, expand=True, resample=Image.BICUBIC))
    _c["w"] = ims
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    er = [0.0] * 4; active = None
    for i, (s, e, _) in enumerate(SEQ):
        u = clamp((t - s) / (e - s)); k = i % 4
        er[k] += u / REPS
        if 0 < u < 1: active = (k, u)
    if cov: er = [0.6, 0.3, 0, 0]; active = None
    for j, (txt, ph, x, y, rot) in enumerate(WORDS):
        im = A["w"][j]
        a = clamp(1 - er[ph] * 1.05)
        if a <= 0.01: continue
        # bekas kapur samar
        paste(c, im, x, y, a)
        if er[ph] > 0: paste(c, im, x, y, min(0.12, er[ph] * 0.2))
    if active and not cov:
        k, u = active
        ws = [w for w in WORDS if w[1] == k]
        idx = min(len(ws) - 1, int(u * len(ws)))
        txt, ph, x, y, rot = ws[idx]
        sw = (u * len(ws)) % 1
        ex = x - 200 + 400 * sw; ey = y + 40 * math.sin(sw * math.pi * 4)
        d = ImageDraw.Draw(c)
        d.rounded_rectangle((ex - 90, ey - 40, ex + 90, ey + 40), 12, fill=(70, 52, 40))
        d.rounded_rectangle((ex - 90, ey + 10, ex + 90, ey + 40), 8, fill=(220, 214, 200))
    if er[3] >= 0.999:
        paste(c, radial_glow(300, (255, 240, 200, 50), 2), 540, 1300, 1)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.4), (123.5, 0.3), (164.8, 0.2), (246.9, 0.05)), 0.010, (2500, 7000, 0.003), 2262)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        for k in range(3): place(s, sfx("paper", 2263 + i * 3 + k), st + 0.6 + k * (en - st) / 3.2, 0.05, (-1) ** k * 0.3)
    rich_sfx2(s, T, E, 2290)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🧽", PH,
    "Ya Allah, ampunilah kesalahanku, kebodohanku, sikap melampaui batas dalam urusanku, dan apa yang Engkau lebih mengetahuinya daripada aku. Ya Allah, ampunilah (dosaku) saat serius dan saat bercanda, yang tidak sengaja dan yang sengaja, dan semua itu ada pada diriku.",
    "Dari Abu Musa Al-Asy'ari radhiyallahu 'anhu, bahwa Nabi shallallahu 'alaihi wa sallam biasa berdoa: \"Allaahummaghfir lii khathii-atii wa jahlii, wa israafii fii amrii, wa maa anta a'lamu bihi minnii. Allaahummaghfir lii jiddii wa hazlii, wa khatha-ii wa 'amdii, wa kullu dzaalika 'indii.\" (HR. Al-Bukhari no. 6398, Muslim no. 2719)",
    "#istighfar #doaampunan #taubat #muhasabah #doanabi")


def cover(im):
    std_cover(im, BG, 226, "Papan yang", "Dihapus Bersih", "allaahummaghfir lii khathii-atii wa jahlii", INK, ACC, 130, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
