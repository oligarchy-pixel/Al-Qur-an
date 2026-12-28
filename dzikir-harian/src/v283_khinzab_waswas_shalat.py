"""283 · Ta‘awwudz saat diganggu was-was dalam shalat: “A‘uudzu billaahi minasy syaithaanir rajiim” (HR. Muslim no. 2203) — gangguan setan Khinzab.
Gaya: seni glitch digital — motif sajadah dengan lengkung mihrab di layar, terganggu pergeseran warna dan pita-pita yang bergeser; setiap ta‘awwudz menenangkan sinyal hingga gambar jernih kembali."""
from rich3 import *

NAME = "283_khinzab_waswas_shalat"
INK = (236, 244, 240); ACC = (120, 220, 190); BG = (16, 22, 26)
PH = [("أَعُوذُ بِاللهِ", "A‘uudzu billaahi", "Aku berlindung kepada Allah", 116),
      ("مِنَ الشَّيْطَانِ الرَّجِيمِ", "minasy syaithaanir rajiim", "dari setan yang terkutuk", 110)]
REPS = 8
E = dict(no=283, title="Saat Was-was Mengganggu Shalat", sub="Nasihat Nabi tentang setan Khinzab",
         story=[("Utsman bin Abil ‘Ash mengadu kepada Nabi shallallahu ‘alaihi wa sallam:", "“Setan menghalangi antara aku dan shalatku.”"),
                ("“Ia mengacaukan bacaanku.”", "Beliau menjawab: “Itu setan bernama Khinzab.”"),
                ("“Jika engkau merasakannya, berlindunglah kepada Allah darinya,", "dan meludahlah (tiupan ringan) ke kiri tiga kali.”")],
         words=[("أَعُوذُ", "aku berlindung"), ("بِاللهِ", "kepada Allah"), ("الشَّيْطَانِ", "setan"),
                ("الرَّجِيمِ", "yang terkutuk"), ("خِنْزَبٌ", "Khinzab")],
         tips=["Jangan putus asa karena pikiran melayang", "Ucapkan ta‘awwudz lalu tiup ringan ke kiri tiga kali",
               "Pahami makna bacaan shalat", "Kurangi gangguan sebelum takbir",
               "Kembali fokus tanpa mengulang shalat", "Was-was adalah tanda iman yang dijaga"],
         msg=("Sinyal yang terganggu menjadi jernih", "saat hati berlindung kepada Allah"),
         dalil="Utsman bin Abil ‘Ash berkata: “Wahai Rasulullah, setan menghalangi antara aku dan shalatku serta mengacaukan bacaanku.” Beliau bersabda: “Itu adalah setan yang disebut Khinzab. Jika engkau merasakannya, berlindunglah kepada Allah darinya dan meludahlah ke kirimu tiga kali.” Ia berkata: “Aku melakukannya, lalu Allah menghilangkannya dariku.”",
         src="HR. MUSLIM NO. 2203", says="", dsize=38,
         virt=[("Sungguh beruntung orang-orang yang beriman, (yaitu) orang yang khusyuk dalam shalatnya.", "QS. AL-MU’MINUN: 1–2"),
               ("Dan jika setan mengganggumu dengan suatu godaan, maka berlindunglah kepada Allah.", "QS. AL-A‘RAF: 200")],
         when=[("SAAT SHALAT", "Ketika pikiran dikacaukan dan bacaan terganggu"),
               ("SAAT MEMBACA AL-QUR’AN", "Memulai dengan ta‘awwudz"),
               ("SAAT WAS-WAS DATANG", "Kembali kepada Allah, bukan menuruti bisikan")],
         points=["Gangguan dalam shalat adalah nyata dan Nabi memberi solusinya.",
                 "Utsman mengamalkannya, lalu Allah menghilangkan gangguan itu darinya.",
                 "Yang meludah adalah tiupan ringan ke kiri, tanpa mengotori tempat shalat."],
         reflect="Apa yang paling sering mencuri fokusku dalam shalat, dan bagaimana aku melawannya?",
         panel=(20, 28, 32, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
SX0, SY0, SW, SH = 110, 840, 860, 860
_c = {}


def rug():
    im = Image.new("RGB", (SW, SH), (24, 74, 68)); d = ImageDraw.Draw(im)
    d.rectangle((20, 20, SW - 20, SH - 20), outline=(220, 180, 100), width=8)
    d.rectangle((50, 50, SW - 50, SH - 50), outline=(180, 60, 60), width=6)
    # pola tepi
    for x in range(70, SW - 70, 40):
        d.polygon([(x, 64), (x + 20, 84), (x + 40, 64)], fill=(220, 180, 100))
        d.polygon([(x, SH - 64), (x + 20, SH - 84), (x + 40, SH - 64)], fill=(220, 180, 100))
    # lengkung mihrab
    d.rectangle((200, 340, SW - 200, SH - 120), fill=(150, 46, 52))
    d.ellipse((200, 160, SW - 200, 520), fill=(150, 46, 52))
    d.polygon([(SW / 2 - 60, 180), (SW / 2, 110), (SW / 2 + 60, 180)], fill=(150, 46, 52))
    d.rectangle((240, 360, SW - 240, SH - 150), outline=(230, 196, 120), width=4)
    d.arc((240, 200, SW - 240, 520), 180, 360, fill=(230, 196, 120), width=4)
    # lampu gantung
    d.line([(SW / 2, 230), (SW / 2, 330)], fill=(230, 196, 120), width=3)
    d.polygon([(SW / 2 - 30, 330), (SW / 2 + 30, 330), (SW / 2, 390)], fill=(240, 210, 130))
    for k in range(6):
        y = 440 + k * 40
        d.line([(300, y), (SW - 300, y)], fill=(170, 60, 64), width=2)
    return np.array(im)


def assets():
    if _c: return _c
    _c["rug"] = rug()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = Image.new("RGBA", (W, H), BG + (255,))
    base = A["rug"]
    # intensitas glitch: tinggi di awal, menurun; denyut acak
    pulse = 0.5 + 0.5 * math.sin(tt * 3.1) * math.sin(tt * 1.7)
    g = (1 - ease(P)) ** 1.3 * (0.4 + 0.6 * pulse)
    if cov: g = 0.05
    img = base.copy()
    rng = np.random.default_rng(int(tt * 12))
    if g > 0.02:
        nb = int(3 + 14 * g)
        for _ in range(nb):
            y0 = rng.integers(0, SH - 20); h = rng.integers(6, int(20 + 80 * g))
            sh = int(rng.integers(-1, 2) * rng.uniform(10, 140) * g)
            img[y0:y0 + h] = np.roll(img[y0:y0 + h], sh, axis=1)
        off = int(18 * g)
        r = np.roll(img[..., 0], off, axis=1); b = np.roll(img[..., 2], -off, axis=1)
        img = np.stack([r, img[..., 1], b], -1)
        noise = rng.integers(0, int(60 * g) + 1, (SH, SW, 1))
        img = np.clip(img.astype(int) + noise - 20 * g, 0, 255).astype(np.uint8)
    # garis pindai CRT
    img = img.astype(np.float32); img[::4] *= 0.86
    scr = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((SX0 - 30, SY0 - 30, SX0 + SW + 30, SY0 + SH + 30), 40, fill=(40, 46, 50), outline=(70, 78, 84), width=4)
    c.alpha_composite(scr, (SX0, SY0))
    paste(c, radial_glow(500, (120, 220, 190, 40), 1.4), W / 2, SY0 + SH / 2, 1 - g)
    # indikator sinyal
    bars = int(1 + 4 * ease(P))
    for k in range(5):
        x = SX0 + SW - 120 + k * 22; h = 12 + k * 10
        d.rectangle((x, SY0 + SH + 20 - h + 0, x + 14, SY0 + SH + 20), fill=ACC if k < bars else (70, 80, 84))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2830, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "drop"))


CAPTION = make_caption2(E, "📺", PH,
    "Aku berlindung kepada Allah dari setan yang terkutuk.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Itu adalah setan yang disebut Khinzab. Jika engkau merasakannya, berlindunglah kepada Allah darinya dan meludahlah ke kirimu tiga kali.\" (HR. Muslim no. 2203)",
    "#khusyuk #shalat #waswas #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 283, "Saat Was-was", "Mengganggu Shalat", "a‘uudzu billaahi minasy syaithaanir rajiim", INK, ACC, 120, 108)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
