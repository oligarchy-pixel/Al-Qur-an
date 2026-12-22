"""40 · Hasbunallaahu wa ni‘mal wakiil (HR. Bukhari 4563; QS Ali ‘Imran 173, Al-Anbiya 69). Gaya: bara api yang berubah menjadi kelopak bunga — api menjadi dingin dan keselamatan."""
from common import *

NAME = "40_hasbunallah_wa_nimal_wakil"
LIGHT = (255, 244, 232); EMB = (255, 140, 50); EMB2 = (255, 220, 120); PET = (255, 196, 214); PET2 = (255, 250, 246); LEAF = (120, 200, 150); MINTG = (170, 236, 200)
PH = [("حَسْبُنَا اللهُ وَنِعْمَ الْوَكِيلُ", "Hasbunallaahu wa ni‘mal wakiil", "Cukuplah Allah bagi kami, dan Dia sebaik-baik pelindung", 100)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["hasbunallah"] * 5, 9.8, 2.2)
T_AYAT = (t1 + 0.1, t1 + 6.5)
T_FAD = (T_AYAT[1] + 0.2, T_AYAT[1] + 12.0)
T_FAD2 = (T_FAD[1] + 0.1, T_FAD[1] + 8.5)
T_OUT = (T_FAD2[1] + 0.1, T_FAD2[1] + 4.8)
DUR = T_OUT[1] + 1.3
KA, KB = SEQ[0][0], SEQ[-1][1] + 0.5          # rentang transformasi api -> taman
N = 170


def K(t):
    if FLAGS["cover"]: return 0.55
    return ease(lin(t, KA, KB))


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(40)
    _c["p"] = dict(x=rng.uniform(-40, W + 40, N), p=rng.uniform(0, 1, N), up=rng.uniform(120, 260, N), sz=rng.uniform(3, 9, N),
                   ph=rng.uniform(0, 6.28, N), th=np.sort(rng.uniform(0, 0.92, N))[rng.permutation(N)], sw=rng.uniform(20, 70, N), rot=rng.uniform(0, 6.28, N))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    _c["yy"] = yy / H; _c["xx"] = xx / W
    _c["n"] = value_noise(W, H, 200, 3, seed=401)
    _c["fire"] = value_noise(W, 900, 70, 4, seed=402)
    # tangkai bunga (kebun yang tumbuh)
    _c["st"] = [(rng.uniform(30, W - 30), rng.uniform(140, 460), rng.uniform(-0.25, 0.25), rng.uniform(0, 1), int(rng.integers(0, 3))) for _ in range(46)]
    # petal sprite
    S = 3; pw, ph = 36, 22
    pm = Image.new("L", (pw * S, ph * S), 0); ImageDraw.Draw(pm).ellipse((0, 0, pw * S - 1, ph * S - 1), fill=255)
    _c["petal"] = pm.resize((pw, ph), Image.LANCZOS)
    return _c


def bg(t, k):
    A = assets()
    yy, xx = A["yy"], A["xx"]
    hot_top = np.array([22, 6, 6], np.float32); hot_bot = np.array([120, 30, 10], np.float32)
    cool_top = np.array([10, 30, 34], np.float32); cool_bot = np.array([36, 84, 66], np.float32)
    top = hot_top * (1 - k) + cool_top * k; bot = hot_bot * (1 - k) + cool_bot * k
    g = yy[..., None] ** 1.8
    col = top * (1 - g) + bot * g
    col *= (0.92 + 0.14 * A["n"])[..., None]
    # cahaya fajar lembut di atas saat tenang
    glow = np.exp(-(((xx - 0.5) / 0.5) ** 2 + ((yy - 0.25) / 0.35) ** 2)) * k
    col += glow[..., None] * np.array([60, 70, 50], np.float32)
    return col


def frame(t):
    A = assets()
    k = K(t)
    col = bg(t, k)
    # api di dasar layar yang mereda
    hgt = 520
    fire = A["fire"]; off = int(t * 120) % 380
    band = fire[off:off + hgt]
    yv = np.linspace(0, 1, hgt)[:, None]
    inten = np.clip(band * 1.7 - 0.25 - (1 - yv) * 1.15, 0, 1) * (1 - k) ** 1.4
    fcol = np.stack([np.full_like(inten, 255), 70 + 170 * inten, 20 + 60 * inten ** 2], -1)
    sub = col[H - hgt:]
    col[H - hgt:] = sub * (1 - inten[..., None] * 0.9) + fcol * inten[..., None] * 0.9
    c = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert("RGBA")
    S = 2
    # kebun tumbuh
    if k > 0.05:
        G = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
        for i, (x, h, lean, d0, kind) in enumerate(A["st"]):
            g = ease(np.clip((k - 0.1 - d0 * 0.45) / 0.4, 0, 1))
            if g <= 0: continue
            hh = h * g
            sway = math.sin(t * 0.8 + i) * 8 * g
            pts = []
            for j in range(13):
                u = j / 12
                pts.append(((x + lean * hh * u * u + sway * u * u) * S, (H - hh * u) * S))
            gd.line(pts, fill=(60, 130, 90, 255), width=4 * S, joint="curve")
            tx, ty = pts[-1][0] / S, pts[-1][1] / S
            for side in (-1, 1):
                lx, ly = x + lean * hh * 0.25 + side * 18, H - hh * 0.45
                gd.ellipse(((lx - 16) * S, (ly - 7) * S, (lx + 16) * S, (ly + 7) * S), fill=(80, 160, 110, 255))
            fb = ease(np.clip((g - 0.7) / 0.3, 0, 1))
            if fb > 0:
                pc = [(255, 190, 210), (255, 246, 236), (255, 214, 150)][kind]
                r = 15 * fb
                for a in range(5):
                    ang = a * 2 * math.pi / 5 + i
                    px, py = tx + math.cos(ang) * r, ty + math.sin(ang) * r
                    gd.ellipse(((px - r * 0.8) * S, (py - r * 0.8) * S, (px + r * 0.8) * S, (py + r * 0.8) * S), fill=pc + (255,))
                gd.ellipse(((tx - r * 0.5) * S, (ty - r * 0.5) * S, (tx + r * 0.5) * S, (ty + r * 0.5) * S), fill=(250, 200, 90, 255))
        c.alpha_composite(G.resize((W, H), Image.LANCZOS))
    # partikel: bara naik -> kelopak melayang turun
    P = A["p"]
    E = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ed = ImageDraw.Draw(E)
    pet = A["petal"]
    tt = t if not FLAGS["cover"] else 20.0
    for i in range(N):
        a0 = KA + P["th"][i] * (KB - KA); b0 = a0 + 2.0
        if tt < a0: I = 0.0
        elif tt < b0: I = (tt - a0) ** 2 / (2 * (b0 - a0))
        else: I = (b0 - a0) / 2 + (tt - b0)
        ki = 1.0 if FLAGS["cover"] and P["th"][i] < 0.45 else (0.0 if FLAGS["cover"] else float(np.clip((tt - a0) / 2.0, 0, 1)))
        up = P["up"][i]; down = up * 0.35
        y = (H + 100) - ((P["p"][i] * (H + 200) + up * tt - (up + down) * I) % (H + 200))
        x = P["x"][i] + math.sin(tt * 0.9 + P["ph"][i]) * P["sw"][i] * (0.4 + 0.6 * ki)
        if ki < 1:   # bara
            r = P["sz"][i] * (0.6 + 0.4 * math.sin(tt * 6 + P["ph"][i]) ** 2) * (1 - ki)
            fl = min(1, max(0, (y - 200) / 900))
            ca = mix(EMB2, EMB, 1 - fl)
            if r > 0.5:
                ed.ellipse((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), fill=ca + (int(50 * (1 - ki)),))
                ed.ellipse((x - r, y - r, x + r, y + r), fill=ca + (int(230 * (1 - ki)),))
        if ki > 0:   # kelopak
            s = P["sz"][i] / 6 * ki
            pc = mix(PET, PET2, (i % 5) / 4) if i % 7 else LEAF
            sp = pet.resize((max(2, int(36 * s)), max(2, int(22 * s * (0.6 + 0.4 * abs(math.sin(tt * 1.5 + P["ph"][i])))))))
            sp = sp.rotate(math.degrees(P["rot"][i] + tt * 0.8), expand=True, resample=Image.BICUBIC)
            lay = Image.new("RGBA", sp.size, pc + (0,)); dim = 0.4 if 520 < y < 1080 else 0.92
            lay.putalpha(sp.point(lambda v: int(v * dim * ki)))
            E.alpha_composite(lay, (int(x - sp.width / 2), int(y - sp.height / 2)))
    if k < 1:
        bl = E.filter(ImageFilter.GaussianBlur(5))
        c.alpha_composite(bl)
    c.alpha_composite(E)
    acc = mix(EMB2, MINTG, k)
    card_intro(c, t, 40, "Hasbunallah", "Cukuplah Allah bagi kami", LIGHT, EMB2, y=760)
    if not FLAGS["cover"]:
        a = window(t, *T_CUE, 0.6, 0.6)
        paste(c, text_img("Saat masalah datang mengepung", "serif", 60, LIGHT, weight=500), W / 2, 640, a * ease(lin(t, T_CUE[0], T_CUE[0] + 0.8)))
        paste(c, text_img("seperti api yang menyala…", "serif", 60, EMB2, weight=600), W / 2, 730, a * ease(lin(t, T_CUE[0] + 1.2, T_CUE[0] + 2.0)))
        paste(c, text_img("ucapkan dengan yakin:", "hand", 56, LIGHT), W / 2, 850, a * ease(lin(t, T_CUE[0] + 2.4, T_CUE[0] + 3.2)))
        show_seq(c, t, SEQ, PH * 5, 700, LIGHT, acc, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= s for s, e, n in SEQ), 5, 1000, acc)
        a = window(t, *T_AYAT, 0.7, 0.7)
        if a > 0:
            paste(c, text_img("Allah berfirman kepada api:", "serif", 50, LIGHT), W / 2, 560, a)
            paste(c, text_img("يَا نَارُ كُونِي بَرْدًا وَسَلَامًا عَلَىٰ إِبْرَاهِيمَ", "amiri_b", 74, LIGHT, max_w=960, gap=1.5), W / 2, 720, a)
            paste(c, text_img("“Wahai api, jadilah dingin dan keselamatan bagi Ibrahim”", "serif", 44, MINTG, weight=600, max_w=900), W / 2, 890, a)
            paste(c, text_img("QS. AL-ANBIYA: 69", "sans", 26, MINTG, weight=700, track=5), W / 2, 980, a)
    pa = max(window(t, *T_FAD, 0.7, 0.3), window(t, *T_FAD2, 0.3, 0.6))
    dark_panel(c, pa, (60, 200, W - 60, 1440), (8, 24, 22), 236)
    card_text(c, t, *T_FAD, "“Hasbunallaahu wa ni‘mal wakiil, diucapkan oleh Ibrahim ‘alaihissalam ketika dilemparkan ke dalam api, dan diucapkan oleh Muhammad shallallahu ‘alaihi wa sallam ketika orang-orang berkata: ‘Sesungguhnya manusia telah berkumpul untuk menyerang kalian, maka takutlah kepada mereka.’ Namun hal itu justru menambah keimanan mereka, dan mereka berkata: Hasbunallaahu wa ni‘mal wakiil.”",
              "HR. BUKHARI NO. 4563", LIGHT, MINTG, y=820, size=40, label="DALIL", says="Ibnu ‘Abbas radhiyallahu ‘anhuma berkata:")
    card_text(c, t, *T_FAD2, "“Maka mereka kembali dengan nikmat dan karunia dari Allah, mereka tidak ditimpa suatu bencana apa pun, dan mereka mengikuti keridaan Allah. Allah mempunyai karunia yang besar.”",
              "QS. ALI ‘IMRAN: 174", LIGHT, MINTG, y=820, size=46, label="BUAHNYA", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, LIGHT, MINTG, dy=-200)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    from common import _fft_filter
    rng = np.random.default_rng(40)
    kk = np.clip((u - KA) / (KB - KA), 0, 1)
    crack = _fft_filter(rng.standard_normal(m), 400, 5000) * 0.05
    pops = np.zeros(m)
    for tt in rng.uniform(0, KB, 260):
        i = int(tt * SR)
        if i < m - 400: pops[i:i + 400] += rng.uniform(-1, 1) * np.exp(-np.arange(400) / 40)
    fire = (crack + pops * 0.25) * (1 - kk) ** 1.5
    roar = _fft_filter(rng.standard_normal(m), 40, 300) * 0.15 * (1 - kk) ** 2
    x = np.stack([fire + roar, fire * 0.9 + roar], 1).astype(np.float32)
    x += noise_bed(DUR, 300, 3000, seed=403, lfo=0.1, depth=0.4) * 0.025 * np.stack([kk, kk], 1).astype(np.float32)   # angin sejuk
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (220, 0.35), (261.6, 0.25), (349.2, 0.12))) * 0.03 * kk
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for j in range(6):
        place(s, sfx("sparkle", 20 + j), KA + 2 + j * 3.2, 0.12)
    for j in range(18):   # kicau burung halus saat taman tumbuh
        tt = rng.uniform(KB - 2, T_FAD[0]); n = int(0.12 * SR); w = np.arange(n) / SR
        f = rng.uniform(2600, 4200) * (1 + 0.3 * np.sin(2 * np.pi * 18 * w))
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * w / w[-1]) ** 2
        place(s, np.stack([ch, ch], 1).astype(np.float32), tt, 0.03, pan=rng.uniform(-0.8, 0.8))
    place(s, sfx("sparkle", 30), T_AYAT[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Hasbunallaahu wa Ni'mal Wakiil — Cukuplah Allah Bagi Kami 🔥➡️🌸
Seri Dzikir Harian #40

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Ibnu 'Abbas radhiyallahu 'anhuma berkata: "Hasbunallaahu wa ni'mal wakiil, diucapkan oleh Ibrahim 'alaihissalam ketika dilemparkan ke dalam api, dan diucapkan oleh Muhammad shallallahu 'alaihi wa sallam ketika orang-orang berkata: 'Sesungguhnya manusia telah berkumpul untuk menyerang kalian, maka takutlah kepada mereka.' Namun hal itu justru menambah keimanan mereka, dan mereka berkata: Hasbunallaahu wa ni'mal wakiil." (HR. Bukhari no. 4563; lihat QS. Ali 'Imran: 173)

🔥 Dan Allah berfirman: "Wahai api, jadilah dingin dan keselamatan bagi Ibrahim." (QS. Al-Anbiya: 69)

Apa pun yang sedang mengepungmu hari ini, serahkan kepada Sebaik-baik Pelindung 🤍

✨ Video penutup seri 3 (#21–40). Terima kasih sudah mengikuti!

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#hasbunallah #hasbunallahwanimalwakil #tawakal #nabiibrahim #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 40", "sans", 32, EMB2, weight=700, track=7), W / 2, 330)
    paste(im, text_img("Hasbunallah", "serif", 136, LIGHT, weight=600), W / 2, 470)
    paste(im, text_img("wa ni‘mal wakiil", "serif", 80, EMB2, weight=600), W / 2, 590)
    paste(im, text_img(PH[0][0], "amiri_b", 90, LIGHT), W / 2, 800)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
