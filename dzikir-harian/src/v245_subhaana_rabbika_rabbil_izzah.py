"""245 · Episode penutup: “Subhaana rabbika rabbil ‘izzati ‘ammaa yashifuun, wa salaamun ‘alal mursaliin, walhamdu lillaahi rabbil ‘aalamiin” (QS. Ash-Shaffat: 180–182).
Gaya: buku bersampul kulit hijau tua dengan ornamen geometris emas — halaman-halaman berbalik pelan, lalu buku tertutup; pola emas di sampul menyala bertahap dan butiran emas naik perlahan."""
from common import *
from rich2 import *

NAME = "245_subhaana_rabbika_rabbil_izzah"
INK = (240, 232, 210); ACC = (226, 186, 100); BG = (16, 30, 26)
PH = [("سُبْحَانَ رَبِّكَ رَبِّ الْعِزَّةِ عَمَّا يَصِفُونَ", "Subhaana rabbika rabbil ‘izzati ‘ammaa yashifuun", "Mahasuci Rabbmu, Rabb Yang Mahaperkasa, dari apa yang mereka sifatkan", 86),
      ("وَسَلَامٌ عَلَى الْمُرْسَلِينَ", "wa salaamun ‘alal mursaliin", "dan salam sejahtera atas para rasul", 110),
      ("وَالْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ", "walhamdu lillaahi rabbil ‘aalamiin", "dan segala puji bagi Allah, Rabb semesta alam", 104)]
REPS = 4
E = dict(no=245, title="Penutup yang Sempurna", sub="Episode penutup: tiga ayat terakhir surat Ash-Shaffat",
         story=[("Surat Ash-Shaffat ditutup dengan tiga ayat:", "tasbih, salam untuk para rasul, dan pujian"),
                ("Ayat-ayat ini menjadi penutup yang indah", "bagi setiap majelis, doa, dan amal"),
                ("Dan dengan kalimat ini pula,", "kita menutup perjalanan dua ratus empat puluh lima episode")],
         words=[("سُبْحَانَ", "Mahasuci"), ("الْعِزَّةِ", "keperkasaan"), ("يَصِفُونَ", "mereka sifatkan"),
                ("سَلَامٌ", "keselamatan, salam"), ("الْمُرْسَلِينَ", "para rasul"), ("الْحَمْدُ", "segala puji")],
         tips=["Sucikan Allah dari segala kekurangan", "Salam untuk seluruh utusan-Nya",
               "Tutup setiap amal dengan pujian", "Akhir yang baik untuk setiap majelis",
               "Alhamdulillah atas setiap episode", "Semoga istiqamah berdzikir setiap hari"],
         msg=("Setiap perjalanan akan berakhir;", "akhirilah dengan tasbih dan tahmid"),
         dalil="Allah Ta’ala berfirman: “Mahasuci Rabbmu, Rabb Yang Mempunyai keperkasaan, dari apa yang mereka katakan. Dan kesejahteraan dilimpahkan atas para rasul. Dan segala puji bagi Allah, Rabb seru sekalian alam.”",
         src="QS. ASH-SHAFFAT: 180–182", says="", dsize=44,
         virt=[("Dan penutup doa mereka ialah: Alhamdulillaahi rabbil ‘aalamiin.", "QS. YUNUS: 10"),
               ("Mahasuci Engkau ya Allah dan dengan memuji-Mu… (doa penutup majelis) menghapus kesalahan selama majelis itu.", "HR. AT-TIRMIDZI NO. 3433")],
         when=[("PENUTUP MAJELIS", "Saat mengakhiri pertemuan dan kajian"),
               ("SETELAH SHALAT", "Menutup dzikir dengan tasbih dan tahmid"),
               ("AKHIR SETIAP AMAL", "Mensucikan Allah dan memuji-Nya")],
         points=["Akhir amal yang baik adalah tasbih dan tahmid.",
                 "Mendoakan para rasul adalah bagian dari iman.",
                 "Setiap selesai, bersyukurlah dan mulailah lagi."],
         reflect="Dari semua dzikir dalam seri ini, mana yang ingin kujaga setiap hari mulai sekarang?",
         panel=(18, 36, 32, 244), dot_y=660, tip_y=1770, ph_y=340, out_dy=0)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
BX, BY, BW, BH = 540, 1330, 380, 520   # sampul (setengah lebar = BW)

_c = {}
def star8(d, cx, cy, r, col, w=3):
    pts = []
    for k in range(16):
        a = math.pi * k / 8 - math.pi / 2; rr = r if k % 2 == 0 else r * 0.62
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, outline=col, width=w)


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (12, 24, 22)), (0.6, (20, 38, 34)), (1, (10, 20, 18))])
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 1700, W, H), fill=(40, 30, 24))
    for k in range(0, W, 90): d.line([(k, 1700), (k + 40, H)], fill=(50, 38, 30), width=3)
    _c["bg"] = bg
    cov = Image.new("RGBA", (BW, BH), (30, 70, 56, 255)); cd = ImageDraw.Draw(cov)
    cd.rectangle((14, 14, BW - 15, BH - 15), outline=(200, 160, 80), width=4)
    cd.rectangle((30, 30, BW - 31, BH - 31), outline=(200, 160, 80), width=2)
    _c["cover"] = cov
    # lapisan ornamen terpisah (dinyalakan bertahap)
    orn = []
    for ring in range(4):
        L = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); od = ImageDraw.Draw(L)
        cx, cy = BW / 2, BH / 2
        if ring == 0: star8(od, cx, cy, 70, ACC + (255,), 5); od.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=ACC + (255,))
        elif ring == 1:
            for k in range(8):
                a = math.pi * k / 4; star8(od, cx + 120 * math.cos(a), cy + 120 * math.sin(a), 30, ACC + (255,), 3)
        elif ring == 2: od.ellipse((cx - 170, cy - 170, cx + 170, cy + 170), outline=ACC + (255,), width=3)
        else:
            for (x, y) in ((50, 50), (BW - 50, 50), (50, BH - 50), (BW - 50, BH - 50)): star8(od, x, y, 22, ACC + (255,), 3)
        orn.append(L)
    _c["orn"] = orn
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    close = ease(clamp((P - 0.12) / 0.38))     # buku menutup antara 12%–50%
    glow = clamp((P - 0.45) / 0.5)
    bx = 540 - (BW / 2) * close
    d = ImageDraw.Draw(c)
    # bayangan
    d.ellipse((bx - BW - 40, BY + BH / 2 - 10, bx + BW + 40, BY + BH / 2 + 40), fill=(8, 14, 12))
    # halaman kanan (diam)
    if close < 1:
        d.rectangle((bx, BY - BH / 2 + 10, bx + BW - 10, BY + BH / 2 - 10), fill=(244, 236, 214))
        for k in range(10): d.line([(bx + 40, BY - BH / 2 + 70 + k * 40), (bx + BW - 50, BY - BH / 2 + 70 + k * 40)], fill=(214, 204, 180), width=3)
    # sampul belakang (bawah, kanan)
    # halaman-halaman berbalik (sebelum menutup)
    for k in range(3):
        u = clamp((t * 0.18 + k / 3) % 1) if P < 0.12 else 1.0
        if close >= 1: break
        ang = math.pi * (1 - u) * (1 - close)
        xr = bx + (BW - 10) * math.cos(ang)
        d.polygon([(bx, BY - BH / 2 + 10), (xr, BY - BH / 2 + 10 - 18 * math.sin(ang)), (xr, BY + BH / 2 - 10 - 18 * math.sin(ang)), (bx, BY + BH / 2 - 10)], fill=mix((236, 226, 200), (250, 244, 228), k / 3))
    # sampul depan berputar dari kiri ke kanan menutup
    ang = math.pi * (1 - close)
    cw = BW * abs(math.cos(ang))
    face = A["cover"].copy()
    for i, L in enumerate(A["orn"]):
        q = clamp(glow * 4 - i)
        if q > 0:
            L2 = L.copy(); L2.putalpha(L.getchannel("A").point(lambda v, q=q: int(v * q))); face.alpha_composite(L2)
    if cw > 4:
        if math.cos(ang) >= 0:
            img = face.resize((int(cw), BH)); c.alpha_composite(img, (int(bx), int(BY - BH / 2)))
        else:
            img = Image.new("RGBA", (int(cw), BH), (26, 60, 48, 255)); c.alpha_composite(img, (int(bx - cw), int(BY - BH / 2)))
            d = ImageDraw.Draw(c); (cw > 24) and d.rectangle((bx - cw + 10, BY - BH / 2 + 10, bx - 6, BY + BH / 2 - 10), fill=(244, 236, 214))
            for k in range(10): d.line([(bx - cw + 40, BY - BH / 2 + 70 + k * 40), (bx - 40, BY - BH / 2 + 70 + k * 40)], fill=(214, 204, 180), width=3) if cw > 90 else None
    d = ImageDraw.Draw(c)
    d.rectangle((bx - 8, BY - BH / 2, bx + 8, BY + BH / 2), fill=(22, 52, 42))
    if glow > 0:
        paste(c, radial_glow(260, (255, 220, 140, 120), 1.6), bx + BW / 2, BY, glow * (0.8 + 0.2 * math.sin(t * 1.5)))
        d = ImageDraw.Draw(c)
        for k in range(int(24 * glow)):
            ph = (t * 0.06 + k * 0.083) % 1
            x = bx + BW / 2 + 260 * math.sin(k * 2.7) * (0.5 + 0.5 * ph); y = BY + 100 - ph * 600
            r = 3 + 2 * math.sin(k) ** 2
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 226, 150, int(230 * (1 - ph))))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (800, 3000, 0.003), 2451)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("paper" if i < 3 else ("sparkle" if i % 2 else "bead"), 2452 + i), st + 0.3, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2480)
    return finish(x, s, SEQ, rv=(2.4, 0.3))


CAPTION = make_caption2(E, "📖", PH,
    "Mahasuci Rabbmu, Rabb Yang Mahaperkasa, dari apa yang mereka sifatkan. Salam sejahtera atas para rasul. Segala puji bagi Allah, Rabb semesta alam.",
    "Allah Ta'ala berfirman: \"Mahasuci Rabbmu, Rabb Yang Mempunyai keperkasaan, dari apa yang mereka katakan. Dan kesejahteraan dilimpahkan atas para rasul. Dan segala puji bagi Allah, Rabb seru sekalian alam.\" (QS. Ash-Shaffat: 180-182)",
    "#episodepenutup #tasbih #alhamdulillah #doaquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 245, "Penutup yang", "Sempurna", "subhaana rabbika rabbil ‘izzati", INK, ACC, 140, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
