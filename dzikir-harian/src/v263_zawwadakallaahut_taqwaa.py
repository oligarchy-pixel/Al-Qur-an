"""263 · Doa untuk orang yang hendak bepergian: “Zawwadakallaahut taqwaa, wa ghafara dzanbak, wa yassara lakal khaira haitsumaa kunt” (HR. At-Tirmidzi no. 3444 — hasan, dari Anas bin Malik).
Gaya: koper kulit vintage bertempel stiker perjalanan — tiga label bergaya stiker hotel kuno (Takwa, Ampunan, Kebaikan) menempel satu per satu, tali kulit mengencang, tiket dan peta kecil di sampingnya."""
from rich3 import *

NAME = "263_zawwadakallaahut_taqwaa"
INK = (52, 38, 30); ACC = (190, 74, 50); BG = (234, 222, 198)
PH = [("زَوَّدَكَ اللَّهُ التَّقْوَى", "Zawwadakallaahut taqwaa", "Semoga Allah membekalimu dengan takwa", 112),
      ("وَغَفَرَ ذَنْبَكَ", "wa ghafara dzanbak", "mengampuni dosamu", 112),
      ("وَيَسَّرَ لَكَ الْخَيْرَ حَيْثُمَا كُنْتَ", "wa yassara lakal khaira haitsumaa kunt", "dan memudahkan kebaikan untukmu di mana pun engkau berada", 94)]
REPS = 5
E = dict(no=263, title="Bekal Terbaik untuk Musafir", sub="Doa untuk orang yang hendak bepergian",
         story=[("Seorang lelaki datang kepada Rasulullah shallallahu ‘alaihi wa sallam:", "“Wahai Rasulullah, aku hendak bepergian, berilah aku bekal.”"),
                ("Beliau bersabda: “Semoga Allah membekalimu dengan takwa.”", "Ia berkata: “Tambahkan lagi.” — “Dan mengampuni dosamu.”"),
                ("“Tambahkan lagi.” Beliau bersabda:", "“Dan memudahkan kebaikan untukmu di mana pun engkau berada.”")],
         words=[("زَوَّدَكَ", "membekalimu"), ("التَّقْوَى", "takwa"), ("غَفَرَ", "mengampuni"),
                ("يَسَّرَ", "memudahkan"), ("حَيْثُمَا كُنْتَ", "di mana pun engkau berada")],
         tips=["Antar kepergian saudaramu dengan doa", "Takwa adalah bekal yang tak pernah habis",
               "Minta didoakan sebelum bepergian", "Bepergian adalah kesempatan berbuat baik",
               "Jaga shalat di perjalanan", "Doakan juga yang merantau dan mudik"],
         msg=("Koper boleh penuh pakaian,", "tetapi bekal terbaik adalah takwa"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu: Seorang lelaki datang kepada Nabi shallallahu ‘alaihi wa sallam dan berkata: “Wahai Rasulullah, aku hendak bepergian, maka berilah aku bekal.” Beliau bersabda: “Zawwadakallaahut taqwaa.” Ia berkata: “Tambahkan.” Beliau bersabda: “Wa ghafara dzanbak.” Ia berkata: “Tambahkan.” Beliau bersabda: “Wa yassara lakal khaira haitsumaa kunt.”",
         src="HR. AT-TIRMIDZI NO. 3444", says="", dsize=36,
         virt=[("Berbekallah, dan sesungguhnya sebaik-baik bekal adalah takwa.", "QS. AL-BAQARAH: 197"),
               ("Tiga doa yang mustajab tanpa diragukan: doa orang yang dizalimi, doa musafir, dan doa orang tua untuk anaknya.", "HR. ABU DAWUD NO. 1536")],
         when=[("SAAT MENGANTAR KEPERGIAN", "Mendoakan saudara yang bepergian"),
               ("SAAT MELEPAS PERANTAU", "Anak yang merantau, kerabat yang mudik"),
               ("SAAT BERPAMITAN", "Saling mendoakan kebaikan")],
         points=["Bekal paling utama yang didoakan adalah takwa.",
                 "Doa ini bertingkat: takwa, ampunan, lalu kemudahan kebaikan.",
                 "Mendoakan musafir adalah bentuk kasih sayang sesama muslim."],
         reflect="Jika hidup ini sebuah perjalanan, bekal apa yang sudah kumasukkan ke dalam koperku?",
         panel=(240, 230, 210, 246), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 0.95, 2, 3, 3)
DUR = T["DUR"]
SX0, SY0, SX1, SY1 = 170, 1030, 910, 1580
STICK = [("TAKWA", "BEKAL TERBAIK", (52, 98, 140), (370, 1200), -8, "circle"),
         ("AMPUNAN", "DOSA DIHAPUS", (190, 74, 50), (700, 1250), 7, "rect"),
         ("KEBAIKAN", "DI MANA PUN", (70, 130, 90), (540, 1440), -3, "oval")]
_c = {}


def sticker(label, sub, col, shape):
    im = Image.new("RGBA", (300, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if shape == "circle":
        d.ellipse((50, 10, 250, 210), fill=(246, 236, 212, 255)); d.ellipse((62, 22, 238, 198), fill=col + (255,))
    elif shape == "rect":
        d.rounded_rectangle((10, 40, 290, 180), 16, fill=(246, 236, 212, 255)); d.rounded_rectangle((22, 52, 278, 168), 10, fill=col + (255,))
    else:
        d.ellipse((10, 40, 290, 180), fill=(246, 236, 212, 255)); d.ellipse((22, 52, 278, 168), fill=col + (255,))
    a = text_img(label, "serif", 40, (250, 240, 220, 255), weight=700)
    b = text_img(sub, "sans", 18, (250, 230, 190, 255), weight=700)
    im.alpha_composite(a, ((300 - a.width) // 2, 100 - a.height // 2 - 8))
    im.alpha_composite(b, ((300 - b.width) // 2, 128))
    return im


def assets():
    if _c: return _c
    n = value_noise(W, H, 50, 3, 2631)
    arr = np.array(BG)[None, None] * (0.94 + 0.08 * n[..., None])
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    sh = blur_shape((W, H), lambda m: m.rounded_rectangle((SX0 + 20, SY0 + 30, SX1 + 20, SY1 + 30), 40, fill=255), 20, (40, 30, 20), 140)
    bg.alpha_composite(sh)
    d = ImageDraw.Draw(bg)
    # pegangan
    d.rounded_rectangle((W / 2 - 110, SY0 - 90, W / 2 + 110, SY0 + 10), 30, outline=(90, 56, 34), width=22)
    # badan koper
    n2 = value_noise(SX1 - SX0, SY1 - SY0, 30, 3, 2632)
    leather = np.array((150, 92, 52))[None, None] * (0.85 + 0.25 * n2[..., None])
    lim = Image.fromarray(np.clip(leather, 0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", lim.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, lim.width - 1, lim.height - 1), 40, fill=255)
    lim.putalpha(m); bg.alpha_composite(lim, (SX0, SY0))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((SX0, SY0, SX1, SY1), 40, outline=(80, 48, 28), width=6)
    d.line([(SX0 + 20, SY0 + 70), (SX1 - 20, SY0 + 70)], fill=(110, 66, 38), width=4)
    for x in (SX0 + 40, SX1 - 40):
        for y in (SY0 + 40, SY1 - 40):
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(214, 176, 100))
    # tiket di bawah
    d.polygon([(640, 1650), (930, 1630), (940, 1720), (650, 1740)], fill=(246, 236, 212), outline=(120, 90, 60))
    d.text((670, 1662), "TIKET · PERJALANAN", font=font("mono", 22), fill=(120, 60, 40))
    _c["bg"] = bg
    _c["st"] = [sticker(*s[:3], s[5]) for s in STICK]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    g = [0.9] * 3 if cov else gprog(t, SEQ, len(PH), REPS)
    d = ImageDraw.Draw(c)
    # tali kulit mengencang
    strap = clamp(P * 1.2)
    for x in (330, 750):
        d.rectangle((x - 22, SY0 - 6, x + 22, SY0 + (SY1 - SY0 + 12) * strap), fill=(100, 60, 36))
        if strap >= 1: d.rectangle((x - 30, SY0 + 260, x + 30, SY0 + 300), outline=(214, 176, 100), width=6)
    for k, st in enumerate(STICK):
        q = clamp(P * 3.3 - k * 1.05)
        if q <= 0: continue
        im = A["st"][k].rotate(st[4] + (1 - q) * 25, expand=True, resample=Image.BICUBIC)
        sc = 1.0 + (1 - ease(q)) * 0.6
        paste(c, im, st[3][0], st[3][1] - (1 - ease(q)) * 120, min(1, q * 2), sc)
    top = vgrad(W, 760, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2630, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.2), (185, 0.05)), ("paper", "pop", "tick"))


CAPTION = make_caption2(E, "🧳", PH,
    "Semoga Allah membekalimu dengan takwa, mengampuni dosamu, dan memudahkan kebaikan untukmu di mana pun engkau berada.",
    "Dari Anas bin Malik radhiyallahu 'anhu: Seorang lelaki datang kepada Nabi shallallahu 'alaihi wa sallam dan berkata: \"Wahai Rasulullah, aku hendak bepergian, maka berilah aku bekal.\" Beliau bersabda: \"Zawwadakallaahut taqwaa.\" Ia berkata: \"Tambahkan.\" Beliau bersabda: \"Wa ghafara dzanbak.\" Ia berkata: \"Tambahkan.\" Beliau bersabda: \"Wa yassara lakal khaira haitsumaa kunt.\" (HR. At-Tirmidzi no. 3444)",
    "#doamusafir #safar #takwa #sunnahnabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 263, "Bekal Terbaik", "untuk Musafir", "zawwadakallaahut taqwaa", INK, ACC, 130, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
