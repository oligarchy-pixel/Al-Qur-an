"""39 · Berlindung dari empat perkara sebelum salam (HR. Muslim 588). Gaya: cetak biru (blueprint) benteng dengan empat menara."""
from common import *
from PIL import ImageChops

NAME = "39_doa_perlindungan_empat_perkara"
BLUE = (16, 58, 112); BLUE2 = (10, 40, 84); LINE = (226, 240, 255); CY = (130, 220, 255); AMB = (255, 214, 120)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ جَهَنَّمَ", "Allaahumma innii a‘uudzu bika min ‘adzaabi jahannam", "Ya Allah, aku berlindung kepada-Mu dari azab Jahannam", 70),
      ("وَمِنْ عَذَابِ الْقَبْرِ", "wa min ‘adzaabil qabri", "dan dari azab kubur", 80),
      ("وَمِنْ فِتْنَةِ الْمَحْيَا وَالْمَمَاتِ", "wa min fitnatil mahyaa wal mamaati", "dan dari fitnah kehidupan dan kematian", 76),
      ("وَمِنْ شَرِّ فِتْنَةِ الْمَسِيحِ الدَّجَّالِ", "wa min syarri fitnatil masiihid dajjaal", "dan dari keburukan fitnah Al-Masih Ad-Dajjal", 74)]
KEYS = ["lindung1", "lindung2", "lindung3", "lindung4"]
SEQ, t1 = seq(KEYS + KEYS, 6.0, 1.7)
T_CUE = (4.6, 5.8)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CYY, HS = W / 2, 1150, 290        # pusat & setengah sisi benteng
TR = 78
TOW = [(CX - HS, CYY - HS), (CX + HS, CYY - HS), (CX - HS, CYY + HS), (CX + HS, CYY + HS)]
LAB = ["AZAB JAHANNAM", "AZAB KUBUR", "FITNAH HIDUP & MATI", "FITNAH DAJJAL"]
NUM = ["01", "02", "03", "04"]


def plen(p):
    return sum(math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]) for i in range(len(p) - 1))


def partial(p, u):
    if u >= 1: return p
    if u <= 0: return p[:1]
    L = plen(p) * u; out = [p[0]]; acc = 0
    for i in range(len(p) - 1):
        s = math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1])
        if acc + s >= L:
            f = (L - acc) / max(s, 1e-6); out.append((p[i][0] + (p[i + 1][0] - p[i][0]) * f, p[i][1] + (p[i + 1][1] - p[i][1]) * f)); break
        out.append(p[i + 1]); acc += s
    return out


def sq(h, gap=0):
    x0, y0, x1, y1 = CX - h, CYY - h, CX + h, CYY + h
    if gap:
        return [(CX - gap, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (CX + gap, y1)]
    return [(x0, y1), (x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def circ(x, y, r, n=64):
    return [(x + r * math.cos(2 * math.pi * k / n - math.pi / 2), y + r * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n + 1)]


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2, 0, 1)
    a = np.zeros((H, W, 3), np.float32)
    for ch in range(3): a[..., ch] = BLUE[ch] * (1 - v * 1.4) + BLUE2[ch] * v * 1.4
    a *= (0.96 + 0.06 * value_noise(W, H, 220, 3, seed=39))[..., None]
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for x in range(0, W, 30): d.line([(x, 0), (x, H)], fill=LINE + (60 if x % 150 == 0 else 22,), width=1)
    for y in range(0, H, 30): d.line([(0, y), (W, y)], fill=LINE + (60 if y % 150 == 0 else 22,), width=1)
    bg.alpha_composite(g)
    # kotak judul (title block) di pojok bawah
    d = ImageDraw.Draw(bg, "RGBA")
    d.rectangle((60, H - 250, W - 60, H - 150), outline=LINE + (150,), width=2)
    d.line([(W - 330, H - 250), (W - 330, H - 150)], fill=LINE + (150,), width=2)
    bg.alpha_composite(text_img("BENTENG PERLINDUNGAN", "sans", 22, LINE + (200,), weight=600, track=3), (84, H - 228))
    bg.alpha_composite(text_img("HR. MUSLIM NO. 588", "sans", 22, CY + (220,), weight=700, track=3), (84, H - 190))
    bg.alpha_composite(text_img("LEMBAR 39/40", "sans", 22, LINE + (200,), weight=600, track=3), (W - 300, H - 210))
    _c["bg"] = bg
    return _c


def lines(d, pts, col, w, S=2):
    if len(pts) > 1: d.line([(x * S, y * S) for x, y in pts], fill=col, width=w * S, joint="curve")


def frame(t):
    A = assets()
    c = A["bg"].copy()
    cov = FLAGS["cover"]
    S = 2
    L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    kw = 1.0 if cov else ease(lin(t, 0.4, 5.0))
    lines(d, partial(sq(HS, 70), kw), LINE + (255,), 5)
    lines(d, partial(sq(HS - 40, 70), kw), LINE + (200,), 2)
    # pintu gerbang
    if kw > 0.95:
        for sgn in (-1, 1):
            lines(d, [(CX + sgn * 70, CYY + HS), (CX + sgn * 70, CYY + HS - 40)], LINE + (200,), 2)
    # garis ukur kanan
    ku = 1.0 if cov else ease(lin(t, 2.5, 4.5))
    if ku > 0:
        xm = CX + HS + 120
        lines(d, partial([(xm, CYY - HS), (xm, CYY + HS)], ku), LINE + (150,), 2)
        for y in (CYY - HS, CYY + HS):
            lines(d, [(xm - 14, y), (xm + 14, y)], LINE + (150,), 2)
    # menara
    for i, (x, y) in enumerate(TOW):
        kt = 1.0 if cov else ease(lin(t, 1.2 + i * 0.5, 2.6 + i * 0.5))
        if kt > 0:
            rb = TR * min(1, kt * 3)
            d.ellipse(((x - rb) * S, (y - rb) * S, (x + rb) * S, (y + rb) * S), fill=BLUE + (255,))
        lines(d, partial(circ(x, y, TR), kt), LINE + (255,), 4)
        lines(d, partial(circ(x, y, TR - 18), kt), LINE + (160,), 2)
    # isi menara yang aktif (arsir + cahaya)
    G = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    act = []
    for i, (x, y) in enumerate(TOW):
        on = 1.0 if cov else max(ease(lin(t, SEQ[i][0], SEQ[i][0] + 0.8)), 0)
        hl = 0 if cov else window(t, SEQ[i + 4][0] - 0.1, SEQ[i + 4][1] + 0.3, 0.2, 0.3)
        act.append((on, hl))
        if on <= 0: continue
        r = (TR - 18) * on
        gd.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=CY + (int(130 + 90 * hl),))
        for k in range(-6, 7):
            off = k * 14 * S
            gd.line([((x - r) * S + off, (y + r) * S), ((x + r) * S + off, (y - r) * S)], fill=LINE + (int(90 * on),), width=S)
    # tutup arsir di luar lingkaran
    msk = Image.new("L", (W * S, H * S), 0); md = ImageDraw.Draw(msk)
    for i, (x, y) in enumerate(TOW):
        r = (TR - 18) * act[i][0]
        if r > 0: md.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=255)
    G.putalpha(ImageChops.multiply(G.getchannel("A"), msk))
    L.alpha_composite(G)
    L = L.resize((W, H), Image.LANCZOS)
    glow = L.filter(ImageFilter.GaussianBlur(8))
    c.alpha_composite(glow); c.alpha_composite(L)
    # dinding pelindung menyala setelah keempatnya aktif
    allk = 1.0 if cov else ease(lin(t, SEQ[3][1], SEQ[3][1] + 1.2))
    if allk > 0:
        paste(c, radial_glow(int(HS * 2.0), CY + (int(70 * allk),), 1.3), CX, CYY, 1)
    if ku > 0:
        tm = text_img("4 PERKARA", "sans", 22, LINE, weight=700, track=4).rotate(90, expand=True)
        paste(c, tm, CX + HS + 150, CYY, ku)
    # label tiap menara
    for i, (x, y) in enumerate(TOW):
        on, hl = act[i]
        top = y < CYY
        ly = y - TR - 70 if top else y + TR + 70
        col = mix(LINE, AMB, max(hl, 0))
        a = 0.45 + 0.55 * on if (cov or t > 2.5) else 0
        paste(c, text_img(NUM[i], "sans", 30, mix((120, 150, 190), CY, on), weight=800), x, ly - 22 if top else ly - 18, a)
        paste(c, text_img(LAB[i], "sans", 25, mix((120, 150, 190), col, on), weight=700, track=3), x, ly + 16 if top else ly + 20, a)
    paste(c, text_img("KAMU", "sans", 26, AMB, weight=800, track=6), CX, CYY - 6, allk)
    paste(c, text_img("dalam penjagaan Allah", "hand", 40, AMB), CX, CYY + 40, allk)
    card_intro(c, t, 39, "Benteng Sebelum Salam", "Berlindung dari empat perkara", LINE, CY, y=380)
    if not cov:
        paste(c, text_img("Setelah tasyahud akhir, sebelum salam:", "serif", 52, LINE, weight=600), W / 2, 380, window(t, T_CUE[0], SEQ[0][0] + 0.2, 0.4, 0.4))
        show_seq(c, t, SEQ, PH + PH, 330, LINE, AMB, t1 + 0.1, pre=0.25)
        paste(c, text_img("Ulangi bersama", "hand", 46, AMB), W / 2, 150, window(t, SEQ[4][0] - 0.3, t1 + 0.1, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Empat menara penjaga", "serif", 66, LINE, weight=600), W / 2, 300, a)
            paste(c, text_img("di setiap akhir shalatmu", "serif", 60, AMB, weight=600), W / 2, 390, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 220, W - 60, 1560), BLUE2, 246)
    card_text(c, t, *T_FAD, "“Apabila salah seorang di antara kalian selesai dari tasyahud akhir, hendaklah ia berlindung kepada Allah dari empat perkara: dari azab Jahannam, dari azab kubur, dari fitnah kehidupan dan kematian, dan dari keburukan fitnah Al-Masih Ad-Dajjal.”",
              "HR. MUSLIM NO. 588", LINE, AMB, y=880, size=44)
    card_outro(c, t, *T_OUT, LINE, AMB, dy=-260)
    watermark(c, y=H - 110)
    return c


def audio():
    x = noise_bed(DUR, 100, 800, seed=391, lfo=0.05, depth=0.3) * 0.03
    m = int(DUR * SR); u = np.arange(m) / SR
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.3), (196, 0.2))) * 0.025 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for k in range(10):
        place(s, sfx("pen", k), 0.5 + k * 0.45, 0.05, pan=(k % 5 - 2) / 3)
    for i in range(4):
        place(s, sfx("thump", i), SEQ[i][0], 0.18)
        place(s, sfx("tick", 40 + i), SEQ[i][0] + 0.05, 0.1)
    place(s, sfx("sparkle", 3), SEQ[3][1] + 0.2, 0.25)
    place(s, sfx("sparkle", 4), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Benteng Sebelum Salam: Berlindung dari 4 Perkara 🏰
Seri Dzikir Harian #39

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "Ya Allah, aku berlindung kepada-Mu dari azab Jahannam, dari azab kubur, dari fitnah kehidupan dan kematian, dan dari keburukan fitnah Al-Masih Ad-Dajjal."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila salah seorang di antara kalian selesai dari tasyahud akhir, hendaklah ia berlindung kepada Allah dari empat perkara: dari azab Jahannam, dari azab kubur, dari fitnah kehidupan dan kematian, dan dari keburukan fitnah Al-Masih Ad-Dajjal." (HR. Muslim no. 588)

Dibaca setelah tasyahud akhir, sebelum salam. Empat perlindungan, dalam setiap shalat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasebelumsalam #tasyahudakhir #doaperlindungan #shalat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 39", "sans", 32, CY, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Benteng", "serif", 128, LINE, weight=600), W / 2, 350)
    paste(im, text_img("Sebelum Salam", "serif", 112, LINE, weight=600), W / 2, 480)
    paste(im, text_img("berlindung dari 4 perkara", "sans", 42, AMB, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
