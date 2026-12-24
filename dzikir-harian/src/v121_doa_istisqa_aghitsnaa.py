"""121 · Doa istisqa "Allaahumma aghitsnaa" (HR. Bukhari 1014, Muslim 897). Gaya: sawah terasering di lereng bukit — petak kering terisi air hujan lalu menghijau, petak demi petak."""
from common import *
from common import _fft_filter

NAME = "121_doa_istisqa_allahumma_aghitsnaa"
INK = (40, 46, 52); ACC = (40, 120, 110)
PH = [("اللَّهُمَّ أَغِثْنَا", "Allaahumma aghitsnaa", "Ya Allah, turunkanlah hujan kepada kami", 128)]
REPS = 3
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=3.4)] * REPS * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NT = 9   # jumlah petak


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    edges = [900 + 1060 * (i / NT) ** 1.3 + (24 + 4 * i) * np.sin(xx[0] / 260 + i * 0.9) + (10 + 2 * i) * np.sin(xx[0] / 97 + i * 2.1) for i in range(NT + 1)]
    T = np.full((H, W), -1, np.int16); lip = np.zeros((H, W), np.float32)
    for i in range(NT):
        top, bot = edges[i][None, :], edges[i + 1][None, :]
        m = (yy >= top) & (yy < bot)
        T[m] = i
        lip += ((yy >= bot - (8 + 3.2 * i)) & (yy < bot)) * 1.0
    T[(yy >= edges[NT][None, :])] = NT - 1
    n = value_noise(W // 4, H // 4, 10, 3, 121)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    rng = np.random.default_rng(121)
    dry = np.array((176, 140, 96), np.float32) * (0.85 + 0.25 * n[..., None])
    cracks = (np.abs(np.sin(xx / 23 + n * 9) * np.sin(yy / 17 + n * 7)) < 0.04)
    dry[cracks] *= 0.7
    wet = np.array((120, 176, 200), np.float32) * (0.9 + 0.15 * (1 - (yy - 900) / 1000)[..., None]) + 10 * np.sin(xx / 7 + yy / 3)[..., None] * 0.2
    rice = np.zeros((H, W), np.float32)   # baris-baris padi
    rice[((xx + (yy // 22) * 9) % 26 < 9) & ((yy % 22) < 14)] = 1
    green = np.array((96, 160, 70), np.float32) * (0.85 + 0.2 * n[..., None])
    _c.update(T=T, lip=np.clip(lip, 0, 1), dry=dry, wet=wet, rice=rice, green=green, valid=(T >= 0))
    _c["sky_dry"] = np.asarray(vgrad(W, 1100, [(0, (236, 214, 170)), (1, (246, 232, 200))]))[..., :3].astype(np.float32)
    _c["sky_wet"] = np.asarray(vgrad(W, 1100, [(0, (170, 180, 192)), (1, (214, 222, 228))]))[..., :3].astype(np.float32)
    _c["sky_fresh"] = np.asarray(vgrad(W, 1100, [(0, (176, 214, 236)), (1, (232, 244, 246))]))[..., :3].astype(np.float32)
    _c["drops"] = rng.random((260, 3))
    _c["hill"] = np.clip((yy[:1100] - (720 + 60 * np.sin(xx[:1100] / 210) + 30 * np.sin(xx[:1100] / 80))) / 3, 0, 1)
    return _c


def progress(t):
    if FLAGS["cover"]: return 1.0, 1.0
    s0 = SEQ[0][0]; e = SEQ[-1][1]
    q = clamp((t - s0) / (e - s0)) * (NT + 1.5)
    rain = window(t, s0 - 2, e + 2, 2.5, 3.0)
    return q, rain


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    q, rain = progress(t)
    after = clamp((t - SEQ[-1][1]) / 4) if not cov else 1.0
    sky = A["sky_dry"] * (1 - rain) + A["sky_wet"] * rain
    sky = sky * (1 - after) + A["sky_fresh"] * after if after > 0 else sky
    img = np.zeros((H, W, 3), np.float32); img[:1100] = sky
    hcol = np.array((150, 150, 120), np.float32) * (1 - after) + np.array((110, 150, 120), np.float32) * after
    img[:1100] = img[:1100] * (1 - A["hill"][..., None] * 0.9) + hcol * A["hill"][..., None] * 0.9
    T = A["T"]; v = A["valid"]
    aw = np.clip(q - np.arange(NT), 0, 1)[np.clip(T, 0, NT - 1)]
    ag = np.clip((q - 1.4 - np.arange(NT)) * 0.8, 0, 1)[np.clip(T, 0, NT - 1)]
    ground = A["dry"] * (1 - aw[..., None]) + A["wet"] * aw[..., None]
    gr = A["rice"] * ag
    ground = ground * (1 - gr[..., None]) + A["green"] * gr[..., None]
    wall = np.array((128, 92, 60), np.float32) * (1 - ag[..., None] * 0.25) + np.array((70, 120, 50), np.float32) * ag[..., None] * 0.25
    ground = ground * (1 - A["lip"][..., None]) + wall * A["lip"][..., None]
    img[v] = ground[v]
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    L, d = lay()
    # awan
    for k in range(6):
        cx = (k * 230 + t * 12) % (W + 400) - 200; cy = 650 + (k % 3) * 40
        col = mix((255, 255, 255), (120, 128, 140), rain * 0.85)
        for j in range(4):
            r = 70 + 20 * ((k + j) % 3)
            d.ellipse((cx + j * 60 - r, cy - r * 0.6, cx + j * 60 + r, cy + r * 0.6), fill=col + (int(220 * (0.3 + 0.7 * max(rain, 0.25 * (1 - after)))),))
    # hujan
    if rain > 0:
        for i, (x0, y0, s) in enumerate(A["drops"][: int(260 * rain)]):
            y = (y0 * 1300 + t * (900 + 300 * s)) % 1300 + 640; x = x0 * W - (y - 640) * 0.12
            d.line([(x, y), (x - 6, y + 34)], fill=(230, 240, 250, 150), width=2)
    # pelangi setelah hujan
    if after > 0:
        for k, col in enumerate(((230, 90, 80), (240, 170, 70), (240, 220, 90), (110, 190, 110), (90, 150, 220), (140, 110, 200))):
            r = 560 - k * 16
            d.arc((540 - r, 940 - r, 540 + r, 940 + r), 195, 345, fill=col + (int(120 * after),), width=16)
    c.alpha_composite(L)
    card_intro(c, t, 121, "Doa Istisqa", "Memohon hujan yang menolong", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat bumi kering dan langit tertahan,", "serif", 58, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("Rasulullah mengangkat kedua tangan…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * len(SEQ), 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 600, ACC, gap=46, r=9)
            paste(c, text_img(f"PUTARAN {(nq - 1) // 3 + 1}/3", "sans", 26, ACC, weight=700, track=5), W / 2, 650)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hujan adalah rahmat,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("mintalah hanya kepada Allah", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 244, 236), 248)
    card_text(c, t, *T_FAD, "Seorang laki-laki masuk masjid pada hari Jumat saat Rasulullah berkhutbah, lalu berkata: “Harta binasa dan jalan-jalan terputus, berdoalah kepada Allah agar menurunkan hujan.” Maka Rasulullah mengangkat kedua tangannya dan berdoa: “Allaahumma aghitsnaa, allaahumma aghitsnaa, allaahumma aghitsnaa.”",
              "HR. BUKHARI NO. 1014 · MUSLIM NO. 897", INK, ACC, y=920, size=44, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    s0, e = SEQ[0][0], SEQ[-1][1]
    rainenv = np.clip((u - (s0 - 2)) / 3, 0, 1) * np.clip((e + 4 - u) / 4, 0, 1)
    rainn = noise_bed(DUR, 1500, 9000, seed=1211, lfo=0.1, depth=0.25)
    wind = noise_bed(DUR, 120, 600, seed=1212, lfo=0.05, depth=0.5) * 0.012 * (1 - rainenv[:, None] * 0.5)
    x = rainn * 0.03 * rainenv[:, None] + wind
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.4), (174.6, 0.25), (220, 0.25), (293.7, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1213)
    for i, (st, en, nm) in enumerate(SEQ):
        for j in range(3): place(s, sfx("drop", 1214 + i * 3 + j), st + 0.3 + j * 0.45 + rng.uniform(0, 0.2), 0.12, rng.uniform(-0.5, 0.5))
    place(s, sfx("thump", 1240), s0 - 1.5, 0.3)
    place(s, sfx("sparkle", 1241), e + 3.5, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Istisqa: Allaahumma Aghitsnaa 🌧️🌾
Seri Dzikir Harian #121

{PH[0][0]}

{PH[0][1]} (3×)

Artinya: "{PH[0][2]}."

📖 Dalil
Anas bin Malik radhiyallahu 'anhu menceritakan, seorang laki-laki masuk masjid pada hari Jumat ketika Rasulullah shallallahu 'alaihi wa sallam sedang berkhutbah. Ia berkata, "Wahai Rasulullah, harta telah binasa dan jalan-jalan terputus, berdoalah kepada Allah agar Dia menurunkan hujan." Maka Rasulullah mengangkat kedua tangannya lalu berdoa: "Allaahumma aghitsnaa, allaahumma aghitsnaa, allaahumma aghitsnaa." (HR. Bukhari no. 1014, Muslim no. 897)

Dibaca tiga kali. Dalam video, doa diulang tiga putaran sebagai latihan menghafal 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaistisqa #doaminta hujan #musimkemarau #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
""".replace("#doaminta hujan", "#doamintahujan")


def cover(im):
    cover_overlay(im, (246, 236, 214), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 121", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Istisqa", "serif", 130, INK, weight=600), W / 2, 340)
    paste(im, text_img("Memohon Hujan", "serif", 92, ACC, weight=600), W / 2, 460)
    paste(im, text_img("اللَّهُمَّ أَغِثْنَا", "amiri", 96, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
