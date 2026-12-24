"""134 · Doa Nabi Nuh ketika turun dari bahtera "Rabbi anzilnii munzalan mubaarakaw wa anta khairul munziliin" (QS. Al-Mu'minun: 29). Gaya: buku pop-up kertas karton — lapisan demi lapisan berdiri dari lipatan halaman."""
from common import *

NAME = "134_doa_nabi_nuh_tempat_yang_diberkahi"
INK = (54, 46, 42); ACC = (180, 90, 60); BG = (232, 220, 200)
PH = [("رَبِّ أَنْزِلْنِي مُنْزَلًا مُبَارَكًا", "Rabbi anzilnii munzalan mubaarakaa", "Ya Rabbku, tempatkanlah aku pada tempat yang diberkahi", 104),
      ("وَأَنْتَ خَيْرُ الْمُنْزِلِينَ", "wa anta khairul munziliin", "dan Engkaulah sebaik-baik pemberi tempat", 110)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.4) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FOLD = 1560


def card(w, h, draw_fn):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    draw_fn(d, w, h)
    a = np.asarray(im)[..., 3]
    # tepi karton putih + bayangan
    edge = Image.fromarray(a).filter(ImageFilter.MaxFilter(9))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste((250, 246, 236, 255), (0, 0), edge)
    out.alpha_composite(im)
    return out


_c = {}
def assets():
    if _c: return _c
    L = []
    def sky(d, w, h):
        d.ellipse((w * 0.62, 40, w * 0.62 + 180, 220), fill=(250, 196, 90))
        for (x, y, s) in ((120, 120, 1.0), (430, 70, 0.8), (700, 230, 0.7)):
            for k in range(3): d.ellipse((x + k * 50 * s, y - 20 * s * (k == 1), x + k * 50 * s + 110 * s, y + 60 * s), fill=(255, 255, 255))
        for k, col in enumerate(((226, 100, 90), (240, 170, 80), (240, 220, 100), (120, 190, 120), (100, 150, 220))):
            r = 380 - k * 24; d.arc((w / 2 - r, h - r * 0.9, w / 2 + r, h + r * 0.9), 180, 360, fill=col, width=24)
    L.append((card(960, 560, sky), 960, 560, 0.0))
    def mts(d, w, h):
        d.polygon([(0, h), (180, 160), (300, 280), (470, 40), (640, 300), (780, 180), (960, h)], fill=(140, 120, 100))
        d.polygon([(400, 140), (470, 40), (540, 140), (500, 120), (470, 150), (440, 120)], fill=(250, 250, 250))
    L.append((card(960, 520, mts), 960, 520, 0.0))
    def ark(d, w, h):
        d.polygon([(40, 150), (520, 150), (460, 260), (100, 260)], fill=(150, 90, 50))
        for k in range(4): d.line([(70 + k * 10, 170 + k * 22), (490 - k * 10, 170 + k * 22)], fill=(120, 70, 40), width=4)
        d.rectangle((160, 60, 400, 150), fill=(190, 130, 80)); d.polygon([(140, 60), (280, 0), (420, 60)], fill=(120, 70, 40))
        for k in range(3): d.rectangle((190 + k * 70, 90, 220 + k * 70, 120), fill=(250, 220, 150))
    L.append((card(560, 270, ark), 560, 270, -40))
    def water(d, w, h):
        for k in range(4):
            y = 30 + k * 40
            d.polygon([(0, h)] + [(x, y + 16 * math.sin(x / 50 + k)) for x in range(0, w + 1, 20)] + [(w, h)], fill=mix((90, 150, 200), (60, 110, 170), k / 3))
    L.append((card(960, 200, water), 960, 200, 0.0))
    def trees(d, w, h):
        for k, x in enumerate((60, 180, 760, 880)):
            d.rectangle((x - 8, 140, x + 8, h), fill=(110, 80, 50)); d.ellipse((x - 60, 30, x + 60, 170), fill=mix((90, 160, 80), (120, 180, 90), k % 2))
        d.polygon([(0, h), (0, 230), (240, 250), (240, h)], fill=(140, 190, 100)); d.polygon([(720, h), (720, 250), (960, 230), (960, h)], fill=(140, 190, 100))
    L.append((card(960, 300, trees), 960, 300, 0.0))
    def birds(d, w, h):
        for (x, y, s) in ((200, 80, 1.0), (300, 50, 0.8), (420, 100, 0.9), (700, 60, 0.7)):
            d.arc((x - 40 * s, y - 20 * s, x, y + 20 * s), 200, 340, fill=(60, 60, 70), width=6)
            d.arc((x, y - 20 * s, x + 40 * s, y + 20 * s), 200, 340, fill=(60, 60, 70), width=6)
    L.append((card(960, 180, birds), 960, 180, 0.0))
    _c["L"] = L
    # posisi tegak tiap lapisan: (dy dari lipatan, kedalaman)
    _c["pos"] = [(-760, 0), (-540, 1), (-430, 2), (-180, 3), (-290, 4), (-900, 5)]
    bg = vgrad(W, H, [(0, (240, 232, 216)), (1, (210, 196, 172))])
    d = ImageDraw.Draw(bg)
    # buku terbuka
    d.polygon([(30, FOLD - 10), (540, FOLD + 20), (540, 1880), (40, 1840)], fill=(246, 240, 226))
    d.polygon([(1050, FOLD - 10), (540, FOLD + 20), (540, 1880), (1040, 1840)], fill=(240, 232, 216))
    d.line([(540, FOLD + 20), (540, 1880)], fill=(200, 186, 160), width=4)
    for k in range(6):
        d.line([(40 + k * 3, 1840 + k * 4), (540, 1880 + k * 3)], fill=(220, 206, 180), width=2)
        d.line([(1040 - k * 3, 1840 + k * 4), (540, 1880 + k * 3)], fill=(214, 198, 172), width=2)
    d.text((290, 1760), "~ bab: setelah banjir ~", font=font("hand", 40), fill=(150, 130, 110), anchor="mm")
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    order = [0, 1, 3, 2, 4, 5]   # urutan muncul: langit, gunung, air, bahtera, daratan hijau, burung
    for li in [0, 5, 1, 2, 3, 4]:
        im, w, h, dx = A["L"][li]
        k = order.index(li)
        s = 0 if cov else SEQ[k][0]
        p = 1.0 if cov else clamp((t - s) / 1.4)
        if p <= 0: continue
        ang = back_out(p, 1.2) if p < 1 else 1.0
        sc = max(0.02, min(1.06, ang))
        dy, depth = A["pos"][li]
        hh = max(2, int(h * sc))
        im2 = im.resize((w, hh), Image.BICUBIC)
        # bahtera: turun perlahan ke gunung seiring air surut
        extra = 0
        if li == 2 and not cov:
            extra = int(80 * (1 - ease(clamp((t - SEQ[3][0]) / (SEQ[-1][1] - SEQ[3][0] + 2)))))
        base = FOLD + dy * 0 - 0
        y_bottom = FOLD + 10 + (dy + h) * sc - h * sc + (dy if li != 0 else dy) * 0
        top = FOLD + 10 + dy * sc + extra * sc
        x = W / 2 - w / 2 + dx
        sh = Image.new("RGBA", im2.size, (0, 0, 0, 0)); sh.paste((60, 40, 20, 70), (0, 0), im2.split()[3])
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (int(x + 10), int(top + 8)))
        c.alpha_composite(im2, (int(x), int(top)))
    card_intro(c, t, 134, "Doa Nabi Nuh\nTurun dari Bahtera", "QS. Al-Mu’minun: 29", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Setiap tempat baru:", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("rumah, kota, pekerjaan…", "hand", 62, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 340, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 650, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Mohon keberkahan", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("di setiap persinggahan", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 242, 230), 250)
    card_text(c, t, *T_FAD, "“Dan berdoalah: ‘Ya Rabbku, tempatkanlah aku pada tempat yang diberkahi, dan Engkau adalah sebaik-baik pemberi tempat.’”",
              "QS. AL-MU’MINUN: 29", INK, ACC, y=900, size=52, label="DALIL", says="Allah Ta‘ala berfirman kepada Nabi Nuh ‘alaihissalam:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = ocean(DUR, seed=1341, period=8.0) * 0.25 * np.clip(1 - (u - 40) / 30, 0.2, 1)[:, None]
    notes = [392, 440, 523.3, 587.3, 659.3]
    mus = np.zeros(m); rng = np.random.default_rng(1342)
    for k in range(int(DUR / 0.9)):
        st = k * 0.9; a = int(st * SR); n = int(1.0 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR; f = notes[(k * 2 + k // 3) % 5]
        mus[a:b] += np.sin(2 * np.pi * f * uu) * np.exp(-uu * 5) * 0.006 * (k % 2 == 0)
    mus *= np.clip((u - 9) / 2, 0, 1) * np.clip((T_FAD[1] - u) / 3, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x = x + np.stack([mus + pad, mus * 0.9 + pad], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("paper", 1343 + i), st, 0.25)
        place(s, sfx("pop", 1350 + i), st + 0.8, 0.1)
    place(s, sfx("paper", 1360), 1.0, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Nuh: Tempatkan Aku di Tempat yang Diberkahi 🚢⛰️
Seri Dzikir Harian #134

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman kepada Nabi Nuh 'alaihissalam: "Dan berdoalah: 'Ya Rabbku, tempatkanlah aku pada tempat yang diberkahi, dan Engkau adalah sebaik-baik pemberi tempat.'" (QS. Al-Mu'minun: 29)

Cocok diamalkan saat pindah rumah, singgah di tempat baru, atau memulai babak baru dalam hidup 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabinuh #doapindahrumah #doaquran #keberkahan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (240, 232, 216), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 134", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Nuh", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Tempat yang Diberkahi", "serif", 86, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbi anzilnii munzalan mubaarakaa", "hand", 54, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
