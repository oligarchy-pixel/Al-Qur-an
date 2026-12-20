"""01 · Dzikir setelah shalat 33-33-33 + tahlil (HR. Muslim 597). Gaya: cincin tasbih 3D berputar."""
from common import *

NAME = "01_tasbih_setelah_shalat"
GOLD = (226, 190, 120); CREAM = (245, 236, 215)
PH = [("سُبْحَانَ اللهِ", "Subhanallah", "Mahasuci Allah", (40, 170, 120)),
      ("الْحَمْدُ لِلَّهِ", "Alhamdulillah", "Segala puji bagi Allah", (222, 170, 70)),
      ("اللهُ أَكْبَرُ", "Allahu Akbar", "Allah Mahabesar", (225, 225, 235))]
TAHLIL = "لَا إِلَٰهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ"
TAHLIL_L = "Laa ilaaha illallaahu wahdahu laa syariika lah, lahul mulku wa lahul hamdu wa huwa 'alaa kulli syai-in qadiir"
T0, DT, NB = 3.4, 1.4, 33
T_END_COUNT = T0 + 99 * DT            # 52.9
T_TAH = (T_END_COUNT + 0.3, T_END_COUNT + 9.4)
T_FAD = (T_TAH[1] + 0.2, T_TAH[1] + 6.8)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.2
CX, CY, RX, RY, BR = W / 2, 1270, 390, 165, 30
SCALES = np.linspace(0.62, 1.25, 14)
WOOD = (88, 56, 38)

COVER = False
_spr = {}
def bead(col, s):
    k = (col, s)
    if k not in _spr:
        r = int(BR * SCALES[s])
        _spr[k] = sphere(r, col, gloss=60 if col != WOOD else 18, ambient=0.22)
    return _spr[k]

_glow = {}
def glow(col, r):
    k = (col, r)
    if k not in _glow:
        _glow[k] = radial_glow(r, col + (110,), 2.2)
    return _glow[k]

BG = None
def bg():
    global BG
    if BG is None:
        im = vgrad(W, H, [(0, (6, 14, 12)), (0.55, (10, 26, 22)), (1, (3, 7, 6))])
        im.alpha_composite(radial_glow(700, (30, 80, 60, 70), 1.6), (int(CX - 700), int(CY - 700)))
        rng = np.random.default_rng(4)
        d = ImageDraw.Draw(im)
        for _ in range(160):
            x, y, r = rng.random() * W, rng.random() * H, rng.random() * 1.8 + 0.3
            d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD + (int(40 + rng.random() * 60),))
        BG = im
    return BG


def state(t):
    """-> (fase, jumlah dalam fase (float, dg easing), jumlah total int)"""
    if t < T0: return 0, 0.0, 0
    k = (t - T0) / DT
    if k >= 99: return 2, 33.0, 99
    n = int(k); frac = k - n
    p, c = divmod(n, 33)
    return p, c + ease_out(lin(frac, 0, 0.45)), n


def draw_ring(c, t, p, pos, bright=1.0, allglow=0.0):
    pts = []
    for i in range(NB):
        th = math.pi / 2 + (i - pos) * 2 * math.pi / NB
        x, y, dpt = CX + RX * math.cos(th), CY + RY * math.sin(th), math.sin(th)
        counted = i < pos - 0.5 or (pos >= 33)
        col = PH[p][3] if counted else (PH[p - 1][3] if p > 0 else WOOD)
        if allglow > 0: col = mix(col, (240, 205, 120), allglow)
        pts.append((dpt, x, y, col, counted or allglow > 0))
    # benang
    d = ImageDraw.Draw(c)
    poly = [(CX + RX * math.cos(a), CY + RY * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 120)]
    d.line(poly + [poly[0]], fill=(150, 120, 80, int(120 * bright)), width=3)
    # imamah di depan-bawah
    for dpt, x, y, col, lit in sorted(pts):
        s = int(round((dpt + 1) / 2 * (len(SCALES) - 1)))
        r = int(BR * SCALES[s])
        if lit:
            g = glow(col, int(r * 2.2))
            paste(c, g, x, y, 0.55 * bright * (0.6 + 0.4 * (dpt + 1) / 2))
        paste(c, bead(col, s), x, y, bright)
    # titik penunjuk & imamah
    imx, imy = CX, CY + RY + 40
    d.line([(imx, CY + RY + 20), (imx, imy + 90)], fill=(150, 120, 80, int(160 * bright)), width=3)
    paste(c, sphere(22, (70, 45, 30), gloss=20), imx, imy + 40, bright)
    tas = Image.new("RGBA", (60, 150), (0, 0, 0, 0)); td = ImageDraw.Draw(tas)
    for k in range(13):
        td.line([(30, 0), (8 + k * 3.6, 145)], fill=GOLD + (170,), width=2)
    paste(c, tas, imx, imy + 140, bright)


def frame(t):
    c = bg().copy()
    p, pos, n = state(t)
    intro = ease_out(lin(t, 0, 2.5))
    end_dim = 1 - 0.6 * ease(lin(t, T_TAH[1] - 0.3, T_TAH[1] + 0.6)) + 0.6 * ease(lin(t, T_OUT[1] - 0.2, DUR))
    allg = ease(lin(t, T_TAH[0], T_TAH[0] + 1.2)) * (1 - ease(lin(t, T_OUT[1] - 0.2, DUR)))
    spin = (1 - intro) * 6 if t < T0 else 0
    ring_pos = pos - spin
    if t > T_OUT[1] - 0.2:   # kembali ke keadaan awal untuk loop
        p, ring_pos = 0, 0.0
    draw_ring(c, t, p, ring_pos, bright=(0.35 + 0.65 * intro) * end_dim if t < T_OUT[1] - 0.2 else 0.35 + 0.65 * end_dim, allglow=allg)

    card_intro(c, t, 1, "Dzikir Setelah Shalat", "33 · 33 · 33  +  1 tahlil  =  100", CREAM, GOLD, y=560)

    # HUD hitungan
    ha = window(t, T0 - 0.4, T_END_COUNT + 0.35, 0.4, 0.4)
    if ha > 0:
        k = (t - T0) / DT if t >= T0 else 0
        pk = clamp(int(k) // 33, 0, 2) if t >= T0 else 0
        ar, la, me, col = PH[pk]
        pa = 1.0
        if t >= T0:   # crossfade antar fase
            ph_start = T0 + pk * 33 * DT
            pa = ease(lin(t, ph_start - 0.05, ph_start + 0.35)) if pk > 0 else 1
        hb = 0 if COVER else 1
        paste(c, text_img(ar, "amiri", 150, CREAM), W / 2, 470, hb * ha * pa, 0.94 + 0.06 * pa)
        paste(c, text_img(la, "serif", 58, col, weight=600), W / 2, 630, hb * ha * pa)
        paste(c, text_img(me, "sans", 30, CREAM, weight=400), W / 2, 690, hb * ha * pa * 0.75)
        # tiga titik fase
        for i in range(3):
            x = W / 2 + (i - 1) * 64
            done = i < pk or (i == pk and n == 99)
            cur = i == pk
            d = ImageDraw.Draw(c)
            r = (11 if cur else 8) * hb
            d.ellipse((x - r, 790 - r, x + r, 790 + r), fill=PH[i][3] + (int(255 * ha),) if (done or cur) else (90, 90, 90, int(200 * ha)))
        cnt = min(33, int(k) - pk * 33 + 1) if t >= T0 else 0
        if t >= T0 and int(k) >= 99: cnt = 33
        pop = 1 + 0.12 * (1 - ease_out(lin((k % 1) if t >= T0 else 1, 0, 0.5)))
        num = text_img(str(cnt), "sans", 150, CREAM, weight=600)
        paste(c, num, W / 2 - 30, CY - 10, ha, pop)
        paste(c, text_img("/33", "sans", 46, GOLD, weight=500), W / 2 + num.width / 2 + 10, CY + 25, ha)
        tot = min(99, int(k) + 1) if t >= T0 else 0
        paste(c, text_img(f"TOTAL  {tot}", "sans", 26, GOLD, weight=600, track=5), W / 2, 1740, ha * 0.8)

    # tahlil penyempurna 100
    a = window(t, *T_TAH, 0.6, 0.5)
    if a > 0:
        paste(c, text_img("PENYEMPURNA KE-100", "sans", 28, GOLD, weight=600, track=6), W / 2, 330, a)
        paste(c, text_img(TAHLIL, "amiri", 72, CREAM, max_w=940, gap=1.45), W / 2, 590, a)
        paste(c, text_img(TAHLIL_L, "serif", 36, GOLD, max_w=900, weight=500), W / 2, 870, a * 0.9)
        paste(c, text_img("100", "sans", 150, CREAM, weight=600), W / 2, CY - 10, a)

    card_text(c, t, *T_FAD, "“Barang siapa bertasbih 33×, bertahmid 33×, bertakbir 33× setiap selesai shalat, lalu menggenapkan seratus dengan tahlil, diampuni kesalahannya walau sebanyak buih di lautan.”",
              "HR. MUSLIM NO. 597", CREAM, GOLD, y=560, size=50)
    card_outro(c, t, *T_OUT, CREAM, GOLD)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 60, 600, seed=11, lfo=0.05) * 0.05
    sfxt = np.zeros_like(x)
    b = sfx("bead")
    for n in range(99):
        place(sfxt, b, T0 + n * DT, 0.55 if n % 33 else 0.75, pan=0.0)
        if n % 33 == 32: place(sfxt, sfx("thump"), T0 + (n + 0.4) * DT, 0.5)
    place(sfxt, sfx("sparkle"), T_TAH[0], 0.4)
    place(sfxt, sfx("whoosh"), T_FAD[0] - 0.3, 0.25)
    place(sfxt, sfx("whoosh"), T_OUT[0] - 0.3, 0.2)
    ev = [(T0 + n * DT + 0.08, ['subhanallah', 'alhamdulillah', 'allahuakbar'][n // 33]) for n in range(99)] + [(T_TAH[0] + 0.9, 'tahlil')]
    return master(fade_audio(with_voice(reverb(x + sfxt * 0.5, 1.4, 0.22), np.zeros_like(x), ev)))


CAPTION = f"""
Dzikir Setelah Shalat · 33 · 33 · 33 + 1 🤲
Seri Dzikir Harian #01

سُبْحَانَ اللهِ ×33
الْحَمْدُ لِلَّهِ ×33
اللهُ أَكْبَرُ ×33
{TAHLIL} ×1

Subhanallah (33×), Alhamdulillah (33×), Allahu Akbar (33×), lalu genapkan seratus dengan:
{TAHLIL_L}

Artinya: "Mahasuci Allah. Segala puji bagi Allah. Allah Mahabesar. Tidak ada tuhan selain Allah semata, tiada sekutu bagi-Nya. Milik-Nya kerajaan dan milik-Nya segala puji, dan Dia Mahakuasa atas segala sesuatu."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa bertasbih kepada Allah setiap selesai shalat 33 kali, bertahmid 33 kali, bertakbir 33 kali — itu 99 — lalu menggenapkan seratus dengan tahlil di atas, maka diampuni kesalahan-kesalahannya walaupun seperti buih di lautan." (HR. Muslim no. 597)

Cuma sekitar 2 menit setelah salam. Yuk, hitung bareng tasbih di video ini 📿

💾 Simpan biar tidak lupa · 📤 Kirim ke keluarga & sahabat
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikir #dzikirsetelahshalat #tasbih #subhanallah #alhamdulillah #allahuakbar #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami #pengingatdiri
"""


def cover(im):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ov.alpha_composite(vgrad(W, 760, [(0, (4, 10, 9)), (0.75, (4, 10, 9)), (1, (4, 10, 9))]).point(lambda v: v), (0, 0))
    a = np.array(ov); a[:760, :, 3] = (np.linspace(250, 0, 760)[:, None] ** 1).astype(np.uint8); ov = Image.fromarray(a)
    im.alpha_composite(ov)
    paste(im, text_img("DZIKIR HARIAN · 01", "sans", 32, GOLD, weight=600, track=7), W / 2, 200)
    paste(im, text_img("Dzikir Setelah\nShalat", "serif", 128, CREAM, weight=700, gap=0.95), W / 2, 400)
    paste(im, text_img("33 · 33 · 33 + 1", "sans", 52, GOLD, weight=600, track=3), W / 2, 600)
    paste(im, text_img("Diampuni dosa walau sebanyak buih di lautan", "serif", 44, CREAM, max_w=820, weight=500), W / 2, 700, 0.9)


def cover_frame(t):
    global COVER
    COVER = True
    try: return frame(t)
    finally: COVER = False


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1: main(NAME, frame, audio, CAPTION, T0 + 45 * DT + 0.3, cover, DUR)
    else:
        save_caption(NAME, CAPTION); save_cover(NAME, cover_frame, T0 + 45 * DT + 0.3, cover); render(NAME, DUR, frame, audio())
