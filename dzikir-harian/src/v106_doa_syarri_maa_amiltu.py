"""106 · "Allaahumma innii a'uudzu bika min syarri maa 'amiltu, wa min syarri maa lam a'mal" (HR. Muslim 2716). Gaya: labirin dilihat dari atas, jejak cahaya menemukan jalan keluar dengan kompas."""
from common import *
from PIL import ImageChops

NAME = "106_doa_berlindung_dari_keburukan_amal"
BG = (232, 226, 210); INK = (40, 46, 56); ACC = (196, 88, 58); WALL = (70, 80, 96); PATH = (214, 120, 70)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ شَرِّ مَا عَمِلْتُ", "Allaahumma innii a‘uudzu bika min syarri maa ‘amiltu", "Ya Allah, aku berlindung kepada-Mu dari keburukan apa yang telah aku perbuat", 70),
      ("وَمِنْ شَرِّ مَا لَمْ أَعْمَلْ", "wa min syarri maa lam a‘mal", "dan dari keburukan apa yang belum aku perbuat", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NC, NR = 13, 13
CS = 66
MX0, MY0 = (W - NC * CS) // 2, 860

_c = {}
def maze():
    if _c: return _c
    rng = np.random.default_rng(1061)
    walls = {(x, y): [True, True, True, True] for x in range(NC) for y in range(NR)}   # N E S W
    seen = {(0, 0)}; st = [(0, 0)]
    D = [(0, -1, 0, 2), (1, 0, 1, 3), (0, 1, 2, 0), (-1, 0, 3, 1)]
    while st:
        x, y = st[-1]
        nb = [(x + dx, y + dy, a, b) for dx, dy, a, b in D if 0 <= x + dx < NC and 0 <= y + dy < NR and (x + dx, y + dy) not in seen]
        if not nb: st.pop(); continue
        nx, ny, a, b = nb[rng.integers(len(nb))]
        walls[(x, y)][a] = False; walls[(nx, ny)][b] = False
        seen.add((nx, ny)); st.append((nx, ny))
    # BFS jalan dari pintu masuk (bawah tengah) ke pintu keluar (atas tengah)
    s, g = (NC // 2, NR - 1), (NC // 2, 0)
    prev = {s: None}; q = [s]
    while q:
        cur = q.pop(0)
        if cur == g: break
        x, y = cur
        for k, (dx, dy, a, b) in enumerate(D):
            n = (x + dx, y + dy)
            if not walls[cur][a] and n not in prev:
                prev[n] = cur; q.append(n)
    path = []; cur = g
    while cur: path.append(cur); cur = prev[cur]
    path = path[::-1]
    walls[s][2] = False; walls[g][0] = False
    _c["walls"], _c["path"] = walls, path
    # gambar statis labirin
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (x, y), w in walls.items():
        X, Y = MX0 + x * CS, MY0 + y * CS
        if w[0]: d.line([(X, Y), (X + CS, Y)], fill=WALL, width=8)
        if w[1]: d.line([(X + CS, Y), (X + CS, Y + CS)], fill=WALL, width=8)
        if w[2]: d.line([(X, Y + CS), (X + CS, Y + CS)], fill=WALL, width=8)
        if w[3]: d.line([(X, Y), (X, Y + CS)], fill=WALL, width=8)
    for (x, y) in walls:   # sambungan bulat
        d.ellipse((MX0 + x * CS - 4, MY0 + y * CS - 4, MX0 + x * CS + 4, MY0 + y * CS + 4), fill=WALL)
    _c["img"] = im
    _c["pts"] = [(MX0 + x * CS + CS / 2, MY0 + y * CS + CS / 2) for x, y in path]
    _c["pts"] = [(_c["pts"][0][0], MY0 + NR * CS + 40)] + _c["pts"] + [(_c["pts"][-1][0], MY0 - 40)]
    return _c


def prog(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = maze(); cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c, "RGBA")
    # tekstur kertas peta + grid halus
    for x in range(0, W, 44): d.line([(x, 760), (x, H)], fill=(220, 212, 194))
    for y in range(760, H, 44): d.line([(0, y), (W, y)], fill=(220, 212, 194))
    # kabut menutup labirin, menipis seiring perlindungan
    p = prog(t)
    pts = A["pts"]; n = len(pts) - 1
    L = p * n; i0 = int(min(L, n - 1e-6)); fr = L - i0
    trail = pts[:i0 + 1] + [(pts[i0][0] + (pts[i0 + 1][0] - pts[i0][0]) * fr, pts[i0][1] + (pts[i0 + 1][1] - pts[i0][1]) * fr)]
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    if len(trail) > 1:
        dg.line(trail, fill=PATH + (170,), width=30, joint="curve")
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
    c.alpha_composite(A["img"])
    d = ImageDraw.Draw(c, "RGBA")
    if len(trail) > 1:
        d.line(trail, fill=PATH, width=10, joint="curve")
    hx, hy = trail[-1]
    # kabut: masker gelap dengan "lubang" sekitar jejak
    fog = Image.new("L", (W, H), int(150 * (1 - p) + 20)); df = ImageDraw.Draw(fog)
    for q in trail[::2] + [trail[-1]]:
        df.ellipse((q[0] - 110, q[1] - 110, q[0] + 110, q[1] + 110), fill=0)
    fog = fog.filter(ImageFilter.GaussianBlur(40))
    box = (MX0 - 40, MY0 - 60, MX0 + NC * CS + 40, MY0 + NR * CS + 60)
    fl = Image.new("RGBA", (W, H), BG + (0,)); fl.putalpha(fog)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255)
    fl.putalpha(ImageChops.multiply(fog, m))
    c.alpha_composite(fl)
    d = ImageDraw.Draw(c, "RGBA")
    # penanda posisi
    paste(c, radial_glow(50, PATH + (200,), 1.5), hx, hy, 1)
    d.ellipse((hx - 14, hy - 14, hx + 14, hy + 14), fill=(255, 250, 240), outline=ACC, width=5)
    # pintu keluar bercahaya
    ex, ey = pts[-1]
    paste(c, radial_glow(90, (255, 220, 150, int(90 + 120 * p)), 1.6), ex, ey + 10, 1)
    # kompas di pojok kanan bawah
    cx, cy, r = 950, 1800, 58
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 244, 230), outline=WALL, width=6)
    for k in range(8):
        a = k * math.pi / 4
        rr = r - 10 if k % 2 == 0 else r - 18
        d.line([(cx + rr * math.cos(a), cy + rr * math.sin(a)), (cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a))], fill=WALL, width=3)
    # jarum mengarah ke pintu keluar (dengan goyangan halus)
    ang = math.atan2(ey - cy, ex - cx) + 0.08 * math.sin(t * 2.3) * (1 - p)
    tipx, tipy = cx + (r - 16) * math.cos(ang), cy + (r - 16) * math.sin(ang)
    px, py = math.cos(ang + math.pi / 2) * 10, math.sin(ang + math.pi / 2) * 10
    d.polygon([(tipx, tipy), (cx + px, cy + py), (cx - px, cy - py)], fill=ACC)
    d.polygon([(cx - (r - 16) * math.cos(ang), cy - (r - 16) * math.sin(ang)), (cx + px, cy + py), (cx - px, cy - py)], fill=WALL)
    d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=(250, 244, 230), outline=WALL, width=2)
    card_intro(c, t, 106, "Berlindung dari Keburukan Amal", "Yang sudah dikerjakan & yang belum", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Amal yang telah lalu,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan yang belum kita tahu akibatnya…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hanya Allah yang menuntun", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("keluar dari setiap keburukan", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 236), 248)
    card_text(c, t, *T_FAD, "‘Aisyah ditanya tentang doa yang biasa dibaca Rasulullah shallallahu ‘alaihi wa sallam. Ia menjawab, beliau biasa berdoa: “Allaahumma innii a‘uudzu bika min syarri maa ‘amiltu, wa min syarri maa lam a‘mal.”",
              "HR. MUSLIM NO. 2716", INK, ACC, y=900, size=48, label="DALIL", says="Dari Farwah bin Naufal al-Asyja‘i:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 120, 1400, seed=1061, lfo=0.05, depth=0.4) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.3), (293.7, 0.2), (349.2, 0.1))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        k = 0; tt = st
        while tt < e + 0.4:   # langkah kaki lembut
            place(s, sfx("tick", 1062 + (i * 11 + k) % 23), tt, 0.04, pan=(-0.25, 0.25)[k % 2]); k += 1; tt += 0.42
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (293.7, 349.2)[i % 2] * (1 + 0.125 * (i // 2))
        tone = (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 3 * uu)) * np.exp(-uu * 2.4) * 0.024
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.15, 1.0)
    place(s, sfx("sparkle", 1069), t1 - 0.4, 0.18)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Keburukan Amal 🧭
Seri Dzikir Harian #106

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Farwah bin Naufal al-Asyja'i: Aku bertanya kepada 'Aisyah radhiyallahu 'anha tentang doa yang biasa dibaca Rasulullah shallallahu 'alaihi wa sallam. Ia menjawab, beliau biasa berdoa dengan doa ini. (HR. Muslim no. 2716)

Kita tak tahu ujung dari setiap amal, baik yang sudah maupun yang belum dikerjakan. Hanya kepada Allah kita berlindung 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaperlindungan #syarrimaaamiltu #doanabi #hadits #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 106", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Keburukan Amal", "serif", 116, ACC, weight=600), W / 2, 460)
    paste(im, text_img("min syarri maa ‘amiltu…", "hand", 62, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
