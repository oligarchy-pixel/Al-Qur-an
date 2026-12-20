"""20 · Dzikir saat mendengar adzan: Radhiitu billaahi rabbaa (HR. Muslim 386). Gaya: visualisasi suara melingkar, garis menara emas."""
from common import *

NAME = "20_radhitu_billahi_rabba"
GOLD = (232, 196, 110); CREAM = (246, 240, 222); GREEN = (10, 26, 24); TEAL = (90, 200, 170)
PH = [
    ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah", "Aku bersaksi bahwa tidak ada tuhan selain Allah semata, tiada sekutu bagi-Nya"),
    ("وَأَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", "Wa anna Muhammadan ‘abduhu wa rasuuluh", "dan bahwa Muhammad adalah hamba dan utusan-Nya"),
    ("رَضِيتُ بِاللهِ رَبًّا", "Radhiitu billaahi rabbaa", "Aku ridha Allah sebagai Rabb"),
    ("وَبِمُحَمَّدٍ رَسُولًا", "Wa bi Muhammadin rasuulaa", "Muhammad sebagai Rasul"),
    ("وَبِالْإِسْلَامِ دِينًا", "Wa bil islaami diinaa", "dan Islam sebagai agama"),
]
CLIPS = [f"radhi{i + 1}" for i in range(5)]
T_CUE = (4.4, 8.2)
SEQ, t1 = seq(CLIPS, 8.4, 1.9)
T_MSG = (t1, t1 + 4.2)
T_FAD = (T_MSG[1] + 0.1, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R0 = W / 2, 1140, 230
NB = 96

# spektrum suara per frame untuk visualisasi
_vt = np.zeros(int(DUR * SR) + SR, np.float32)
for s, e, n in SEQ:
    v = voice(n)[:, 0]; i = int(s * SR); _vt[i:i + len(v)] += v
_NF = int(DUR * FPS) + 2
SPEC = np.zeros((_NF, NB // 2), np.float32)
_win = np.hanning(2048).astype(np.float32)
_edges = np.geomspace(3, 300, NB // 2 + 1).astype(int)
for f in range(_NF):
    i = int(f / FPS * SR)
    seg = _vt[i:i + 2048]
    if len(seg) < 2048 or not np.any(seg): continue
    X = np.abs(np.fft.rfft(seg * _win))
    SPEC[f] = [X[_edges[k]:max(_edges[k] + 1, _edges[k + 1])].mean() for k in range(NB // 2)]
SPEC = SPEC / (np.percentile(SPEC[SPEC > 0], 98) + 1e-9)
SPEC = np.clip(SPEC, 0, 1.2)
SPEC = np.maximum(SPEC, np.roll(SPEC, 1, 0) * 0.82)   # peluruhan halus
SPEC = (SPEC + np.roll(SPEC, 1, 1) + np.roll(SPEC, -1, 1)) / 3
SPEC = np.concatenate([SPEC, SPEC[:, ::-1]], 1)   # simetris kiri-kanan


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (6, 18, 18)), (0.55, (12, 34, 32)), (1, (4, 12, 12))])
    bg.alpha_composite(radial_glow(560, (40, 120, 100, 70), 1.6), (int(CX - 560), int(CY - 560)))
    # pola geometris samar
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(8):
        a = k / 8 * math.pi
        for rr in (420, 520, 640):
            d.line([(CX + rr * math.cos(a), CY + rr * math.sin(a)), (CX - rr * math.cos(a), CY - rr * math.sin(a))], fill=(232, 196, 110, 255), width=1)
    for rr in (360, 470, 600, 760):
        d.ellipse((CX - rr, CY - rr, CX + rr, CY + rr), outline=(232, 196, 110, 255), width=1)
    bg.alpha_composite(fade(lay, 0.06))
    # menara garis emas di tengah
    S = 2
    m = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    def L(pts, w=3): d.line([(x * S, y * S) for x, y in pts], fill=GOLD + (255,), width=w * S, joint="curve")
    bx, by = CX, CY + 182
    L([(bx - 46, by), (bx - 40, by - 200), (bx + 40, by - 200), (bx + 46, by), (bx - 46, by)])
    L([(bx - 58, by - 200), (bx + 58, by - 200)]); L([(bx - 52, by - 214), (bx + 52, by - 214)])
    L([(bx - 34, by - 214), (bx - 30, by - 300), (bx + 30, by - 300), (bx + 34, by - 214)])
    L([(bx - 44, by - 300), (bx + 44, by - 300)])
    d.arc(((bx - 30) * S, (by - 350) * S, (bx + 30) * S, (by - 280) * S), 180, 360, fill=GOLD + (255,), width=3 * S)
    L([(bx, by - 350), (bx, by - 378)])
    d.arc(((bx - 9) * S, (by - 398) * S, (bx + 9) * S, (by - 378) * S), 300, 240, fill=GOLD + (255,), width=2 * S)
    for yy in (by - 60, by - 120):
        d.arc(((bx - 14) * S, (yy - 34) * S, (bx + 14) * S, (yy - 6) * S), 180, 360, fill=GOLD + (255,), width=2 * S)
        L([(bx - 14, yy - 20), (bx - 14, yy)], 2); L([(bx + 14, yy - 20), (bx + 14, yy)], 2)
    _c["minaret"] = m.resize((W, H), Image.LANCZOS)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    fi = min(_NF - 1, int(t * FPS))
    sp = SPEC[fi] if not FLAGS["cover"] else 0.35 + 0.35 * np.abs(np.sin(np.arange(NB) * 0.37))
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # cincin gelombang saat kalimat mulai
    for s, e, n in SEQ + [(T_CUE[0], T_CUE[0], None)]:
        for kk in range(3):
            u = (t - s - kk * 0.35) / 2.6
            if 0 < u < 1:
                rr = R0 + 40 + u * 520
                d.ellipse(((CX - rr) * S, (CY - rr) * S, (CX + rr) * S, (CY + rr) * S), outline=TEAL + (int(120 * (1 - u)),), width=2 * S)
    base = 0.08 + 0.04 * math.sin(t * 1.5)
    for k in range(NB):
        a = k / NB * 2 * math.pi - math.pi / 2
        v = base + float(sp[k]) * 0.9
        r1, r2 = R0 + 14, R0 + 14 + 190 * v
        col = mix(GOLD, TEAL, clamp(v))
        x1, y1 = CX + r1 * math.cos(a), CY + r1 * math.sin(a)
        x2, y2 = CX + r2 * math.cos(a), CY + r2 * math.sin(a)
        d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill=col + (235,), width=6 * S)
    d.ellipse(((CX - R0) * S, (CY - R0) * S, (CX + R0) * S, (CY + R0) * S), outline=GOLD + (200,), width=3 * S)
    d.ellipse(((CX - R0 + 14) * S, (CY - R0 + 14) * S, (CX + R0 - 14) * S, (CY + R0 - 14) * S), outline=GOLD + (80,), width=1 * S)
    c.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    lvl = float(np.mean(sp))
    paste(c, radial_glow(R0, (232, 196, 110, 60), 1.4), CX, CY, clamp(0.3 + lvl * 2))
    c.alpha_composite(A["minaret"])

    card_intro(c, t, 20, "Saat Mendengar Adzan", "Diampuni dosanya dengan kalimat ridha", CREAM, GOLD, y=360)
    if not FLAGS["cover"]:
        a = window(t, *T_CUE, 0.5, 0.5)
        if a > 0:
            paste(c, text_img("Ketika muadzin mengucapkan", "serif", 54, CREAM, weight=600), W / 2, 260, a)
            paste(c, text_img("dua kalimat syahadat, ucapkanlah:", "serif", 54, GOLD, weight=600), W / 2, 340, a)
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t1 + 0.1
            phrase_block(c, *PH[i], 240, window(t, s - 0.3, nxt, 0.4, 0.4), CREAM, GOLD, ar_size=84 if i >= 2 else 66, shadow=4)
            ia = window(t, s - 0.3, nxt, 0.4, 0.4)
            if ia > 0:
                dd = ImageDraw.Draw(c)
                for j in range(5):
                    x = W / 2 + (j - 2) * 40; y = 1560
                    dd.ellipse((x - 8, y - 8, x + 8, y + 8), fill=GOLD if j <= i else None, outline=GOLD, width=2)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("رَضِيتُ بِاللهِ رَبًّا", "amiri_b", 80, GOLD, shadow=4), W / 2, 200, a)
            paste(c, text_img("Ridha kepada Allah, Rasul-Nya,", "serif", 54, CREAM, weight=600), W / 2, 320, a)
            paste(c, text_img("dan agama-Nya", "serif", 54, CREAM, weight=600), W / 2, 395, a)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((60, 100, W - 60, 960), 36, fill=(6, 18, 18, int(225 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Barang siapa ketika mendengar muadzin lalu mengucapkan: Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah, wa anna Muhammadan ‘abduhu wa rasuuluh, radhiitu billaahi rabbaa, wa bi Muhammadin rasuulaa, wa bil islaami diinaa, maka diampuni dosanya.”",
              "HR. MUSLIM NO. 386", CREAM, GOLD, y=560, size=40)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-460)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 90, 700, seed=201, lfo=0.05, depth=0.3) * 0.045 + noise_bed(DUR, 1500, 5000, seed=202, lfo=0.1) * 0.01
    s = np.zeros_like(x)
    place(s, sfx("whoosh", 1), T_CUE[0], 0.15)
    for st, e, n in SEQ:
        place(s, sfx("sparkle", int(st)), st - 0.1, 0.2)
    place(s, sfx("sparkle", 77), T_MSG[0], 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.8, 0.25), np.zeros_like(x), [(st, n) for st, e, n in SEQ])))


AR_ALL = "، ".join(p[0] for p in PH)
CAPTION = f"""
Saat Mendengar Adzan — Radhiitu Billaahi Rabbaa 🕌
Seri Dzikir Harian #20

{AR_ALL}

{", ".join(p[1] for p in PH)}.

Artinya: "{", ".join(p[2] for p in PH)}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa ketika mendengar muadzin lalu mengucapkan: Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah, wa anna Muhammadan ‘abduhu wa rasuuluh, radhiitu billaahi rabbaa, wa bi Muhammadin rasuulaa, wa bil islaami diinaa, maka diampuni dosanya." (HR. Muslim no. 386)

Dibaca ketika mendengar muadzin mengucapkan dua kalimat syahadat. Amalan ringan setiap kali adzan berkumandang 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaadzan #radhitubillahirabba #adzan #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((680, W, 4), np.uint8); a[..., :3] = (6, 18, 18)
    a[..., 3] = np.linspace(250, 0, 680)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 20", "sans", 32, GOLD, weight=700, track=7), W / 2, 130)
    paste(im, text_img("Saat Mendengar Adzan", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 245)
    paste(im, text_img("ucapkan, dan dosamu diampuni", "sans", 40, GOLD, weight=500), W / 2, 350)
    paste(im, text_img("رَضِيتُ بِاللهِ رَبًّا", "amiri_b", 92, CREAM, shadow=6), W / 2, 480)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, SEQ[2][0] + 0.8, cover, DUR)
