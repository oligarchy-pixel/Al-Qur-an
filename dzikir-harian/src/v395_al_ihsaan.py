"""395 · Ihsan — dalam hadits Jibril, Rasulullah ditanya tentang ihsan, beliau menjawab: “An ta‘budallaaha ka'annaka taraah, fa in lam takun taraahu fa innahu yaraak” (HR. Muslim no. 8; Bukhari no. 50). Episode penutup seri ini.
Gaya: observatorium malam — kubah observatorium terbuka perlahan; teleskop kuningan mengarah ke langit; pandangan melalui lensa (lingkaran besar) memperlihatkan nebula berwarna dan bintang-bintang yang semakin jelas saat fokus diputar; tulisan halus “Dia melihatmu” muncul di antara bintang. Tanpa sosok manusia."""
from rich3 import *

NAME = "395_al_ihsaan"
INK = (236, 232, 246); ACC = (200, 170, 255); BG = (10, 10, 26)
PH = [("أَنْ تَعْبُدَ اللهَ كَأَنَّكَ تَرَاهُ", "An ta‘budallaaha ka'annaka taraah", "Engkau beribadah kepada Allah seakan-akan engkau melihat-Nya", 100)]
REPS = 12
E = dict(no=395, title="Ihsan", sub="Beribadah seakan melihat-Nya",
         story=[("Seorang lelaki berpakaian sangat putih datang dan duduk di hadapan Rasulullah shallallahu ‘alaihi wa sallam.", "Ia bertanya tentang Islam, iman, dan ihsan."),
                ("Beliau menjawab tentang ihsan: engkau beribadah kepada Allah seakan melihat-Nya,", "jika engkau tidak melihat-Nya, sungguh Dia melihatmu."),
                ("Setelah ia pergi, beliau bersabda: itu adalah Jibril,", "datang mengajarkan agama kalian.")],
         words=[("تَعْبُدَ", "engkau beribadah"), ("كَأَنَّكَ", "seakan-akan engkau"), ("تَرَاهُ", "melihat-Nya"),
                ("يَرَاكَ", "Dia melihatmu"), ("الْإِحْسَانُ", "ihsan")],
         tips=["Hadirkan hati saat takbiratul ihram", "Perbaiki wudhu dengan sempurna",
               "Baca dengan tartil dan pahami maknanya", "Jaga amal saat sendirian",
               "Kerjakan pekerjaan dengan sebaik-baiknya", "Ingat Allah melihat setiap saat"],
         msg=("Engkau mungkin tak melihat-Nya", "tetapi Dia selalu melihatmu"),
         dalil="Allah Ta'ala berfirman: “Dan Dia bersama kamu di mana saja kamu berada. Dan Allah Maha Melihat apa yang kamu kerjakan.”",
         src="QS. AL-HADID: 4", says="", dsize=46,
         virt=[("Sesungguhnya Allah mewajibkan ihsan atas segala sesuatu.", "HR. MUSLIM NO. 1955"),
               ("Sesungguhnya Allah mencintai jika seseorang mengerjakan suatu pekerjaan, ia mengerjakannya dengan itqan (sempurna).", "HR. ATH-THABARANI (AL-AUSATH) NO. 897")],
         when=[("SAAT SHALAT", "Seakan melihat-Nya"),
               ("SAAT SENDIRI", "Dia melihatmu"),
               ("SAAT BEKERJA", "Kerjakan dengan ihsan")],
         points=["Ihsan adalah puncak tingkatan agama.",
                 "Merasa dilihat Allah menjaga amal.",
                 "Allah mewajibkan ihsan dalam segala hal."],
         reflect="Jika aku sungguh merasa dilihat Allah, apa yang akan kuubah dari ibadahku?",
         panel=(20, 18, 40, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
LX, LY, LR = 540, 1200, 250


def assets():
    if _c: return _c
    s = 2 * LR
    n1 = value_noise(s, s, 60, 4, 3951); n2 = value_noise(s, s, 30, 3, 3952)
    yy, xx = np.mgrid[0:s, 0:s]
    r = np.hypot(xx - s / 2, yy - s / 2) / (s / 2)
    neb = np.clip((n1 - 0.35) * 2.2 * (1 - r * 0.6), 0, 1)
    img = np.zeros((s, s, 3), np.float32)
    img += neb[..., None] * np.array([150, 70, 200]) + (n2 * neb)[..., None] * np.array([60, 140, 200])
    img += 14
    rng = np.random.default_rng(3953)
    _c["neb"] = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    st = Image.new("RGBA", (s, s), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for _ in range(140):
        x, y = rng.uniform(0, s), rng.uniform(0, s); rr = rng.uniform(1, 3.2)
        sd.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 250, 240, 255))
    _c["stars"] = st
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse((0, 0, s, s), fill=255)
    _c["mask"] = m
    rng2 = np.random.default_rng(3954)
    _c["bgstars"] = [(rng2.uniform(0, W), rng2.uniform(900, 1700), rng2.uniform(0.8, 2), rng2.uniform(0, 6)) for _ in range(80)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.75 if cov else (tt / 40.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    for (x, y, r, ph) in A["bgstars"]:
        a = int(160 * (0.5 + 0.5 * math.sin(tt + ph)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 220, 255, a))
    fade = 1 - ease(clamp((cyc - 0.93) / 0.07))
    focus = ease(clamp((cyc - 0.1) / 0.5)) * fade
    # pandangan lensa
    blur = 1 + (1 - focus) * 14
    view = A["neb"].copy()
    view.alpha_composite(A["stars"])
    view = view.rotate(tt * 1.5, resample=Image.BICUBIC)
    view = view.filter(ImageFilter.GaussianBlur(blur))
    br = 0.35 + 0.65 * focus
    view = Image.eval(view.convert("RGB"), lambda v: int(v * br)).convert("RGBA")
    # tanda silang bidik
    vd = ImageDraw.Draw(view)
    s = 2 * LR
    vd.line([(s / 2, 20), (s / 2, s - 20)], fill=(200, 200, 230, 80), width=1)
    vd.line([(20, s / 2), (s - 20, s / 2)], fill=(200, 200, 230, 80), width=1)
    c.paste(view, (LX - LR, LY - LR), A["mask"])
    d = ImageDraw.Draw(c)
    d.ellipse((LX - LR - 18, LY - LR - 18, LX + LR + 18, LY + LR + 18), outline=(190, 150, 80), width=18)
    d.ellipse((LX - LR - 30, LY - LR - 30, LX + LR + 30, LY + LR + 30), outline=(120, 90, 50), width=4)
    for k in range(48):
        a = k * 2 * math.pi / 48 + focus * 2
        r0 = LR + 22
        d.line([(LX + r0 * math.cos(a), LY + r0 * math.sin(a)), (LX + (r0 + 10) * math.cos(a), LY + (r0 + 10) * math.sin(a))], fill=(90, 60, 30), width=2)
    # tulisan di antara bintang
    if focus > 0.7:
        a = int(255 * (focus - 0.7) / 0.3)
        d.text((LX, LY + 120), "Dia melihatmu", font=font("hand", 46), fill=(240, 230, 255, a), anchor="mm")
    # skala fokus
    d.rounded_rectangle((200, 1560, 880, 1580), 10, fill=(40, 36, 70))
    d.rounded_rectangle((200, 1560, 200 + 680 * focus, 1580), 10, fill=ACC)
    d.text((540, 1620), "fokus" if focus < 0.98 else "jelas: seakan melihat-Nya", font=font("sans", 28, 700), fill=INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3950, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "🔭", PH,
    "Ihsan: beribadah kepada Allah seakan melihat-Nya.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda tentang ihsan: \"Engkau beribadah kepada Allah seakan-akan engkau melihat-Nya; jika engkau tidak melihat-Nya, maka sesungguhnya Dia melihatmu.\" (HR. Muslim no. 8; Bukhari no. 50)",
    "#ihsan #ikhlas #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 395, "Puncak Agama", "Ihsan", "ka'annaka taraah", INK, ACC, 118, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
