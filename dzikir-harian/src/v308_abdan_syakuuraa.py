"""308 · Ibadah malam Nabi hingga kakinya bengkak — “Afalaa akuunu ‘abdan syakuuraa” (HR. Bukhari no. 4837; Muslim no. 2820).
Gaya: kotak cahaya kertas potong berlapis (lightbox) — lapisan-lapisan siluet bukit, pohon kurma, dan kubah sederhana diterangi dari belakang; bulan bergeser sepanjang malam dan bintang berputar pelan, dari isya hingga sahar."""
from rich3 import *

NAME = "308_abdan_syakuuraa"
INK = (238, 236, 250); ACC = (150, 190, 255); BG = (14, 16, 38)
PH = [("أَفَلَا أَكُونُ عَبْدًا شَكُورًا", "Afalaa akuunu ‘abdan syakuuraa", "Tidakkah aku pantas menjadi hamba yang bersyukur?", 112)]
REPS = 13
E = dict(no=308, title="Hamba yang Bersyukur", sub="Shalat malam Rasulullah",
         story=[("Nabi shallallahu ‘alaihi wa sallam berdiri shalat malam", "begitu lama hingga kedua kakinya bengkak."),
                ("Aisyah bertanya: “Mengapa engkau melakukan ini, wahai Rasulullah,", "padahal Allah telah mengampuni dosamu?”"),
                ("Beliau menjawab dengan lembut:", "“Tidakkah aku pantas menjadi hamba yang bersyukur?”")],
         words=[("أَفَلَا", "tidakkah"), ("أَكُونُ", "aku menjadi"), ("عَبْدًا", "hamba"),
                ("شَكُورًا", "yang banyak bersyukur"), ("قَامَ", "berdiri (shalat)")],
         tips=["Mulai dengan dua rakaat saja", "Bangun di sepertiga malam terakhir",
               "Panjangkan bacaan sesuai kemampuan", "Ibadah sebagai syukur, bukan sekadar permintaan",
               "Tutup dengan witir", "Sedikit namun rutin lebih dicintai Allah"],
         msg=("Lapis demi lapis malam berlalu", "ibadah yang lahir dari rasa syukur"),
         dalil="Dari Aisyah radhiyallahu ‘anha: Nabi shallallahu ‘alaihi wa sallam shalat malam hingga kedua kakinya pecah-pecah. Aisyah berkata: “Mengapa engkau melakukan ini, padahal Allah telah mengampuni dosamu yang lalu dan yang akan datang?” Beliau bersabda: “Tidakkah aku pantas menjadi hamba yang bersyukur?”",
         src="HR. BUKHARI NO. 4837 · MUSLIM NO. 2820", says="", dsize=38,
         virt=[("Shalat yang paling utama setelah shalat wajib adalah shalat malam.", "HR. MUSLIM NO. 1163"),
               ("Allah Ta'ala berfirman: “Lambung mereka jauh dari tempat tidurnya; mereka berdoa kepada Rabbnya dengan rasa takut dan harap.”", "QS. AS-SAJDAH: 16")],
         when=[("SETELAH ISYA", "Waktu shalat malam dimulai"),
               ("SEPERTIGA MALAM TERAKHIR", "Waktu paling utama"),
               ("SEBELUM FAJAR", "Ditutup dengan witir")],
         points=["Ibadah Nabi lahir dari rasa syukur, bukan hanya rasa takut.",
                 "Shalat malam adalah shalat paling utama setelah yang wajib.",
                 "Kesungguhan dalam ibadah adalah wujud terima kasih kepada Allah."],
         reflect="Nikmat apa malam ini yang ingin kusyukuri dengan dua rakaat?",
         panel=(22, 24, 50, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.0) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def hills(y, amp, f, ph, col, seed, palms=0, dome=False):
    l = layer(); d = ImageDraw.Draw(l)
    pts = [(x, y - amp * (0.5 + 0.5 * math.sin(x / f + ph)) - amp * 0.3 * math.sin(x / (f * 0.37) + ph * 2)) for x in range(0, W + 10, 10)]
    d.polygon(pts + [(W, H), (0, H)], fill=col + (255,))
    rng = np.random.default_rng(seed)
    for k in range(palms):
        x = rng.uniform(60, W - 60); yy = y - amp * (0.5 + 0.5 * math.sin(x / f + ph)) - amp * 0.3 * math.sin(x / (f * 0.37) + ph * 2)
        h = rng.uniform(120, 200); lean = rng.uniform(-20, 20)
        d.line([(x, yy + 10), (x + lean * 0.5, yy - h * 0.5), (x + lean, yy - h)], fill=col + (255,), width=10, joint="curve")
        for a in np.linspace(-2.8, -0.3, 6):
            tx, ty = x + lean, yy - h
            d.line([(tx, ty), (tx + 50 * math.cos(a), ty + 30 * math.sin(a) + 10), (tx + 80 * math.cos(a), ty + 50 * math.sin(a) + 40)], fill=col + (255,), width=7, joint="curve")
    if dome:
        x = W * 0.68; yy = y - amp * 0.4
        d.rectangle((x - 110, yy - 90, x + 110, yy + 40), fill=col + (255,))
        d.pieslice((x - 90, yy - 180, x + 90, yy), 180, 360, fill=col + (255,))
        d.rectangle((x + 140, yy - 240, x + 170, yy + 40), fill=col + (255,))
        d.polygon([(x + 135, yy - 240), (x + 175, yy - 240), (x + 155, yy - 290)], fill=col + (255,))
        for k in range(3):
            d.rounded_rectangle((x - 70 + k * 55, yy - 60, x - 45 + k * 55, yy - 10), 10, fill=(255, 220, 150, 255))
    return l


def assets():
    if _c: return _c
    cols = [(78, 88, 160), (52, 58, 120), (32, 36, 82), (12, 12, 34)]
    _c["L"] = [hills(1300, 120, 160, 0.3, cols[0], 1),
               hills(1430, 110, 130, 1.7, cols[1], 2, 3),
               hills(1560, 90, 190, 2.9, cols[2], 3, 0, True),
               hills(1680, 60, 110, 4.1, cols[3], 4, 2)]
    shadows = []
    for l in _c["L"]:
        a = l.split()[3].filter(ImageFilter.GaussianBlur(14))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.6)))
        shadows.append(sh)
    _c["S"] = shadows
    G = []
    for l in _c["L"]:
        a = l.split()[3].filter(ImageFilter.GaussianBlur(22))
        g = Image.new("RGBA", (W, H), (230, 190, 220, 0)); g.putalpha(a.point(lambda v: int(min(v, 255 - v) * 0.9)))
        G.append(g)
    _c["G"] = G
    rng = np.random.default_rng(3081)
    _c["stars"] = [(rng.uniform(-700, 700), rng.uniform(-700, 700), rng.uniform(1, 3), rng.uniform(0, 6)) for _ in range(160)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.6 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    u = clamp(P)
    c = vgrad(W, H, [(0, BG + (255,)), (0.6, (30, 36, 80, 255)), (1, (60 + int(60 * u), 60 + int(30 * u), 110, 255))])
    # bintang berputar mengelilingi kutub
    l = layer(); d = ImageDraw.Draw(l)
    pole = (W / 2, 860); rot = tt * 0.004
    for x, y, r, ph in A["stars"]:
        a = math.atan2(y, x) + rot; R = math.hypot(x, y)
        px, py = pole[0] + R * math.cos(a), pole[1] + R * math.sin(a)
        if 800 < py < 1500:
            al = int(150 + 100 * math.sin(tt * 1.2 + ph))
            d.ellipse((px - r, py - r, px + r, py + r), fill=(240, 240, 255, al))
    c.alpha_composite(l)
    # bulan melintas dari kiri ke kanan sepanjang malam
    mx = 150 + (W - 300) * u; my = 1120 - 220 * math.sin(u * math.pi)
    paste(c, radial_glow(200, (210, 220, 255, 90), 1.3), mx, my, 1)
    d = ImageDraw.Draw(c)
    d.ellipse((mx - 55, my - 55, mx + 55, my + 55), fill=(244, 244, 236))
    d.ellipse((mx - 30, my - 66, mx + 80, my + 44), fill=c.getpixel((int(min(W - 1, mx + 120)), int(my)))[:3])
    for k, (lay, sh) in enumerate(zip(A["L"], A["S"])):
        dx = (k + 1) * 6 * math.sin(tt * 0.08)
        c.alpha_composite(A["G"][k], (int(dx), -24))
        c.alpha_composite(sh, (int(dx + 8), -10))
        c.alpha_composite(lay, (int(dx), 0))
    # jam kecil: malam berjalan
    labels = ["Isya", "Tengah malam", "Sepertiga akhir", "Sahar"]
    i = min(3, int(u * 4))
    d = ImageDraw.Draw(c)
    d.text((W / 2, 1700), labels[i], font=font("serif", 34, 700), fill=(220, 226, 255), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3080, ((46.2, 0.4), (69.3, 0.3), (92.5, 0.12), (138.6, 0.04)), ("bead", "sparkle"))


CAPTION = make_caption2(E, "🌙", PH,
    "Tidakkah aku pantas menjadi hamba yang bersyukur?",
    "Aisyah bertanya mengapa beliau shalat malam hingga kakinya bengkak, padahal telah diampuni. Beliau menjawab: \"Afalaa akuunu 'abdan syakuuraa.\" (HR. Bukhari no. 4837; Muslim no. 2820)",
    "#qiyamullail #tahajjud #syukur #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 308, "Hamba yang", "Bersyukur", "afalaa akuunu ‘abdan syakuuraa", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
