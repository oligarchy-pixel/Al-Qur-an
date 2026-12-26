"""219 · Doa Nabi Yusuf saat digoda: “Rabbis sijnu ahabbu ilayya mimmaa yad‘uunanii ilaih, wa illaa tashrif ‘annii kaidahunna ashbu ilaihinna wa akum minal jaahiliin” (QS. Yusuf: 33).
Gaya: lorong pintu-pintu berlapis dalam perspektif satu titik — pintu-pintu tertutup satu per satu (pintu godaan), hanya jalan cahaya di ujung lorong yang tetap terbuka."""
from common import *
from rich2 import *

NAME = "219_rabbis_sijnu_ahabbu_ilayya"
INK = (240, 232, 220); ACC = (226, 180, 100); BG = (36, 24, 34)
PH = [("رَبِّ السِّجْنُ أَحَبُّ إِلَيَّ مِمَّا يَدْعُونَنِي إِلَيْهِ", "Rabbis sijnu ahabbu ilayya mimmaa yad‘uunanii ilaih", "Ya Rabbku, penjara lebih aku sukai daripada memenuhi ajakan mereka kepadaku", 66),
      ("وَإِلَّا تَصْرِفْ عَنِّي كَيْدَهُنَّ أَصْبُ إِلَيْهِنَّ وَأَكُنْ مِنَ الْجَاهِلِينَ", "wa illaa tashrif ‘annii kaidahunna ashbu ilaihinna wa akum minal jaahiliin", "Jika Engkau tidak menghindarkan tipu daya mereka dariku, aku akan cenderung kepada mereka dan termasuk orang yang bodoh", 60)]
REPS = 4
E = dict(no=219, title="Lebih Baik Penjara daripada Maksiat", sub="Doa Nabi Yusuf saat pintu-pintu godaan dikunci",
         story=[("Istri Al-‘Aziz menutup semua pintu", "dan mengajak Yusuf berbuat maksiat…"),
                ("Yusuf berlari ke arah pintu: “Ma‘aadzallaah!”", "Ancaman pun datang: patuh atau dipenjara"),
                ("Yusuf memilih penjara. Ia tidak mengandalkan kekuatannya,", "ia memohon Allah memalingkan godaan itu darinya")],
         words=[("السِّجْنُ", "penjara"), ("أَحَبُّ", "lebih kusukai"), ("تَصْرِفْ", "Engkau palingkan"),
                ("كَيْدَهُنَّ", "tipu daya mereka"), ("أَصْبُ", "aku cenderung"), ("الْجَاهِلِينَ", "orang-orang bodoh")],
         tips=["Tanpa pertolongan-Nya, aku pasti tergelincir", "Lebih baik sempit di dunia daripada celaka di akhirat",
               "Lari dari tempat dan pintu godaan", "Iman sejati: memilih Allah walau berat"],
         msg=("Kekuatan menahan godaan", "bukan dari diri, tetapi dari Allah"),
         dalil="Allah Ta’ala berfirman: “Yusuf berkata: ‘Wahai Rabbku, penjara lebih aku sukai daripada memenuhi ajakan mereka kepadaku. Dan jika tidak Engkau hindarkan dariku tipu daya mereka, tentu aku akan cenderung (untuk memenuhi keinginan mereka) dan tentulah aku termasuk orang-orang yang bodoh.’ Maka Rabbnya memperkenankan doa Yusuf dan Dia menghindarkan Yusuf dari tipu daya mereka.”",
         src="QS. YUSUF: 33–34", says="", dsize=36,
         virt=[("Allah langsung mengabulkan dan memalingkan tipu daya itu darinya.", "QS. YUSUF: 34"),
               ("Pemuda yang menolak ajakan maksiat karena takut kepada Allah dinaungi pada hari kiamat.", "HR. BUKHARI NO. 660 · MUSLIM NO. 1031")],
         when=[("SAAT DIGODA", "Ketika ajakan maksiat datang"),
               ("SAAT DIANCAM", "Ketika taat kepada Allah membawa risiko"),
               ("SAAT LEMAH", "Ketika merasa hati mulai cenderung")],
         how="Disertai usaha: menjauhi tempat godaan, seperti Yusuf berlari menuju pintu",
         points=["Mengakui kelemahan diri di hadapan Allah adalah kekuatan.",
                 "Pilihan yang sulit demi Allah berbuah kemuliaan.",
                 "Doa dan usaha menjauhi maksiat berjalan bersamaan."],
         reflect="Pintu godaan mana yang harus kututup hari ini, walau terasa berat?",
         panel=(30, 20, 28, 244), dot_y=795, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
VX, VY = 540, 1240     # titik hilang
ND = 8

_c = {}
def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(bg)
    # lantai & dinding lorong (perspektif)
    d.polygon([(0, H), (W, H), (VX + 60, VY + 80), (VX - 60, VY + 80)], fill=(70, 44, 52))
    d.polygon([(0, 820), (VX - 60, VY - 80), (VX - 60, VY + 80), (0, H)], fill=(56, 34, 44))
    d.polygon([(W, 820), (VX + 60, VY - 80), (VX + 60, VY + 80), (W, H)], fill=(56, 34, 44))
    d.polygon([(0, 820), (W, 820), (VX + 60, VY - 80), (VX - 60, VY - 80)], fill=(44, 28, 38))
    for k in range(1, 12):
        u = 1 - (k / 12) ** 1.6
        y = VY + 80 + (H - VY - 80) * u
        x0 = VX - 60 - (VX - 60) * u; x1 = VX + 60 + (W - VX - 60) * u
        d.line([(x0, y), (x1, y)], fill=(84, 54, 60), width=2)
    _c["bg"] = bg
    return _c


def wallpt(z, side, v):
    """Titik di dinding: z 0 (dekat) .. 1 (ujung), v 0 (lantai) .. 1 (plafon)."""
    f = (1 - 1 / (1 + 5 * z)) / (1 - 1 / 6)
    x = (0 if side < 0 else W) + ((VX - 60 if side < 0 else VX + 60) - (0 if side < 0 else W)) * f
    yb = H + (VY + 80 - H) * f; yt = 820 + (VY - 80 - 820) * f
    return x, yb + (yt - yb) * v


DOORS = [(side, 0.06 + j * 0.23) for j in range(4) for side in (-1, 1)]   # dekat -> jauh


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    gl = 0.4 + 0.6 * P
    paste(c, radial_glow(260, (255, 226, 160, 200), 2), VX, VY, gl)
    d = ImageDraw.Draw(c)
    d.rectangle((VX - 60, VY - 80, VX + 60, VY + 80), fill=mix((120, 90, 70), (255, 236, 190), gl))
    n = len(DOORS)
    for k, (side, z0) in enumerate(DOORS):
        z1 = z0 + 0.13
        q = 1.0 if cov else clamp(P * n * 1.08 - k)
        a0 = wallpt(z0, side, 0.0); a1 = wallpt(z0, side, 0.72); b0 = wallpt(z1, side, 0.0); b1 = wallpt(z1, side, 0.72)
        opening = [a0, a1, b1, b0]
        d.polygon(opening, fill=mix((255, 196, 150), (30, 20, 26), ease(q)))
        if q < 1:
            paste(c, radial_glow(int(abs(b0[0] - a0[0]) + 30), (255, 190, 140, 90), 2), (a0[0] + b0[0]) / 2, (a0[1] + a1[1]) / 2, 1 - q)
            d = ImageDraw.Draw(c)
        # daun pintu: berayun dari engsel (sisi jauh) ke arah lorong lalu menutup
        e = ease(q)
        sw = (1 - e) * 0.55
        tipx = a0[0] + (b0[0] + (VX - b0[0]) * 0.5 - a0[0]) * sw
        fx0 = (tipx, a0[1] + (b0[1] - a0[1]) * sw * 0.6 + 20 * sw)
        fx1 = (tipx, a1[1] + (b1[1] - a1[1]) * sw * 0.6 - 10 * sw)
        d.polygon([b0, b1, fx1, fx0], fill=mix((150, 92, 70), (122, 72, 58), e), outline=(90, 56, 48))
        fc = (110, 74, 60)
        d.line(opening + [opening[0]], fill=fc, width=max(2, int(6 * (1 - z0))))
        if q >= 1:
            kx = a0[0] + (b0[0] - a0[0]) * 0.2; ky = a0[1] + (a1[1] - a0[1]) * 0.45
            r = 7 * (1 - z0 * 0.8)
            d.ellipse((kx - r, ky - r, kx + r, ky + r), fill=ACC)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.polygon([(VX - 40, VY + 80), (VX + 40, VY + 80), (VX + 200, H), (VX - 200, H)], fill=(255, 220, 150, int(40 + 70 * P)))
    c.alpha_composite(L)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), 0.011, (200, 1200, 0.004), 2191)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("thump", 2192 + i), st + 0.3, 0.07, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2210)
    return finish(x, s, SEQ, rv=(2.2, 0.3))


CAPTION = make_caption2(E, "🚪", PH,
    "Ya Rabbku, penjara lebih aku sukai daripada memenuhi ajakan mereka kepadaku. Jika Engkau tidak menghindarkan tipu daya mereka dariku, aku akan cenderung kepada mereka dan termasuk orang-orang yang bodoh.",
    "Allah Ta'ala berfirman: \"Yusuf berkata: 'Wahai Rabbku, penjara lebih aku sukai daripada memenuhi ajakan mereka kepadaku. Dan jika tidak Engkau hindarkan dariku tipu daya mereka, tentu aku akan cenderung (untuk memenuhi keinginan mereka) dan tentulah aku termasuk orang-orang yang bodoh.' Maka Rabbnya memperkenankan doa Yusuf dan Dia menghindarkan Yusuf dari tipu daya mereka.\" (QS. Yusuf: 33-34)",
    "#doanabiyusuf #menahangodaan #hijrah #doaquran #pemuda")


def cover(im):
    std_cover(im, BG, 219, "Lebih Baik Penjara", "daripada Maksiat", "rabbis sijnu ahabbu ilayya", INK, ACC, 108, 108)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
