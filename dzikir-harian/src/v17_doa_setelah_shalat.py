"""17 · Allahumma a‘innii (HR. Abu Dawud 1522, Nasa'i 1303). Gaya: jam langit minimalis, matahari berputar melewati lima waktu shalat."""
from common import *

NAME = "17_doa_akhir_shalat"
AR = "اللَّهُمَّ أَعِنِّي عَلَىٰ ذِكْرِكَ وَشُكْرِكَ وَحُسْنِ عِبَادَتِكَ"
LA = "Allaahumma a‘innii ‘alaa dzikrika wa syukrika wa husni ‘ibaadatik"
ME = "Ya Allah, tolonglah aku untuk berdzikir kepada-Mu, bersyukur kepada-Mu, dan beribadah kepada-Mu dengan baik"
PR = ["SUBUH", "ZHUHUR", "ASHAR", "MAGHRIB", "ISYA"]
# (sudut matahari derajat, sudut bulan, warna atas, warna bawah, warna garis)
PAL = [
    (192, None, (36, 48, 96), (196, 132, 150), (255, 236, 220)),
    (92, None, (92, 170, 220), (196, 230, 240), (255, 255, 255)),
    (38, None, (222, 170, 96), (246, 216, 150), (255, 250, 236)),
    (2, None, (110, 60, 110), (238, 120, 80), (255, 236, 220)),
    (-40, 140, (12, 18, 44), (36, 44, 90), (240, 236, 255)),
]
T0, MOVE, VL, HOLD = 4.6, 2.2, voice_len("ainni"), 1.4
SEG = MOVE + VL + HOLD
TS = [T0 + i * SEG for i in range(5)]
TE = T0 + 5 * SEG
T_FAD = (TE + 0.2, TE + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R = W / 2, 1060, 380


def state(t):
    """-> (palet_awal, palet_tujuan, k, indeks_shalat)"""
    if FLAGS["cover"]: t = TS[3] + MOVE + 1
    if t < T0: return PAL[0], PAL[0], 1.0, 0
    i = min(4, int((t - T0) / SEG))
    k = ease(lin(t, TS[i], TS[i] + MOVE)) if i > 0 else 1.0
    return PAL[max(0, i - 1)], PAL[i], k, i


def lerp(a, b, k):
    return a + (b - a) * k


_c = {}

def frame(t):
    a, b, k, i = state(t)
    top = mix(a[2], b[2], k); bot = mix(a[3], b[3], k); ln = mix(a[4], b[4], k)
    c = vgrad(W, H, [(0, top), (0.62, bot), (1, mix(bot, (0, 0, 0), 0.35))])
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # bintang (malam & subuh)
    night = 1.0 if i == 0 else (1 - k if i == 1 else (k if i == 4 else 0.0))
    rng = np.random.default_rng(3)
    for _ in range(120):
        x, y, s = rng.random() * W, rng.random() * 1200, rng.random() * 2 + 0.6
        d.ellipse(((x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S), fill=(255, 255, 255, int(200 * night * rng.random())))
    # lingkaran jam langit
    d.ellipse(((CX - R) * S, (CY - R) * S, (CX + R) * S, (CY + R) * S), outline=ln + (150,), width=3 * S)
    d.ellipse(((CX - R - 26) * S, (CY - R - 26) * S, (CX + R + 26) * S, (CY + R + 26) * S), outline=ln + (50,), width=1 * S)
    for j in range(60):
        ang = j / 60 * 2 * math.pi
        r0 = R + (10 if j % 5 else 18)
        d.line([((CX + R * math.cos(ang)) * S, (CY + R * math.sin(ang)) * S), ((CX + r0 * math.cos(ang)) * S, (CY + r0 * math.sin(ang)) * S)], fill=ln + (110,), width=S * (2 if j % 5 == 0 else 1))
    # cakrawala
    d.line([((CX - R - 60) * S, CY * S), ((CX + R + 60) * S, CY * S)], fill=ln + (200,), width=3 * S)
    # masjid garis
    m = [(-120, 0), (-120, -90), (-60, -90), (-60, -120)]
    col = ln + (230,)
    d.arc(((CX - 70) * S, (CY - 230) * S, (CX + 70) * S, (CY - 90) * S), 180, 360, fill=col, width=3 * S)
    d.line([((CX - 70) * S, (CY - 160) * S), ((CX - 70) * S, CY * S)], fill=col, width=3 * S)
    d.line([((CX + 70) * S, (CY - 160) * S), ((CX + 70) * S, CY * S)], fill=col, width=3 * S)
    d.line([(CX * S, (CY - 230) * S), (CX * S, (CY - 262) * S)], fill=col, width=3 * S)
    d.arc(((CX - 9) * S, (CY - 282) * S, (CX + 9) * S, (CY - 262) * S), 300, 240, fill=col, width=2 * S)
    for mx in (-170, 170):
        d.line([((CX + mx) * S, (CY - 250) * S), ((CX + mx) * S, CY * S)], fill=col, width=3 * S)
        d.line([((CX + mx - 14) * S, (CY - 250) * S), ((CX + mx) * S, (CY - 290) * S), ((CX + mx + 14) * S, (CY - 250) * S)], fill=col, width=3 * S)
    d.arc(((CX - 26) * S, (CY - 60) * S, (CX + 26) * S, (CY + 0) * S), 180, 360, fill=col, width=3 * S)
    lay = lay.resize((W, H), Image.LANCZOS)
    c.alpha_composite(lay)
    # matahari
    sa = math.radians(lerp(a[0], b[0], k))
    sx, sy = CX + (R - 70) * math.cos(sa), CY - (R - 70) * math.sin(sa)
    if sy < CY + 40:
        vis = clamp((CY + 40 - sy) / 80)
        paste(c, radial_glow(150, (255, 236, 180, 170), 1.8), sx, sy, vis)
        paste(c, radial_glow(46, (255, 246, 220, 255), 0.35), sx, sy, vis)
    if i == 4:
        ma = math.radians(140)
        mx, my = CX + (R - 90) * math.cos(ma), CY - (R - 90) * math.sin(ma)
        mm = Image.new("L", (120, 120), 0); dm = ImageDraw.Draw(mm)
        dm.ellipse((20, 20, 100, 100), fill=255); dm.ellipse((42, 10, 122, 90), fill=0)
        moon = Image.new("RGBA", (120, 120), (250, 240, 210, 255)); moon.putalpha(mm)
        paste(c, radial_glow(110, (220, 220, 255, 90), 2), mx, my, k)
        paste(c, moon, mx, my, k)
    # penutup bawah cakrawala (air tenang)
    low = Image.new("RGBA", (W, H - int(CY)), mix(bot, (0, 0, 0), 0.25) + (120,))
    c.alpha_composite(low, (0, int(CY) + 2))
    if sy < CY + 40:   # pantulan matahari di air
        ref = radial_glow(60, (255, 236, 190, 120), 1.5).resize((90, 420))
        paste(c, ref, sx, CY + 230, clamp((CY + 40 - sy) / 80) * 0.8)
    if "shade" not in _c:
        g = np.zeros((760, W, 4), np.uint8); g[..., 3] = (np.linspace(1, 0, 760) ** 1.2 * 120)[:, None].astype(np.uint8)
        _c["shade"] = Image.fromarray(g)
    c.alpha_composite(_c["shade"])
    lc = ln
    # label waktu shalat
    if not FLAGS["cover"]:
        for j, name in enumerate(PR):
            x = W / 2 + (j - 2) * 190
            on = j == i and t >= T0
            done = j < i or (j == i and t > TS[j] + MOVE + VL)
            paste(c, text_img(name, "sans", 26, lc + (255,), weight=700 if on else 500, track=4), x, 1580, 1.0 if on else 0.55)
            dd = ImageDraw.Draw(c)
            r = 10 if on else 7
            dd.ellipse((x - r, 1625 - r, x + r, 1625 + r), fill=lc if done else None, outline=lc, width=2)
    card_intro(c, t, 17, "Doa di Akhir Shalat", "Wasiat Rasulullah kepada Mu‘adz bin Jabal", (255, 250, 240), (255, 220, 190), y=380)
    if not FLAGS["cover"]:
        for j, s in enumerate(TS):
            a_ = window(t, s + MOVE - 0.4, s + SEG + 0.1, 0.4, 0.4)
            if a_ > 0:
                paste(c, text_img(f"SELESAI SHALAT {PR[j]}", "sans", 28, lc + (255,), weight=700, track=6), W / 2, 120, a_)
                phrase_block(c, AR, LA, ME, 250, a_, (255, 252, 244), lc if i != 1 else (255, 255, 255), ar_size=64, shadow=5)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((60, 120, W - 60, 900), 36, fill=(10, 14, 36, int(210 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Wahai Mu‘adz, demi Allah sungguh aku mencintaimu. Aku wasiatkan kepadamu, jangan engkau tinggalkan di akhir setiap shalat untuk mengucapkan: Allahumma a‘innii ‘alaa dzikrika wa syukrika wa husni ‘ibaadatik.”",
              "HR. ABU DAWUD NO. 1522 · NASA'I NO. 1303", (255, 250, 240), (255, 214, 160), y=560, size=44)
    card_outro(c, t, *T_OUT, (255, 250, 240), (255, 214, 160), dy=-440)
    watermark(c)
    return c


def audio():
    from v02_istighfar_100 import crickets
    from v04_kebun_kurma import birds
    x = noise_bed(DUR, 200, 1600, seed=171, lfo=0.06, depth=0.3) * 0.035
    n = len(x); tt = np.arange(n) / SR
    bi = birds(DUR) * 0.05; cr = crickets(DUR) * 0.03
    day = np.clip((tt - TS[1]) / 3, 0, 1) * (1 - np.clip((tt - TS[3]) / 3, 0, 1))
    nightv = 1 - np.clip((tt - TS[0] - 3) / 3, 0, 1) + np.clip((tt - TS[4]) / 3, 0, 1)
    x = x + bi * day[:, None] + cr * np.clip(nightv, 0, 1)[:, None]
    s = np.zeros_like(x)
    for j, st in enumerate(TS):
        if j: place(s, sfx("whoosh", j), st, 0.12)
        place(s, sfx("sparkle", j), st + MOVE - 0.2, 0.3)
    place(s, sfx("whoosh", 9), T_FAD[0] - 0.3, 0.12)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.6, 0.22), np.zeros_like(x), [(st + MOVE, "ainni") for st in TS])))


CAPTION = f"""
Doa di Akhir Setiap Shalat — Wasiat untuk Mu‘adz 🕌
Seri Dzikir Harian #17

{AR}
{LA}
Artinya: "{ME}."

✨ Dalil
Rasulullah shallallahu 'alaihi wa sallam memegang tangan Mu‘adz bin Jabal radhiyallahu ‘anhu dan bersabda: "Wahai Mu‘adz, demi Allah sungguh aku mencintaimu. Aku wasiatkan kepadamu wahai Mu‘adz, jangan engkau tinggalkan di akhir setiap shalat untuk mengucapkan: Allahumma a‘innii ‘alaa dzikrika wa syukrika wa husni ‘ibaadatik." (HR. Abu Dawud no. 1522, Nasa'i no. 1303)

Lima waktu, lima kali doa, agar dzikir, syukur, dan ibadah kita makin baik 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasetelahshalat #allahummaainni #wasiatnabi #muadzbinjabal #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((680, W, 4), np.uint8); a[..., :3] = (80, 44, 90)
    a[..., 3] = np.linspace(230, 0, 680)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 17", "sans", 32, (255, 214, 170), weight=700, track=7), W / 2, 130)
    paste(im, text_img("Doa di Akhir Shalat", "serif", 106, (255, 250, 240), weight=600, shadow=6), W / 2, 250)
    paste(im, text_img("wasiat Rasulullah untuk Mu‘adz", "sans", 40, (255, 214, 170), weight=500), W / 2, 360)
    paste(im, text_img("اللَّهُمَّ أَعِنِّي عَلَىٰ ذِكْرِكَ وَشُكْرِكَ وَحُسْنِ عِبَادَتِكَ", "amiri_b", 58, (255, 250, 240), max_w=1000, shadow=5), W / 2, 490)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TS[3] + MOVE + 1, cover, DUR)
