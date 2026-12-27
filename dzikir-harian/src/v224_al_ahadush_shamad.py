"""224 · “Allaahumma innii as-aluka bi annii asyhadu annaka antallaahu laa ilaaha illaa anta, al-ahadush shamad, alladzii lam yalid wa lam yuulad, wa lam yakun lahuu kufuwan ahad” (HR. Abu Dawud no. 1493, At-Tirmidzi no. 3475; shahih).
Gaya: tinta hitam di kertas putih minimalis (sumi) — satu titik tinta menjadi lingkaran sempurna yang tak terputus; garis-garis lain memudar, hanya satu yang tetap."""
from common import *
from rich2 import *

NAME = "224_al_ahadush_shamad"
INK = (30, 30, 32); ACC = (176, 40, 40); BG = (246, 244, 238)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ بِأَنِّي أَشْهَدُ أَنَّكَ أَنْتَ اللهُ لَا إِلَٰهَ إِلَّا أَنْتَ", "Allaahumma innii as-aluka bi annii asyhadu annaka antallaahu laa ilaaha illaa ant", "Ya Allah, aku memohon kepada-Mu dengan kesaksianku bahwa Engkaulah Allah, tiada tuhan selain Engkau", 58),
      ("الْأَحَدُ الصَّمَدُ، الَّذِي لَمْ يَلِدْ وَلَمْ يُولَدْ", "al-ahadush shamad, alladzii lam yalid wa lam yuulad", "Yang Maha Esa, tempat bergantung, yang tidak beranak dan tidak diperanakkan", 70),
      ("وَلَمْ يَكُنْ لَهُ كُفُوًا أَحَدٌ", "wa lam yakun lahuu kufuwan ahad", "dan tidak ada satu pun yang setara dengan-Nya", 92)]
REPS = 3
E = dict(no=224, title="Bertawasul dengan Tauhid", sub="Doa yang disebut Rasulullah pasti diberi",
         story=[("Buraidah mendengar seorang laki-laki berdoa.", "Ia tidak menyebut harta, tidak menyebut jabatan…"),
                ("Ia hanya bersaksi: Engkaulah Allah, Yang Esa,", "tempat bergantung, tiada yang setara dengan-Mu"),
                ("Rasulullah bersabda: “Ia telah meminta dengan nama-Nya", "yang jika diminta, Dia memberi; jika diseru, Dia mengabulkan”")],
         words=[("أَشْهَدُ", "aku bersaksi"), ("الْأَحَدُ", "Yang Maha Esa"), ("الصَّمَدُ", "tempat bergantung"),
                ("يَلِدْ", "beranak"), ("يُولَدْ", "diperanakkan"), ("كُفُوًا", "yang setara")],
         tips=["Kesaksian ini adalah inti hidupku", "Hanya Engkau tempat semua hajat bergantung",
               "Tak ada yang serupa dengan-Mu", "Tauhid adalah wasilah terbaik dalam berdoa",
               "Lepaskan sandaran selain Allah"],
         msg=("Wasilah terbaik dalam berdoa", "adalah tauhid yang murni"),
         dalil="Dari Buraidah radhiyallahu ‘anhu, bahwa Rasulullah shallallahu ‘alaihi wa sallam mendengar seseorang berdoa: “Allaahumma innii as-aluka bi annii asyhadu annaka antallaahu laa ilaaha illaa antal ahadush shamad, alladzii lam yalid wa lam yuulad wa lam yakun lahuu kufuwan ahad.” Maka beliau bersabda: “Sungguh ia telah meminta kepada Allah dengan nama-Nya yang jika diminta dengannya Dia memberi, dan jika diseru dengannya Dia mengabulkan.”",
         src="HR. ABU DAWUD NO. 1493 · AT-TIRMIDZI NO. 3475", says="", dsize=34,
         virt=[("Surat Al-Ikhlas yang dikandungnya setara dengan sepertiga Al-Qur’an.", "HR. AL-BUKHARI NO. 5013"),
               ("Disebut Rasulullah sebagai doa yang pasti diberi dan dikabulkan.", "HR. ABU DAWUD NO. 1493")],
         when=[("PEMBUKA DOA", "Sebelum menyampaikan hajat apa pun"),
               ("SETELAH TASYAHUD", "Sebelum salam dalam shalat"),
               ("SAAT GENTING", "Ketika hanya Allah tempat berharap")],
         points=["Tawasul yang disyariatkan: dengan nama dan sifat Allah.",
                 "Al-Ikhlas bukan hanya untuk dibaca, tetapi juga untuk berdoa.",
                 "Hati yang bertauhid tidak bergantung kepada makhluk."],
         reflect="Hajat apa yang selama ini lebih kugantungkan kepada manusia daripada kepada Allah?",
         panel=(248, 246, 240, 250), dot_y=740, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
CX, CY, R = 540, 1300, 330

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 160, 2, 2241)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.985 + 0.02 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = bg
    rng = np.random.default_rng(224)
    _c["strokes"] = [(rng.uniform(80, W - 80), rng.uniform(900, 1750), rng.uniform(80, 220), rng.uniform(-0.6, 0.6), rng.uniform(0, 6.28)) for _ in range(14)]
    return _c


def brush(d, pts, w0, col):
    n = len(pts)
    for i in range(n - 1):
        w = w0 * min(1, 0.5 + i / 12) * min(1, 0.4 + (n - 1 - i) / 10)
        d.line([pts[i], pts[i + 1]], fill=col, width=int(w))
        d.ellipse((pts[i][0] - w / 2, pts[i][1] - w / 2, pts[i][0] + w / 2, pts[i][1] + w / 2), fill=col)


def span_pre(P): return clamp((P - 0.04) / 0.9) * 352


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    # goresan-goresan lain: memudar seiring tauhid
    fade = clamp(1 - P * 3)
    if fade > 0:
        L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L2)
        for x, y, L, a, ph in A["strokes"]:
            pts = [(x + L * k / 10 * math.cos(a), y + L * k / 10 * math.sin(a) + 10 * math.sin(k * 0.7 + ph)) for k in range(11)]
            brush(ld, pts, 12, (60, 60, 64, 255))
        al = L2.getchannel("A").point(lambda v: int(v * 0.7 * fade)); L2.putalpha(al); c.alpha_composite(L2); d = ImageDraw.Draw(c)
    # satu titik -> lingkaran (ensō)
    dot = 26 + 10 * min(1, P * 6)
    if span_pre(P) < 30:
        dy = CY - R * clamp(P / 0.05)
        d.ellipse((CX - dot, dy - dot, CX + dot, dy + dot), fill=INK)
    span = clamp((P - 0.04) / 0.9) * 352
    if span > 2:
        n = max(3, int(span / 2))
        pts = [(CX + R * math.cos(math.radians(-90 + span * k / n)), CY + R * math.sin(math.radians(-90 + span * k / n))) for k in range(n + 1)]
        brush(d, pts, 36, INK)
    # stempel merah kecil
    if P > 0.5:
        a = int(255 * clamp((P - 0.5) * 4))
        d.rounded_rectangle((CX + 250, CY + 300, CX + 330, CY + 380), 8, fill=ACC + (a,))
        d.rectangle((CX + 268, CY + 318, CX + 312, CY + 362), outline=(250, 230, 220, a), width=4)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.04)), 0.010, (800, 3000, 0.002), 2242)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("pen" if i % 3 else "bead", 2243 + i), st + 0.2, 0.05, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2270)
    return finish(x, s, SEQ, rv=(2.0, 0.25))


CAPTION = make_caption2(E, "⚫", PH,
    "Ya Allah, aku memohon kepada-Mu dengan kesaksianku bahwa Engkaulah Allah, tiada tuhan selain Engkau, Yang Maha Esa, tempat bergantung, yang tidak beranak dan tidak diperanakkan, dan tidak ada satu pun yang setara dengan-Nya.",
    "Dari Buraidah radhiyallahu 'anhu, bahwa Rasulullah shallallahu 'alaihi wa sallam mendengar seseorang berdoa dengan doa ini, lalu bersabda: \"Sungguh ia telah meminta kepada Allah dengan nama-Nya yang jika diminta dengannya Dia memberi, dan jika diseru dengannya Dia mengabulkan.\" (HR. Abu Dawud no. 1493, At-Tirmidzi no. 3475)",
    "#tauhid #alikhlas #tawasul #doamustajab #asmaulhusna")


def cover(im):
    std_cover(im, BG, 224, "Bertawasul", "dengan Tauhid", "al-ahadush shamad, alladzii lam yalid wa lam yuulad", INK, ACC, 130, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
