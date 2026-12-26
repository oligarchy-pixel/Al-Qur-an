"""180 · Dzikir di bukit Shafa & Marwah "Laa ilaaha illallaahu wahdah, anjaza wa‘dah…" (HR. Muslim no. 1218; QS. Al-Baqarah: 158). Gaya: diagram garis sa‘i bergaya blueprint hangat — titik cahaya berjalan bolak-balik tujuh kali antara dua bukit, meninggalkan jejak; zona lampu hijau di tengah; air Zamzam memancar di akhir."""
from common import *
from rich import *

NAME = "180_dzikir_shafa_marwah"
INK = (236, 244, 248); ACC = (120, 220, 190); BG = (16, 40, 52)
PH = [("لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "Laa ilaaha illallaahu wahdahu laa syariika lah", "Tiada ilah yang berhak disembah selain Allah semata, tiada sekutu bagi-Nya", 82),
      ("لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ", "lahul mulku wa lahul hamdu wa huwa ‘alaa kulli syai-in qadiir", "milik-Nya kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu", 70),
      ("لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ أَنْجَزَ وَعْدَهُ", "Laa ilaaha illallaahu wahdah, anjaza wa‘dah", "Tiada ilah selain Allah semata, Dia menepati janji-Nya", 84),
      ("وَنَصَرَ عَبْدَهُ وَهَزَمَ الْأَحْزَابَ وَحْدَهُ", "wa nashara ‘abdah, wa hazamal ahzaaba wahdah", "menolong hamba-Nya, dan mengalahkan pasukan sekutu sendirian", 84)]
REPS = 2
E = dict(no=180, title="Dzikir di Shafa & Marwah", sub="Mengikuti jejak kesabaran Hajar",
         story=[("Seorang ibu di lembah tandus,", "bayinya menangis kehausan…"),
                ("Hajar berlari dari bukit ke bukit,", "tujuh kali, penuh harap kepada Allah"),
                ("Allah memancarkan Zamzam,", "dan langkahnya menjadi ibadah hingga kiamat")],
         words=[("وَحْدَهُ", "semata / sendiri"), ("أَنْجَزَ وَعْدَهُ", "menepati janji-Nya"), ("نَصَرَ عَبْدَهُ", "menolong hamba-Nya"),
                ("هَزَمَ", "mengalahkan"), ("الْأَحْزَابَ", "pasukan sekutu")],
         points=["Di atas Shafa dan Marwah: menghadap kiblat, bertakbir, dan membaca dzikir ini 3 kali, berdoa di antaranya.",
                 "Sa‘i tujuh kali: dari Shafa ke Marwah dihitung satu.",
                 "Pelajaran Hajar: usaha maksimal + yakin penuh, pertolongan Allah pasti datang."],
         msg=("Allah tidak menyia-nyiakan", "hamba yang berusaha dan berharap kepada-Nya"),
         dalil="Allah Ta‘ala berfirman: “Sesungguhnya Shafa dan Marwah merupakan sebagian syiar (agama) Allah.” (QS. Al-Baqarah: 158)\n\nJabir radhiyallahu ‘anhu menceritakan haji Nabi: beliau naik ke Shafa hingga melihat Ka‘bah, menghadap kiblat, mentauhidkan Allah dan bertakbir, lalu membaca dzikir ini tiga kali dengan berdoa di antaranya; kemudian melakukan hal yang sama di Marwah.",
         src="QS. AL-BAQARAH: 158 · HR. MUSLIM NO. 1218", says="", panel=(10, 28, 38), dsize=37, dot_y=720)
SEQ, T = plan(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.3)
DUR = T["DUR"]
Y0, XA, XB = 1230, 170, 910

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (12, 34, 46)), (1, (20, 50, 62))])
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=(28, 58, 72), width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=(28, 58, 72), width=1)
    for x in range(0, W, 200): d.line([(x, 0), (x, H)], fill=(36, 70, 86), width=2)
    for y in range(0, H, 200): d.line([(0, y), (W, y)], fill=(36, 70, 86), width=2)
    # koridor
    d.rectangle((XA, Y0 - 150, XB, Y0 + 150), outline=(140, 200, 210), width=3)
    d.line([(XA, Y0), (XB, Y0)], fill=(70, 120, 134), width=2)
    # zona hijau
    gx0, gx1 = 460, 620
    z = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(z).rectangle((gx0, Y0 - 150, gx1, Y0 + 150), fill=(80, 220, 130, 50))
    bg.alpha_composite(z)
    d.line([(gx0, Y0 - 170), (gx0, Y0 + 170)], fill=(100, 230, 150), width=4); d.line([(gx1, Y0 - 170), (gx1, Y0 + 170)], fill=(100, 230, 150), width=4)
    d.text((540, Y0 + 200), "zona lampu hijau · lari-lari kecil (laki-laki)", font=font("sans", 22, 600), fill=(120, 220, 160), anchor="mm")
    # bukit (kontur)
    for cx, name in ((XA, "SHAFA"), (XB, "MARWAH")):
        for r in range(30, 150, 24): d.ellipse((cx - r, Y0 - r * 0.8, cx + r, Y0 + r * 0.8), outline=(170, 210, 200), width=2)
        d.text((cx, Y0 - 210), name, font=font("sans", 32, 700), fill=INK, anchor="mm")
    d.line([(XA, Y0 + 260), (XB, Y0 + 260)], fill=(140, 200, 210), width=2)
    for x in (XA, XB): d.line([(x, Y0 + 245), (x, Y0 + 275)], fill=(140, 200, 210), width=2)
    d.text((540, Y0 + 290), "± 450 m · 7 putaran", font=font("sans", 24, 600), fill=(170, 210, 220), anchor="mm")
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    laps = 7 * (1.0 if cov else clamp(P * 1.0))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    full = int(laps)
    for k in range(full + 1):
        f = 1.0 if k < full else laps - full
        if f <= 0: continue
        y = Y0 - 120 + k * 40
        x0, x1 = (XA, XB) if k % 2 == 0 else (XB, XA)
        xe = x0 + (x1 - x0) * f
        ld.line([(x0, y), (xe, y)], fill=ACC + (220,), width=5)
        if k > 0:
            yp = y - 40
            ld.line([(x0, yp), (x0, y)], fill=ACC + (140,), width=3)
        ld.text((x0 + (18 if x0 == XA else -18), y), str(k + 1), font=font("sans", 22, 700), fill=ACC + (255,), anchor="mm")
        if k == full and not cov:
            paste(L, radial_glow(30, (200, 255, 230, 255), 2), xe, y)
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(4))); c.alpha_composite(L)
    # zamzam
    zz = 1.0 if cov else clamp((t - T["T1"] + 2) / 3)
    if zz > 0:
        for q in range(5):
            r = (40 + q * 30 + (t * 30) % 30) * zz
            paste(c, radial_glow(int(r) + 2, (120, 200, 255, int(120 * zz * (1 - q / 5))), 3), XA, Y0 + 420)
        paste(c, text_img("ZAMZAM", "sans", 28, (170, 220, 255), weight=700, track=6), XA, Y0 + 420, zz)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((87.3, 0.4), (130.8, 0.3), (174.6, 0.2), (220, 0.08)), 0.011, (120, 900, 0.008), 1801)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1802 + i), st, 0.06, (-1) ** i * 0.4)
    m = len(x); u = np.arange(m) / SR
    water = noise_bed(DUR, 400, 4000, seed=1803, lfo=0.5, depth=0.6) * 0.008
    env = np.clip((u - T["T1"] + 2) / 3, 0, 1) * np.clip((T["PTS"][0] - u) / 2, 0, 1)
    x = (x + water * env[:, None]).astype(np.float32)
    place(s, sfx("drop", 1810), T["T1"] - 1.5, 0.12)
    rich_sfx(s, T, E["words"], E["points"], 1880)
    return finish(x, s, SEQ)


CAPTION = make_caption(180, "Dzikir di Bukit Shafa & Marwah", "💧", PH,
    "Tiada ilah yang berhak disembah selain Allah semata, tiada sekutu bagi-Nya, milik-Nya kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu. Tiada ilah selain Allah semata, Dia menepati janji-Nya, menolong hamba-Nya, dan mengalahkan pasukan sekutu sendirian.",
    "Allah Ta'ala berfirman: \"Sesungguhnya Shafa dan Marwah merupakan sebagian syiar (agama) Allah.\" (QS. Al-Baqarah: 158)\nRasulullah shallallahu 'alaihi wa sallam membaca dzikir ini 3 kali di atas Shafa dan Marwah, berdoa di antaranya. (HR. Muslim no. 1218)",
    E["words"], E["points"], "#sai #shafamarwah #umrah #haji #hajar #zamzam")


def cover(im):
    std_cover(im, BG, 180, "Dzikir di", "Shafa & Marwah", "mengikuti jejak kesabaran Hajar", INK, ACC, 110, 110)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
