"""206 · “Afdhaludz dzikri laa ilaaha illallaah, wa afdhalud du‘aa-i alhamdulillaah” (HR. Tirmidzi no. 3383, Ibnu Majah no. 3800, hasan).
Gaya: mercusuar di tengah malam — sorot cahaya tauhid berputar menyapu laut gelap; perahu-perahu kecil menemukan arah, setiap “Laa ilaaha illallaah” memancarkan denyut cahaya."""
from common import *
from rich2 import *

NAME = "206_afdhaludz_dzikri_laa_ilaaha_illallaah"
INK = (236, 236, 228); ACC = (250, 210, 110); BG = (12, 20, 40)
LIA = ("لَا إِلَٰهَ إِلَّا اللهُ", "Laa ilaaha illallaah", "Tiada sesembahan yang benar selain Allah", 120)
HMD = ("الْحَمْدُ لِلَّهِ", "Alhamdulillaah", "Segala puji bagi Allah — doa yang paling utama", 120)
N = 9
PH = [LIA] * N + [HMD]
REPS = 1
E = dict(no=206, title="Dzikir Paling Utama, Doa Paling Utama", sub="Kalimat tauhid dan kalimat pujian",
         story=[("Ada banyak dzikir yang diajarkan Rasulullah,", "namun beliau menyebut satu sebagai yang paling utama…"),
                ("Kalimat yang menjadi kunci surga,", "pembeda antara iman dan kekafiran"),
                ("Dan doa yang paling utama ternyata bukan permintaan,", "melainkan pujian kepada Allah")],
         words=[("أَفْضَلُ", "paling utama"), ("الذِّكْرِ", "dzikir"), ("لَا إِلَٰهَ", "tiada sesembahan"),
                ("إِلَّا اللهُ", "selain Allah"), ("الدُّعَاءِ", "doa")],
         tips=["Kosongkan hati dari segala sandaran selain Allah", "Setiap “laa” meniadakan; setiap “illallaah” menetapkan",
               "Seperti mercusuar: tauhid menunjukkan arah hidup", "Tutup dengan pujian: doa yang paling utama"],
         msg=("Tauhid adalah cahaya penunjuk arah", "di tengah gelapnya lautan dunia"),
         dalil="“Dzikir yang paling utama adalah ‘Laa ilaaha illallaah,’ dan doa yang paling utama adalah ‘Alhamdulillaah.’”",
         src="HR. TIRMIDZI NO. 3383 · IBNU MAJAH NO. 3800 · HASAN", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", dsize=50,
         virt=[("Dzikir yang paling utama menurut sabda Rasulullah.", "HR. TIRMIDZI NO. 3383"),
               ("Kalimat terbaik yang diucapkan para nabi.", "HR. TIRMIDZI NO. 3585"),
               ("Siapa yang akhir ucapannya “Laa ilaaha illallaah” masuk surga.", "HR. ABU DAWUD NO. 3116")],
         when=[("SETIAP SAAT", "Dzikir paling ringan yang bisa diulang di mana saja"),
               ("SETELAH SHALAT", "Bersama tahlil dan pujian lainnya"),
               ("SAAT BERDOA", "Awali doa dengan memuji Allah (alhamdulillaah)")],
         how="Mengapa alhamdulillaah disebut doa? Karena orang yang memuji sedang meminta tambahan nikmat",
         points=["Perbarui iman dengan memperbanyak kalimat tauhid.",
                 "Pujian kepada Allah adalah bentuk doa yang paling indah.",
                 "Berharap akhir hayat ditutup dengan kalimat tauhid."],
         reflect="Jika hari ini adalah hari terakhirku, kalimat apa yang paling sering kuucapkan?",
         panel=(10, 16, 34, 244), dot_y=650, tip_y=1760, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.6) for p in PH], 1.4, 3, 3, 3)
DUR = T["DUR"]
LX, LY = 760, 1010   # lampu mercusuar

_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 16, 36)), (0.55, (20, 30, 60)), (0.6, (14, 26, 48)), (1, (6, 14, 28))])
    d = ImageDraw.Draw(bg); rng = np.random.default_rng(206)
    for _ in range(110):
        x, y = rng.uniform(0, W), rng.uniform(0, 1000); r = rng.uniform(0.8, 2.2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, int(rng.uniform(80, 220))))
    # tanjung batu
    d.polygon([(560, 1170), (640, 1120), (900, 1110), (1080, 1150), (1080, 1300), (520, 1300)], fill=(20, 24, 34))
    # menara bergaris
    tw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tw)
    top, bot = LY + 40, 1140
    for k in range(6):
        y0 = top + (bot - top) * k / 6; y1 = top + (bot - top) * (k + 1) / 6
        w0 = 34 + 36 * k / 6; w1 = 34 + 36 * (k + 1) / 6
        td.polygon([(LX - w0, y0), (LX + w0, y0), (LX + w1, y1), (LX - w1, y1)], fill=(236, 232, 224) if k % 2 == 0 else (190, 60, 60))
    td.rectangle((LX - 44, LY + 30, LX + 44, LY + 44), fill=(40, 40, 50))
    td.rectangle((LX - 30, LY - 30, LX + 30, LY + 30), outline=(40, 40, 50), width=6)
    td.polygon([(LX - 40, LY - 30), (LX + 40, LY - 30), (LX, LY - 80)], fill=(190, 60, 60))
    bg.alpha_composite(tw)
    _c["bg"] = bg
    return _c


def boat(c, x, y, s, lit):
    d = ImageDraw.Draw(c)
    d.polygon([(x - 40 * s, y), (x + 40 * s, y), (x + 28 * s, y + 14 * s), (x - 28 * s, y + 14 * s)], fill=(30, 30, 40))
    d.line([(x, y), (x, y - 50 * s)], fill=(30, 30, 40), width=max(2, int(3 * s)))
    d.polygon([(x + 2, y - 48 * s), (x + 2, y - 6 * s), (x + 30 * s, y - 6 * s)], fill=mix((60, 60, 80), (240, 230, 200), lit))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    # denyut cahaya tiap bacaan
    pulse = 0.0
    for s, e, _ in SEQ:
        pulse = max(pulse, math.exp(-max(0, t - s) * 1.5) if t >= s else 0)
    an = (t * 0.55) % (2 * math.pi) if not cov else 2.6
    L = Image.new("L", (W, H), 0); ld = ImageDraw.Draw(L)
    for sgn in (0, math.pi):
        a0 = an + sgn
        ln = 1400
        p1 = (LX + ln * math.cos(a0 - 0.12), LY + ln * 0.35 * math.sin(a0 - 0.12))
        p2 = (LX + ln * math.cos(a0 + 0.12), LY + ln * 0.35 * math.sin(a0 + 0.12))
        vis = 0.45 + 0.55 * max(0, math.cos(a0 - math.pi * 0.95)) if sgn == 0 else 0.25
        ld.polygon([(LX, LY), p1, p2], fill=int((70 + 90 * pulse) * vis * (0.6 + 0.4 * P)))
    beam = Image.new("RGBA", (W, H), (255, 236, 170, 255)); beam.putalpha(L.filter(ImageFilter.GaussianBlur(14)))
    c.alpha_composite(beam)
    paste(c, radial_glow(120 + int(60 * pulse), (255, 236, 170, 255), 1.6), LX, LY, 0.7 + 0.3 * pulse)
    d = ImageDraw.Draw(c)
    # laut berkilau
    for k in range(12):
        y = 1180 + k * 50
        x0 = (k * 97 + t * 18 * (1 + k % 3)) % W
        d.line([(x0, y), (x0 + 60 + k * 6, y)], fill=(80, 110, 160, 90), width=3)
    # perahu menemukan arah
    for i in range(4):
        u = clamp(P * 1.2 - i * 0.12)
        x = 120 + i * 120 + 260 * ease(u); y = 1500 + i * 70 - 200 * ease(u)
        boat(c, x, y + 4 * math.sin(t * 1.4 + i), 1.0 + 0.2 * i, u)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (150, 900, 0.009), 2061)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("thump" if i < N else "sparkle", 2062 + i), st + 0.1, 0.06 if i < N else 0.1)
    rich_sfx2(s, T, E, 2080)
    return finish(x, s, SEQ, rv=(2.2, 0.28))


CAPTION = make_caption2(E, "🗼", [LIA, HMD],
    "Tiada sesembahan yang benar selain Allah. Segala puji bagi Allah.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Dzikir yang paling utama adalah 'Laa ilaaha illallaah,' dan doa yang paling utama adalah 'Alhamdulillaah.'\" (HR. Tirmidzi no. 3383, Ibnu Majah no. 3800, hasan)",
    "#laailahaillallah #dzikirterbaik #tauhid #alhamdulillah #kalimattauhid")


def cover(im):
    std_cover(im, BG, 206, "Dzikir Paling Utama,", "Doa Paling Utama", "laa ilaaha illallaah · alhamdulillaah", INK, ACC, 100, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
