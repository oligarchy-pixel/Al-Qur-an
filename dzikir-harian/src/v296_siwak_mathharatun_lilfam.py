"""296 · Amalan Nabi: bersiwak — “As-siwaaku mathharatun lil fami, mardhaatun lir rabb” (HR. An-Nasa’i no. 5; Al-Bukhari secara mu‘allaq).
Gaya: ilustrasi botani gravir (engraving) — ranting pohon arak (Salvadora persica) dan batang siwak digambar garis arsir demi garis arsir di atas kertas krem, dengan label ala buku herbarium lama."""
from rich3 import *

NAME = "296_siwak_mathharatun_lilfam"
INK = (52, 44, 36); ACC = (120, 96, 50); BG = (240, 232, 214)
PH = [("السِّوَاكُ مَطْهَرَةٌ لِلْفَمِ", "As-siwaaku mathharatun lil fami", "Siwak itu membersihkan mulut", 112),
      ("مَرْضَاةٌ لِلرَّبِّ", "mardhaatun lir rabb", "dan mendatangkan ridha Rabb", 120)]
REPS = 8
E = dict(no=296, title="Siwak: Bersih dan Diridhai", sub="Amalan harian Rasulullah",
         story=[("Setiap kali bangun malam, Nabi shallallahu ‘alaihi wa sallam", "menggosok mulutnya dengan siwak."),
                ("Saat masuk rumah, yang pertama beliau lakukan", "adalah bersiwak — begitu kata Aisyah."),
                ("Bahkan di hari terakhir hidupnya,", "beliau masih meminta sebatang siwak…")],
         words=[("السِّوَاكُ", "siwak"), ("مَطْهَرَةٌ", "pembersih"), ("لِلْفَمِ", "bagi mulut"),
                ("مَرْضَاةٌ", "sebab keridhaan"), ("لِلرَّبِّ", "bagi Rabb")],
         tips=["Bersiwak saat bangun tidur", "Bersiwak sebelum wudhu dan shalat",
               "Bersiwak saat masuk rumah", "Sikat gigi dengan niat sunnah juga berpahala",
               "Kebersihan mulut adalah adab kepada sesama", "Amalan kecil, ridha Allah yang besar"],
         msg=("Sebatang ranting sederhana", "membawa kebersihan dan ridha Allah"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Siwak itu membersihkan mulut dan mendatangkan ridha Rabb.”",
         src="HR. AN-NASA’I NO. 5", says="", dsize=46,
         virt=[("Seandainya tidak memberatkan umatku, niscaya aku perintahkan mereka bersiwak setiap kali hendak shalat.", "HR. BUKHARI NO. 887"),
               ("Aisyah ditanya: Apa yang pertama dilakukan Nabi ketika masuk rumah? Ia menjawab: Bersiwak.", "HR. MUSLIM NO. 253")],
         when=[("BANGUN TIDUR", "Terutama saat bangun untuk shalat malam"),
               ("SEBELUM SHALAT & WUDHU", "Setiap kali hendak shalat"),
               ("MASUK RUMAH", "Amalan pertama Nabi saat tiba di rumah")],
         points=["Siwak menggabungkan kebersihan jasmani dan ibadah.",
                 "Nabi sangat mencintai siwak hingga akhir hayatnya.",
                 "Menghidupkan sunnah kecil setiap hari mendatangkan ridha Allah."],
         reflect="Sudahkah kebersihanku sehari-hari kuniatkan untuk mengikuti sunnah?",
         panel=(244, 238, 222, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def build():
    rng = np.random.default_rng(2961)
    S = []

    def ln(pts, w=2, a=230):
        S.append((pts, w, a))
    # ranting utama (kurva) dengan daun-daun lonjong
    pts = [(150 + k * 36, 1520 - k * 22 + 40 * math.sin(k / 3.5)) for k in range(23)]
    for o in (-5, 0, 5):
        ln([(x, y + o) for x, y in pts], 3, 230)
    for k in range(1, 22, 1):
        x, y = pts[k]
        side = 1 if k % 2 else -1
        ang = -math.pi / 2 + side * 0.9 + rng.normal(0, 0.15)
        L = rng.uniform(110, 160)
        cx, cy = x + math.cos(ang) * L / 2, y + math.sin(ang) * L / 2
        ux, uy = math.cos(ang), math.sin(ang)
        px, py = -uy, ux
        a = [(cx + ux * L / 2 * math.cos(t) + px * L * 0.22 * math.sin(t), cy + uy * L / 2 * math.cos(t) + py * L * 0.22 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)]
        ln(a, 2, 230)
        ln([(cx - ux * L / 2, cy - uy * L / 2), (cx + ux * L / 2, cy + uy * L / 2)], 1, 200)
        for j in range(6):
            q = -0.4 + j * 0.16
            sx, sy = cx + ux * L * q, cy + uy * L * q
            ln([(sx, sy), (sx + px * L * 0.15 + ux * 10, sy + py * L * 0.15 + uy * 10)], 1, 140)
    # buah kecil bergerombol
    for k in range(9):
        x, y = pts[16][0] + rng.normal(0, 30), pts[16][1] + 60 + rng.normal(0, 20)
        ln([(x + 9 * math.cos(t), y + 9 * math.sin(t)) for t in np.linspace(0, 6.3, 12)], 2, 220)
    # batang siwak yang sudah dipotong (horizontal di bawah)
    y0 = 1640
    ln([(200, y0), (880, y0)], 3, 240); ln([(200, y0 + 34), (880, y0 + 34)], 3, 240)
    ln([(880 + 17 * math.cos(t), y0 + 17 + 17 * math.sin(t)) for t in np.linspace(-1.6, 1.6, 12)], 3, 240)
    for k in range(40):
        x = 220 + k * 16
        ln([(x, y0 + 4), (x + 10, y0 + 30)], 1, 120)
    for k in range(14):
        ln([(200, y0 + 4 + k * 2.2), (160 - rng.uniform(0, 30), y0 + 2 + k * 2.4)], 1, 200)
    return S


def assets():
    if _c: return _c
    n = value_noise(W, H, 40, 3, 2962)
    arr = np.array(BG)[None, None] * (0.95 + 0.07 * n[..., None])
    _c["paper"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    _c["S"] = build()
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 1.0 if cov else prog(t, SEQ)
    c = A["paper"].copy()
    d = ImageDraw.Draw(c)
    d.rectangle((60, 820, W - 60, 1740), outline=(150, 126, 90), width=2)
    d.rectangle((72, 832, W - 72, 1728), outline=(150, 126, 90), width=1)
    S = A["S"]
    n = int(len(S) * clamp(P / 0.8))
    l = layer(); dl = ImageDraw.Draw(l)
    for k in range(n):
        pts, w, a = S[k]
        dl.line(pts, fill=(52, 44, 36, a), width=w, joint="curve")
    c.alpha_composite(l)
    lq = clamp((P - 0.8) * 6)
    if lq > 0:
        d = ImageDraw.Draw(c)
        f = font("serif", 30, 400)
        col = (90, 70, 40, int(255 * lq))
        d.text((W / 2 + 170, 1420), "Salvadora persica", font=font("serif", 40, 700), fill=col, anchor="mm")
        d.text((W / 2 + 170, 1465), "pohon arak · sumber kayu siwak", font=f, fill=col, anchor="mm")
        d.text((W / 2, 1712), "Fig. 1 — batang siwak", font=font("serif", 24, 400), fill=col, anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2960, ((55, 0.4), (82.4, 0.3), (110, 0.15), (164.8, 0.05)), ("pen", "paper"))


CAPTION = make_caption2(E, "🌿", PH,
    "Siwak itu membersihkan mulut dan mendatangkan ridha Rabb.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"As-siwaaku mathharatun lil fami, mardhaatun lir rabb.\" (HR. An-Nasa'i no. 5)",
    "#siwak #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 296, "Siwak: Bersih", "dan Diridhai", "as-siwaaku mathharatun lil fami", INK, ACC, 128, 132)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
