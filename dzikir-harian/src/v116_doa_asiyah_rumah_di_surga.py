"""116 · Doa Asiyah istri Fir'aun: "Rabbibni lii 'indaka baitan fil jannah…" (QS. At-Tahrim: 11). Gaya: wireframe 3D emas — rumah di surga dibangun garis demi garis, piramida merah tenggelam."""
from common import *

NAME = "116_doa_asiyah_rumah_di_surga"
BG = (8, 10, 24); INK = (255, 246, 222); ACC = (255, 204, 110); GOLD = (255, 200, 90); RED = (200, 60, 60)
PH = [("رَبِّ ابْنِ لِي عِنْدَكَ بَيْتًا فِي الْجَنَّةِ", "Rabbibni lii ‘indaka baitan fil jannah", "Ya Rabbku, bangunkanlah untukku sebuah rumah di sisi-Mu dalam surga", 76),
      ("وَنَجِّنِي مِنْ فِرْعَوْنَ وَعَمَلِهِ", "wa najjinii min fir‘auna wa ‘amalih", "selamatkanlah aku dari Fir‘aun dan perbuatannya", 86),
      ("وَنَجِّنِي مِنَ الْقَوْمِ الظَّالِمِينَ", "wa najjinii minal qaumizh zhaalimiin", "dan selamatkanlah aku dari kaum yang zalim", 84)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1300


def house_edges():
    V, E = [], []
    def add(p): V.append(p); return len(V) - 1
    # badan rumah 2x1.4x2
    b = [add((x, y, z)) for y in (0, 1.4) for x in (-1, 1) for z in (-1, 1)]
    for i, j in ((0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)): E.append((b[i], b[j]))
    # kubah: lingkaran meridian
    top = 1.4; R = 0.9; segs = 16
    rings = []
    for la in (0, 0.35, 0.7, 1.0, 1.25):
        r = R * math.cos(la); y = top + R * math.sin(la)
        ring = [add((r * math.cos(2 * math.pi * k / segs), y, r * math.sin(2 * math.pi * k / segs))) for k in range(segs)]
        for k in range(segs): E.append((ring[k], ring[(k + 1) % segs]))
        rings.append(ring)
    for k in range(0, segs, 2):
        for a, b2 in zip(rings[:-1], rings[1:]): E.append((a[k], b2[k]))
    tip = add((0, top + R + 0.35, 0)); E.append((rings[-1][0], tip))
    # pintu lengkung & jendela di sisi depan (z = 1)
    dpts = [add((0.32 * math.cos(a), 0.55 + 0.32 * math.sin(a), 1)) for a in np.linspace(0, math.pi, 7)]
    for i in range(6): E.append((dpts[i], dpts[i + 1]))
    l0 = add((-0.32, 0, 1)); r0 = add((0.32, 0, 1)); E.append((l0, dpts[-1])); E.append((r0, dpts[0]))
    # menara kecil di empat sudut
    for x in (-1, 1):
        for z in (-1, 1):
            a = add((x, 1.4, z)); bb = add((x, 2.0, z)); E.append((a, bb))
            c1 = add((x - 0.1, 2.0, z)); c2 = add((x + 0.1, 2.0, z)); E.append((c1, c2))
    return V, E


def pyr_edges():
    V = [(-1.6, 0, -1.6), (1.6, 0, -1.6), (1.6, 0, 1.6), (-1.6, 0, 1.6), (0, 2.2, 0)]
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]
    for k in range(1, 5):   # lapisan batu
        y = 2.2 * k / 5; s = 1.6 * (1 - k / 5)
        base = len(V)
        V += [(-s, y, -s), (s, y, -s), (s, y, s), (-s, y, s)]
        E += [(base, base + 1), (base + 1, base + 2), (base + 2, base + 3), (base + 3, base)]
    return V, E


HV, HE = house_edges()
PV, PE = pyr_edges()


def project(p, ang, sc, ox, oy, lift=0.0):
    x, y, z = p
    ca, sa = math.cos(ang), math.sin(ang)
    x, z = x * ca - z * sa, x * sa + z * ca
    # kemiringan kamera
    t_ = 0.32
    y2 = y * math.cos(t_) - z * math.sin(t_); z2 = y * math.sin(t_) + z * math.cos(t_)
    f = 6 / (6 + z2)
    return ox + x * sc * f, oy - (y2 + lift) * sc * f


def frame(t):
    cov = FLAGS["cover"]
    c = vgrad(W, H, [(0, BG), (0.6, (16, 18, 46)), (1, (8, 8, 20))])
    d = ImageDraw.Draw(c, "RGBA")
    rng = np.random.default_rng(1161)
    for _ in range(160):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.6, 2)
        tw = 0.5 + 0.5 * math.sin(t * rng.uniform(0.5, 2) + rng.uniform(0, 6))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 200, 255, int(60 + 150 * tw)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    ang = t * 0.25
    # lantai grid
    for k in range(-5, 6):
        a = project((k * 0.6, 0, -3), ang, 190, CX, CY + 200); b = project((k * 0.6, 0, 3), ang, 190, CX, CY + 200)
        dl.line([a, b], fill=GOLD + (40,), width=2)
        a = project((-3, 0, k * 0.6), ang, 190, CX, CY + 200); b = project((3, 0, k * 0.6), ang, 190, CX, CY + 200)
        dl.line([a, b], fill=GOLD + (40,), width=2)
    # piramida merah (Fir'aun) — tenggelam & meredup saat frasa "najjinii"
    nj = 1.0 if cov else sum(ease(lin(t, s, e + 0.5)) for k, (s, e, _) in enumerate(SEQ) if k % 3 != 0) / 4
    if nj < 0.999:
        for i, j in PE:
            a = project(PV[i], -ang * 0.6 + 0.4, 85, 800, CY + 30, -2.6 * nj)
            b = project(PV[j], -ang * 0.6 + 0.4, 85, 800, CY + 30, -2.6 * nj)
            if a[1] > CY + 50 and b[1] > CY + 50: continue
            dl.line([a, b], fill=RED + (int(200 * (1 - nj)),), width=3)
    # rumah emas dibangun: semua frasa menambah garis
    pb = 1.0 if cov else sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / len(SEQ)
    pb = max(pb, 0.04 if t > SEQ[0][0] else 0)
    n = int(len(HE) * pb)
    for idx, (i, j) in enumerate(HE[:n + 1] if pb > 0 else []):
        a = project(HV[i], ang, 190, CX, CY + 200); b = project(HV[j], ang, 190, CX, CY + 200)
        if idx == n:   # garis yang sedang "digambar"
            fr = len(HE) * pb - n
            b = (a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr)
            dl.ellipse((b[0] - 6, b[1] - 6, b[0] + 6, b[1] + 6), fill=(255, 255, 255, 255))
        dl.line([a, b], fill=GOLD + (235,), width=3)
    glow = lay.filter(ImageFilter.GaussianBlur(7))
    c.alpha_composite(glow); c.alpha_composite(glow); c.alpha_composite(lay)
    if pb > 0.95:
        paste(c, radial_glow(300, (255, 210, 120, int(120 * (pb - 0.95) / 0.05)), 1.8), CX, CY - 40, 1)
    card_intro(c, t, 116, "Rumah di Sisi-Mu", "Doa Asiyah, istri Fir‘aun", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Hidup di istana Fir‘aun,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("namun yang ia minta rumah di surga…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 3, 3, 700, ACC, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tetangga terbaik:", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("di sisi Allah", "serif", 76, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (10, 12, 30), 245)
    card_text(c, t, *T_FAD, "“Dan Allah membuat istri Fir‘aun perumpamaan bagi orang-orang yang beriman, ketika ia berkata: Ya Rabbku, bangunkanlah untukku sebuah rumah di sisi-Mu dalam surga, selamatkanlah aku dari Fir‘aun dan perbuatannya, dan selamatkanlah aku dari kaum yang zalim.”",
              "QS. AT-TAHRIM: 11", INK, ACC, y=900, size=46, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1161, lfo=0.04, depth=0.3) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u + 0.2 * np.sin(2 * np.pi * 0.07 * u)) * a for f, a in ((110, 0.5), (164.8, 0.35), (220, 0.25), (277.2, 0.15), (329.6, 0.1))) * 0.017 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        tt = st; k = 0
        while tt < e + 0.4:   # ketukan digital halus saat garis tersusun
            place(s, sfx("tick", 1162 + (i * 7 + k) % 27), tt, 0.03, pan=math.sin(tt) * 0.4); tt += 0.28; k += 1
        if i % 3 != 0:
            n = int(1.6 * SR); uu = np.arange(n) / SR
            dn = np.sin(2 * np.pi * np.cumsum(180 - 120 * uu / uu[-1]) / SR) * np.exp(-uu * 2) * 0.02
            place(s, np.stack([dn, dn], 1).astype(np.float32), e, 1.0, pan=0.4)
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (440, 554.4, 659.3)[i % 3]
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.4) * 0.022
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.2, 1.0)
    place(s, sfx("sparkle", 1199), t1 - 0.4, 0.18)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.26), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Asiyah: Rumah di Surga 🏠✨
Seri Dzikir Harian #116

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Allah Ta'ala berfirman: "Dan Allah membuat istri Fir'aun perumpamaan bagi orang-orang yang beriman, ketika ia berkata: Ya Rabbku, bangunkanlah untukku sebuah rumah di sisi-Mu dalam surga…" (QS. At-Tahrim: 11)

Asiyah hidup di istana termegah pada zamannya, tetapi yang ia minta adalah rumah di sisi Allah. Dahulukan tetangga (Allah) sebelum rumah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaasiyah #rumahdisurga #doaquran #surahattahrim #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 116", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Rumah di Surga", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Doa Asiyah", "serif", 108, ACC, weight=600), W / 2, 465)
    paste(im, text_img("rabbibni lii ‘indaka baitan fil jannah", "hand", 54, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
