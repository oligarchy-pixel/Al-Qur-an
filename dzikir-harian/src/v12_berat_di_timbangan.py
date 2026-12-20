"""12 · Dua kalimat ringan di lisan, berat di timbangan (HR. Bukhari 6406). Gaya: timbangan kuningan elegan, mutiara jatuh ke piringan."""
from common import *

NAME = "12_berat_di_timbangan"
BRASS = (214, 170, 92); BRASS_D = (140, 98, 44); CREAM = (250, 242, 222); TEAL = (10, 52, 58)
AR = "سُبْحَانَ اللهِ وَبِحَمْدِهِ، سُبْحَانَ اللهِ الْعَظِيمِ"
LA = "Subhaanallaahi wa bihamdih, subhaanallaahil ‘azhiim"
ME = "Mahasuci Allah dan segala puji bagi-Nya, Mahasuci Allah Yang Mahaagung"
T0, DT, N = 4.4, 4.45, 33
TE = T0 + N * DT
T_FAD = (TE + 0.3, TE + 8.6)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PX, PY = W / 2, 1010          # titik tumpu
BL = 380                       # setengah panjang lengan
CH = 330                       # panjang rantai
FALL = 1.7

rng = np.random.default_rng(12)
PILE = []                      # posisi mutiara di piringan (koordinat lokal)
rows = [7, 6, 6, 5, 4, 3, 2]
k = 0
for r, n in enumerate(rows):
    for j in range(n):
        PILE.append(((j - (n - 1) / 2) * 30 + rng.normal(0, 2), -14 - r * 24 + rng.normal(0, 1.5)))
PILE = PILE[:N]


def count_at(t):
    if FLAGS["cover"]: return N
    if t < T0: return 0
    return min(N, int((t - T0 - FALL) / DT) + 1) if t >= T0 + FALL else 0


def tilt(t):
    if FLAGS["cover"]: return math.radians(14)
    th = 0.0
    for i in range(N):
        land = T0 + i * DT + FALL
        if t >= land:
            u = t - land
            th += math.radians(14 / N) + math.radians(1.1) * math.exp(-u * 3.2) * math.cos(u * 9)
    return th


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (6, 34, 40)), (0.5, (12, 60, 66)), (1, (4, 24, 28))])
    n = value_noise(W, H, 220, 4, seed=21)
    arr = np.asarray(bg, np.float32); arr[..., :3] *= (0.9 + 0.2 * n)[..., None]
    bg = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ring)
    for r in range(80, 900, 60):   # pola lingkaran halus
        d.ellipse((PX - r, PY - 120 - r, PX + r, PY - 120 + r), outline=(255, 230, 170, 255), width=2)
    bg.alpha_composite(fade(ring, 0.07))
    bg.alpha_composite(radial_glow(520, (255, 220, 150, 50), 1.6), (int(PX - 520), int(PY - 640)))
    _c["bg"] = bg
    _c["pearl"] = sphere(15, (240, 226, 196), gloss=30, ambient=0.45, rim=0.4)
    _c["glowp"] = radial_glow(40, (255, 236, 180, 200), 2.2)
    return _c


def draw_scale(t, th):
    S = 2
    ox, oy = 0, 560
    im = Image.new("RGBA", (W * S, (H - oy) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    def P(x, y): return (x * S, (y - oy) * S)
    # tiang dan alas
    d.polygon([P(PX - 26, PY), P(PX + 26, PY), P(PX + 40, 1640), P(PX - 40, 1640)], fill=BRASS_D)
    d.polygon([P(PX - 10, PY), P(PX + 6, PY), P(PX + 10, 1640), P(PX - 14, 1640)], fill=BRASS)
    d.rounded_rectangle((*P(PX - 190, 1640), *P(PX + 190, 1690)), 14 * S, fill=BRASS_D)
    d.rounded_rectangle((*P(PX - 150, 1620), *P(PX + 150, 1650)), 10 * S, fill=BRASS)
    # lengan
    cs, sn = math.cos(th), math.sin(th)
    L = (PX - BL * cs, PY - BL * sn); R = (PX + BL * cs, PY + BL * sn)
    nx, ny = -sn * 9, cs * 9
    d.polygon([P(L[0] - nx, L[1] - ny), P(R[0] - nx, R[1] - ny), P(R[0] + nx, R[1] + ny), P(L[0] + nx, L[1] + ny)], fill=BRASS)
    d.line([P(L[0] - nx * 0.6, L[1] - ny * 0.6), P(R[0] - nx * 0.6, R[1] - ny * 0.6)], fill=(250, 220, 150), width=3 * S)
    for e in (L, R):
        d.ellipse((*P(e[0] - 14, e[1] - 14), *P(e[0] + 14, e[1] + 14)), fill=BRASS)
    # penunjuk + ornamen tumpu
    tip = (PX + 150 * sn, PY - 150 * cs)
    d.polygon([P(PX - 10 * cs, PY - 10 * sn), P(tip[0], tip[1]), P(PX + 10 * cs, PY + 10 * sn)], fill=BRASS)
    d.ellipse((*P(PX - 34, PY - 34), *P(PX + 34, PY + 34)), fill=BRASS_D)
    d.ellipse((*P(PX - 22, PY - 22), *P(PX + 22, PY + 22)), fill=BRASS)
    d.polygon([P(PX - 40, PY - 172), P(PX + 40, PY - 172), P(PX, PY - 130)], fill=BRASS_D)
    pans = []
    for e in (L, R):
        cx, py = e[0], e[1] + CH
        for dx in (-118, 0, 118):
            d.line([P(e[0], e[1]), P(cx + dx, py)], fill=(200, 160, 90), width=2 * S)
        # piringan (mangkuk)
        bowl = [P(cx - 135, py)] + [P(cx + 135 * math.cos(a), py + 46 * math.sin(a)) for a in np.linspace(math.pi, 0, 30)][::-1][::-1]
        pts = [P(cx + 135 * math.cos(a), py + 52 * math.sin(a)) for a in np.linspace(0, math.pi, 30)]
        d.polygon(pts, fill=BRASS_D)
        d.ellipse((*P(cx - 135, py - 12), *P(cx + 135, py + 12)), fill=BRASS)
        d.ellipse((*P(cx - 120, py - 7), *P(cx + 120, py + 7)), fill=(120, 84, 38))
        pans.append((cx, py))
    im = im.resize((W, H - oy), Image.LANCZOS)
    return im, oy, pans


def frame(t):
    A = assets()
    c = A["bg"].copy()
    th = tilt(t)
    sc, oy, pans = draw_scale(t, th)
    c.alpha_composite(sc, (0, oy))
    n = count_at(t)
    rx, ry = pans[1]
    gl = 0.3 + 0.7 * n / N
    if n:
        paste(c, A["glowp"], rx, ry - 70, 0.5 * gl, 3.4)
    for i in range(n):
        x, y = PILE[i]
        paste(c, A["pearl"], rx + x, ry + y - 4)
    # mutiara yang sedang turun (ringan melayang)
    if not FLAGS["cover"]:
        for i in range(N):
            s = T0 + i * DT
            if s <= t < s + FALL:
                u = (t - s) / FALL
                x0, y0 = W / 2, 560
                tx, ty = rx + PILE[i][0], ry + PILE[i][1] - 4
                x = x0 + (tx - x0) * ease(u) + 30 * math.sin(u * 6) * (1 - u)
                y = y0 + (ty - y0) * (u ** 1.6)
                paste(c, A["glowp"], x, y, 0.8 * (1 - u * 0.5), 1.2)
                paste(c, A["pearl"], x, y, ease(lin(u, 0, 0.2)))

    card_intro(c, t, 12, "Ringan di Lisan,\nBerat di Timbangan", "Dua kalimat yang dicintai Ar-Rahman", CREAM, BRASS, y=470)
    ha = window(t, T0 - 0.5, TE + 0.4, 0.5, 0.5)
    if FLAGS["cover"]: ha = 0
    if ha > 0:
        paste(c, text_img(AR, "amiri_b", 70, CREAM, max_w=1000, gap=1.5, shadow=5), W / 2, 250, ha)
        paste(c, text_img(LA, "serif", 38, BRASS, max_w=980, weight=700, shadow=3), W / 2, 395, ha)
        paste(c, text_img(ME, "sans", 29, CREAM, max_w=900, weight=400, shadow=3), W / 2, 470, ha * 0.88)
        k = (t - T0 - FALL) / DT if t >= T0 + FALL else 0
        pop = 1 + 0.15 * (1 - ease_out(lin(k % 1, 0, 0.3))) if n else 1
        paste(c, text_img(str(n), "sans", 92, CREAM, weight=600, shadow=6), PX - 260, 700, ha, pop)
        paste(c, text_img("/ 33", "sans", 34, BRASS, weight=500), PX - 260, 770, ha)
    card_text(c, t, *T_FAD, "“Dua kalimat yang ringan di lisan, berat di timbangan, dan dicintai oleh Ar-Rahman: Subhanallahi wa bihamdihi, subhanallahil ‘azhim.”",
              "HR. BUKHARI NO. 6406 · MUSLIM NO. 2694", CREAM, BRASS, y=430, size=50)
    card_outro(c, t, *T_OUT, CREAM, BRASS, dy=-420)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 100, 700, seed=121, lfo=0.06, depth=0.3) * 0.05 + noise_bed(DUR, 1500, 6000, seed=122, lfo=0.15) * 0.01
    s = np.zeros_like(x)
    for i in range(N):
        place(s, sfx("sparkle", i), T0 + i * DT, 0.12)
        place(s, sfx("tick", i), T0 + i * DT + FALL, 0.35)
        place(s, sfx("thump", i), T0 + i * DT + FALL, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.15)
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.6, 0.25), np.zeros_like(x), [(T0 + i * DT + 0.1, "kalimatain") for i in range(N)])))


CAPTION = f"""
Ringan di Lisan, Berat di Timbangan ⚖️
Seri Dzikir Harian #12

{AR}
{LA}
Artinya: "{ME}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Dua kalimat yang ringan di lisan, berat di timbangan, dan dicintai oleh Ar-Rahman: Subhanallahi wa bihamdihi, subhanallahil 'azhim." (HR. Bukhari no. 6406, Muslim no. 2694)

Hanya beberapa detik untuk diucapkan, tapi beratnya di timbangan amal luar biasa. Video ini menemani 33 kali bacaan dengan tempo pelan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#subhanallahiwabihamdihi #subhanallahilazhim #dzikir #dzikirharian #amalanharian #timbanganamal #sunnah #muslim #islam #reelsislami #tasbih
"""


def cover(im):
    a = np.zeros((760, W, 4), np.uint8); a[..., :3] = (6, 34, 40)
    a[..., 3] = np.linspace(245, 0, 760)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 12", "sans", 32, BRASS, weight=700, track=7), W / 2, 150)
    paste(im, text_img("Ringan di Lisan", "serif", 104, CREAM, weight=600, shadow=6), W / 2, 270)
    paste(im, text_img("Berat di Timbangan", "serif", 104, BRASS, weight=600, shadow=6), W / 2, 390)
    paste(im, text_img("سُبْحَانَ اللهِ وَبِحَمْدِهِ سُبْحَانَ اللهِ الْعَظِيمِ", "amiri_b", 64, CREAM, max_w=1000, shadow=5), W / 2, 540)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE, cover, DUR)
