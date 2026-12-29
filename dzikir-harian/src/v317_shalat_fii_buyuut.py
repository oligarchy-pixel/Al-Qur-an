"""317 · Kebiasaan Nabi: shalat sunnah di rumah — “Ij‘aluu min shalaatikum fii buyuutikum wa laa tattakhidzuuhaa qubuuraa” (HR. Bukhari no. 432; Muslim no. 777); sebaik-baik shalat seseorang di rumahnya kecuali yang wajib (HR. Bukhari no. 731).
Gaya: rumah boneka penampang (dollhouse cross-section) — rumah dua lantai dengan empat ruangan; sajadah kecil muncul di setiap ruangan satu per satu dan ruangan itu menyala hangat, rumah gelap berubah menjadi rumah bercahaya."""
from rich3 import *

NAME = "317_shalat_fii_buyuut"
INK = (60, 44, 36); ACC = (210, 120, 70); BG = (226, 232, 238)
PH = [("اجْعَلُوا مِنْ صَلَاتِكُمْ فِي بُيُوتِكُمْ", "Ij‘aluu min shalaatikum fii buyuutikum", "Jadikanlah sebagian shalat kalian di rumah kalian", 96),
      ("وَلَا تَتَّخِذُوهَا قُبُورًا", "wa laa tattakhidzuuhaa qubuuraa", "dan jangan jadikan rumah kalian seperti kuburan", 116)]
REPS = 6
E = dict(no=317, title="Rumah yang Bercahaya", sub="Shalat sunnah Rasulullah di rumah",
         story=[("Nabi shallallahu ‘alaihi wa sallam shalat wajib", "berjamaah di masjid."),
                ("Namun sebagian besar shalat sunnahnya", "beliau kerjakan di rumah."),
                ("Beliau bersabda: jangan jadikan rumah kalian", "seperti kuburan yang sunyi dari shalat…")],
         words=[("اجْعَلُوا", "jadikanlah"), ("صَلَاتِكُمْ", "shalat kalian"), ("بُيُوتِكُمْ", "rumah-rumah kalian"),
                ("تَتَّخِذُوهَا", "kalian jadikan ia"), ("قُبُورًا", "kuburan")],
         tips=["Kerjakan rawatib ba‘diyah di rumah", "Siapkan sudut shalat yang bersih di rumah",
               "Ajak anak melihat dan ikut shalat", "Shalat witir dan tahajjud di rumah",
               "Bacalah Al-Baqarah agar rumah terjaga", "Rumah yang hidup dengan dzikir dan shalat"],
         msg=("Satu per satu ruangan menyala", "rumah yang hidup dengan shalat"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Jadikanlah sebagian shalat kalian di rumah kalian, dan jangan jadikan rumah kalian seperti kuburan.”",
         src="HR. BUKHARI NO. 432 · MUSLIM NO. 777", says="", dsize=44,
         virt=[("Shalatlah wahai manusia di rumah kalian, karena sebaik-baik shalat seseorang adalah di rumahnya, kecuali shalat wajib.", "HR. BUKHARI NO. 731"),
               ("Apabila salah seorang dari kalian selesai shalat di masjid, hendaklah ia menjadikan bagian dari shalatnya untuk rumahnya; Allah menjadikan kebaikan di rumahnya karena shalat itu.", "HR. MUSLIM NO. 778")],
         when=[("SHALAT RAWATIB", "Terutama ba‘diyah setelah pulang dari masjid"),
               ("SHALAT MALAM", "Tahajjud dan witir di rumah"),
               ("SHALAT DHUHA", "Di rumah atau tempat kerja")],
         points=["Sebaik-baik shalat sunnah adalah di rumah.",
                 "Rumah tanpa shalat diibaratkan kuburan.",
                 "Shalat di rumah mendatangkan kebaikan bagi penghuninya."],
         reflect="Ruangan mana di rumahku yang belum pernah menjadi tempat sujud?",
         panel=(232, 236, 242, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
HX0, HX1, HY0, HY1 = 140, 940, 1080, 1680
ROOMS = [(HX0 + 20, 1100 + 0, 520, 1370, "Kamar"), (540, 1100, HX1 - 20, 1370, "Ruang baca"),
         (HX0 + 20, 1390, 520, 1660, "Ruang keluarga"), (540, 1390, HX1 - 20, 1660, "Dapur")]
WALLS = [(250, 210, 190), (200, 220, 200), (220, 210, 236), (240, 226, 190)]
_c = {}


def rug(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h), fill=(150, 40, 50))
    d.rectangle((6, 6, w - 6, h - 6), outline=(230, 190, 110), width=3)
    d.polygon([(14, h * 0.4), (w / 2, 10), (w - 14, h * 0.4)], outline=(230, 190, 110))
    return im


def frame(t):
    cov = FLAGS["cover"]
    P = 0.8 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    if "rug" not in _c: _c["rug"] = rug(140, 70)
    c = vgrad(W, H, [(0, BG + (255,)), (0.6, (60, 70, 100, 255)), (1, (30, 34, 56, 255))])
    d = ImageDraw.Draw(c)
    # bintang di langit malam
    rng = np.random.default_rng(3171)
    for k in range(50):
        x, y = rng.uniform(0, W), rng.uniform(860, 1080)
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(240, 240, 255, int(120 + 100 * math.sin(tt + k))))
    # atap
    d.polygon([(HX0 - 50, HY0), (W / 2, 880), (HX1 + 50, HY0)], fill=(140, 70, 50))
    d.polygon([(HX0 - 30, HY0 - 6), (W / 2, 900), (HX1 + 30, HY0 - 6)], outline=(100, 50, 36), width=6)
    # badan rumah (penampang)
    d.rectangle((HX0, HY0, HX1, HY1), fill=(110, 80, 60))
    n_on = clamp(P / 0.85) * 4
    for k, ((x0, y0, x1, y1, lab), wc) in enumerate(zip(ROOMS, WALLS)):
        q = clamp(n_on - k)
        dark = tuple(int(v * 0.3) for v in wc)
        col = tuple(int(dark[i] + (wc[i] - dark[i]) * q) for i in range(3))
        d.rectangle((x0, y0, x1, y1), fill=col)
        d.rectangle((x0, y1 - 24, x1, y1), fill=tuple(int(v * 0.7) for v in col))  # lantai
        # perabot siluet sederhana
        if k == 0: d.rectangle((x0 + 20, y1 - 90, x0 + 170, y1 - 24), fill=tuple(int(v * 0.75) for v in col))
        if k == 1:
            for j in range(4): d.rectangle((x1 - 150 + j * 30, y0 + 60, x1 - 128 + j * 30, y0 + 160), fill=tuple(int(v * (0.6 + 0.1 * j)) for v in col))
        if k == 2: d.rounded_rectangle((x0 + 210, y1 - 110, x1 - 20, y1 - 24), 20, fill=tuple(int(v * 0.75) for v in col))
        if k == 3: d.rectangle((x1 - 160, y1 - 140, x1 - 20, y1 - 24), fill=tuple(int(v * 0.75) for v in col))
        # lampu gantung
        lx = (x0 + x1) / 2
        d.line([(lx, y0), (lx, y0 + 40)], fill=(60, 50, 40), width=3)
        d.chord((lx - 30, y0 + 30, lx + 30, y0 + 70), 180, 360, fill=(255, 220, 140) if q > 0 else (90, 80, 70))
        if q > 0:
            paste(c, radial_glow(150, (255, 210, 130, int(90 * q)), 1.2), lx, y0 + 80, 1)
            d = ImageDraw.Draw(c)
            # sajadah muncul
            r = _c["rug"]
            paste(c, r, (x0 + 110) if k in (1, 3) else (x1 - 110), y1 - 40, q)
            d = ImageDraw.Draw(c)
        d.text((x0 + 16, y0 + 12), lab, font=font("sans", 22, 700), fill=(255, 255, 255, int(120 + 135 * q)) if q > 0 else (170, 160, 150))
    # lantai pemisah & dinding
    d.rectangle((HX0, 1370, HX1, 1390), fill=(110, 80, 60)); d.rectangle((520, HY0, 540, HY1), fill=(110, 80, 60))
    d.rectangle((HX0 - 60, HY1, HX1 + 60, HY1 + 30), fill=(70, 90, 60))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3170, ((58.3, 0.4), (87.3, 0.3), (116.5, 0.15), (174.6, 0.05)), ("pop", "bead"))


CAPTION = make_caption2(E, "🏠", PH,
    "Jadikanlah sebagian shalat kalian di rumah kalian, dan jangan jadikan rumah kalian seperti kuburan.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Ij'aluu min shalaatikum fii buyuutikum wa laa tattakhidzuuhaa qubuuraa.\" (HR. Bukhari no. 432; Muslim no. 777)",
    "#shalatsunnah #rumahislami #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 317, "Rumah yang", "Bercahaya", "ij‘aluu min shalaatikum fii buyuutikum", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
