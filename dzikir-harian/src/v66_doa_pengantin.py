"""66 · Doa untuk pengantin (HR. Abu Dawud 2130, Tirmidzi 1091). Gaya: lukisan henna/mehndi — mandala tergambar lapis demi lapis."""
from common import *

NAME = "66_doa_untuk_pengantin"
SKIN = (244, 222, 200); HENNA = (120, 52, 30); ACC = (170, 70, 60); INK = (80, 40, 28)
PH = [("بَارَكَ اللهُ لَكَ، وَبَارَكَ عَلَيْكَ", "Baarakallaahu laka, wa baaraka ‘alaika", "Semoga Allah memberkahimu dan melimpahkan keberkahan atasmu", 86),
      ("وَجَمَعَ بَيْنَكُمَا فِي خَيْرٍ", "wa jama‘a bainakumaa fii khair", "dan mengumpulkan kalian berdua dalam kebaikan", 92)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["barak1", "barak2"] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
C = (540, 1250)


def ring_k(i, t):
    if FLAGS["cover"]: return 1.0
    if i == 0: return ease(lin(t, 1.0, 3.5))
    s, e, n = SEQ[i - 1]
    return ease(lin(t, s - 0.2, e + 0.6))


def draw_ring(d, i, k):
    """menggambar ring ke-i hingga sudut k*360 (jejak 'kerucut henna')."""
    if k <= 0: return
    cx, cy = C; col = HENNA + (255,)
    amax = 2 * math.pi * k
    def arc_pts(r, a0, a1, n=40):
        return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0, a1, n)]
    if i == 0:
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=col)
        for j in range(8):
            a = j * math.pi / 4
            if a > amax: break
            tip = (cx + 70 * math.cos(a), cy + 70 * math.sin(a))
            l = (cx + 34 * math.cos(a - 0.35), cy + 34 * math.sin(a - 0.35)); r = (cx + 34 * math.cos(a + 0.35), cy + 34 * math.sin(a + 0.35))
            d.line([l, tip, r], fill=col, width=4, joint="curve")
        d.line(arc_pts(90, 0, amax, 60), fill=col, width=3)
    elif i == 1:
        n = 12
        for j in range(n):
            a = j * 2 * math.pi / n
            if a > amax: break
            pts = []
            for u in np.linspace(0, math.pi, 20):
                rr = 95 + 60 * math.sin(u); aa = a - 0.22 + 0.44 * u / math.pi
                pts.append((cx + rr * math.cos(aa), cy + rr * math.sin(aa)))
            d.line(pts, fill=col, width=4)
            d.ellipse((cx + 125 * math.cos(a) - 5, cy + 125 * math.sin(a) - 5, cx + 125 * math.cos(a) + 5, cy + 125 * math.sin(a) + 5), fill=col)
    elif i == 2:
        n = 24
        for j in range(n):
            a0 = j * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n
            if a0 > amax: break
            pts = [(cx + (175 + 22 * math.sin(math.pi * u)) * math.cos(a0 + (a1 - a0) * u), cy + (175 + 22 * math.sin(math.pi * u)) * math.sin(a0 + (a1 - a0) * u)) for u in np.linspace(0, 1, 10)]
            d.line(pts, fill=col, width=4)
            am = (a0 + a1) / 2
            d.ellipse((cx + 212 * math.cos(am) - 4, cy + 212 * math.sin(am) - 4, cx + 212 * math.cos(am) + 4, cy + 212 * math.sin(am) + 4), fill=col)
        d.line(arc_pts(168, 0, amax, 80), fill=col, width=2)
    elif i == 3:
        n = 16
        for j in range(n):
            a = j * 2 * math.pi / n
            if a > amax: break
            base = (cx + 230 * math.cos(a), cy + 230 * math.sin(a)); tip = (cx + 320 * math.cos(a), cy + 320 * math.sin(a))
            for sgn in (-1, 1):
                pts = []
                for u in np.linspace(0, 1, 14):
                    w = 26 * math.sin(math.pi * u)
                    px = base[0] + (tip[0] - base[0]) * u - sgn * w * math.sin(a); py = base[1] + (tip[1] - base[1]) * u + sgn * w * math.cos(a)
                    pts.append((px, py))
                d.line(pts, fill=col, width=4)
            d.line([base, tip], fill=col, width=2)
    elif i == 4:
        d.line(arc_pts(345, 0, amax, 120), fill=col, width=4)
        d.line(arc_pts(362, 0, amax, 120), fill=col, width=2)
        n = 60
        for j in range(n):
            a = j * 2 * math.pi / n
            if a > amax: break
            r = 378
            d.ellipse((cx + r * math.cos(a) - 5, cy + r * math.sin(a) - 5, cx + r * math.cos(a) + 5, cy + r * math.sin(a) + 5), fill=col)
    elif i == 5:
        n = 30
        for j in range(n):
            a0 = j * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n
            if a0 > amax: break
            pts = [(cx + (395 + 28 * math.sin(math.pi * u)) * math.cos(a0 + (a1 - a0) * u), cy + (395 + 28 * math.sin(math.pi * u)) * math.sin(a0 + (a1 - a0) * u)) for u in np.linspace(0, 1, 10)]
            d.line(pts, fill=col, width=4)
    elif i == 6:
        # sulur paisley di sudut atas & bawah
        for (px, py, sgn) in ((150, 760, 1), (930, 760, -1), (150, 1750, 1), (930, 1750, -1)):
            pts = []
            for u in np.linspace(0, 2.2 * math.pi * k, 60):
                r = 70 * (1 - u / (2.4 * math.pi)) + 6
                pts.append((px + sgn * r * math.cos(u), py + r * math.sin(u) * (1 if py < 1200 else -1)))
            if len(pts) > 1: d.line(pts, fill=col, width=4)


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 30, 3, 661)
    sk = np.array(SKIN, np.float32)[None, None] * (0.95 + 0.07 * n[..., None])
    im = Image.fromarray(sk.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    _c["bg"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(7):
        draw_ring(d, i, ring_k(i, t))
    # pewarnaan henna mengering: sedikit lebih gelap & tebal saat selesai
    sh = lay.filter(ImageFilter.GaussianBlur(2.2))
    a = np.asarray(sh).copy(); a[..., :3] = (60, 24, 12); a[..., 3] = (a[..., 3] * 0.35).astype(np.uint8)
    c.alpha_composite(Image.fromarray(a), (3, 4))
    c.alpha_composite(lay)
    # kerucut henna (ujung pena) mengikuti ring aktif
    if not cov:
        for i in range(1, 7):
            s, e, n = SEQ[i - 1]
            if s - 0.2 < t < e + 0.6:
                k = ring_k(i, t); r = [0, 125, 185, 300, 350, 410, 380][i]
                ang = 2 * math.pi * k
                tx, ty = C[0] + r * math.cos(ang), C[1] + r * math.sin(ang)
                cone = Image.new("RGBA", (60, 220), (0, 0, 0, 0)); cd = ImageDraw.Draw(cone)
                cd.polygon([(30, 220), (6, 40), (54, 40)], fill=(220, 200, 170, 255)); cd.polygon([(30, 220), (24, 180), (36, 180)], fill=HENNA + (255,))
                cd.rectangle((10, 0, 50, 44), fill=(200, 60, 60, 255))
                cone = cone.rotate(25, Image.BICUBIC, expand=True)
                c.alpha_composite(cone, (int(tx - cone.width * 0.25), int(ty - cone.height + 10)))
    # dua cincin di tengah sebagai simbol pernikahan
    rk = 1.0 if cov else ease(lin(t, SEQ[-1][1] + 0.3, SEQ[-1][1] + 1.6))
    if rk > 0:
        dd = ImageDraw.Draw(c)
        for dx in (-26, 26):
            dd.ellipse((C[0] + dx - 46, C[1] - 46, C[0] + dx + 46, C[1] + 46), outline=(214, 168, 70, int(255 * rk)), width=9)
        dd.polygon([(C[0] + 26, C[1] - 64), (C[0] + 14, C[1] - 52), (C[0] + 26, C[1] - 40), (C[0] + 38, C[1] - 52)], fill=(240, 240, 255, int(255 * rk)))
    card_intro(c, t, 66, "Doa untuk Pengantin", "Ucapan selamat sesuai Sunnah", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat menghadiri pernikahan,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("doakanlah kedua mempelai…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Lebih indah dari ucapan biasa:", "serif", 60, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("doa keberkahan dari Nabi", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 242, 232), 250)
    card_text(c, t, *T_FAD, "Nabi shallallahu ‘alaihi wa sallam apabila mendoakan orang yang menikah, beliau mengucapkan: “Baarakallaahu laka, wa baaraka ‘alaika, wa jama‘a bainakumaa fii khair.”",
              "HR. ABU DAWUD NO. 2130 · TIRMIDZI NO. 1091", INK, ACC, y=880, size=48, label="DALIL", says="Abu Hurairah radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2400, seed=661, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (185, 0.3), (220, 0.3), (293.7, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    # gesekan pena henna saat menggambar
    scr = noise_bed(DUR, 1800, 5000, seed=662, lfo=4, depth=0.8) * 0.02
    env = np.zeros(m, np.float32)
    for s, e, n in SEQ: env[int((s - 0.2) * SR):int((e + 0.6) * SR)] = 1
    env = np.convolve(env, np.ones(2000) / 2000, mode="same").astype(np.float32)
    x += scr * env[:, None]
    s = np.zeros_like(x)
    place(s, sfx("sparkle", 669), SEQ[-1][1] + 0.4, 0.24)
    place(s, sfx("sparkle", 668), T_MSG[0], 0.16)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Pengantin (Ucapan Selamat Menikah) 💍
Seri Dzikir Harian #66

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Abu Hurairah radhiyallahu 'anhu berkata: Nabi shallallahu 'alaihi wa sallam apabila mendoakan orang yang menikah, beliau mengucapkan: "Baarakallaahu laka, wa baaraka 'alaika, wa jama'a bainakumaa fii khair." (HR. Abu Dawud no. 2130, Tirmidzi no. 1091, hasan shahih)

Kirimkan doa ini kepada sahabat dan saudara yang menikah — doa terbaik dari Rasulullah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#baarakallahulaka #doapengantin #pernikahan #walimah #dzikir #dzikirharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 66", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa untuk", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Pengantin", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("baarakallaahu laka…", "hand", 62, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
