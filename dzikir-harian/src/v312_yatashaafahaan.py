"""312 · Sunnah Nabi: berjabat tangan saat bertemu — “Maa min muslimaini yaltaqiyaani fa yatashaafahaani illaa ghufira lahumaa qabla an yaftariqaa” (HR. Abu Dawud no. 5212; Tirmidzi no. 2727).
Gaya: string art — paku-paku di atas papan kayu, benang warna-warni ditarik dari paku ke paku membentuk dua lengkung yang saling bertaut (simbol pertemuan dua tangan, tanpa wajah), lalu sebuah hati di tengah."""
from rich3 import *

NAME = "312_yatashaafahaan"
INK = (250, 242, 228); ACC = (240, 170, 100); BG = (44, 32, 26)
PH = [("مَا مِنْ مُسْلِمَيْنِ يَلْتَقِيَانِ فَيَتَصَافَحَانِ", "Maa min muslimaini yaltaqiyaani fa yatashaafahaani", "Tidaklah dua muslim bertemu lalu berjabat tangan", 54),
      ("إِلَّا غُفِرَ لَهُمَا قَبْلَ أَنْ يَفْتَرِقَا", "illaa ghufira lahumaa qabla an yaftariqaa", "melainkan keduanya diampuni sebelum berpisah", 66)]
REPS = 6
E = dict(no=312, title="Jabat Tangan yang Mengampuni", sub="Sunnah Rasulullah saat bertemu",
         story=[("Para sahabat Nabi shallallahu ‘alaihi wa sallam", "terbiasa berjabat tangan ketika bertemu."),
                ("Anas bin Malik ditanya: apakah berjabat tangan", "ada di kalangan sahabat Nabi? Ia menjawab: “Ya.”"),
                ("Dan Nabi bersabda: dua muslim yang berjabat tangan", "diampuni sebelum keduanya berpisah…")],
         words=[("مُسْلِمَيْنِ", "dua orang muslim"), ("يَلْتَقِيَانِ", "keduanya bertemu"), ("فَيَتَصَافَحَانِ", "lalu berjabat tangan"),
                ("غُفِرَ", "diampuni"), ("يَفْتَرِقَا", "keduanya berpisah")],
         tips=["Awali dengan salam, lalu berjabat tangan", "Jabat dengan hangat dan wajah cerah",
               "Jangan menarik tangan lebih dulu", "Berjabat tangan dengan sesama mahram/sejenis",
               "Doakan saudaramu saat bersalaman", "Lepaskan dendam bersama lepasnya genggaman"],
         msg=("Benang-benang bertaut di satu titik", "dua tangan bertemu, dosa berguguran"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Tidaklah dua orang muslim bertemu lalu berjabat tangan, melainkan keduanya diampuni sebelum berpisah.”",
         src="HR. ABU DAWUD NO. 5212 · TIRMIDZI NO. 2727", says="", dsize=44,
         virt=[("Qatadah bertanya kepada Anas: Apakah berjabat tangan ada pada sahabat Nabi? Ia menjawab: Ya.", "HR. BUKHARI NO. 6263"),
               ("Sebarkanlah salam di antara kalian, niscaya kalian saling mencintai.", "HR. MUSLIM NO. 54")],
         when=[("SAAT BERTEMU", "Setelah salam, berjabat tangan"),
               ("SETELAH LAMA TAK JUMPA", "Menguatkan kembali ukhuwah"),
               ("SESAMA MAHRAM / SEJENIS", "Menjaga adab berjabat tangan")],
         points=["Berjabat tangan adalah kebiasaan para sahabat Nabi.",
                 "Dua muslim yang bersalaman diampuni sebelum berpisah.",
                 "Sunnah sederhana yang menyatukan hati."],
         reflect="Siapa saudara yang ingin kujabat tangannya dan kumaafkan hari ini?",
         panel=(52, 38, 32, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY, R = W / 2, 1270, 400
N = 60
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 8, 2, 3121)
    grain = np.sin(np.linspace(0, 120, H))[:, None] * 0.05 + np.sin(np.linspace(0, 9, W))[None, :] * 0.02
    arr = np.array((130, 90, 60))[None, None] * (0.85 + 0.15 * n[..., None] + grain[..., None])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((60, 820, W - 60, 1730), outline=(70, 46, 30), width=16)
    _c["board"] = im
    pins = [(CX + R * math.cos(-math.pi / 2 + k * 2 * math.pi / N), CY + R * math.sin(-math.pi / 2 + k * 2 * math.pi / N)) for k in range(N)]
    _c["pins"] = pins
    # dua kardioid/lengkung yang saling bertaut: chord k -> (2k + off) mod N
    S = []
    for k in range(N):
        S.append((k, (2 * k) % N, (240, 140, 90)))
    for k in range(N):
        S.append(((k + N // 2) % N, (2 * k + N // 2) % N, (120, 190, 220)))
    _c["S"] = S
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["board"].copy()
    pins = A["pins"]; S = A["S"]
    l = layer(); d = ImageDraw.Draw(l)
    n = clamp(P / 0.85) * len(S)
    for k, (a, b, col) in enumerate(S):
        q = clamp(n - k)
        if q <= 0: break
        x0, y0 = pins[a]; x1, y1 = pins[b]
        d.line([(x0, y0), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q)], fill=col + (200,), width=2)
    c.alpha_composite(l)
    # hati di tengah setelah benang selesai
    hq = clamp((P - 0.85) * 8) if not cov else 1
    if hq > 0:
        hl = layer(); dh = ImageDraw.Draw(hl)
        hx, hy, s = CX, CY - 10, 150 * (0.8 + 0.2 * hq) * (1 + 0.04 * math.sin(tt * 2))
        pts = [(hx + s * 16 * math.sin(a) ** 3 / 16, hy - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in np.linspace(0, 2 * math.pi, 60)]
        for k in range(0, 60, 2):
            dh.line([pts[k], pts[(k + 9) % 60]], fill=(250, 220, 120, int(230 * hq)), width=2)
        dh.line(pts + [pts[0]], fill=(255, 230, 140, int(255 * hq)), width=4)
        c.alpha_composite(hl)
    d = ImageDraw.Draw(c)
    for x, y in pins:
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(200, 200, 205)); d.ellipse((x - 3, y - 4, x + 1, y), fill=(255, 255, 255))
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3120, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("tick", "pen"))


CAPTION = make_caption2(E, "🤝", PH,
    "Tidaklah dua orang muslim bertemu lalu berjabat tangan, melainkan keduanya diampuni sebelum berpisah.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Maa min muslimaini yaltaqiyaani fa yatashaafahaani illaa ghufira lahumaa qabla an yaftariqaa.\" (HR. Abu Dawud no. 5212; Tirmidzi no. 2727)",
    "#jabattangan #ukhuwah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 312, "Jabat Tangan yang", "Mengampuni", "fa yatashaafahaani illaa ghufira lahumaa", INK, ACC, 108, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
