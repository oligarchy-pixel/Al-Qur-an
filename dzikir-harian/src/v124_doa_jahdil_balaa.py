"""124 · Berlindung dari beratnya musibah, kesengsaraan, takdir buruk & kegembiraan musuh (HR. Bukhari 6616, Muslim 2707). Gaya: papan catur kayu tampak perspektif — bidak-bidak ancaman tumbang satu per satu, raja tetap berdiri dalam lindungan."""
from common import *
from common import _fft_filter

NAME = "124_doa_berlindung_dari_jahdil_balaa"
INK = (244, 236, 222); ACC = (226, 180, 100); BG = (26, 22, 20)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ جَهْدِ الْبَلَاءِ", "Allaahumma innii a‘uudzu bika min jahdil balaa’", "Ya Allah, aku berlindung kepada-Mu dari beratnya musibah", 84),
      ("وَدَرَكِ الشَّقَاءِ وَسُوءِ الْقَضَاءِ", "wa darakisy syaqaa’i wa suu-il qadhaa’", "dari kesengsaraan yang menimpa dan takdir yang buruk", 92),
      ("وَشَمَاتَةِ الْأَعْدَاءِ", "wa syamaatatil a‘daa’", "dan dari kegembiraan musuh (atas musibahku)", 106)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
# proyeksi papan 8x8
BX0, BX1, BTOP, BBOT, TOPW = 60, 1020, 900, 1760, 0.62


def proj(u, v):
    """u,v di 0..8 -> layar (perspektif sederhana)."""
    k = v / 8; y = BTOP + (BBOT - BTOP) * math.copysign(abs(k) ** 1.25, k)
    sc = TOPW + (1 - TOPW) * k
    x = W / 2 + (u - 4) / 8 * (BX1 - BX0) * sc
    return x, y, sc


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


_c = {}
def assets():
    if _c: return _c
    c = vgrad(W, H, [(0, (34, 28, 26)), (0.45, (52, 40, 32)), (1, (20, 16, 14))])
    d = ImageDraw.Draw(c)
    d.polygon([proj(-0.3, -0.3)[:2], proj(8.3, -0.3)[:2], proj(8.3, 8.3)[:2], proj(-0.3, 8.3)[:2]], fill=(70, 44, 28))
    for i in range(8):
        for j in range(8):
            q = [proj(i, j)[:2], proj(i + 1, j)[:2], proj(i + 1, j + 1)[:2], proj(i, j + 1)[:2]]
            d.polygon(q, fill=(226, 200, 156) if (i + j) % 2 == 0 else (120, 76, 46))
    arr = np.asarray(c).astype(np.float32)
    n = value_noise(W // 2, H // 2, 6, 3, 124)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255
    grain = (np.sin(np.arange(W)[None, :] / 3 + n * 30) * 0.5 + 0.5) * 14
    arr[..., :3] = np.clip(arr[..., :3] - grain[..., None] * (np.arange(H)[:, None, None] > BTOP - 20), 0, 255)
    _c["bg"] = Image.fromarray(arr.astype(np.uint8))
    return _c


def piece(d, x, y, sc, kind, col, edge, tilt=0.0):
    """Bidak siluet sederhana. tilt: 0 tegak .. 1 rebah."""
    h = {"k": 220, "p": 120, "n": 170, "r": 160, "b": 190}[kind] * sc
    w = 70 * sc
    if tilt > 0:   # rebah: gambar tegak di lapisan kecil lalu diputar dari alasnya
        T = Image.new("RGBA", (500, 500), (0, 0, 0, 0))
        piece(ImageDraw.Draw(T), 250, 330, sc, kind, col, edge, 0.0)
        T = T.rotate(-82 * tilt, center=(250, 330), resample=Image.BICUBIC)
        d._image.alpha_composite(T, (int(x - 250), int(y - 330 + 18 * sc * tilt)))
        return
    d.ellipse((x - w * 0.62, y - w * 0.22, x + w * 0.62, y + w * 0.22), fill=col, outline=edge, width=2)
    d.polygon([(x - w * 0.45, y - w * 0.05), (x - w * 0.25, y - h * 0.65), (x + w * 0.25, y - h * 0.65), (x + w * 0.45, y - w * 0.05)], fill=col)
    if kind == "k":
        d.ellipse((x - w * 0.33, y - h * 0.86, x + w * 0.33, y - h * 0.6), fill=col, outline=edge, width=2)
        d.rectangle((x - w * 0.06, y - h, x + w * 0.06, y - h * 0.84), fill=col); d.rectangle((x - w * 0.18, y - h * 0.95, x + w * 0.18, y - h * 0.9), fill=col)
    elif kind == "p":
        d.ellipse((x - w * 0.3, y - h, x + w * 0.3, y - h * 0.55), fill=col, outline=edge, width=2)
    elif kind == "n":
        d.polygon([(x - w * 0.3, y - h * 0.6), (x - w * 0.1, y - h), (x + w * 0.45, y - h * 0.78), (x + w * 0.2, y - h * 0.62)], fill=col, outline=edge)
    elif kind == "r":
        d.rectangle((x - w * 0.35, y - h, x + w * 0.35, y - h * 0.62), fill=col, outline=edge, width=2)
        for k in range(3): d.rectangle((x - w * 0.35 + k * w * 0.27, y - h - 12 * sc, x - w * 0.2 + k * w * 0.27, y - h), fill=col)
    else:
        d.ellipse((x - w * 0.28, y - h, x + w * 0.28, y - h * 0.55), fill=col, outline=edge, width=2)


# bidak ancaman: (u, v, jenis, fase bacaan yang menumbangkan)
THREATS = [(1.5, 1.5, "r", 0), (6.5, 1.5, "r", 0), (2.5, 2.5, "n", 1), (5.5, 2.5, "b", 1), (3.5, 1.5, "p", 2), (4.5, 1.5, "p", 2),
           (1.5, 3.5, "p", 3), (6.5, 3.5, "n", 4), (2.5, 4.5, "b", 4), (5.5, 4.5, "p", 5), (3.5, 3.5, "p", 5)]


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    L, d = lay()
    # cahaya sorot di raja
    nseen = len(SEQ) if cov else sum(t >= s for s, e, _ in SEQ)
    kx, ky, ks = proj(4, 6.5)
    glow = 0.35 + 0.65 * (1.0 if cov else clamp((t - SEQ[0][0]) / (SEQ[-1][1] - SEQ[0][0])))
    g = radial_glow(380, (255, 220, 150, int(110 * glow)), 1.8)
    items = []
    for (u, v, kind, ph) in THREATS:
        s = SEQ[ph][0]
        tilt = 1.0 if cov else ease(clamp((t - s - 0.6) / 0.9))
        items.append((v, u, kind, tilt, False))
    items.append((6.5, 4, "k", 0.0, True))
    for v, u, kind, tilt, me in sorted(items):
        x, y, sc = proj(u, v)
        if me:
            c.alpha_composite(L); L, d = lay()
            paste(c, g, x, y - 80 * sc)
            piece(d, x, y, sc, "k", (250, 244, 230), (180, 150, 110))
            # perisai cahaya di sekitar raja
            r = 150 * sc * (0.8 + 0.2 * glow)
            d.ellipse((x - r, y - r * 1.6, x + r, y + r * 0.4), outline=(255, 214, 130, int(150 * glow)), width=4)
        else:
            col = (36, 30, 30) if tilt < 1 else (36, 30, 30)
            a = int(255 * (1 - 0.55 * tilt))
            piece(d, x, y, sc, kind, col[:3] + (a,), (90, 80, 70, a), tilt)
    c.alpha_composite(L)
    card_intro(c, t, 124, "Berlindung dari\nBeratnya Musibah", "Empat perkara yang dimohonkan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ujian datang dari segala arah,", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("namun Allah sebaik-baik Pelindung…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, (nseen - 1) // 3, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Berlindunglah kepada Allah", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("sebelum, saat, dan sesudah ujian", "serif", 58, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (22, 18, 16), 246)
    card_text(c, t, *T_FAD, "“Berlindunglah kalian kepada Allah dari beratnya musibah, kesengsaraan yang menimpa, takdir yang buruk, dan kegembiraan musuh (atas musibah yang menimpa).”",
              "HR. BUKHARI NO. 6616 · MUSLIM NO. 2707", INK, ACC, y=900, size=50, label="DALIL")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1241, lfo=0.05, depth=0.4) * 0.008
    clock = np.zeros(m)
    for k in range(int(DUR)):
        a = int(k * SR); n = int(0.03 * SR)
        if a + n < m: clock[a:a + n] += np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 200) * (0.012 if k % 2 else 0.008)
    clock *= np.clip((T_FAD[0] - u) / 2, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.45), (130.8, 0.3), (164.8, 0.25), (220, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x += np.stack([clock + pad, clock * 0.8 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for (uu, v, kind, ph) in THREATS:
        st = SEQ[ph][0] + 0.6 + 0.9
        place(s, sfx("thump", 1242 + int(uu * 10 + v)), st, 0.18, (uu - 4) / 5)
        place(s, sfx("bead", 1260 + int(uu * 10 + v)), st + 0.08, 0.12, (uu - 4) / 5)
    place(s, sfx("sparkle", 1280), SEQ[-1][1] + 1.0, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Beratnya Musibah ♟️🤲
Seri Dzikir Harian #124

{PH[0][0]} {PH[1][0]} {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Berlindunglah kalian kepada Allah dari beratnya musibah, kesengsaraan yang menimpa, takdir yang buruk, dan kegembiraan musuh (atas musibah yang menimpa)." (HR. Bukhari no. 6616, Muslim no. 2707)

Empat perkara yang sering menimpa manusia. Mohonlah perlindungan kepada Allah sebelum ujian datang 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #musibah #ujianhidup #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (24, 20, 18), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 124", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 110, INK, weight=600), W / 2, 335)
    paste(im, text_img("Beratnya Musibah", "serif", 104, ACC, weight=600), W / 2, 455)
    paste(im, text_img("min jahdil balaa’", "hand", 62, INK), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
