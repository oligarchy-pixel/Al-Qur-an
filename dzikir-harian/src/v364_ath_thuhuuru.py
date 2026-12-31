"""364 · Bersuci separuh iman — “Ath-thuhuuru syathrul iimaan” (HR. Muslim no. 223). Ketika seorang muslim berwudhu dan membasuh wajahnya, keluarlah dari wajahnya setiap dosa yang dilihat matanya bersama air atau tetes air terakhir (HR. Muslim no. 244). Allah memuji penduduk Quba yang suka bersuci (QS. At-Taubah: 108).
Gaya: gelembung sabun iridesen di latar teal gelap — tetes-tetes air jatuh dari atas; gelembung-gelembung berwarna pelangi (interferensi lapisan tipis) naik perlahan, masing-masing membawa titik noda kecil; saat pecah, noda itu luruh dan lenyap; permukaan air di bawah beriak bening. Tanpa sosok manusia."""
from rich3 import *

NAME = "364_ath_thuhuuru"
INK = (226, 244, 246); ACC = (140, 230, 230); BG = (10, 40, 50)
PH = [("الطُّهُورُ شَطْرُ الْإِيمَانِ", "Ath-thuhuuru syathrul iimaan", "Bersuci adalah separuh iman", 112)]
REPS = 14
E = dict(no=364, title="Bersuci Separuh Iman", sub="Dosa berguguran bersama tetes air",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: bersuci adalah separuh iman.", "Kebersihan lahir membuka jalan kebersihan batin."),
                ("Ketika seorang muslim membasuh wajahnya saat wudhu,", "keluarlah dosa pandangan matanya bersama tetes air terakhir."),
                ("Begitu pula tangan dan kakinya,", "hingga ia keluar dalam keadaan bersih dari dosa.")],
         words=[("الطُّهُورُ", "bersuci"), ("شَطْرُ", "separuh"), ("الْإِيمَانِ", "iman"),
                ("الْمُتَطَهِّرِينَ", "orang-orang yang bersuci"), ("وُضُوء", "wudhu")],
         tips=["Jaga wudhu sepanjang hari", "Sempurnakan wudhu dengan tertib",
               "Bersihkan badan, pakaian, dan tempat shalat", "Gunakan air secukupnya, jangan boros",
               "Bersiwak dan merapikan diri", "Berdoa setelah wudhu"],
         msg=("Air membasuh badan", "taubat membasuh hati"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya Allah menyukai orang-orang yang bertaubat dan menyukai orang-orang yang menyucikan diri.”",
         src="QS. AL-BAQARAH: 222", says="", dsize=46,
         virt=[("Jika seorang muslim berwudhu lalu membasuh wajahnya, keluarlah dari wajahnya setiap dosa yang ia lihat dengan matanya bersama air atau tetes air terakhir.", "HR. MUSLIM NO. 244"),
               ("Di dalamnya ada orang-orang yang suka menyucikan diri, dan Allah menyukai orang-orang yang menyucikan diri.", "QS. AT-TAUBAH: 108")],
         when=[("SEBELUM SHALAT", "Wudhu yang sempurna"),
               ("SEBELUM TIDUR", "Tidur dalam keadaan suci"),
               ("SEPANJANG HARI", "Jaga kebersihan")],
         points=["Bersuci adalah separuh iman.",
                 "Wudhu menggugurkan dosa-dosa kecil.",
                 "Allah mencintai orang yang menyucikan diri."],
         reflect="Sudahkah wudhuku sempurna dan khusyuk, bukan sekadar kebiasaan?",
         panel=(16, 52, 64, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
NB = 9


def bubble(r, hue0):
    s = int(r * 2 + 8)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    dx, dy = (xx - s / 2) / r, (yy - s / 2) / r
    rr = np.sqrt(dx ** 2 + dy ** 2)
    edge = np.clip((rr - 0.55) / 0.45, 0, 1) ** 2 * (rr <= 1)
    th = np.arctan2(dy, dx)
    h = (hue0 + 0.5 * rr + 0.15 * np.sin(th * 3) + 0.2 * dy) % 1
    rgb = np.stack([0.5 + 0.5 * np.cos(2 * np.pi * (h + k / 3)) for k in range(3)], -1)
    a = (edge * 200 + 18 * (rr <= 1)).clip(0, 255)
    arr = np.dstack([rgb * 255, a]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((s * 0.26, s * 0.2, s * 0.44, s * 0.32), fill=(255, 255, 255, 200))
    d.ellipse((s * 0.62, s * 0.66, s * 0.7, s * 0.72), fill=(255, 255, 255, 120))
    return im


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (8, 34, 44, 255)), (0.6, (12, 54, 66, 255)), (1, (16, 70, 84, 255))]))
    _c["bg"] = c
    _c["b"] = [bubble(r, h) for r, h in ((90, 0.0), (70, 0.33), (110, 0.66), (60, 0.15), (80, 0.5))]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # tetes air jatuh
    for k in range(10):
        u = ((tt * 0.35 + k * 0.137) % 1)
        x = 80 + (k * 131) % (W - 160)
        y = 900 + u * 760
        d.ellipse((x - 6, y - 6, x + 6, y + 10), fill=(170, 230, 240, int(200 * (1 - u))))
        d.polygon([(x - 5, y - 2), (x + 5, y - 2), (x, y - 18)], fill=(170, 230, 240, int(200 * (1 - u))))
    # permukaan air & riak
    d.rectangle((0, 1640, W, H), fill=(20, 90, 104))
    for k in range(3):
        r = ((tt * 40 + k * 120) % 360)
        cx = 300 + (int((tt * 40 + k * 120) // 360) * 233) % 500
        a = int(160 * (1 - r / 360))
        d.ellipse((cx - r, 1650 - r * 0.15, cx + r, 1650 + r * 0.15), outline=(160, 230, 240, a), width=3)
    # gelembung naik membawa noda
    for k in range(NB):
        per = 14 + (k % 3) * 3
        u = ((tt + k * 2.3) % per) / per
        im = A["b"][k % 5]
        r = im.width / 2
        x = 120 + (k * 113) % (W - 240) + 40 * math.sin(tt * 0.6 + k)
        y = 1640 - u * 720
        pop = u > 0.82
        if not pop:
            a = min(1, u * 8)
            paste(c, im, x, y, a, 1)
            d.ellipse((x - 9, y - 9 + r * 0.1, x + 9, y + 9 + r * 0.1), fill=(30, 30, 40, int(220 * a)))
        else:
            v = (u - 0.82) / 0.18
            for j in range(10):
                ang = j * math.pi / 5
                rr = r * (1 + v * 0.6)
                d.line([(x + rr * math.cos(ang), y + rr * math.sin(ang)), (x + (rr + 14) * math.cos(ang), y + (rr + 14) * math.sin(ang))], fill=(200, 250, 255, int(220 * (1 - v))), width=3)
            d.ellipse((x - 9 * (1 - v), y + r * 0.1 + v * 80 - 9 * (1 - v), x + 9 * (1 - v), y + r * 0.1 + v * 80 + 9 * (1 - v)), fill=(30, 30, 40, int(220 * (1 - v))))
    d.text((W / 2, 1700), "dosa berguguran bersama tetes air", font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3640, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("drop", "pop"))


CAPTION = make_caption2(E, "🫧", PH,
    "Bersuci adalah separuh iman.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Bersuci adalah separuh iman.\" (HR. Muslim no. 223)",
    "#bersuci #wudhu #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 364, "Bersuci", "Separuh Iman", "ath-thuhuuru syathrul iimaan", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
