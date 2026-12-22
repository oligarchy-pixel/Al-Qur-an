"""31 · Doa ketika angin bertiup kencang (HR. Muslim 899). Gaya: garis arus angin generatif di atas bukit pasir, mengalir mengitari lingkaran perlindungan."""
from common import *

NAME = "31_doa_angin_kencang"
CREAM = (250, 240, 222); GOLD = (244, 196, 110); NIGHT = (20, 20, 40)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ خَيْرَهَا، وَخَيْرَ مَا فِيهَا، وَخَيْرَ مَا أُرْسِلَتْ بِهِ", "Allaahumma innii as-aluka khairahaa, wa khaira maa fiihaa, wa khaira maa ursilat bih",
       "Ya Allah, aku memohon kepada-Mu kebaikannya, kebaikan yang ada padanya, dan kebaikan yang ia diutus dengannya", 58),
      ("وَأَعُوذُ بِكَ مِنْ شَرِّهَا، وَشَرِّ مَا فِيهَا، وَشَرِّ مَا أُرْسِلَتْ بِهِ", "Wa a‘uudzu bika min syarrihaa, wa syarri maa fiihaa, wa syarri maa ursilat bih",
       "dan aku berlindung kepada-Mu dari keburukannya, keburukan yang ada padanya, dan keburukan yang ia diutus dengannya", 58)]
SEQ, t1 = seq(["angin1", "angin2", "angin1", "angin2"], 6.0, 1.7)
T_SHIELD = (SEQ[1][0] - 0.4, SEQ[1][0] + 2.4)
T_FAD = (t1 + 0.2, t1 + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, RS = W / 2, 900, 430
NPT = 140


def field(x, y, R):
    dx, dy = x - CX, y - CY
    r2 = dx * dx + dy * dy + 1e-6
    U = 1.0
    if R > 0:
        u = U * (1 - R * R * (dx * dx - dy * dy) / (r2 * r2))
        v = -U * 2 * R * R * dx * dy / (r2 * r2)
    else:
        u, v = U, 0.0
    v += 0.32 * math.sin(x / 210 + y / 380) + 0.12 * math.sin(x / 90 - y / 160)
    return u, v


def stream(y0, R):
    x, y = -120.0, y0; pts = [(x, y)]
    for _ in range(2000):
        u, v = field(x, y, R)
        n = math.hypot(u, v) + 1e-9
        x += 6 * u / n; y += 6 * v / n
        if R > 0 and math.hypot(x - CX, y - CY) < R + 2:
            ang = math.atan2(y - CY, x - CX); x, y = CX + (R + 2) * math.cos(ang), CY + (R + 2) * math.sin(ang)
        pts.append((x, y))
        if x > W + 120: break
    # resample
    P = np.array(pts); seg = np.hypot(*np.diff(P, axis=0).T); s = np.concatenate([[0], np.cumsum(seg)])
    q = np.linspace(0, s[-1], NPT)
    return np.stack([np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1])], 1), s[-1]


SEEDS = np.linspace(80, 1840, 64) + np.random.default_rng(31).uniform(-10, 10, 64)
L0 = [stream(y, 0) for y in SEEDS]
L1 = [stream(y, RS) for y in SEEDS]
RNG = np.random.default_rng(5)
DASH = [(RNG.uniform(0, 1), RNG.uniform(0.75, 1.3), RNG.integers(2, 4)) for _ in SEEDS]


def shield_k(t):
    return 1.0 if FLAGS["cover"] else ease(lin(t, *T_SHIELD))


_c = {}
def assets():
    if _c: return _c
    sky = vgrad(W, H, [(0, (16, 18, 44)), (0.45, (60, 44, 80)), (0.72, (170, 100, 90)), (1, (90, 56, 60))])
    S = 2
    for i, (yb, amp, col) in enumerate([(1500, 90, (110, 66, 64)), (1620, 70, (84, 50, 52)), (1760, 60, (58, 36, 42))]):
        m = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(m)
        pts = [(x * S, (yb - amp * math.sin(x / W * (1.4 + i * 0.5) * math.pi + i * 1.7) ** 2) * S) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W * S, H * S), (0, H * S)], fill=255)
        lay = Image.new("RGBA", (W, H), col + (0,)); lay.putalpha(m.resize((W, H), Image.LANCZOS))
        sky.alpha_composite(lay)
    rng = np.random.default_rng(1)
    d = ImageDraw.Draw(sky, "RGBA")
    for _ in range(80):
        x, y, r = rng.uniform(0, W), rng.uniform(0, 700), rng.uniform(0.8, 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 245, 225, int(rng.uniform(80, 200))))
    _c["bg"] = sky
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    k = shield_k(t)
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    speed = 0.10
    for j, ((p0, len0), (p1, len1)) in enumerate(zip(L0, L1)):
        P = p0 * (1 - k) + p1 * k
        ph, sp, nd = DASH[j]
        y_rel = abs(P[NPT // 2, 1] - CY) / 900
        col = mix(GOLD, (230, 210, 255), clamp(y_rel * 1.2))
        # garis dasar tipis
        d.line([(x * S, y * S) for x, y in P], fill=col + (26,), width=1 * S)
        # potongan bergerak
        for q in range(nd):
            u0 = (ph + q / nd + t * speed * sp) % 1.0
            i0 = int(u0 * NPT); i1 = min(NPT, i0 + 14)
            if i1 - i0 < 2: continue
            seg = P[i0:i1]
            d.line([(x * S, y * S) for x, y in seg], fill=col + (200,), width=3 * S, joint="curve")
    c.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    # lingkaran perlindungan
    if k > 0:
        L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        r = RS * (0.85 + 0.15 * k)
        d.ellipse(((CX - r) * S, (CY - r) * S, (CX + r) * S, (CY + r) * S), fill=(18, 16, 36, int(200 * k)), outline=GOLD + (int(220 * k),), width=3 * S)
        r2 = r + 16
        d.ellipse(((CX - r2) * S, (CY - r2) * S, (CX + r2) * S, (CY + r2) * S), outline=GOLD + (int(80 * k),), width=1 * S)
        c.alpha_composite(L.resize((W, H), Image.LANCZOS))
    else:
        pass
    band = np.zeros((760, W, 4), np.uint8); yy = np.linspace(-1, 1, 760)
    band[..., :3] = (14, 14, 32); band[..., 3] = (np.clip(1 - np.abs(yy) ** 2, 0, 1) * 150 * (1 - k))[:, None].astype(np.uint8)
    c.alpha_composite(Image.fromarray(band), (0, int(CY - 380)))

    card_intro(c, t, 31, "Doa Saat Angin Kencang", "Memohon kebaikannya, berlindung dari keburukannya", CREAM, GOLD, y=880)
    if not FLAGS["cover"]:
        a = window(t, SEQ[0][0] - 0.8, t1 + 0.1, 0.5, 0.5)
        paste(c, text_img("KETIKA ANGIN BERTIUP KENCANG", "sans", 32, GOLD, weight=700, track=6, shadow=4), W / 2, 230, a)
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t1 + 0.1
            aa = window(t, s - 0.3, nxt, 0.4, 0.4)
            if aa > 0:
                p = PH[i % 2]
                im = text_img(p[0], "amiri", 54, CREAM, max_w=700, gap=1.4, shadow=4)
                li = text_img(p[1], "serif", 36, GOLD, max_w=760, weight=700, shadow=3)
                mi = text_img(p[2], "sans", 28, CREAM, max_w=720, weight=400, shadow=3)
                tot = im.height + li.height + mi.height + 30
                y = CY - tot / 2
                paste(c, im, W / 2, y + im.height / 2, aa); y += im.height + 10
                paste(c, li, W / 2, y + li.height / 2, aa); y += li.height + 20
                paste(c, mi, W / 2, y + mi.height / 2, aa * 0.9)
        lbl = [("MEMOHON KEBAIKAN", 0), ("BERLINDUNG DARI KEBURUKAN", 1)]
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t1 + 0.1
            paste(c, text_img(lbl[i % 2][0], "sans", 28, CREAM, weight=600, track=6, shadow=3), W / 2, 1420, window(t, s - 0.3, nxt, 0.4, 0.4) * 0.85)
        paste(c, text_img("Ulangi bersama", "hand", 44, GOLD, shadow=3), W / 2, 300, window(t, SEQ[2][0] - 0.3, SEQ[3][1] + 0.4, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 300, W - 60, 1460), NIGHT, 238)
    card_text(c, t, *T_FAD, "Apabila angin bertiup kencang, Nabi shallallahu ‘alaihi wa sallam berdoa: “Allaahumma innii as-aluka khairahaa, wa khaira maa fiihaa, wa khaira maa ursilat bih, wa a‘uudzu bika min syarrihaa, wa syarri maa fiihaa, wa syarri maa ursilat bih.”",
              "HR. MUSLIM NO. 899", CREAM, GOLD, y=880, size=42, label="DALIL", says="Aisyah radhiyallahu ‘anha berkata:")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=40)
    watermark(c)
    return c


def audio():
    tt = np.arange(int(DUR * SR)) / SR
    gust = 0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * tt) * np.sin(2 * np.pi * 0.043 * tt + 1)
    x = noise_bed(DUR, 150, 1400, seed=311, lfo=0.13, depth=0.6) * 0.06 * gust[:, None]
    x += noise_bed(DUR, 1800, 5000, seed=312, lfo=0.21, depth=0.8) * 0.012
    kk = np.clip((tt - T_SHIELD[0]) / 2.8, 0, 1)
    x *= (1 - 0.45 * kk)[:, None]
    s = np.zeros_like(x)
    for j in range(5):
        place(s, sfx("whoosh", j), 1.0 + j * 4.3, 0.18, pan=(j % 2) * 0.6 - 0.3)
    place(s, sfx("thump", 3), T_SHIELD[0] + 1.2, 0.2)
    place(s, sfx("sparkle", 4), T_SHIELD[0] + 1.3, 0.25)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.8, duck=0.5)))


CAPTION = f"""
Doa Ketika Angin Bertiup Kencang 🌬️
Seri Dzikir Harian #31

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Aisyah radhiyallahu 'anha berkata: Apabila angin bertiup kencang, Nabi shallallahu 'alaihi wa sallam berdoa: "Allaahumma innii as-aluka khairahaa, wa khaira maa fiihaa, wa khaira maa ursilat bih, wa a'uudzu bika min syarrihaa, wa syarri maa fiihaa, wa syarri maa ursilat bih." (HR. Muslim no. 899)

Angin bisa membawa rahmat, bisa pula membawa azab. Mintalah kebaikannya, berlindunglah dari keburukannya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaangin #anginkencang #doaharian #cuacaekstrem #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 31", "sans", 32, GOLD, weight=700, track=7, shadow=4), W / 2, 160)
    paste(im, text_img("Doa Saat", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 280)
    paste(im, text_img("Angin Kencang", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 380)
    paste(im, text_img("اللَّهُمَّ إِنِّي أَسْأَلُكَ خَيْرَهَا", "amiri_b", 74, GOLD, shadow=4), W / 2, 860)
    paste(im, text_img("dan aku berlindung dari keburukannya", "serif", 44, CREAM, weight=600, shadow=3), W / 2, 960)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
