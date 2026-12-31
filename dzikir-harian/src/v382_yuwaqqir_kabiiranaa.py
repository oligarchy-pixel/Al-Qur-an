"""382 · Menghormati yang tua, menyayangi yang muda — “Laisa minnaa man lam yarham shaghiiranaa wa yuwaqqir kabiiranaa” (HR. Tirmidzi no. 1919; Abu Dawud no. 4943).
Gaya: lukisan tinta sumi-e di kertas washi — sebuah bonsai tua dengan batang berkelok dan berlumut ditulis dengan sapuan kuas; di sampingnya tunas muda yang rapuh. Ranting tua perlahan condong memberi naungan dari hujan tinta, dan tunas muda tumbuh dengan daun yang menghadap pohon tua; stempel merah hanko di pojok. Tanpa sosok manusia."""
from rich3 import *

NAME = "382_yuwaqqir_kabiiranaa"
INK = (30, 30, 30); ACC = (190, 40, 40); BG = (240, 234, 220)
PH = [("لَيْسَ مِنَّا مَنْ لَمْ يَرْحَمْ صَغِيرَنَا وَيُوَقِّرْ كَبِيرَنَا", "Laisa minnaa man lam yarham shaghiiranaa wa yuwaqqir kabiiranaa", "Bukan golongan kami orang yang tidak menyayangi yang kecil dan tidak menghormati yang besar", 70)]
REPS = 9
E = dict(no=382, title="Hormati yang Tua, Sayangi yang Muda", sub="Akar tua menaungi tunas baru",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: bukan golongan kami", "orang yang tidak menyayangi yang kecil dan tidak menghormati yang besar."),
                ("Beliau mencium cucunya Al-Hasan, lalu Al-Aqra' berkata: aku punya sepuluh anak dan tak pernah menciumnya.", "Beliau bersabda: siapa tidak menyayangi, tidak disayangi."),
                ("Saat utusan datang, beliau bersabda: “Kabbir, kabbir”,", "dahulukan yang lebih tua untuk berbicara.")],
         words=[("لَيْسَ مِنَّا", "bukan golongan kami"), ("يَرْحَمْ", "menyayangi"), ("صَغِيرَنَا", "yang kecil di antara kami"),
                ("يُوَقِّرْ", "menghormati"), ("كَبِيرَنَا", "yang besar di antara kami")],
         tips=["Dahulukan orang tua dalam berbicara", "Beri tempat duduk kepada yang lebih tua",
               "Sapa anak-anak dengan lembut", "Dengarkan nasihat orang yang lebih tua",
               "Jangan meremehkan pendapat anak", "Kunjungi kakek dan nenek"],
         msg=("Yang tua menaungi, yang muda menghormati", "tumbuh bersama dalam rahmat"),
         dalil="Allah Ta'ala berfirman: “Dan rendahkanlah dirimu terhadap keduanya dengan penuh kasih sayang, dan ucapkanlah: Wahai Tuhanku, sayangilah keduanya sebagaimana mereka berdua telah mendidik aku pada waktu kecil.”",
         src="QS. AL-ISRA': 24", says="", dsize=38,
         virt=[("Termasuk mengagungkan Allah adalah memuliakan muslim yang beruban.", "HR. ABU DAWUD NO. 4843"),
               ("Siapa yang tidak menyayangi, tidak akan disayangi.", "HR. BUKHARI NO. 5997")],
         when=[("DI MAJELIS", "Dahulukan yang tua"),
               ("DI RUMAH", "Sayangi yang kecil"),
               ("DI JALAN", "Bantu lansia")],
         points=["Menyayangi yang kecil dan menghormati yang besar tanda umat Rasulullah.",
                 "Memuliakan orang beruban bagian dari mengagungkan Allah.",
                 "Kasih sayang dibalas kasih sayang."],
         reflect="Kapan terakhir aku memuliakan orang tua dan menyayangi anak kecil dengan sengaja?",
         panel=(246, 242, 230, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def brush(d, pts, w0, w1, col=(30, 30, 30, 235)):
    n = len(pts)
    for i in range(n - 1):
        w = w0 + (w1 - w0) * i / (n - 1)
        d.line([pts[i], pts[i + 1]], fill=col, width=max(1, int(w)))
        d.ellipse((pts[i][0] - w / 2, pts[i][1] - w / 2, pts[i][0] + w / 2, pts[i][1] + w / 2), fill=col)


def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 3, 3821)
    c = Image.fromarray(np.clip(np.stack([232 + 12 * n, 226 + 12 * n, 210 + 12 * n], -1), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    # pot
    d.polygon([(150, 1560), (560, 1560), (520, 1640), (190, 1640)], fill=(60, 50, 46))
    d.rectangle((130, 1540, 580, 1562), fill=(40, 34, 30))
    # batang tua
    trunk = [(360, 1545), (330, 1470), (380, 1390), (330, 1300), (400, 1220), (460, 1170)]
    sm = []
    for i in range(len(trunk) - 1):
        for k in range(10):
            u = k / 10
            sm.append((trunk[i][0] + (trunk[i + 1][0] - trunk[i][0]) * u, trunk[i][1] + (trunk[i + 1][1] - trunk[i][1]) * u))
    brush(d, sm, 54, 18)
    for (x, y) in ((340, 1460), (370, 1370), (350, 1290)):
        d.arc((x - 20, y - 14, x + 20, y + 14), 200, 340, fill=(240, 234, 220), width=3)
    d.ellipse((340, 1520, 420, 1548), fill=(70, 100, 60, 200))
    _c["bg"] = c.filter(ImageFilter.GaussianBlur(0.6))
    rng = np.random.default_rng(3822)
    _c["rain"] = [(rng.uniform(560, 1000), rng.uniform(0, 1), rng.uniform(0.08, 0.16)) for _ in range(26)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.7 if cov else (tt / 40.0) % 1
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    fade = 1 - ease(clamp((cyc - 0.93) / 0.07))
    lean = ease(clamp((cyc - 0.15) / 0.3)) * fade
    grow = ease(clamp((cyc - 0.3) / 0.45)) * fade
    # cabang tua yang memanjang dan condong ke arah tunas
    bx0, by0 = 460, 1170
    tipx = 560 + 260 * lean + 6 * math.sin(tt * 0.5); tipy = 1130 + 40 * lean
    pts = [(bx0 + (tipx - bx0) * u, by0 + (tipy - by0) * u - 50 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 24)]
    brush(d, pts, 18, 5)
    # bantalan daun (gaya sumi-e: gumpalan tinta pucat)
    for k, (u, r) in enumerate(((0.3, 60), (0.6, 70), (0.95, 80))):
        x, y = pts[int(u * 23)]
        d.ellipse((x - r, y - r * 0.55 - 30, x + r, y + r * 0.45 - 30), fill=(70, 90, 60, 150))
        d.ellipse((x - r * 0.6, y - r * 0.4 - 40, x + r * 0.5, y + r * 0.2 - 40), fill=(40, 60, 40, 170))
    d.ellipse((200, 1080, 380, 1180), fill=(70, 90, 60, 150))
    d.ellipse((240, 1070, 340, 1140), fill=(40, 60, 40, 170))
    # tunas muda di tanah
    gx, gy = 800, 1640
    d.rectangle((640, 1640, 980, 1660), fill=(80, 70, 60, 180))
    h = 60 + 170 * grow
    sp = [(gx + 18 * math.sin(u * 2 + tt * 0.6) * u - 30 * grow * u * u, gy - h * u) for u in np.linspace(0, 1, 14)]
    brush(d, sp, 8, 3, (60, 90, 50, 240))
    for k in range(1 + int(4 * grow)):
        x, y = sp[min(13, 4 + k * 2)]
        side = -1 if k % 2 == 0 else 1
        d.ellipse((x + side * 6 - (34 if side < 0 else 0), y - 12, x + side * 6 + (34 if side > 0 else 0), y + 8), fill=(80, 120, 60, 220))
    # hujan tinta: berhenti di bawah naungan
    shelter_x0, shelter_x1 = tipx - 120, tipx + 80
    for (x, y0, sp_) in A["rain"]:
        y = 1000 + ((y0 + tt * sp_) % 1) * 640
        if shelter_x0 < x < shelter_x1 and y > tipy and lean > 0.6:
            continue
        d.line([(x, y), (x - 4, y + 22)], fill=(40, 40, 50, 120), width=2)
    # hanko
    d.rounded_rectangle((900, 1000, 980, 1080), 6, fill=ACC)
    d.text((940, 1040), "رحمة", font=font("naskh", 30), fill=(250, 240, 230), anchor="mm")
    lab = "yang tua menaungi" if grow < 0.7 else "yang muda tumbuh menghormati"
    d.text((W / 2, 1712), lab, font=font("hand", 42), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3820, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("drop", "pen"))


CAPTION = make_caption2(E, "🌳", PH,
    "Sayangi yang kecil, hormati yang besar.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Bukan termasuk golongan kami orang yang tidak menyayangi yang kecil di antara kami dan tidak menghormati yang besar di antara kami.\" (HR. Tirmidzi no. 1919; Abu Dawud no. 4943)",
    "#adab #hormatiorangtua #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 382, "Hormati yang Tua", "Sayangi yang Muda", "wa yuwaqqir kabiiranaa", INK, ACC, 104, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
