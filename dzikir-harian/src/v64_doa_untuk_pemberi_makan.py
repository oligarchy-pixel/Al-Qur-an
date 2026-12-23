"""64 · Doa untuk orang yang memberi makan & minum (HR. Muslim 2055). Gaya: neumorfisme lembut — piring & gelas timbul dari permukaan."""
from common import *
from PIL import ImageChops

NAME = "64_doa_untuk_yang_memberi_makan"
BASE = (232, 226, 218); INK = (72, 64, 58); ACC = (196, 112, 64); WATER = (120, 176, 214)
PH = [("اللَّهُمَّ أَطْعِمْ مَنْ أَطْعَمَنِي", "Allaahumma ath‘im man ath‘amanii", "Ya Allah, berilah makan orang yang telah memberiku makan", 88),
      ("وَاسْقِ مَنْ سَقَانِي", "wasqi man saqaanii", "dan berilah minum orang yang telah memberiku minum", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["athim1", "athim2"] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LIGHT = (250, 246, 240); DARK = (206, 198, 188)


def neu(c, box, r, depth=1.0, inset=False, col=BASE, ellipse=False):
    """elemen neumorfik: bayangan terang kiri-atas, gelap kanan-bawah."""
    if depth <= 0: return
    x0, y0, x1, y1 = box; pad = 60
    lay = Image.new("RGBA", (int(x1 - x0) + 2 * pad, int(y1 - y0) + 2 * pad), (0, 0, 0, 0))
    dd = ImageDraw.Draw(lay)
    o = 14 * depth
    shp = (pad, pad, pad + x1 - x0, pad + y1 - y0)
    def draw(dr, b, fill):
        if ellipse: dr.ellipse(b, fill=fill)
        else: dr.rounded_rectangle(b, r, fill=fill)
    if not inset:
        sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        draw(sd, (shp[0] + o, shp[1] + o, shp[2] + o, shp[3] + o), DARK + (int(255 * depth),))
        draw(sd, (shp[0] - o, shp[1] - o, shp[2] - o, shp[3] - o), LIGHT + (int(255 * depth),))
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        draw(dd, shp, col + (255,))
    else:
        draw(dd, shp, tuple(int(v * 0.97) for v in col) + (255,))
        inner = Image.new("RGBA", lay.size, (0, 0, 0, 0)); idr = ImageDraw.Draw(inner)
        draw(idr, (shp[0] - 30, shp[1] - 30, shp[2] + 30, shp[3] + 30), DARK + (200,))
        draw(idr, (shp[0] + o, shp[1] + o, shp[2] + o * 0.3, shp[3] + o * 0.3), (0, 0, 0, 0))
        inner = inner.filter(ImageFilter.GaussianBlur(10))
        m = Image.new("L", lay.size, 0); draw(ImageDraw.Draw(m), shp, 255)
        inner.putalpha(ImageChops.multiply(inner.getchannel("A"), m))
        lay.alpha_composite(inner)
    c.alpha_composite(lay, (int(x0 - pad), int(y0 - pad)))


def kf(t, i):
    if FLAGS["cover"]: return 1.0
    return ease(lin(t, SEQ[i][0] - 0.2, SEQ[i][0] + 1.2))


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BASE + (255,))
    # panel besar (meja lembut)
    neu(c, (70, 780, W - 70, 1740), 60, 1.0)
    # piring (kiri) & gelas (kanan) — terisi tiap putaran
    food = sum(kf(t, i) for i in (0, 2, 4)) / 3
    drink = sum(kf(t, i) for i in (1, 3, 5)) / 3
    px, py, pr = 340, 1130, 190
    neu(c, (px - pr, py - pr, px + pr, py + pr), 0, 1.0, ellipse=True)
    neu(c, (px - pr + 46, py - pr + 46, px + pr - 46, py + pr - 46), 0, 0.8, inset=True, ellipse=True)
    d = ImageDraw.Draw(c)
    # kurma & roti muncul satu per satu
    items = [(-60, -30, "d"), (40, -50, "d"), (-10, 40, "b"), (70, 30, "d"), (-80, 50, "d"), (20, -110, "d")]
    for j, (dx, dy, kind) in enumerate(items):
        a = clamp(food * len(items) - j)
        if a <= 0: continue
        s = 0.6 + 0.4 * back_out(a)
        x, y = px + dx, py + dy
        if kind == "d":
            d.ellipse((x - 34 * s, y - 18 * s, x + 34 * s, y + 18 * s), fill=(120, 60, 34, int(255 * a)))
            d.ellipse((x - 20 * s, y - 12 * s, x + 4 * s, y - 2 * s), fill=(170, 100, 60, int(200 * a)))
        else:
            d.rounded_rectangle((x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s), 24 * s, fill=(222, 170, 104, int(255 * a)))
            for k in range(3): d.line([(x - 30 * s + k * 26 * s, y - 20 * s), (x - 20 * s + k * 26 * s, y + 18 * s)], fill=(190, 130, 70, int(255 * a)), width=4)
    # gelas
    gx0, gy0, gx1, gy1 = 620, 920, 860, 1340
    neu(c, (gx0, gy0, gx1, gy1), 46, 1.0)
    neu(c, (gx0 + 30, gy0 + 30, gx1 - 30, gy1 - 30), 34, 0.8, inset=True)
    lvl = gy1 - 36 - (gy1 - gy0 - 80) * 0.85 * drink
    if drink > 0:
        wl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(wl)
        wave = [(x, lvl + 6 * math.sin(x * 0.05 + t * 3)) for x in range(gx0 + 30, gx1 - 29, 6)]
        wd.polygon(wave + [(gx1 - 30, gy1 - 30), (gx0 + 30, gy1 - 30)], fill=WATER + (200,))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((gx0 + 30, gy0 + 30, gx1 - 30, gy1 - 30), 34, fill=255)
        wl.putalpha(ImageChops.multiply(wl.getchannel("A"), m)); c.alpha_composite(wl)
        d = ImageDraw.Draw(c)
        for k in range(5):
            by = gy1 - 50 - ((t * 60 + k * 70) % max(1, (gy1 - 50 - lvl)))
            if by > lvl + 10: d.ellipse((gx0 + 60 + k * 30, by - 5, gx0 + 70 + k * 30, by + 5), outline=(255, 255, 255, 150), width=2)
    # tombol & label UI
    for i, (lab, val) in enumerate((("MAKANAN", food), ("MINUMAN", drink))):
        x0 = 150 + i * 420
        neu(c, (x0, 1420, x0 + 360, 1500), 40, 0.8, inset=True)
        if val > 0:
            neu(c, (x0 + 10, 1430, x0 + 10 + 340 * val, 1490), 30, 0.6, col=(ACC if i == 0 else WATER))
        paste(c, text_img(lab, "sans", 24, INK, weight=800, track=6), x0 + 180, 1540, 0.8)
    # hati: tombol "doakan"
    hk = 1.0 if cov else max([window(t, s, e + 0.4, 0.2, 0.4) for s, e, n in SEQ] + [0])
    neu(c, (440, 1580, 640, 1700), 60, 0.9 - 0.5 * hk, inset=hk > 0.5)
    hx, hy = 540, 1640
    pts = [(hx + 2.1 * 16 * math.sin(a) ** 3, hy - 2.1 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 2 * math.pi, 50)]
    ImageDraw.Draw(c).polygon(pts, fill=mix((200, 190, 180), (220, 96, 90), hk) + (255,))
    card_intro(c, t, 64, "Doa untuk yang Memberi Makan", "Balas jamuan dengan doa terbaik", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat dijamu makan & minum,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("doakanlah tuan rumahnya…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 640, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Kebaikan dibalas kebaikan,", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("jamuan dibalas doa", "serif", 70, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (244, 240, 234), 250)
    card_text(c, t, *T_FAD, "Ketika dijamu, Nabi shallallahu ‘alaihi wa sallam mengangkat kepalanya ke langit lalu berdoa: “Allaahumma ath‘im man ath‘amanii, wasqi man saqaanii.”",
              "HR. MUSLIM NO. 2055", INK, ACC, y=880, size=46, label="DALIL", says="Al-Miqdad bin Al-Aswad radhiyallahu ‘anhu bercerita:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2000, seed=641, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.45), (246.9, 0.3), (293.7, 0.25), (392, 0.1))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("pop" if i % 2 == 0 else "drop", 640 + i), st + 0.2, 0.18, pan=-0.4 if i % 2 == 0 else 0.4)
    place(s, sfx("sparkle", 649), T_MSG[0], 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.3, 0.16), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Orang yang Memberi Makan & Minum 🍽️
Seri Dzikir Harian #64

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari Al-Miqdad bin Al-Aswad radhiyallahu 'anhu, ketika Nabi shallallahu 'alaihi wa sallam dijamu, beliau mengangkat kepalanya ke langit lalu berdoa: "Allaahumma ath'im man ath'amanii, wasqi man saqaanii." (HR. Muslim no. 2055)

Balaslah setiap jamuan — dari keluarga, teman, atau tetangga — dengan doa ini 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doauntuktuanrumah #adabmakan #doa #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 64", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa untuk yang", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Memberi Makan", "serif", 112, INK, weight=600), W / 2, 455)
    paste(im, text_img("balas jamuan dengan doa", "hand", 58, ACC), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
