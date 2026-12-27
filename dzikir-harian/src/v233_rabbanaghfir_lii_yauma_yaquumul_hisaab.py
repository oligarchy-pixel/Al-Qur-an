"""233 · Doa Nabi Ibrahim ‘alaihissalam: “Rabbanaghfir lii wa liwaalidayya wa lil mu’miniina yauma yaquumul hisaab” (QS. Ibrahim: 41).
Gaya: gravir botani hijau di atas kertas krem — pohon besar dengan tiga dahan (aku, orang tua, kaum mukminin) yang daunnya menghijau bergiliran; di bawahnya timbangan hisab yang perlahan condong ke arah kebaikan."""
from common import *
from rich2 import *

NAME = "233_rabbanaghfir_lii_yauma_yaquumul_hisaab"
INK = (30, 54, 40); ACC = (60, 120, 80); BG = (240, 236, 220)
PH = [("رَبَّنَا اغْفِرْ لِي وَلِوَالِدَيَّ", "Rabbanaghfir lii wa liwaalidayya", "Ya Rabb kami, ampunilah aku dan kedua orang tuaku", 98),
      ("وَلِلْمُؤْمِنِينَ يَوْمَ يَقُومُ الْحِسَابُ", "wa lil mu’miniina yauma yaquumul hisaab", "dan semua orang beriman pada hari ditegakkannya perhitungan", 86)]
REPS = 5
E = dict(no=233, title="Bekal untuk Hari Perhitungan", sub="Doa Nabi Ibrahim yang kita baca dalam shalat",
         story=[("Ibrahim telah membangun Ka‘bah dan mendoakan negeri itu.", "Di akhir doanya yang panjang…"),
                ("Ia memikirkan hari yang paling menentukan:", "hari ketika semua amal dihitung"),
                ("Ia meminta ampun untuk dirinya, orang tuanya,", "dan semua orang beriman hingga akhir zaman")],
         words=[("اغْفِرْ", "ampunilah"), ("لِوَالِدَيَّ", "kedua orang tuaku"), ("الْمُؤْمِنِينَ", "orang-orang beriman"),
                ("يَوْمَ", "pada hari"), ("يَقُومُ", "ditegakkan"), ("الْحِسَابُ", "perhitungan amal")],
         tips=["Hari hisab pasti datang", "Ampunan adalah bekal terbaik untuk hari itu",
               "Orang tua menanti doa anaknya", "Kaum mukminin di seluruh bumi adalah saudaraku",
               "Doa yang luas memperluas pahala", "Banyak orang membacanya dalam doa sebelum salam"],
         msg=("Doa terbaik untuk orang tua", "adalah ampunan di hari perhitungan"),
         dalil="Allah Ta’ala berfirman: “Ya Rabb kami, beri ampunlah aku dan kedua ibu bapakku dan sekalian orang-orang mukmin pada hari terjadinya hisab (perhitungan).”",
         src="QS. IBRAHIM: 41", says="", dsize=46,
         virt=[("Apabila manusia wafat, terputus amalnya kecuali tiga: … anak saleh yang mendoakannya.", "HR. MUSLIM NO. 1631"),
               ("Mohonlah ampun untuk dosamu dan untuk orang-orang mukmin laki-laki dan perempuan.", "QS. MUHAMMAD: 19")],
         when=[("SEBELUM SALAM", "Dalam doa setelah tasyahud akhir"),
               ("SETIAP HARI", "Doa rutin untuk ayah dan ibu"),
               ("SAAT MENGINGAT AKHIRAT", "Ketika teringat hari perhitungan")],
         points=["Persiapkan hari hisab dari sekarang.",
                 "Doa anak adalah amal yang terus mengalir bagi orang tua.",
                 "Mendoakan kaum mukminin menumbuhkan ukhuwah."],
         reflect="Jika hari hisab tiba besok, ampunan untuk dosa apa yang paling kuharapkan?",
         panel=(244, 240, 226, 248), dot_y=650, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.5) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
TX, TY = 540, 1400

_c = {}
def branch(d, x, y, ang, L, w, depth, col, out):
    ex, ey = x + L * math.cos(ang), y + L * math.sin(ang)
    d.line([(x, y), (ex, ey)], fill=col, width=max(2, int(w)))
    if depth == 0:
        out.append((ex, ey)); return
    for da in (-0.42, 0.38):
        branch(d, ex, ey, ang + da, L * 0.72, w * 0.68, depth - 1, col, out)


def assets():
    if _c: return _c
    n = value_noise(W, H, 160, 2, 2331)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.97 + 0.04 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.line([(TX, TY + 140), (TX, TY - 90)], fill=INK, width=34)
    for k in range(6): d.line([(TX - 14 + k * 6, TY + 140), (TX - 10 + k * 5, TY - 80)], fill=(70, 90, 70), width=1)
    tips = []
    for gi, ang in enumerate((-2.3, -1.57, -0.84)):
        out = []
        branch(d, TX, TY - 90, ang, 150, 20, 4, INK, out)
        tips.append(out)
    for k in range(9): d.line([(TX - 120 + k * 30, TY + 150), (TX - 200 + k * 50, TY + 200)], fill=INK, width=2)
    _c["tips"] = tips
    _c["bg"] = bg
    return _c


LAB = ["AKU", "ORANG TUA", "KAUM MUKMININ"]


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    g = [0.0, 0.0, 0.0]
    for i, (s, e, _) in enumerate(SEQ):
        u = clamp((t - s) / (e - s))
        if i % 2 == 0: g[0] += clamp(u * 2) / REPS; g[1] += clamp(u * 2 - 1) / REPS
        else: g[2] += u / REPS
    if cov: g = [1, 1, 0.8]
    tf = font("sans", 24, 700)
    for gi, tips in enumerate(A["tips"]):
        q = min(1, g[gi])
        for k, (x, y) in enumerate(tips):
            on = clamp(q * len(tips) * 1.1 - k)
            r = 16 + 10 * on
            col = mix((214, 206, 180), (90, 160, 100), on)
            d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=col, outline=INK)
        cx = sum(p[0] for p in tips) / len(tips); cy = min(p[1] for p in tips) - 50
        tw = d.textlength(LAB[gi], font=tf)
        d.text((cx - tw / 2, cy), LAB[gi], font=tf, fill=mix((150, 150, 130), INK, min(1, q * 2)))
    # timbangan
    P = sum(g) / 3
    tilt = -0.18 * ease(P)
    bx, by = TX, 1690
    d.line([(bx, by - 20), (bx, by - 70)], fill=INK, width=6)
    L = 170
    lx, ly = bx - L * math.cos(tilt), by - 70 + L * math.sin(-tilt) * -1
    rx, ry = bx + L * math.cos(tilt), by - 70 - L * math.sin(-tilt) * -1
    d.line([(lx, ly), (rx, ry)], fill=INK, width=6)
    for px, py, fill in ((lx, ly, (90, 160, 100)), (rx, ry, (214, 206, 180))):
        d.line([(px, py), (px - 40, py + 50)], fill=INK, width=2); d.line([(px, py), (px + 40, py + 50)], fill=INK, width=2)
        d.chord((px - 50, py + 30, px + 50, py + 70), 0, 180, fill=fill, outline=INK)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((82.4, 0.4), (123.5, 0.3), (164.8, 0.2), (246.9, 0.05)), 0.010, (1500, 6000, 0.003), 2332)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pop" if i % 2 else "bead", 2333 + i), st + 0.3, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2360)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🌳", PH,
    "Ya Rabb kami, ampunilah aku, kedua orang tuaku, dan semua orang beriman pada hari ditegakkannya perhitungan (hisab).",
    "Allah Ta'ala berfirman: \"Ya Rabb kami, beri ampunlah aku dan kedua ibu bapakku dan sekalian orang-orang mukmin pada hari terjadinya hisab (perhitungan).\" (QS. Ibrahim: 41)",
    "#doaorangtua #doanabiibrahim #harihisab #doaquran #birrulwalidain")


def cover(im):
    std_cover(im, BG, 233, "Bekal untuk", "Hari Perhitungan", "rabbanaghfir lii wa liwaalidayya", INK, ACC, 130, 116)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
