"""26 · Doa setelah makan (HR. Abu Dawud 4023, Tirmidzi 3458, Ibnu Majah 3285). Gaya: ikon garis emas yang tergambar, lingkaran perjalanan rezeki."""
from common import *

NAME = "26_doa_setelah_makan"
CREAM = (244, 240, 226); GOLD = (226, 190, 110); BG = (12, 36, 32)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنِي هَٰذَا الطَّعَامَ، وَرَزَقَنِيهِ", "Alhamdulillaahil ladzii ath‘amanii haadzath tha‘aama wa razaqaniihi",
       "Segala puji bagi Allah yang telah memberiku makanan ini dan merezekikannya kepadaku", 64),
      ("مِنْ غَيْرِ حَوْلٍ مِنِّي وَلَا قُوَّةٍ", "min ghairi haulin minnii wa laa quwwah", "tanpa daya dan kekuatan dariku", 74)]
SEQ, t1 = seq(["kenyang1", "kenyang2", "kenyang1", "kenyang2"], 5.6, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.6)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, RR = W / 2, 820, 330
LABELS = ["Matahari", "Hujan", "Tanah", "Gandum", "Petani", "Hidangan"]
DRAW = (4.4, SEQ[1][1] + 0.5)          # ikon-ikon tergambar selama bacaan pertama


def arc_pts(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def icon(i):
    """Garis-garis ikon (koordinat lokal ±60)."""
    S = []
    if i == 0:      # matahari
        S.append(arc_pts(0, 0, 26, 0, 360, 36))
        for k in range(8):
            a = math.radians(k * 45)
            S.append([(38 * math.cos(a), 38 * math.sin(a)), (54 * math.cos(a), 54 * math.sin(a))])
    elif i == 1:    # awan & hujan
        S.append(arc_pts(-22, -6, 20, 90, 270, 14) + arc_pts(4, -18, 26, 200, 340, 16) + arc_pts(32, -2, 18, 270, 450, 14) + [(-22, 14)])
        for x in (-24, -2, 20):
            S.append([(x, 28), (x - 6, 46)])
    elif i == 2:    # tanah & benih
        S.append([(-56, 20)] + [(-56 + k * 8, 20 + 4 * math.sin(k)) for k in range(15)])
        S.append(arc_pts(0, 30, 10, 0, 360, 20))
        S.append([(0, 20), (0, -10)])
        S.append(arc_pts(-12, -10, 12, 270, 360, 8) + [(0, -10)])
        S.append(arc_pts(12, -22, 12, 90, 180, 8) + [(0, -10)])
    elif i == 3:    # gandum
        S.append([(0, 56), (0, -50)])
        for k in range(5):
            y = -40 + k * 16
            S.append(arc_pts(-10, y, 10, -60, 120, 10))
            S.append(arc_pts(10, y, 10, 60, 240, 10))
        S.append([(0, 20), (-26, -6)]); S.append([(0, 30), (26, 4)])
    elif i == 4:    # petani (topi caping + tangan)
        S.append([(-50, -8), (0, -40), (50, -8), (-50, -8)])
        S.append(arc_pts(0, 8, 16, 0, 360, 24))
        S.append([(-34, 56), (-26, 32), (26, 32), (34, 56)])
    elif i == 5:    # mangkuk & uap
        S.append([(-52, 4), (52, 4)])
        S.append(arc_pts(0, 4, 52, 0, 180, 24))
        S.append([(-20, 56), (20, 56)])
        for x in (-18, 0, 18):
            S.append([(x + 5 * math.sin(k * 0.9), -6 - k * 6) for k in range(8)])
    return S


ICONS = [icon(i) for i in range(6)]


def plen(p):
    return sum(math.hypot(p[k + 1][0] - p[k][0], p[k + 1][1] - p[k][1]) for k in range(len(p) - 1))


def draw_partial(d, strokes, ox, oy, prog, col, width, S=2, sc=1.0):
    tot = sum(plen(s) for s in strokes)
    budget = tot * clamp(prog)
    for s in strokes:
        if budget <= 0: break
        pts = [((ox + x * sc) * S, (oy + y * sc) * S) for x, y in s]
        L = plen(s)
        if budget >= L:
            d.line(pts, fill=col, width=width * S, joint="curve"); budget -= L
        else:
            out = [pts[0]]; acc = 0
            for k in range(len(s) - 1):
                seg = math.hypot(s[k + 1][0] - s[k][0], s[k + 1][1] - s[k][1])
                if acc + seg >= budget:
                    u = (budget - acc) / max(seg, 1e-6)
                    out.append((pts[k][0] + (pts[k + 1][0] - pts[k][0]) * u, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * u)); break
                out.append(pts[k + 1]); acc += seg
            if len(out) > 1: d.line(out, fill=col, width=width * S, joint="curve")
            budget = 0


def pos(i):
    a = math.radians(-90 + i * 60)
    return CX + RR * math.cos(a), CY + RR * math.sin(a)


def prog_at(t):
    if FLAGS["cover"]: return 6.0
    return 6.0 * ease(lin(t, *DRAW)) if t < DRAW[1] else 6.0


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (8, 28, 26)), (0.5, (14, 44, 40)), (1, (6, 22, 20))])
    n = value_noise(W, H, 300, 3, seed=26)
    a = np.asarray(bg, np.float32).copy(); a[..., :3] *= (0.92 + 0.14 * n)[..., None]
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for r in (RR - 110, RR + 110, RR + 170):
        d.ellipse((CX - r, CY - r, CX + r, CY + r), outline=GOLD + (255,), width=1)
    bg.alpha_composite(fade(lay, 0.18))
    _c["bg"] = bg
    _c["glow"] = radial_glow(110, (226, 190, 110, 70), 1.8)
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    p = prog_at(t)
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # busur penghubung antarikon
    for i in range(6):
        u = clamp(p - i - 0.55) / 0.45 if p > i + 0.55 else 0
        if u <= 0: continue
        a0 = -90 + i * 60 + 17; a1 = a0 + (60 - 34) * min(1, u)
        pts = arc_pts(CX, CY, RR, a0, a1, 20)
        d.line([(x * S, y * S) for x, y in pts], fill=GOLD + (170,), width=3 * S)
        if u < 1 and i < 5:
            ex, ey = pts[-1]; d.ellipse(((ex - 6) * S, (ey - 6) * S, (ex + 6) * S, (ey + 6) * S), fill=GOLD + (255,))
    # ikon
    for i in range(6):
        u = clamp(p - i) / 0.55
        if u <= 0: continue
        x, y = pos(i)
        d.ellipse(((x - 74) * S, (y - 74) * S, (x + 74) * S, (y + 74) * S), fill=(10, 32, 30, 255), outline=GOLD + (int(120 * min(1, u * 2)),), width=2 * S)
        draw_partial(d, ICONS[i], x, y, u, GOLD + (255,), 4, S, 0.95)
    c.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    for i in range(6):
        x, y = pos(i)
        u = clamp(p - i - 0.4) / 0.6
        if u > 0:
            ang = math.radians(-90 + i * 60)
            paste(c, text_img(LABELS[i], "sans", 26, CREAM, weight=600, track=3), CX + (RR + 150) * math.cos(ang), CY + (RR + 118) * math.sin(ang), u * 0.85)
    # pusat: "Alhamdulillah" & denyut cahaya
    pa = 1.0 if FLAGS["cover"] else ease(lin(t, DRAW[1] - 0.6, DRAW[1] + 0.8))
    if pa > 0:
        pulse = 0.8 + 0.2 * math.sin(t * 2.2)
        paste(c, radial_glow(220, (226, 190, 110, 70), 1.6), CX, CY, pa * pulse)
        paste(c, text_img("الْحَمْدُ لِلَّهِ", "amiri_b", 92, GOLD, shadow=4), CX, CY - 10, pa)
        paste(c, text_img("semua dari-Nya", "serif", 38, CREAM, weight=600), CX, CY + 76, pa * 0.85)
    elif not FLAGS["cover"]:
        paste(c, text_img("Dari mana", "serif", 46, CREAM, weight=600), CX, CY - 34, window(t, 4.6, DRAW[1] - 0.4, 0.6, 0.6))
        paste(c, text_img("makanan kita?", "serif", 46, CREAM, weight=600), CX, CY + 26, window(t, 4.6, DRAW[1] - 0.4, 0.6, 0.6))

    card_intro(c, t, 26, "Doa Setelah Makan", "Diampuni dosa yang telah lalu", CREAM, GOLD, y=1530)
    if not FLAGS["cover"]:
        a = window(t, SEQ[0][0] - 0.8, t1 + 0.1, 0.5, 0.5)
        paste(c, text_img("SELESAI MAKAN, UCAPKAN:", "sans", 32, GOLD, weight=700, track=6), W / 2, 200, a)
        show_seq(c, t, SEQ, PH + PH, 1460, CREAM, GOLD, t1 + 0.1, shadow=3)
        paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1352, window(t, SEQ[2][0] - 0.3, SEQ[3][1] + 0.4, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Diampuni dosanya", "serif", 64, CREAM, weight=600), W / 2, 1460, a)
            paste(c, text_img("yang telah lalu", "serif", 64, GOLD, weight=600), W / 2, 1545, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 380, W - 60, 1280), BG, 235)
    card_text(c, t, *T_FAD, "“Barang siapa makan suatu makanan lalu mengucapkan: Alhamdulillaahil ladzii ath‘amanii haadzath tha‘aama wa razaqaniihi min ghairi haulin minnii wa laa quwwah, maka diampuni dosanya yang telah lalu.”",
              "HR. ABU DAWUD 4023 · TIRMIDZI 3458 · IBNU MAJAH 3285", CREAM, GOLD, y=850, size=42)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=620)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 100, 800, seed=261, lfo=0.05, depth=0.3) * 0.035
    s = np.zeros_like(x)
    for i in range(6):
        ti = DRAW[0] + (DRAW[1] - DRAW[0]) * (i / 6)
        place(s, sfx("pen", i), ti, 0.10, pan=(i - 2.5) / 4)
        place(s, sfx("pop", i), ti + 0.05, 0.12)
    place(s, sfx("sparkle", 7), DRAW[1] - 0.2, 0.3)
    place(s, sfx("sparkle", 8), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Setelah Makan — Diampuni Dosa yang Telah Lalu 🍲
Seri Dzikir Harian #26

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa makan suatu makanan lalu mengucapkan: Alhamdulillaahil ladzii ath'amanii haadzath tha'aama wa razaqaniihi min ghairi haulin minnii wa laa quwwah, maka diampuni dosanya yang telah lalu." (HR. Abu Dawud no. 4023, Tirmidzi no. 3458, Ibnu Majah no. 3285)

Matahari, hujan, tanah, petani… sepiring makanan lahir dari karunia yang tak mampu kita ciptakan sendiri 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasetelahmakan #alhamdulillah #adabmakan #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 26", "sans", 32, GOLD, weight=700, track=7), W / 2, 150)
    paste(im, text_img("Doa Setelah Makan", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 270)
    paste(im, text_img("dosa yang telah lalu diampuni", "sans", 42, GOLD, weight=600), W / 2, 1460)
    paste(im, text_img("satu doa, setiap selesai makan", "serif", 50, CREAM, weight=500), W / 2, 1550)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
