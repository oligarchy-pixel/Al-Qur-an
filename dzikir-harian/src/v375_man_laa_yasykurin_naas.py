"""375 · Berterima kasih kepada manusia — “Man laa yasykurin naasa laa yasykurullaah” (HR. Abu Dawud no. 4811; Tirmidzi no. 1954). Siapa yang diberi kebaikan lalu mengucapkan “Jazaakallaahu khairan”, ia telah sungguh-sungguh memuji (HR. Tirmidzi no. 2035).
Gaya: diorama kertas berlapis sebuah ngarai — gelombang suara “terima kasih” dipantulkan dinding-dinding ngarai, berlapis-lapis kembali sebagai gema yang membesar dan berubah menjadi cahaya keemasan yang naik ke langit (syukur kepada Allah). Tanpa sosok manusia."""
from rich3 import *

NAME = "375_man_laa_yasykurin_naas"
INK = (60, 36, 30); ACC = (210, 110, 50); BG = (252, 232, 206)
PH = [("مَنْ لَا يَشْكُرُ النَّاسَ لَا يَشْكُرُ اللهَ", "Man laa yasykurin naasa laa yasykurullaah", "Siapa yang tidak berterima kasih kepada manusia, ia tidak bersyukur kepada Allah", 92)]
REPS = 10
E = dict(no=375, title="Berterima Kasih kepada Manusia", sub="Gema terima kasih sampai ke langit",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam mengajarkan:", "siapa yang tidak berterima kasih kepada manusia, ia tidak bersyukur kepada Allah."),
                ("Beliau membalas hadiah dengan hadiah,", "dan mendoakan orang yang berbuat baik kepadanya."),
                ("Beliau bersabda: siapa yang diberi kebaikan lalu berkata", "“Jazaakallaahu khairan”, ia telah sungguh-sungguh memuji.")],
         words=[("يَشْكُرُ", "berterima kasih, bersyukur"), ("النَّاسَ", "manusia"), ("اللهَ", "Allah"),
                ("جَزَاكَ", "semoga membalasmu"), ("خَيْرًا", "dengan kebaikan")],
         tips=["Ucapkan terima kasih dengan tulus", "Doakan Jazaakallaahu khairan",
               "Balas kebaikan walau sederhana", "Sebut jasa orang di hadapan orang lain",
               "Berterima kasih kepada orang tua dan guru", "Jangan lupakan kebaikan lama"],
         msg=("Terima kasih kepada manusia", "bergema menjadi syukur kepada Allah"),
         dalil="Allah Ta'ala berfirman: “Dan (ingatlah) ketika Tuhanmu memaklumkan: Sesungguhnya jika kamu bersyukur, niscaya Aku akan menambah (nikmat) kepadamu.”",
         src="QS. IBRAHIM: 7", says="", dsize=44,
         virt=[("Siapa yang diberi kebaikan lalu berkata kepada pelakunya: Jazaakallaahu khairan, sungguh ia telah sangat memuji.", "HR. TIRMIDZI NO. 2035"),
               ("Siapa yang berbuat baik kepada kalian, balaslah. Jika tidak mampu, doakanlah hingga kalian merasa telah membalasnya.", "HR. ABU DAWUD NO. 1672")],
         when=[("SAAT DIBANTU", "Ucapkan terima kasih"),
               ("SAAT DIBERI", "Balas dan doakan"),
               ("SETIAP HARI", "Syukuri nikmat Allah")],
         points=["Berterima kasih kepada manusia bagian dari syukur kepada Allah.",
                 "Doa Jazaakallaahu khairan adalah pujian terbaik.",
                 "Syukur menambah nikmat."],
         reflect="Siapa yang belum sempat kuucapkan terima kasih atas kebaikannya?",
         panel=(254, 242, 226, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
SRC = (W / 2, 1600)
LAYERS = [((170, 90, 64), 0), ((200, 116, 80), 1), ((220, 140, 96), 2), ((240, 180, 130), 3)]


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    c.alpha_composite(vgrad(W, H, [(0, (250, 220, 180, 255)), (0.5, (252, 236, 210, 255)), (1, (240, 200, 160, 255))]))
    lay = []
    for k, (col, i) in enumerate(LAYERS):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        inset = 60 + k * 90
        left = [(0, 900 + k * 60)] + [(inset * 0.5 + 40 * math.sin(y / 60 + k) + (y - 900) * 0.12 * (k + 1) * 0.6, y) for y in range(900 + k * 60, 1720, 30)] + [(0, 1720)]
        right = [(W, 900 + k * 60)] + [(W - inset * 0.5 - 40 * math.sin(y / 70 + k * 2) - (y - 900) * 0.12 * (k + 1) * 0.6, y) for y in range(900 + k * 60, 1720, 30)] + [(W, 1720)]
        d.polygon(left, fill=col + (255,)); d.polygon(right, fill=col + (255,))
        sh = L.split()[3].filter(ImageFilter.GaussianBlur(10))
        shadow = Image.new("RGBA", (W, H), (60, 30, 20, 0)); shadow.putalpha(sh.point(lambda v: v * 0.35))
        lay.append((shadow, L))
    _c["bg"] = c; _c["lay"] = lay[::-1]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 22 if cov else t
    c = A["bg"].copy()
    for shadow, L in A["lay"]:
        c.alpha_composite(shadow, (8, 8)); c.alpha_composite(L)
    d = ImageDraw.Draw(c)
    # gelombang gema: dipancarkan berkala, memantul berlapis, membesar
    for k in range(6):
        u = ((tt / 2.5 + k / 6) % 1)
        r = 60 + u * 520
        a = int(200 * (1 - u))
        col = (int(250 - 40 * u), int(150 + 60 * u), int(80 + 60 * u))
        d.arc((SRC[0] - r, SRC[1] - r * 0.8, SRC[0] + r, SRC[1] + r * 0.8), 200, 340, fill=col + (a,), width=5)
    # cahaya naik
    for k in range(14):
        u = ((tt * 0.12 + k / 14) % 1)
        x = W / 2 + 200 * math.sin(k * 2.3 + tt * 0.3) * (1 - u * 0.5)
        y = 1500 - u * 620
        paste(c, radial_glow(22, (255, 220, 140, int(220 * math.sin(math.pi * u))), 1.6), x, y, 1)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((SRC[0] - 150, SRC[1] - 30, SRC[0] + 150, SRC[1] + 34), 22, fill=(255, 248, 236), outline=ACC, width=3)
    d.text(SRC, "terima kasih", font=font("hand", 40), fill=ACC, anchor="mm")
    word = ["jazaakallaahu khairan", "alhamdulillaah", "syukran"][int(tt / 6) % 3]
    a = int(255 * math.sin(math.pi * ((tt % 6) / 6)))
    d.text((W / 2, 1000), word, font=font("hand", 46), fill=INK + (a,), anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3750, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("sparkle", "whoosh"))


CAPTION = make_caption2(E, "🙏", PH,
    "Siapa yang tidak berterima kasih kepada manusia, ia tidak bersyukur kepada Allah.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Siapa yang tidak berterima kasih kepada manusia, ia tidak bersyukur kepada Allah.\" (HR. Abu Dawud no. 4811; Tirmidzi no. 1954)",
    "#terimakasih #syukur #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 375, "Berterima Kasih", "kepada Manusia", "man laa yasykurin naas", INK, ACC, 112, 112)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
