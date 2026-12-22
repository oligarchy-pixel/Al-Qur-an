"""28 · Syahadat setelah wudhu: dibukakan 8 pintu surga (HR. Muslim 234). Gaya: paper-cut berlapis, delapan gerbang yang terbuka, ombak kertas."""
from common import *

NAME = "28_doa_setelah_wudhu"
CREAM = (248, 242, 226); GOLD = (240, 200, 110); DEEP = (8, 40, 48)
LAYERS = [(14, 66, 76), (20, 86, 96), (30, 110, 118), (44, 134, 138)]
PH = [("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah", "Aku bersaksi bahwa tidak ada tuhan selain Allah semata, tiada sekutu bagi-Nya", 64),
      ("وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", "Wa asyhadu anna Muhammadan ‘abduhu wa rasuuluh", "dan aku bersaksi bahwa Muhammad adalah hamba dan utusan-Nya", 70)]
SEQ, t1 = seq(["radhi1", "wudhu2", "radhi1", "wudhu2"], 6.0, 1.6)
T_GATES = (SEQ[0][0] + 0.3, SEQ[1][1] + 0.4)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GW, GH = 160, 280
GATES = [(W / 2 + (j - 1.5) * 238, 570 + r * 400) for r in range(2) for j in range(4)]
WY = 1240     # puncak ombak


def gate_open(t, i):
    if FLAGS["cover"]: return 1.0
    t0 = T_GATES[0] + (T_GATES[1] - T_GATES[0]) * i / 8
    return ease(lin(t, t0, t0 + 1.4))


def arch_mask(w, h, S=3, inset=0):
    m = Image.new("L", (w * S, h * S), 0); d = ImageDraw.Draw(m)
    x0, x1, y0, y1 = inset, w - inset, inset, h - inset
    r = (x1 - x0) / 2
    d.ellipse((x0 * S, y0 * S, x1 * S, (y0 + 2 * r * 1.15) * S), fill=255)
    d.rectangle((x0 * S, (y0 + r * 1.15) * S, x1 * S, y1 * S), fill=255)
    return m.resize((w, h), Image.LANCZOS)


def solid(mask, col):
    im = Image.new("RGBA", mask.size, col + (0,)); im.putalpha(mask); return im


def with_shadow(im, off=(6, 10), blur=10, a=0.45):
    p = blur * 3
    out = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
    al = Image.new("L", out.size, 0); al.paste(im.getchannel("A"), (p + off[0], p + off[1]))
    sh = Image.new("RGBA", out.size, (0, 10, 14, 0)); sh.putalpha(al.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)))
    out.alpha_composite(sh); out.alpha_composite(im, (p, p))
    return out


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (6, 30, 38)), (0.6, (10, 48, 56)), (1, (6, 30, 36))])
    n = value_noise(W, H, 4, 2, seed=28)        # serat kertas
    a = np.asarray(bg, np.float32).copy(); a[..., :3] *= (0.96 + 0.06 * n)[..., None]
    _c["bg"] = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    # bingkai gerbang: lapisan kertas bertumpuk
    PW, PH_ = GW + 60, GH + 60
    frame_im = Image.new("RGBA", (PW, PH_), (0, 0, 0, 0))
    outer = arch_mask(PW, PH_)
    lay = with_shadow(solid(outer, LAYERS[1]), (5, 8), 8, 0.55)
    _c["frame_back"] = lay
    for k, ins in enumerate((14, 26)):
        m = arch_mask(PW, PH_, inset=ins)
        _c[f"frame{k}"] = with_shadow(solid(m, LAYERS[2 + k]), (3, 6), 5, 0.5)
    hole = arch_mask(PW, PH_, inset=38)
    _c["hole"] = hole
    lg = vgrad(PW, PH_, [(0, (255, 248, 222)), (0.6, (255, 222, 150)), (1, (240, 180, 90))])
    d = ImageDraw.Draw(lg, "RGBA")
    for k in range(5):     # sinar
        x = PW / 2 + (k - 2) * 26
        d.polygon([(PW / 2, 30), (x - 8, PH_), (x + 8, PH_)], fill=(255, 255, 240, 60))
    for k, (x, h) in enumerate(((60, 70), (PW - 60, 90), (PW / 2, 50))):   # siluet taman
        d.ellipse((x - h * 0.4, PH_ - 40 - h, x + h * 0.4, PH_ - 40), fill=(120, 160, 90, 150))
    d.rectangle((0, PH_ - 46, PW, PH_), fill=(130, 170, 100, 170))
    lg.putalpha(hole)
    _c["light"] = lg
    gl = radial_glow(200, (255, 220, 150, 140), 1.6)
    _c["glow"] = gl
    # daun pintu (kertas krem dengan motif)
    hw = (PW - 76) // 2; hh = PH_ - 76
    leaf = Image.new("RGBA", (hw * 3, hh * 3), CREAM + (255,)); d = ImageDraw.Draw(leaf)
    for k in range(4):
        y = (30 + k * (hh - 40) / 4) * 3
        d.rectangle((14 * 3, y, (hw - 14) * 3, y + (hh - 60) / 4 * 3), outline=(206, 190, 160, 255), width=6)
    leaf = leaf.resize((hw, hh), Image.LANCZOS)
    _c["leaf"] = leaf; _c["leafw"] = hw; _c["leafh"] = hh
    _c["PW"], _c["PH"] = PW, PH_
    return _c


def wave_layer(t, k_open):
    S = 2; top = WY - 80
    L = Image.new("RGBA", (W * S, (H - top) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, col in enumerate([(12, 60, 70), (18, 84, 94), (28, 108, 116), (44, 134, 140)][::-1]):
        i2 = 3 - i
        base = WY + i2 * 70 - top
        amp = 26 + i2 * 6; fr = 2.2 + i2 * 0.5; sp = 0.35 + i2 * 0.12
        pts = [(x * S, (base + amp * math.sin(x / W * fr * math.pi + t * sp + i2) + 8 * math.sin(x / W * 7 * math.pi - t * sp * 1.7)) * S) for x in range(0, W + 20, 20)]
        poly = pts + [(W * S, (H - top) * S), (0, (H - top) * S)]
        d.polygon([(x + 6 * S, y + 12 * S) for x, y in poly], fill=(0, 12, 16, 90))
        d.polygon(poly, fill=col + (255,))
    return L.resize((W, H - top), Image.LANCZOS), top


def frame(t):
    A = assets()
    c = A["bg"].copy()
    PW, PH_ = A["PW"], A["PH"]
    for i, (gx, gy) in enumerate(GATES):
        o = gate_open(t, i)
        x0, y0 = int(gx - PW / 2), int(gy - PH_ / 2)
        fb = A["frame_back"]; p = (fb.width - PW) // 2
        c.alpha_composite(fb, (x0 - p, y0 - p))
        if o > 0:
            paste(c, A["glow"], gx, gy + 20, o * 0.9)
        f0 = A["frame0"]; p = (f0.width - PW) // 2
        c.alpha_composite(f0, (x0 - p, y0 - p))
        # bagian dalam: cahaya + daun pintu
        inner = Image.new("RGBA", (PW, PH_), (0, 0, 0, 0))
        inner.alpha_composite(fade(A["light"], 0.25 + 0.75 * o))
        hw, hh = A["leafw"], A["leafh"]
        for side in (0, 1):
            w_ = max(1, int(hw * (1 - 0.88 * o)))
            lf = A["leaf"].resize((w_, hh), Image.BICUBIC)
            if o > 0:
                arr = np.asarray(lf, np.float32).copy(); arr[..., :3] *= (1 - 0.3 * o); lf = Image.fromarray(arr.astype(np.uint8))
            x = 38 if side == 0 else PW - 38 - w_
            inner.alpha_composite(lf, (x, 38))
        al = np.minimum(np.asarray(inner.getchannel("A")), np.asarray(A["hole"]))
        inner.putalpha(Image.fromarray(al))
        f1 = A["frame1"]; p = (f1.width - PW) // 2
        c.alpha_composite(f1, (x0 - p, y0 - p))
        c.alpha_composite(inner, (x0, y0))
        # nomor pintu
        paste(c, text_img(str(i + 1), "sans", 24, GOLD, weight=700), gx, gy + PH_ / 2 + 26, 0.4 + 0.6 * o)
    wl, top = wave_layer(t, 0)
    c.alpha_composite(wl, (0, top))

    card_intro(c, t, 28, "Doa Setelah Wudhu", "Dibukakan delapan pintu surga", CREAM, GOLD, y=1530)
    if not FLAGS["cover"]:
        a = window(t, SEQ[0][0] - 0.9, t1 + 0.1, 0.5, 0.5)
        paste(c, text_img("SELESAI WUDHU, UCAPKAN:", "sans", 32, GOLD, weight=700, track=6), W / 2, 230, a)
        show_seq(c, t, SEQ, PH + PH, 1440, CREAM, GOLD, t1 + 0.1, shadow=3)
        paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1340, window(t, SEQ[2][0] - 0.3, SEQ[3][1] + 0.4, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Dibukakan baginya", "serif", 58, CREAM, weight=600, shadow=3), W / 2, 1420, a)
            paste(c, text_img("delapan pintu surga", "serif", 70, GOLD, weight=700, shadow=3), W / 2, 1505, a)
            paste(c, text_img("masuk dari pintu mana saja yang ia kehendaki", "sans", 30, CREAM, weight=500), W / 2, 1590, a * 0.9)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 300, W - 60, 1260), DEEP, 246)
    card_text(c, t, *T_FAD, "“Tidaklah salah seorang dari kalian berwudhu lalu menyempurnakan wudhunya, kemudian mengucapkan: Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah, wa asyhadu anna Muhammadan ‘abduhu wa rasuuluh, melainkan dibukakan baginya delapan pintu surga, ia masuk dari pintu mana saja yang ia kehendaki.”",
              "HR. MUSLIM NO. 234", CREAM, GOLD, y=800, size=40)
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 80, 600, seed=281, lfo=0.12, depth=0.5) * 0.03 + ocean(DUR, seed=282, period=6.5) * 0.02
    s = np.zeros_like(x)
    rng = np.random.default_rng(28)
    for j in range(8):          # tetes air di awal
        place(s, sfx("drop", j), 0.6 + j * 0.45 + rng.uniform(0, 0.2), 0.15, pan=rng.uniform(-0.6, 0.6))
    for i in range(8):
        t0 = T_GATES[0] + (T_GATES[1] - T_GATES[0]) * i / 8
        place(s, sfx("paper", i), t0, 0.2, pan=(i % 4 - 1.5) / 2)
        place(s, sfx("sparkle", i), t0 + 0.6, 0.12)
    place(s, sfx("sparkle", 99), T_MSG[0], 0.35)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Setelah Wudhu — Delapan Pintu Surga Dibukakan 💧
Seri Dzikir Harian #28

{PH[0][0]}، {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Tidaklah salah seorang dari kalian berwudhu lalu menyempurnakan wudhunya, kemudian mengucapkan: Asyhadu an laa ilaaha illallaahu wahdahu laa syariika lah, wa asyhadu anna Muhammadan 'abduhu wa rasuuluh, melainkan dibukakan baginya delapan pintu surga, ia masuk dari pintu mana saja yang ia kehendaki." (HR. Muslim no. 234)

Wudhu kita setiap hari bisa menjadi kunci pintu-pintu surga 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasetelahwudhu #wudhu #pintusurga #syahadat #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    a = np.zeros((360, W, 4), np.uint8); a[..., :3] = (6, 30, 38)
    a[..., 3] = np.linspace(240, 0, 360)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 28", "sans", 32, GOLD, weight=700, track=7), W / 2, 110)
    paste(im, text_img("Doa Setelah Wudhu", "serif", 96, CREAM, weight=600, shadow=6), W / 2, 230)
    paste(im, text_img("8 pintu surga dibukakan", "serif", 78, GOLD, weight=700, shadow=4), W / 2, 1470)
    paste(im, text_img("dari pintu mana saja yang ia kehendaki", "sans", 36, CREAM, weight=500), W / 2, 1570)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
