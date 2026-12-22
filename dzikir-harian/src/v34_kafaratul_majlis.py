"""34 · Doa kafaratul majelis (HR. Tirmidzi 3433, Abu Dawud 4858). Gaya: papan tulis kapur; coretan obrolan dihapus, doa tertulis rapi."""
from common import *

NAME = "34_doa_kafaratul_majelis"
CHALK = (240, 240, 232); YEL = (250, 226, 130); PINK = (246, 170, 170); BOARD = (34, 52, 46)
PH = [("سُبْحَانَكَ اللَّهُمَّ وَبِحَمْدِكَ", "Subhaanakallaahumma wa bihamdik", "Mahasuci Engkau ya Allah, dan dengan memuji-Mu"),
      ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا أَنْتَ", "Asyhadu an laa ilaaha illaa anta", "aku bersaksi tiada tuhan selain Engkau"),
      ("أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ", "Astaghfiruka wa atuubu ilaik", "aku memohon ampun dan bertobat kepada-Mu")]
T_CUE = (4.6, 8.6)
SEQ, t1 = seq(["majlis1", "majlis2", "majlis3", "majlis1", "majlis2", "majlis3"], 11.2, 1.5)
T_ERASE = (7.8, 10.6)
T_MSG = (t1 + 0.1, t1 + 4.6)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LY = [560, 820, 1080]


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 200, 4, seed=34)
    a = np.zeros((H, W, 4), np.float32)
    for ch in range(3): a[..., ch] = BOARD[ch] * (0.85 + 0.3 * n)
    a[..., 3] = 255
    # bekas hapusan samar
    sm = value_noise(W, H, 60, 3, seed=35)
    a[..., :3] += (np.clip(sm - 0.55, 0, 1) * 40)[..., None]
    bg = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(bg)
    # bingkai kayu
    for k, col in enumerate([(110, 72, 40), (140, 96, 56), (96, 62, 34)]):
        d.rectangle((k * 10, k * 10, W - 1 - k * 10, H - 1 - k * 10), outline=col, width=12)
    d.rectangle((40, H - 130, W - 40, H - 100), fill=(120, 80, 46))
    for x, col in ((200, CHALK), (260, YEL), (310, PINK)):
        d.rounded_rectangle((x, H - 146, x + 44, H - 130), 6, fill=col)
    _c["bg"] = bg
    g = np.random.default_rng(3).random((H, W)).astype(np.float32)
    g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    _c["grain"] = np.clip(0.35 + g * 1.0, 0, 1)
    # coretan obrolan
    sc = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sc)
    rng = np.random.default_rng(7)
    items = []
    words = ["bla bla", "katanya…", "eh tahu nggak", "haha", "terus?", "gosip", "wkwk", "masa sih", "?!", "nah itu"]
    for i in range(12):
        x, y = rng.uniform(130, W - 130), rng.uniform(380, 1500)
        items.append((x, y, words[i % len(words)], rng.uniform(-0.25, 0.25)))
    _c["items"] = items
    _c["bubbles"] = []
    for x, y, wd, rot in items:
        im = Image.new("RGBA", (360, 200), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.ellipse((14, 14, 346, 150), outline=CHALK + (220,), width=4)
        dd.polygon([(90, 140), (70, 190), (130, 146)], outline=CHALK + (220,), fill=None)
        dd.line([(90, 142), (70, 190), (130, 148)], fill=CHALK + (220,), width=4)
        ti = text_img(wd, "hand", 54, CHALK + (230,))
        im.alpha_composite(ti, ((360 - ti.width) // 2, (164 - ti.height) // 2))
        im = im.rotate(math.degrees(rot), resample=Image.BICUBIC, expand=True)
        _c["bubbles"].append(im)
    return _c


def chalk(im, ox=0, oy=0):
    A = assets()
    a = np.asarray(im, np.float32).copy()
    h, w = a.shape[:2]
    oy = max(0, min(H - h, int(oy))); ox = max(0, min(W - w, int(ox)))
    g = A["grain"][oy:oy + h, ox:ox + w]
    if g.shape != a.shape[:2]: return im
    a[..., 3] *= g
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def cpaste(c, im, cx, cy, a=1.0, reveal=1.0, rtl=False):
    if a <= 0 or reveal <= 0: return
    x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
    im = chalk(im, x0, y0)
    if reveal < 1:
        m = Image.new("L", im.size, 0); w = int(im.width * reveal)
        ImageDraw.Draw(m).rectangle((im.width - w, 0, im.width, im.height) if rtl else (0, 0, w, im.height), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(6))
        al = (np.asarray(im.getchannel("A"), np.float32) * np.asarray(m, np.float32) / 255).astype(np.uint8)
        im.putalpha(Image.fromarray(al))
    paste(c, im, cx, cy, a)


def frame(t):
    A = assets()
    c = A["bg"].copy()
    cov = FLAGS["cover"]
    # coretan obrolan muncul satu per satu lalu dihapus
    er = 0.0 if cov else ease(lin(t, *T_ERASE))
    if not cov and t < T_ERASE[1] + 0.2:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for i, ((x, y, wd, rot), b) in enumerate(zip(A["items"], A["bubbles"])):
            ti = T_CUE[0] - 0.4 + i * 0.32
            u = lin(t, ti, ti + 0.25)
            if u > 0: lay.alpha_composite(chalk(b, int(x - b.width / 2), int(y - b.height / 2)) if True else b, (int(x - b.width / 2), int(y - b.height / 2)))
        if er > 0:   # sapuan penghapus zig-zag dari atas ke bawah
            m = Image.new("L", (W, H), 255); d = ImageDraw.Draw(m)
            yb = 300 + er * 1500
            d.rectangle((0, 0, W, yb - 120), fill=0)
            for k in range(8):
                xx = (k % 2) * W
                d.ellipse((0, yb - 200, W, yb), fill=0)
            m = m.filter(ImageFilter.GaussianBlur(30))
            al = (np.asarray(lay.getchannel("A"), np.float32) * np.asarray(m, np.float32) / 255).astype(np.uint8)
            lay.putalpha(Image.fromarray(al))
            ex = W / 2 + 330 * math.sin(er * 22)
            ey = 300 + er * 1500 - 100
            d2 = ImageDraw.Draw(lay)
            d2.rounded_rectangle((ex - 120, ey - 44, ex + 120, ey + 44), 12, fill=(150, 110, 70, 255))
            d2.rectangle((ex - 120, ey + 14, ex + 120, ey + 44), fill=(70, 70, 76, 255))
            # debu kapur
            for k in range(14):
                dx = math.sin(k * 3.1 + t * 7) * 140; dy = 60 + (k * 13 + t * 90) % 110
                d2.ellipse((ex + dx - 3, ey + dy - 3, ex + dx + 3, ey + dy + 3), fill=(230, 230, 220, 120))
        c.alpha_composite(lay)

    if t < 4.6 and not cov:
        a = window(t, 0.2, 4.2, 0.6, 0.5)
        cpaste(c, text_img("DZIKIR HARIAN · 34/40", "sans", 30, YEL, weight=700, track=6), W / 2, 230, a)
        cpaste(c, text_img("Kafaratul Majelis", "hand", 120, CHALK), W / 2, 380, a, reveal=1 if cov else ease(lin(t, 0.4, 2.0)))
        cpaste(c, text_img("penghapus dosa obrolan", "hand", 60, YEL), W / 2, 500, a)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.6)
        cpaste(c, text_img("Selesai duduk-duduk & mengobrol?", "hand", 66, YEL), W / 2, 240, a)
        a2 = window(t, SEQ[0][0] - 0.6, t1 + 0.1, 0.5, 0.5)
        cpaste(c, text_img("sebelum berdiri, ucapkan:", "hand", 60, YEL), W / 2, 300, a2)
        for i in range(3):
            s0 = SEQ[i][0]
            rv = ease(lin(t, s0 - 0.1, s0 + SEQ[i][1] - SEQ[i][0]))
            hl = max(window(t, SEQ[i][0] - 0.1, SEQ[i][1] + 0.4, 0.2, 0.3), window(t, SEQ[i + 3][0] - 0.1, SEQ[i + 3][1] + 0.4, 0.2, 0.3))
            ar_col = mix(CHALK, YEL, hl)
            y = LY[i]
            cpaste(c, text_img(PH[i][0], "amiri_b", 74, ar_col, max_w=960), W / 2, y, a2, reveal=rv, rtl=True)
            cpaste(c, text_img(PH[i][1], "hand", 52, PINK if hl > 0.5 else YEL), W / 2, y + 90, a2 * ease(lin(t, s0 + 0.6, s0 + 1.4)))
            cpaste(c, text_img(PH[i][2], "sans", 28, CHALK, weight=500), W / 2, y + 148, a2 * 0.9 * ease(lin(t, s0 + 0.9, s0 + 1.7)))
        paste(c, text_img("Ulangi bersama", "hand", 50, PINK), W / 2, 1300, window(t, SEQ[3][0] - 0.3, SEQ[5][1] + 0.4, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            cpaste(c, text_img("…diampuni baginya", "hand", 80, CHALK), W / 2, 1360, a)
            cpaste(c, text_img("apa yang terjadi di majelis itu", "hand", 64, YEL), W / 2, 1460, a)
    else:
        for i in range(3):
            cpaste(c, text_img(PH[i][0], "amiri_b", 74, CHALK, max_w=960), W / 2, LY[i] + 300, 1)
            cpaste(c, text_img(PH[i][1], "hand", 52, YEL), W / 2, LY[i] + 390, 1)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 160, W - 60, 1180), BOARD, 245)
    if window(t, *T_FAD, 0.7, 0.6) > 0:
        card_text(c, t, *T_FAD, "“Barang siapa duduk di suatu majelis lalu banyak obrolan yang sia-sia, kemudian sebelum berdiri dari majelisnya ia mengucapkan: Subhaanakallaahumma wa bihamdik, asyhadu an laa ilaaha illaa anta, astaghfiruka wa atuubu ilaik, melainkan diampuni baginya apa yang terjadi di majelisnya itu.”",
                  "HR. TIRMIDZI NO. 3433 · ABU DAWUD NO. 4858", CHALK, YEL, y=680, size=42)
    card_outro(c, t, *T_OUT, CHALK, YEL, dy=-200)
    watermark(c, y=H - 190)
    return c


def audio():
    x = noise_bed(DUR, 150, 1200, seed=341, lfo=0.05, depth=0.3) * 0.02
    s = np.zeros_like(x)
    for i in range(12):
        place(s, sfx("pen", i), T_CUE[0] - 0.4 + i * 0.32, 0.06, pan=(i % 5 - 2) / 3)
    m = int((T_ERASE[1] - T_ERASE[0]) * SR); u = np.arange(m) / SR
    rng = np.random.default_rng(34)
    from common import _fft_filter
    rub = _fft_filter(rng.standard_normal(m), 300, 3000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3.5 * u))) * np.sin(np.pi * u / u[-1]) ** 0.5
    rub /= np.abs(rub).max()
    place(s, np.stack([rub, rub], 1).astype(np.float32), T_ERASE[0], 0.12)
    for i in range(3):
        place(s, sfx("pen", 30 + i), SEQ[i][0], 0.08)
    place(s, sfx("sparkle", 3), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Kafaratul Majelis — Penghapus Dosa Obrolan 🗣️
Seri Dzikir Harian #34

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Barang siapa duduk di suatu majelis lalu banyak obrolan yang sia-sia, kemudian sebelum berdiri dari majelisnya ia mengucapkan: Subhaanakallaahumma wa bihamdik, asyhadu an laa ilaaha illaa anta, astaghfiruka wa atuubu ilaik, melainkan diampuni baginya apa yang terjadi di majelisnya itu." (HR. Tirmidzi no. 3433, Abu Dawud no. 4858)

Nongkrong, rapat, ngobrol di grup… tutup dengan doa ini sebelum beranjak 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#kafaratulmajelis #doapenutupmajelis #doaharian #adabbergaul #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    cpaste(im, text_img("DZIKIR HARIAN · 34", "sans", 32, YEL, weight=700, track=7), W / 2, 230)
    cpaste(im, text_img("Kafaratul Majelis", "hand", 130, CHALK), W / 2, 380)
    cpaste(im, text_img("doa sebelum bubar dari obrolan", "hand", 62, YEL), W / 2, 510)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
