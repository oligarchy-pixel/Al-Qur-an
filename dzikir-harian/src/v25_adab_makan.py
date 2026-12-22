"""25 · Bismillah sebelum makan & jika lupa (HR. Abu Dawud 3767, Tirmidzi 1858). Gaya: ilustrasi flat-lay hidangan dari atas."""
from common import *

NAME = "25_bismillah_sebelum_makan"
CREAM = (252, 246, 234); GOLD = (244, 196, 104); WOOD = (92, 58, 36)
PH1 = ("بِسْمِ اللهِ", "Bismillaah", "Dengan nama Allah", 110)
PH2 = ("بِسْمِ اللهِ أَوَّلَهُ وَآخِرَهُ", "Bismillaahi awwalahu wa aakhirahu", "Dengan nama Allah, di awal dan di akhirnya", 84)
SEQ1, t1 = seq(["rumah1", "rumah1"], 5.8, 2.2)
T_EAT = (t1 + 0.2, t1 + 3.4)
SEQ2, t2 = seq(["makan2", "makan2"], T_EAT[1] + 1.6, 2.2)
T_FAD = (t2 + 0.3, t2 + 10.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
TX, TY, TR = W / 2, 800, 380
ITEMS = [  # nama, dx, dy, waktu masuk
    ("plate", 0, 30, 0.5), ("dates", -235, -190, 0.9), ("glass", 240, -200, 1.2), ("bread", 230, 220, 1.5), ("salt", -250, 210, 1.8)]


def eaten(t):
    if FLAGS["cover"]: return 0.0
    return ease(lin(t, *T_EAT))


_c = {}
def sprite(draw_fn, w, h, S=3):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(im), S, w, h)
    return im.resize((w, h), Image.LANCZOS)


def shadow_of(im, blur=14, a=0.35):
    p = blur * 3
    al = Image.new("L", (im.width + 2 * p, im.height + 2 * p), 0)
    al.paste(im.getchannel("A"), (p, p))
    al = al.filter(ImageFilter.GaussianBlur(blur))
    sh = Image.new("RGBA", al.size, (30, 16, 8, 0)); sh.putalpha(al.point(lambda v: int(v * a)))
    return sh


def assets():
    if _c: return _c
    # meja kayu
    n = value_noise(W, H, 160, 3, seed=25)
    ns = np.asarray(Image.fromarray((value_noise(W, H // 12, 6, 3, seed=26) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
    xs = np.linspace(0, 1, W)[None, :]
    grain = np.sin((xs * 90 + ns * 4 + n * 1.2) * math.pi) * 0.5 + 0.5
    grain = 0.6 * grain + 0.4 * ns
    arr = np.zeros((H, W, 3), np.float32)
    for ch, v in enumerate(WOOD): arr[..., ch] = v * (0.82 + 0.16 * grain + 0.1 * n)
    for xb in range(0, W, 180): arr[:, xb:xb + 3] *= 0.7       # sambungan papan
    bg = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
    vig = radial_glow(1100, (0, 0, 0, 255), 1.0)
    va = np.asarray(vig.getchannel("A"), np.float32)
    v2 = Image.new("RGBA", vig.size, (0, 0, 0, 0)); v2.putalpha(Image.fromarray((255 - va).clip(0, 255).astype(np.uint8)).point(lambda v: int(v * 0.6)))
    bg.alpha_composite(v2, (int(W / 2 - 1100), int(860 - 1100)))
    _c["bg"] = bg
    # nampan kuningan
    def tray(d, S, w, h):
        r = w / 2
        d.ellipse((0, 0, w * S, h * S), fill=(196, 150, 72, 255))
        d.ellipse((14 * S, 14 * S, (w - 14) * S, (h - 14) * S), fill=(214, 172, 92, 255))
        for k in range(16):
            a = k / 16 * 2 * math.pi
            cx, cy = r + (r - 40) * math.cos(a), r + (r - 40) * math.sin(a)
            d.ellipse(((cx - 7) * S, (cy - 7) * S, (cx + 7) * S, (cy + 7) * S), outline=(160, 112, 50, 255), width=2 * S)
        d.ellipse((60 * S, 60 * S, (w - 60) * S, (h - 60) * S), outline=(176, 128, 60, 255), width=3 * S)
    _c["tray"] = sprite(tray, TR * 2, TR * 2)
    def plate(d, S, w, h):
        d.ellipse((0, 0, w * S, h * S), fill=(244, 240, 232, 255))
        d.ellipse((24 * S, 24 * S, (w - 24) * S, (h - 24) * S), fill=(232, 226, 214, 255))
        for k in range(24):
            a = k / 24 * 2 * math.pi; r = w / 2 - 12
            cx, cy = w / 2 + r * math.cos(a), h / 2 + r * math.sin(a)
            d.ellipse(((cx - 4) * S, (cy - 4) * S, (cx + 4) * S, (cy + 4) * S), fill=(40, 110, 120, 255))
    _c["plate"] = sprite(plate, 330, 330)
    rng = np.random.default_rng(5)
    def rice(d, S, w, h):
        for _ in range(900):
            a, r = rng.uniform(0, 6.28), w / 2 * math.sqrt(rng.uniform(0, 1)) * 0.95
            x, y = w / 2 + r * math.cos(a), h / 2 + r * math.sin(a)
            ang = rng.uniform(0, 3.14)
            dx, dy = 6 * math.cos(ang), 6 * math.sin(ang)
            c = (250, 236, 200) if rng.random() > 0.3 else (236, 200, 120)
            d.line([((x - dx) * S, (y - dy) * S), ((x + dx) * S, (y + dy) * S)], fill=c + (255,), width=4 * S)
        for _ in range(14):   # sayuran
            x, y = rng.uniform(60, w - 60), rng.uniform(60, h - 60)
            d.ellipse(((x - 9) * S, (y - 9) * S, (x + 9) * S, (y + 9) * S), fill=(90, 160, 80, 255))
        for _ in range(8):
            x, y = rng.uniform(60, w - 60), rng.uniform(60, h - 60)
            d.rounded_rectangle(((x - 12) * S, (y - 8) * S, (x + 12) * S, (y + 8) * S), 4 * S, fill=(214, 110, 60, 255))
    _c["rice"] = sprite(rice, 230, 230)
    def dates(d, S, w, h):
        d.ellipse((0, 0, w * S, h * S), fill=(236, 230, 214, 255))
        d.ellipse((14 * S, 14 * S, (w - 14) * S, (h - 14) * S), fill=(60, 120, 120, 255))
        for k in range(7):
            a = k / 7 * 6.28 + 0.3; r = 34 if k else 0
            cx, cy = w / 2 + r * math.cos(a), h / 2 + r * math.sin(a)
            for (ox, oy) in ((0, 0),):
                d.ellipse(((cx - 16) * S, (cy - 24) * S, (cx + 16) * S, (cy + 24) * S), fill=(110, 46, 22, 255))
                d.ellipse(((cx - 8) * S, (cy - 16) * S, (cx - 1) * S, (cy - 2) * S), fill=(170, 90, 50, 255))
    _c["dates"] = sprite(dates, 150, 150)
    def glass(d, S, w, h):
        d.ellipse((0, 0, w * S, h * S), fill=(200, 230, 240, 150))
        d.ellipse((10 * S, 10 * S, (w - 10) * S, (h - 10) * S), fill=(140, 200, 226, 200))
        d.ellipse((10 * S, 10 * S, (w - 10) * S, (h - 10) * S), outline=(240, 250, 255, 230), width=4 * S)
        d.arc((24 * S, 22 * S, (w - 30) * S, (h - 30) * S), 200, 270, fill=(255, 255, 255, 230), width=6 * S)
    _c["glass"] = sprite(glass, 120, 120)
    def bread(d, S, w, h):
        d.ellipse((0, 0, w * S, h * S), fill=(206, 146, 70, 255))
        d.ellipse((10 * S, 8 * S, (w - 10) * S, (h - 14) * S), fill=(226, 172, 92, 255))
        for k in range(5):
            x = 30 + k * (w - 60) / 4
            d.arc(((x - 10) * S, (h / 2 - 24) * S, (x + 10) * S, (h / 2 + 24) * S), 260, 100, fill=(180, 120, 56, 255), width=4 * S)
    _c["bread"] = sprite(bread, 170, 120)
    def salt(d, S, w, h):
        d.ellipse((0, 0, w * S, h * S), fill=(236, 230, 214, 255))
        d.ellipse((12 * S, 12 * S, (w - 12) * S, (h - 12) * S), fill=(176, 40, 46, 255))
        for _ in range(30):
            x, y = rng.uniform(26, w - 26), rng.uniform(26, h - 26)
            d.ellipse(((x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S), fill=(120, 20, 26, 255))
    _c["salt"] = sprite(salt, 120, 120)
    for k in ("tray", "plate", "dates", "glass", "bread", "salt"):
        _c[k + "_sh"] = shadow_of(_c[k])
    # sendok
    def spoon(d, S, w, h):
        d.ellipse((0, 0, 44 * S, 60 * S), fill=(214, 214, 220, 255))
        d.rounded_rectangle((16 * S, 54 * S, 28 * S, h * S), 6 * S, fill=(200, 200, 208, 255))
        d.ellipse((8 * S, 8 * S, 24 * S, 30 * S), fill=(245, 245, 250, 255))
    _c["spoon"] = sprite(spoon, 44, 200).rotate(-30, expand=True, resample=Image.BICUBIC)
    _c["spoon_sh"] = shadow_of(_c["spoon"], 8)
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    paste(c, A["tray_sh"], TX + 14, TY + 24)
    paste(c, A["tray"], TX, TY)
    ek = eaten(t)
    for nm, dx, dy, t0 in ITEMS:
        u = 1.0 if FLAGS["cover"] else lin(t, t0, t0 + 0.7)
        if u <= 0: continue
        sc = 0.6 + 0.4 * back_out(u)
        lift = (1 - ease_out(u)) * 50
        x, y = TX + dx, TY + dy
        paste(c, A[nm + "_sh"], x + 10 + lift * 0.5, y + 16 + lift, u, sc)
        paste(c, A[nm], x, y - lift * 0.3, u, sc)
        if nm == "plate":
            r = A["rice"]
            if ek > 0:      # sebagian sudah dimakan: potong sektor
                m = Image.new("L", r.size, 255)
                a0 = -60; a1 = -60 + 110 * ek
                ImageDraw.Draw(m).pieslice((-40, -40, r.width + 40, r.height + 40), a0, a1, fill=0)
                rr = r.copy(); al = np.minimum(np.asarray(rr.getchannel("A")), np.asarray(m)); rr.putalpha(Image.fromarray(al))
                r = rr
            paste(c, r, x, y - lift * 0.3, u, sc)
    # sendok muncul saat makan
    sa = 1.0 if FLAGS["cover"] else ease(lin(t, 1.9, 2.6))
    sx = TX + 150 - 60 * math.sin(ek * math.pi) ; sy = TY + 70 - 40 * math.sin(ek * math.pi)
    paste(c, A["spoon_sh"], sx + 8, sy + 12, sa)
    paste(c, A["spoon"], sx, sy, sa)
    # uap hangat
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(4):
        ph = (t * 0.35 + k * 0.25) % 1.0
        x0 = TX - 60 + k * 40
        pts = [(x0 + 18 * math.sin(j * 0.25 + t * 1.5 + k), TY - 20 - j * 8 - ph * 120) for j in range(18)]
        d.line(pts, fill=(255, 255, 255, int(110 * math.sin(math.pi * ph))), width=6, joint="curve")
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
    # gradasi bawah & atas
    g = np.zeros((640, W, 4), np.uint8); g[..., :3] = (34, 20, 12)
    g[..., 3] = (np.clip(np.linspace(0, 1.5, 640), 0, 1) * 240)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(g), (0, H - 640))
    g = np.zeros((330, W, 4), np.uint8); g[..., :3] = (34, 20, 12)
    g[..., 3] = (np.linspace(1, 0, 330) * 220)[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(g), (0, 0))

    card_intro(c, t, 25, "Bismillah Sebelum Makan", "Dan doa bila terlupa di awal", CREAM, GOLD, y=1580)
    if not FLAGS["cover"]:
        a = window(t, SEQ1[0][0] - 0.8, t1 + 0.2, 0.5, 0.5)
        paste(c, text_img("SEBELUM MAKAN", "sans", 36, GOLD, weight=700, track=8), W / 2, 150, a)
        paste(c, text_img("sebut nama Allah", "serif", 50, CREAM, weight=600), W / 2, 220, a)
        a = window(t, T_EAT[0] + 0.4, t2 + 0.2, 0.5, 0.5)
        paste(c, text_img("LUPA DI AWAL?", "sans", 36, GOLD, weight=700, track=8), W / 2, 150, a)
        paste(c, text_img("ucapkan ketika teringat:", "serif", 50, CREAM, weight=600), W / 2, 220, a)
        show_seq(c, t, SEQ1, [PH1, PH1], 1500, CREAM, GOLD, t1 + 0.2, shadow=4)
        show_seq(c, t, SEQ2, [PH2, PH2], 1500, CREAM, GOLD, t2 + 0.2, shadow=4)
        for SQ in (SEQ1, SEQ2):
            paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1385, window(t, SQ[1][0] - 0.3, SQ[1][1] + 1.0, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 420, W - 60, 1380), (34, 20, 12), 232)
    card_text(c, t, *T_FAD, "“Apabila salah seorang dari kalian makan, hendaklah ia menyebut nama Allah Ta‘ala. Jika ia lupa menyebut nama Allah Ta‘ala di awalnya, hendaklah ia mengucapkan: Bismillaahi awwalahu wa aakhirahu.”",
              "HR. ABU DAWUD NO. 3767 · TIRMIDZI NO. 1858", CREAM, GOLD, y=900, size=44, label="DALIL")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=640)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 120, 1200, seed=251, lfo=0.07, depth=0.35) * 0.03
    s = np.zeros_like(x)
    for nm, dx, dy, t0 in ITEMS:
        place(s, sfx("thump", int(t0 * 10)), t0 + 0.35, 0.18)
        place(s, sfx("tick", int(t0 * 7)), t0 + 0.38, 0.08)
    place(s, sfx("tick", 9), 2.4, 0.12)
    for k in range(3):
        place(s, sfx("tick", 20 + k), T_EAT[0] + 0.6 + k * 0.9, 0.09)
    place(s, sfx("sparkle", 3), SEQ1[0][0] - 0.2, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ1 + SEQ2]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Bismillah Sebelum Makan & Doa Jika Lupa 🍽️
Seri Dzikir Harian #25

Sebelum makan:
{PH1[0]}
{PH1[1]} — "{PH1[2]}"

Jika lupa di awal, ucapkan ketika teringat:
{PH2[0]}
{PH2[1]}
Artinya: "{PH2[2]}."

📖 Dalil
Aisyah radhiyallahu 'anha meriwayatkan, Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila salah seorang dari kalian makan, hendaklah ia menyebut nama Allah Ta'ala. Jika ia lupa menyebut nama Allah Ta'ala di awalnya, hendaklah ia mengucapkan: Bismillaahi awwalahu wa aakhirahu." (HR. Abu Dawud no. 3767, Tirmidzi no. 1858)

Satu kalimat yang menjadikan makanan berkah dan menjauhkan setan dari hidangan kita 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamakan #bismillah #adabmakan #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 25", "sans", 32, GOLD, weight=700, track=7), W / 2, 110)
    paste(im, text_img("Lupa Baca Bismillah?", "serif", 96, CREAM, weight=600, shadow=6), W / 2, 220)
    paste(im, text_img("بِسْمِ اللهِ أَوَّلَهُ وَآخِرَهُ", "amiri_b", 88, CREAM, shadow=6), W / 2, 1520)
    paste(im, text_img("Bismillaahi awwalahu wa aakhirahu", "serif", 48, GOLD, weight=600), W / 2, 1660)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
