"""254 · Doa ketika berbaring: “Bismika rabbii wadha‘tu janbii wa bika arfa‘uh, in amsakta nafsii farhamhaa, wa in arsaltahaa fahfazhhaa bimaa tahfazhu bihi ‘ibaadakash shaalihiin” (HR. Al-Bukhari no. 6320, Muslim no. 2714).
Gaya: sulaman sashiko — jahitan putih jelujur di atas kain nila, membentuk pola daun rami (asanoha) tusuk demi tusuk; bulan sabit tersulam di sudut, selembut selimut malam."""
from rich3 import *

NAME = "254_bismika_rabbii_wadhatu_janbii"
INK = (240, 240, 236); ACC = (246, 206, 128); BG = (22, 36, 66)
PH = [("بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي وَبِكَ أَرْفَعُهُ", "Bismika rabbii wadha‘tu janbii wa bika arfa‘uh", "Dengan nama-Mu, wahai Rabbku, aku meletakkan lambungku, dan dengan-Mu aku mengangkatnya", 70),
      ("إِنْ أَمْسَكْتَ نَفْسِي فَارْحَمْهَا", "in amsakta nafsii farhamhaa", "Jika Engkau menahan jiwaku, maka rahmatilah ia", 100),
      ("وَإِنْ أَرْسَلْتَهَا فَاحْفَظْهَا بِمَا تَحْفَظُ بِهِ عِبَادَكَ الصَّالِحِينَ", "wa in arsaltahaa fahfazhhaa bimaa tahfazhu bihi ‘ibaadakash shaalihiin", "dan jika Engkau melepaskannya, maka jagalah ia sebagaimana Engkau menjaga hamba-hamba-Mu yang shalih", 62)]
REPS = 4
E = dict(no=254, title="Dengan Nama-Mu Aku Berbaring", sub="Doa ketika meletakkan lambung di tempat tidur",
         story=[("Tidur adalah “kematian kecil”:", "jiwa ditahan, lalu dilepaskan kembali di pagi hari…"),
                ("Rasulullah shallallahu ‘alaihi wa sallam mengajarkan:", "kibaskan tempat tidur, lalu ucapkan doa ini."),
                ("Jika jiwa tak kembali, mohonlah rahmat-Nya;", "jika kembali, mohonlah penjagaan-Nya.")],
         words=[("وَضَعْتُ", "aku meletakkan"), ("جَنْبِي", "lambungku"), ("أَمْسَكْتَ", "Engkau menahan"),
                ("فَارْحَمْهَا", "maka rahmatilah ia"), ("أَرْسَلْتَهَا", "Engkau melepaskannya"), ("فَاحْفَظْهَا", "maka jagalah ia")],
         tips=["Kibaskan tempat tidur tiga kali dulu", "Berbaring di sisi kanan", "Tidur dalam keadaan berwudhu",
               "Maafkan semua orang sebelum terlelap", "Serahkan jiwamu kepada Allah", "Niatkan tidur untuk kuat beribadah",
               "Jahitan kecil setiap malam membentuk kebiasaan"],
         msg=("Setiap malam kita menitipkan jiwa;", "titipkanlah kepada Penjaga terbaik"),
         dalil="Dari Abu Hurairah radhiyallahu ‘anhu, Nabi shallallahu ‘alaihi wa sallam bersabda: “Apabila salah seorang dari kalian hendak tidur, hendaklah ia mengibaskan tempat tidurnya dengan ujung sarungnya … kemudian mengucapkan: Bismika rabbii wadha‘tu janbii wa bika arfa‘uh, in amsakta nafsii farhamhaa, wa in arsaltahaa fahfazhhaa bimaa tahfazhu bihi ‘ibaadakash shaalihiin.”",
         src="HR. AL-BUKHARI NO. 6320 · MUSLIM NO. 2714", says="", dsize=38,
         virt=[("Allah memegang jiwa (orang) ketika matinya dan (memegang) jiwa (orang) yang belum mati di waktu tidurnya.", "QS. AZ-ZUMAR: 42"),
               ("Karena ia tidak tahu apa yang terjadi padanya (di tempat tidur) sepeninggalnya.", "HR. AL-BUKHARI NO. 6320")],
         when=[("SEBELUM TIDUR MALAM", "Setelah mengibaskan tempat tidur"),
               ("SAAT TIDUR SIANG", "Doa yang sama untuk setiap tidur"),
               ("SAAT TERBANGUN LALU TIDUR LAGI", "Mengibaskan dan berdoa kembali")],
         points=["Tidur adalah saudara kematian: jiwa berada di genggaman Allah.",
                 "Doa ini adalah penyerahan total sebelum terlelap.",
                 "Yang diminta: rahmat jika wafat, penjagaan jika hidup."],
         reflect="Jika malam ini jiwaku tidak dikembalikan, apakah aku sudah siap?",
         panel=(20, 32, 60, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.5) for p in PH] * REPS, 0.9, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def asanoha_segments():
    """Pola asanoha pada kisi segitiga; kembalikan daftar segmen (x0,y0,x1,y1) terurut dari tengah."""
    segs = []
    s = 150; h = s * math.sqrt(3) / 2
    for r in range(-1, 9):
        for q in range(-1, 9):
            ox = 540 + (q - 3.5) * s + (r % 2) * s / 2
            oy = 1260 + (r - 3.5) * h
            # segitiga atas
            A = (ox, oy); B = (ox + s, oy); C = (ox + s / 2, oy - h)
            for tri in ((A, B, C), (A, B, (ox + s / 2, oy + h))):
                cx = sum(p[0] for p in tri) / 3; cy = sum(p[1] for p in tri) / 3
                for p in tri: segs.append((cx, cy, p[0], p[1]))
                segs.append((tri[0][0], tri[0][1], tri[1][0], tri[1][1]))
    segs = [sg for sg in segs if 40 < (sg[0] + sg[2]) / 2 < W - 40 and 800 < (sg[1] + sg[3]) / 2 < 1740]
    segs.sort(key=lambda sg: math.hypot((sg[0] + sg[2]) / 2 - 540, (sg[1] + sg[3]) / 2 - 1270))
    out = []; seen = set()
    for sg in segs:
        k = tuple(sorted([(round(sg[0]), round(sg[1])), (round(sg[2]), round(sg[3]))]))
        if k in seen: continue
        seen.add(k); out.append(sg)
    return out


SEGS = asanoha_segments()


def assets():
    if _c: return _c
    n = value_noise(W, H, 30, 3, 2541)
    yy, xx = np.mgrid[0:H, 0:W]
    weave = 0.96 + 0.04 * np.sin(xx * 1.3) * np.sin(yy * 1.3)
    arr = np.array(BG)[None, None] * (0.85 + 0.25 * n[..., None]) * weave[..., None]
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def dashed(d, x0, y0, x1, y1, q, col):
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1: return
    n = max(1, int(L / 16))
    for i in range(n):
        u0 = i / n; u1 = u0 + 0.6 / n
        if u0 > q: break
        u1 = min(u1, q)
        d.line([(x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0), (x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1)], fill=col, width=4)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.7 if cov else prog(t, SEQ)
    d = ImageDraw.Draw(c)
    N = len(SEGS)
    done = P * N * 1.02
    for i, (x0, y0, x1, y1) in enumerate(SEGS):
        q = clamp(done - i)
        if q <= 0: break
        dashed(d, x0, y0, x1, y1, q, (236, 232, 222))
    # jarum di ujung jahitan
    if not cov and 0 < P < 0.98:
        i = min(N - 1, int(done)); x0, y0, x1, y1 = SEGS[i]; q = done - i
        px, py = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
        d.line([(px, py), (px + 70, py - 70)], fill=(210, 214, 220), width=4)
        d.ellipse((px + 62, py - 78, px + 74, py - 66), outline=(210, 214, 220), width=2)
    # bulan sabit tersulam
    mx, my = 860, 900
    lay = layer(); dl = ImageDraw.Draw(lay)
    dl.ellipse((mx - 70, my - 70, mx + 70, my + 70), fill=(246, 206, 128, 255))
    dl.ellipse((mx - 40, my - 86, mx + 96, my + 50), fill=(0, 0, 0, 0))
    c.alpha_composite(lay)
    d = ImageDraw.Draw(c)
    for a in np.linspace(0.4, 4.0, 22):
        d.line([(mx + 74 * math.cos(a + 1.2), my + 74 * math.sin(a + 1.2)), (mx + 80 * math.cos(a + 1.24), my + 80 * math.sin(a + 1.24))], fill=(250, 226, 170), width=3)
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2540, ((49, 0.4), (73.4, 0.3), (98, 0.2), (146.8, 0.05)), ("tick", "bead"), rv=(2.4, 0.3))


CAPTION = make_caption2(E, "🧵", PH,
    "Dengan nama-Mu, wahai Rabbku, aku meletakkan lambungku, dan dengan-Mu aku mengangkatnya. Jika Engkau menahan jiwaku, maka rahmatilah ia; dan jika Engkau melepaskannya, maka jagalah ia sebagaimana Engkau menjaga hamba-hamba-Mu yang shalih.",
    "Dari Abu Hurairah radhiyallahu 'anhu, Nabi shallallahu 'alaihi wa sallam bersabda: \"Apabila salah seorang dari kalian hendak tidur, hendaklah ia mengibaskan tempat tidurnya dengan ujung sarungnya... kemudian mengucapkan: Bismika rabbii wadha'tu janbii wa bika arfa'uh, in amsakta nafsii farhamhaa, wa in arsaltahaa fahfazhhaa bimaa tahfazhu bihi 'ibaadakash shaalihiin.\" (HR. Al-Bukhari no. 6320, Muslim no. 2714)",
    "#doatidur #adabtidur #sunnahnabi #doaharian #dzikirharian")


def cover(im):
    std_cover(im, BG, 254, "Dengan Nama-Mu", "Aku Berbaring", "bismika rabbii wadha‘tu janbii", INK, ACC, 124, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
