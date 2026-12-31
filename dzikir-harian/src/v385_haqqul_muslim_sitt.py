"""385 · Enam hak muslim atas muslim lainnya — “Haqqul muslimi ‘alal muslimi sitt”: jika bertemu ucapkan salam, jika mengundang penuhilah, jika meminta nasihat nasihatilah, jika bersin lalu memuji Allah doakanlah, jika sakit jenguklah, dan jika meninggal antarkanlah jenazahnya (HR. Muslim no. 2162).
Gaya: permata low-poly 3D — sebuah batu permata heksagonal berputar perlahan di atas latar gelap; setiap kali satu hak disebut, satu sisi permata menyala dengan warnanya sendiri; ketika keenam sisi menyala, permata memancarkan cahaya pelangi yang lembut. Tanpa sosok manusia."""
from rich3 import *

NAME = "385_haqqul_muslim_sitt"
INK = (236, 238, 246); ACC = (130, 220, 230); BG = (14, 16, 30)
PH = [("حَقُّ الْمُسْلِمِ عَلَى الْمُسْلِمِ سِتٌّ", "Haqqul muslimi ‘alal muslimi sitt", "Hak seorang muslim atas muslim lainnya ada enam", 104)]
REPS = 12
E = dict(no=385, title="Enam Hak Sesama Muslim", sub="Enam sisi yang membuat ukhuwah berkilau",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: hak muslim atas muslim lainnya ada enam.", ""),
                ("Jika bertemu ucapkan salam, jika diundang penuhilah,", "jika meminta nasihat berilah nasihat."),
                ("Jika bersin lalu memuji Allah doakanlah, jika sakit jenguklah,", "dan jika meninggal antarkanlah jenazahnya.")],
         words=[("حَقُّ", "hak"), ("سِتٌّ", "enam"), ("فَسَلِّمْ", "ucapkan salam"),
                ("فَعُدْهُ", "jenguklah dia"), ("فَاتَّبِعْهُ", "antarkanlah dia")],
         tips=["Ucapkan salam lebih dahulu", "Penuhi undangan saudaramu",
               "Nasihati dengan tulus dan rahasia", "Jawab bersin dengan yarhamukallaah",
               "Jenguk saudara yang sakit", "Antarkan jenazah dan doakan"],
         msg=("Enam hak yang ditunaikan", "membuat ukhuwah berkilau"),
         dalil="Allah Ta'ala berfirman: “Orang-orang yang beriman, laki-laki dan perempuan, sebagian mereka menjadi penolong bagi sebagian yang lain. Mereka menyuruh (berbuat) yang makruf dan mencegah dari yang mungkar.”",
         src="QS. AT-TAUBAH: 71", says="", dsize=40,
         virt=[("Siapa yang menjenguk orang sakit, ia senantiasa berada di taman surga hingga ia pulang.", "HR. MUSLIM NO. 2568"),
               ("Siapa yang menyaksikan jenazah hingga dishalatkan, baginya satu qirath; dan siapa yang menyaksikan hingga dimakamkan, baginya dua qirath.", "HR. BUKHARI NO. 1325")],
         when=[("SAAT BERTEMU", "Salam"),
               ("SAAT SAUDARA SAKIT", "Jenguk"),
               ("SAAT ADA JENAZAH", "Antarkan")],
         points=["Enam hak muslim adalah amalan harian yang mudah.",
                 "Menjenguk orang sakit seperti berada di taman surga.",
                 "Mengantar jenazah berpahala dua qirath."],
         reflect="Dari enam hak ini, mana yang paling sering kulupakan?",
         panel=(24, 26, 46, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY = 540, 1290
FACECOL = [(240, 90, 100), (250, 170, 70), (240, 220, 90), (90, 200, 130), (80, 170, 240), (170, 110, 240)]
LABS = ["salam", "undangan", "nasihat", "doa bersin", "jenguk", "jenazah"]


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.8 if cov else (tt / 42.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    fade = 1 - ease(clamp((cyc - 0.94) / 0.06))
    lit = [ease(clamp((cyc - 0.06 - k * 0.1) / 0.06)) * fade for k in range(6)]
    full = min(lit)
    if full > 0:
        ray = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ray)
        for k in range(6):
            th = tt * 0.2 + k * math.pi / 3
            col = FACECOL[k]
            d.polygon([(CX, CY), (CX + 900 * math.cos(th - 0.07), CY + 900 * math.sin(th - 0.07)), (CX + 900 * math.cos(th + 0.07), CY + 900 * math.sin(th + 0.07))], fill=col + (int(255 * full),))
        ray = ray.filter(ImageFilter.GaussianBlur(18)); ray.putalpha(ray.split()[3].point(lambda v: v * 0.5))
        c.alpha_composite(ray)
        paste(c, radial_glow(320, (200, 220, 255, int(90 * full)), 1.3), CX, CY, 1)
        d = ImageDraw.Draw(c)
    # permata: proyeksi heksagonal berputar (mahkota + paviliun)
    rot = tt * 0.25
    R, top_r = 230, 130
    tilt = 0.32
    faces = []
    for k in range(6):
        a0 = rot + k * math.pi / 3; a1 = a0 + math.pi / 3
        def P(r, a, h):
            return (CX + r * math.cos(a), CY + h + r * math.sin(a) * tilt)
        g0, g1 = P(R, a0, 0), P(R, a1, 0)
        t0, t1 = P(top_r, a0, -110), P(top_r, a1, -110)
        bot = (CX, CY + 230)
        depth = math.sin((a0 + a1) / 2)
        faces.append((depth, k, [t0, t1, g1, g0], [g0, g1, bot]))
    faces.sort()
    # meja atas
    table = [(CX + top_r * math.cos(rot + k * math.pi / 3), CY - 110 + top_r * math.sin(rot + k * math.pi / 3) * tilt) for k in range(6)]
    for depth, k, crown, pav in faces:
        shade = 0.55 + 0.45 * (depth + 1) / 2
        base = (70, 80, 110)
        col = tuple(int((base[i] * (1 - lit[k]) + FACECOL[k][i] * lit[k]) * shade) for i in range(3))
        col2 = tuple(int(v * 0.8) for v in col)
        if depth > -0.2:
            d.polygon(pav, fill=col2, outline=(200, 210, 240))
            d.polygon(crown, fill=col, outline=(220, 230, 250))
    d.polygon(table, fill=(150, 170, 210) if full < 0.5 else (230, 240, 255), outline=(230, 236, 255))
    # kilau
    sp = (tt * 0.6) % 1
    if sp < 0.2:
        x, y = table[1]
        s = math.sin(math.pi * sp / 0.2) * 26
        d.line([(x - s, y), (x + s, y)], fill=(255, 255, 255), width=3); d.line([(x, y - s), (x, y + s)], fill=(255, 255, 255), width=3)
    # label hak
    for k in range(6):
        x = 120 + (k % 3) * 420; y = 1620 + (k // 3) * 56
        x = [180, 540, 900][k % 3]
        a = 0.35 + 0.65 * lit[k]
        d.rounded_rectangle((x - 125, y - 22, x + 125, y + 22), 18, outline=FACECOL[k] + (int(255 * a),), width=2, fill=FACECOL[k] + (int(50 * lit[k]),))
        d.text((x, y), f"{k + 1}. {LABS[k]}", font=font("sans", 26, 700), fill=INK + (int(255 * a),), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3850, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "💎", PH,
    "Hak seorang muslim atas muslim lainnya ada enam.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Hak muslim atas muslim lainnya ada enam: jika engkau bertemu dengannya ucapkanlah salam, jika ia mengundangmu penuhilah, jika ia meminta nasihat berilah nasihat, jika ia bersin lalu memuji Allah doakanlah, jika ia sakit jenguklah, dan jika ia meninggal antarkanlah jenazahnya.\" (HR. Muslim no. 2162)",
    "#ukhuwah #hakmuslim #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 385, "Enam Hak", "Sesama Muslim", "haqqul muslimi ‘alal muslimi sitt", INK, ACC, 124, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
