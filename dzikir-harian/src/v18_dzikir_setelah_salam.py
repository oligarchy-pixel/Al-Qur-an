"""18 · Dzikir setelah salam: istighfar 3× + Allahumma antas salaam (HR. Muslim 591). Gaya: tenun songket, tiap bacaan menenun satu bagian kain."""
from common import *

NAME = "18_dzikir_setelah_salam"
GOLD = (226, 180, 84); GOLD_H = (252, 218, 128); MAROON = (122, 18, 38); CREAM = (252, 242, 222); WOODC = (110, 70, 40)
PH_I = ("أَسْتَغْفِرُ اللهَ", "Astaghfirullaah", "Aku memohon ampun kepada Allah")
PH_S = ("اللَّهُمَّ أَنْتَ السَّلَامُ وَمِنْكَ السَّلَامُ، تَبَارَكْتَ يَا ذَا الْجَلَالِ وَالْإِكْرَامِ",
        "Allaahumma antas salaam wa minkas salaam, tabaarakta yaa dzal jalaali wal ikraam",
        "Ya Allah, Engkau-lah As-Salam, dan dari-Mu keselamatan. Mahaberkah Engkau, wahai Pemilik keagungan dan kemuliaan")
GX, GY, CS = 70, 90, 11
LX, LY = (W - GX * CS) // 2, 1730          # pojok kiri-bawah kain
T0 = 4.6
SEGS = []    # (mulai, klip, baris_awal, baris_akhir, durasi_tenun)
t = T0
for k in range(3):
    SEGS.append((t, "astaghfirullah", 12 * k, 12 * k + 12, 3.2)); t += 4.0
SEGS.append((t, "antassalam", 36, 78, 7.0)); t += 7.6
SEGS.append((t, None, 78, 90, 2.4)); t += 3.0
T_MSG = (t, t + 4.0)
TE = T_MSG[1]
T_FAD = (TE + 0.1, TE + 9.6)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def pattern():
    P = np.zeros((GY, GX), np.uint8)    # 0 dasar, 1 emas, 2 emas terang
    def band(r0, up=True):
        for x in range(GX):
            P[r0, x] = P[r0 + 1, x] = 1; P[r0 + 10, x] = P[r0 + 11, x] = 1
        for x in range(GX):
            u = x % 10
            h = 5 - abs(u - 5)
            for y in range(h * 2 if h else 0):
                yy = r0 + 2 + y if up else r0 + 9 - y
                if abs(u - 5) <= 5 - y // 2:
                    P[yy, x] = 2 if (y + x) % 3 == 0 else 1
            if u == 5: P[r0 + 5 if up else r0 + 6, x] = 0
    for k in range(3): band(12 * k, up=True)
    band(78, up=False)
    cx, cy = GX // 2, 57
    for y in range(36, 78):
        for x in range(GX):
            d = abs(x - cx) + abs(y - cy)
            if 18 <= d <= 19: P[y, x] = 1
            elif d <= 11:
                P[y, x] = 2 if d % 3 == 0 else 1
                if (abs(x - cx) == abs(y - cy) or x == cx or y == cy) and d < 9: P[y, x] = 0
            elif d <= 13 and (x + y) % 2 == 0: P[y, x] = 1
            for bx, by in ((8, 42), (61, 42), (8, 72), (61, 72), (20, 50), (49, 50), (20, 64), (49, 64)):
                if abs(x - bx) + abs(y - by) <= 2: P[y, x] = 1 if abs(x - bx) + abs(y - by) == 2 else 2
    return P


_c = {}
def assets():
    if _c: return _c
    P = pattern()
    img = np.zeros((GY * CS, GX * CS, 3), np.float32)
    yy, xx = np.mgrid[0:CS, 0:CS]
    for y in range(GY):
        for x in range(GX):
            v = P[y, x]
            base = np.array(MAROON if v == 0 else GOLD if v == 1 else GOLD_H, np.float32)
            tw = 1 + (0.09 if (x + y) % 4 < 2 else -0.05)
            cell = base[None, None, :] * tw * (1 - 0.18 * (np.abs(yy - CS / 2) / CS) ** 1)[..., None]
            if v: cell = cell * (0.9 + 0.2 * ((xx + yy) % 4 < 2))[..., None]
            img[(GY - 1 - y) * CS:(GY - y) * CS, x * CS:(x + 1) * CS] = cell
    _c["cloth"] = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert("RGBA")
    bg = vgrad(W, H, [(0, (40, 16, 22)), (1, (18, 8, 10))])
    d = ImageDraw.Draw(bg)
    x0, x1 = LX - 40, LX + GX * CS + 40
    ytop = LY - GY * CS
    for xx_ in range(LX + 4, LX + GX * CS, 8):     # benang lungsin
        d.line([(xx_, ytop - 40), (xx_, LY)], fill=(214, 196, 168), width=1)
    d.rounded_rectangle((x0, ytop - 80, x1, ytop - 40), 12, fill=WOODC)
    d.rounded_rectangle((x0, LY + 10, x1, LY + 50), 12, fill=WOODC)
    d.rectangle((x0 + 10, ytop - 70, x1 - 10, ytop - 60), fill=(140, 96, 56))
    _c["bg"] = bg
    sh = Image.new("RGBA", (220, 44), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.polygon([(0, 22), (40, 4), (180, 4), (220, 22), (180, 40), (40, 40)], fill=(170, 112, 60))
    ds.rectangle((70, 14, 150, 30), fill=(90, 56, 30)); ds.line([(80, 22), (140, 22)], fill=GOLD_H, width=3)
    _c["shuttle"] = sh
    return _c


def woven(t):
    """-> (jumlah baris utuh, pecahan baris berjalan)"""
    if FLAGS["cover"]: return GY, 0.0
    rows = 0.0
    for s, clip, r0, r1, dur in SEGS:
        if t >= s:
            rows = r0 + (r1 - r0) * lin(t, s + 0.1, s + 0.1 + dur)
    return int(rows), rows - int(rows)


def frame(t):
    A = assets()
    c = A["bg"].copy()
    n, f = woven(t)
    if n > 0:
        h = n * CS
        c.alpha_composite(A["cloth"].crop((0, GY * CS - h, GX * CS, GY * CS)), (LX, LY - h))
    if n < GY and f > 0:
        row = A["cloth"].crop((0, (GY - 1 - n) * CS, GX * CS, (GY - n) * CS))
        wv = int(GX * CS * f)
        rtl = n % 2 == 1
        if wv > 0:
            if rtl:
                c.alpha_composite(row.crop((GX * CS - wv, 0, GX * CS, CS)), (LX + GX * CS - wv, LY - (n + 1) * CS))
            else:
                c.alpha_composite(row.crop((0, 0, wv, CS)), (LX, LY - (n + 1) * CS))
        sx = LX + (GX * CS - wv if rtl else wv)
        paste(c, A["shuttle"], sx, LY - (n + 0.5) * CS)
    # kilau emas
    if n >= GY and not FLAGS["cover"]:
        g = (t - T_MSG[0]) / 3.0
        if 0 < g < 1.2:
            lay = Image.new("RGBA", (GX * CS, GY * CS), (0, 0, 0, 0))
            ImageDraw.Draw(lay).polygon([(g * 1400 - 400, 0), (g * 1400 - 250, 0), (g * 1400 - 650, GY * CS), (g * 1400 - 800, GY * CS)], fill=(255, 245, 200, 90))
            c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)), (LX, LY - GY * CS))

    card_intro(c, t, 18, "Dzikir Setelah Salam", "Seperti yang Rasulullah ucapkan selepas shalat", CREAM, GOLD, y=360)
    if not FLAGS["cover"]:
        for i, (s, clip, r0, r1, dur) in enumerate(SEGS):
            if clip is None: continue
            nxt = SEGS[i + 1][0] if i + 1 < len(SEGS) else TE
            a = window(t, s - 0.3, nxt - 0.05, 0.4, 0.4)
            if a <= 0: continue
            if clip == "astaghfirullah":
                paste(c, text_img(f"{i + 1} / 3", "sans", 30, GOLD, weight=700, track=4), W / 2, 110, a)
                phrase_block(c, *PH_I, 250, a, CREAM, GOLD, ar_size=100, shadow=4)
            else:
                phrase_block(c, *PH_S, 190, a, CREAM, GOLD, ar_size=56, shadow=4)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Engkau-lah As-Salam,", "serif", 66, CREAM, weight=600, shadow=4), W / 2, 300, a)
            paste(c, text_img("dan dari-Mu keselamatan", "serif", 66, GOLD, weight=600, shadow=4), W / 2, 390, a)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((60, 560, W - 60, 1420), 36, fill=(30, 10, 14, int(225 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Rasulullah shallallahu ‘alaihi wa sallam apabila selesai dari shalatnya, beliau beristighfar tiga kali dan mengucapkan: Allahumma antas salaam wa minkas salaam, tabaarakta yaa dzal jalaali wal ikraam.”",
              "HR. MUSLIM NO. 591", CREAM, GOLD, y=1010, size=44, label="DALIL", says="Tsauban radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-450)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 120, 900, seed=181, lfo=0.06, depth=0.3) * 0.04
    s = np.zeros_like(x)
    for st, clip, r0, r1, dur in SEGS:
        nrow = r1 - r0
        for j in range(nrow):
            tj = st + 0.1 + dur * j / nrow
            place(s, sfx("tick", int(tj * 10)), tj, 0.10, pan=0.4 if j % 2 else -0.4)
            if j % 4 == 0: place(s, sfx("thump", int(tj * 10)), tj, 0.10)
    place(s, sfx("sparkle", 18), T_MSG[0], 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st + 0.15, clip) for st, clip, *_ in SEGS if clip]
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.4, 0.22), np.zeros_like(x), ev)))


CAPTION = f"""
Dzikir Setelah Salam — Istighfar 3× & Allahumma Antas Salaam 🧵
Seri Dzikir Harian #18

أَسْتَغْفِرُ اللهَ (3×)
Astaghfirullaah (3×)

{PH_S[0]}
{PH_S[1]}
Artinya: "{PH_S[2]}."

✨ Dalil
Tsauban radhiyallahu ‘anhu berkata: "Rasulullah shallallahu 'alaihi wa sallam apabila selesai dari shalatnya, beliau beristighfar tiga kali dan mengucapkan: Allahumma antas salaam wa minkas salaam, tabaarakta yaa dzal jalaali wal ikraam." (HR. Muslim no. 591)

Seperti kain songket yang ditenun helai demi helai, dzikir selepas shalat merajut ketenangan hari kita 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirsetelahshalat #allahummaantassalam #istighfar #wiridshalat #songket #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((700, W, 4), np.uint8); a[..., :3] = (34, 12, 18)
    a[..., 3] = np.linspace(250, 0, 700)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 18", "sans", 32, GOLD, weight=700, track=7), W / 2, 120)
    paste(im, text_img("Dzikir Setelah Salam", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 235)
    paste(im, text_img("istighfar 3× · Allahumma antas salaam", "sans", 38, GOLD, weight=500), W / 2, 340)
    paste(im, text_img("اللَّهُمَّ أَنْتَ السَّلَامُ وَمِنْكَ السَّلَامُ", "amiri_b", 70, CREAM, shadow=6), W / 2, 470)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE - 1, cover, DUR)
