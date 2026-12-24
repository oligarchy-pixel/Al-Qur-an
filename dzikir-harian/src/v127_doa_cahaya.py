"""127 · Doa cahaya: "Allaahummaj'al fii qalbii nuuraa…" (HR. Muslim 763). Gaya: serat optik — berkas helai cahaya tipis mekar dari satu pangkal, denyut cahaya mengalir di setiap helai."""
from common import *

NAME = "127_doa_memohon_cahaya"
INK = (236, 240, 252); ACC = (255, 210, 120); BG = (6, 8, 22)
PH = [("اللَّهُمَّ اجْعَلْ فِي قَلْبِي نُورًا وَفِي لِسَانِي نُورًا", "Allaahummaj‘al fii qalbii nuuraa, wa fii lisaanii nuuraa", "Ya Allah, jadikanlah cahaya di hatiku dan cahaya di lisanku", 76),
      ("وَاجْعَلْ فِي سَمْعِي نُورًا وَاجْعَلْ فِي بَصَرِي نُورًا", "waj‘al fii sam‘ii nuuraa, waj‘al fii basharii nuuraa", "jadikanlah cahaya di pendengaranku dan cahaya di penglihatanku", 76),
      ("وَاجْعَلْ مِنْ خَلْفِي نُورًا وَمِنْ أَمَامِي نُورًا", "waj‘al min khalfii nuuraa, wa min amaamii nuuraa", "jadikanlah cahaya di belakangku dan cahaya di depanku", 76),
      ("وَاجْعَلْ مِنْ فَوْقِي نُورًا وَمِنْ تَحْتِي نُورًا", "waj‘al min fauqii nuuraa, wa min tahtii nuuraa", "jadikanlah cahaya di atasku dan cahaya di bawahku", 76),
      ("اللَّهُمَّ أَعْطِنِي نُورًا", "Allaahumma a‘thinii nuuraa", "Ya Allah, berikanlah aku cahaya", 112)]
LAB = ["HATI · LISAN", "PENDENGARAN · PENGLIHATAN", "BELAKANG · DEPAN", "ATAS · BAWAH", "CAHAYA"]
COLS = [(255, 170, 120), (140, 200, 255), (190, 150, 255), (120, 240, 200), (255, 226, 140)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], k=0.5, base=3.0) for p in PH] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
BASE = (540, 1990)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(127)
    strands = []
    for i in range(110):
        g = i % 5
        ang = -math.pi / 2 + (rng.random() - 0.5) * 2.2
        L = rng.uniform(600, 1000)
        ex, ey = BASE[0] + math.cos(ang) * L, BASE[1] + math.sin(ang) * L * 1.05
        ey = max(ey, 820 + rng.uniform(0, 120))
        cx, cy = BASE[0] + (ex - BASE[0]) * 0.2, BASE[1] - L * 0.5
        pts = []
        for k in range(30):
            u = k / 29
            x = (1 - u) ** 2 * BASE[0] + 2 * (1 - u) * u * cx + u * u * ex
            y = (1 - u) ** 2 * BASE[1] + 2 * (1 - u) * u * cy + u * u * ey
            pts.append((x, y))
        strands.append((g, pts, rng.uniform(0, 1), rng.uniform(0.25, 0.5)))
    _c["s"] = strands
    _c["stars"] = rng.random((120, 3))
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    nseen = len(SEQ) if cov else sum(t >= s for s, e, _ in SEQ)
    lit = []
    for g in range(5):
        if cov: lit.append(1.0); continue
        s = SEQ[g][0]
        lit.append(ease(clamp((t - s + 0.2) / 2.2)))
    boost = 0 if cov else max([window(t, SEQ[k][0] - 0.2, SEQ[k][0] + 2.0, 0.3, 1.2) for k in range(5, 10)] + [0])
    base = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(base)
    for (x, y, b) in A["stars"]:
        v = int(40 + 60 * b * (0.6 + 0.4 * math.sin(t * 2 + x * 10)))
        d.point((x * W, y * H), fill=(v, v, v + 20))
    glow = Image.new("RGB", (W, H), (0, 0, 0)); dg = ImageDraw.Draw(glow)
    for (g, pts, ph, sp) in A["s"]:
        a = lit[g]
        dim = (40, 44, 70)
        col = mix(dim, COLS[g], a)
        d.line(pts, fill=col, width=2)
        if a > 0.05:
            ex, ey = pts[-1]
            r = 5 + 3 * a
            d.ellipse((ex - r, ey - r, ex + r, ey + r), fill=mix(col, (255, 255, 255), 0.5))
            dg.ellipse((ex - r * 2, ey - r * 2, ex + r * 2, ey + r * 2), fill=tuple(int(cc * a) for cc in COLS[g]))
            # denyut mengalir
            u = (t * sp + ph) % 1
            j = int(u * 29); px, py = pts[j]
            dg.ellipse((px - 7, py - 7, px + 7, py + 7), fill=tuple(int(cc * a) for cc in COLS[g]))
            d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=(255, 255, 255))
    # pangkal bercahaya
    dg.ellipse((BASE[0] - 120, BASE[1] - 120, BASE[0] + 120, BASE[1] + 120), fill=(200, 170, 120))
    gb = np.asarray(glow.filter(ImageFilter.GaussianBlur(14))).astype(np.float32) * (0.9 + 0.5 * boost)
    img = np.asarray(base).astype(np.float32) + gb + np.asarray(glow.filter(ImageFilter.GaussianBlur(4))).astype(np.float32) * 0.6
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # label kelompok yang sedang menyala
    if not cov:
        for g in range(5):
            s = SEQ[g][0]; a = window(t, s + 0.5, s + 4.2, 0.4, 0.6)
            if a > 0: paste(c, text_img(LAB[g], "sans", 30, COLS[g], weight=700, track=6), W / 2, 1690, a)
    card_intro(c, t, 127, "Doa Memohon Cahaya", "Cahaya di hati, lisan & seluruh arah", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di setiap langkah dan arah,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kita butuh cahaya dari-Nya…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, (nseen - 1) % 5, 5, 700, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Allah adalah cahaya", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("langit dan bumi", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (6, 8, 22), 240)
    card_text(c, t, *T_FAD, "Ibnu ‘Abbas menceritakan, Rasulullah keluar menuju shalat (Subuh) sambil berdoa: “Allaahummaj‘al fii qalbii nuuraa, wa fii lisaanii nuuraa… wa min fauqii nuuraa, wa min tahtii nuuraa. Allaahumma a‘thinii nuuraa.”",
              "HR. MUSLIM NO. 763", INK, ACC, y=900, size=46, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 60, 300, seed=1271, lfo=0.04, depth=0.4) * 0.008
    pad = np.zeros(m)
    chord = (130.8, 196, 261.6, 329.6, 392)
    for k, f in enumerate(chord):
        on = np.clip((u - (SEQ[k][0] if k < len(SEQ) else 10)) / 3, 0, 1)
        pad += np.sin(2 * np.pi * f * u + 0.4 * np.sin(2 * np.pi * 0.07 * u * (k + 1))) * 0.006 * on
    pad += np.sin(2 * np.pi * 65.4 * u) * 0.008 * np.clip(u / 5, 0, 1)
    pad *= np.clip((DUR - 1 - u) / 6, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 1272 + i), st + 0.1, 0.1)
        n = int(2.0 * SR); uu = np.arange(n) / SR
        bl = np.sin(2 * np.pi * (COLS[i % 5][0] * 4 + 300) * uu) * np.exp(-uu * 2) * 0.12
        place(s, np.stack([bl, bl], 1).astype(np.float32), st, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.28), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Cahaya ✨
Seri Dzikir Harian #127

{chr(10).join(p[0] for p in PH)}

{', '.join(p[1] for p in PH)}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}. {PH[4][2]}."

📖 Dalil
Ibnu 'Abbas radhiyallahu 'anhuma menceritakan bahwa Rasulullah shallallahu 'alaihi wa sallam keluar menuju shalat sambil membaca doa ini. (HR. Muslim no. 763)

Cahaya hidayah di hati, lisan, pendengaran, penglihatan, dan dari segala arah. Mohonlah cahaya kepada Pemilik cahaya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doacahaya #doamenujumasjid #hidayah #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 127", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Memohon", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Cahaya", "serif", 130, ACC, weight=600), W / 2, 470)
    paste(im, text_img("allaahumma a‘thinii nuuraa", "hand", 60, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
