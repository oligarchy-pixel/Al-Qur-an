"""88 · Rabbi hab lii hukmaw wa alhiqnii bish shaalihiin (QS. Asy-Syu'ara: 83). Gaya: taman pasir tampak atas — garis garu pasir terbentuk melingkari batu."""
from common import *

NAME = "88_doa_hab_li_hukman"
SAND = (232, 224, 204); INK = (60, 60, 54); ACC = (110, 140, 90)
PH = [("رَبِّ هَبْ لِي حُكْمًا", "Rabbi hab lii hukmaa", "Ya Rabb-ku, berikanlah kepadaku hikmah (ilmu & pemahaman)", 124),
      ("وَأَلْحِقْنِي بِالصَّالِحِينَ", "wa alhiqnii bish shaalihiin", "dan gabungkanlah aku dengan orang-orang yang saleh", 112)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.0) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GX0, GY0, GX1, GY1 = 60, 720, W - 60, 1800
STONES = [(330, 1050, 90), (760, 1300, 120), (420, 1560, 70)]
_yy, _xx = np.mgrid[0:(GY1 - GY0) // 2, 0:(GX1 - GX0) // 2].astype(np.float32) * 2


def rake_field():
    """jarak efektif: lingkaran konsentris di dekat batu, garis lurus di tempat lain."""
    best = np.full(_xx.shape, 1e9, np.float32); lab = np.full(_xx.shape, -1, np.int8)
    for i, (sx, sy, r) in enumerate(STONES):
        dd = np.sqrt((_xx - (sx - GX0)) ** 2 + (_yy - (sy - GY0)) ** 2) - r
        m = dd < best; best[m] = dd[m]; lab[m] = i
    straight = _yy
    ring = best < 150
    v = np.where(ring, best, straight)
    return v, ring, best


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 2, 2, 881)
    base = np.array((226, 216, 196), np.float32)[None, None] * (0.95 + 0.08 * value_noise(W, H, 30, 3, 882)[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    # bingkai kayu
    d.rectangle((GX0 - 26, GY0 - 26, GX1 + 26, GY1 + 26), fill=(130, 100, 70), outline=(70, 50, 34), width=6)
    v, ring, best = rake_field()
    _c["v"], _c["ring"], _c["best"] = v, ring, best
    gn = value_noise(GX1 - GX0, GY1 - GY0, 2, 1, 883)
    _c["grain"] = gn
    _c["bg"] = im
    # batu-batu
    st = []
    for i, (sx, sy, r) in enumerate(STONES):
        s = int(r * 2.4); m = Image.new("L", (s, s), 0); dm = ImageDraw.Draw(m)
        rng = np.random.default_rng(884 + i)
        pts = [(s / 2 + r * (0.9 + 0.12 * rng.random()) * math.cos(a), s / 2 + r * (0.85 + 0.12 * rng.random()) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        dm.polygon(pts, fill=255); m = m.filter(ImageFilter.GaussianBlur(4))
        mm = np.asarray(m).astype(np.float32) / 255
        gy, gx = np.gradient(mm)
        light = np.clip(0.7 + (-gx - gy) * 14, 0.4, 1.3)
        tex = value_noise(s, s, 8, 3, 885 + i)
        rgb = np.array((110, 108, 104), np.float32)[None, None] * light[..., None] * (0.85 + 0.3 * tex[..., None])
        img = Image.fromarray(np.dstack([rgb.clip(0, 255), (mm > 0.5) * 255]).astype(np.uint8))
        # lumut
        dl = ImageDraw.Draw(img)
        for _ in range(12):
            a = rng.uniform(0.6, 2.4); rr = r * 0.85
            x, y = s / 2 + rr * math.cos(a + math.pi), s / 2 + rr * math.sin(a + math.pi) * 0.9
            dl.ellipse((x - 14, y - 10, x + 14, y + 10), fill=(90, 130, 70, 220))
        st.append(img)
    _c["stones"] = st
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.4)) for s, e, _ in SEQ) / 6
    v = A["v"]
    # alur garu: sinus jarak → bayangan & sorot
    sp = 22.0
    wave = np.sin(v / sp * 2 * math.pi)
    # garu menyapu dari atas ke bawah sesuai kemajuan
    front = k * (GY1 - GY0 + 60)
    revealed = np.clip((front - _yy) / 60, 0, 1)
    shade = 1 + 0.12 * wave * revealed
    g = A["grain"][::2, ::2][: shade.shape[0], : shade.shape[1]]
    rgb = np.array(SAND, np.float32)[None, None] * shade[..., None] * (0.95 + 0.08 * g[..., None])
    sand = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).resize((GX1 - GX0, GY1 - GY0), Image.BILINEAR).convert("RGBA")
    c.alpha_composite(sand, (GX0, GY0))
    # garu kayu di garis depan
    d = ImageDraw.Draw(c, "RGBA")
    if 0 < k < 1:
        fy = GY0 + front
        if fy < GY1:
            d.rectangle((GX0 + 20, fy - 8, GX1 - 20, fy + 8), fill=(120, 86, 52))
            for x in range(GX0 + 30, GX1 - 20, 22):
                d.line([(x, fy + 8), (x, fy + 22)], fill=(100, 70, 44), width=5)
            d.line([(W / 2, fy), (W / 2 + 120 * math.sin(t * 0.5), fy - 300)], fill=(140, 100, 60), width=12)
    # bayangan + batu
    for (sx, sy, r), img in zip(STONES, A["stones"]):
        paste(c, radial_glow(int(r * 1.2), (40, 30, 20, 90), 1.3), sx + 16, sy + 20, 1)
        c.alpha_composite(img, (int(sx - img.width / 2), int(sy - img.height / 2)))
    # daun momiji gugur pelan
    for j in range(5):
        ph = (t * 0.03 + j * 0.21) % 1
        x = GX0 + 80 + (j * 197) % (GX1 - GX0 - 160) + 40 * math.sin(t * 0.8 + j); y = GY0 - 100 + ph * (GY1 - GY0 + 100)
        a = t * 1.2 + j
        lf = Image.new("RGBA", (40, 24), (0, 0, 0, 0)); ImageDraw.Draw(lf).ellipse((2, 4, 38, 20), fill=(196, 120, 64, 255))
        paste(c, lf.rotate(math.degrees(a), expand=True), x, y, math.sin(ph * math.pi) * 0.85)
    card_intro(c, t, 88, "Doa Memohon Hikmah", "Doa Nabi Ibrahim ‘alaihissalam", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ilmu yang menata hati,", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan teman-teman yang saleh…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hikmah menata langkah", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("seperti garu menata pasir", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 242, 232), 250)
    card_text(c, t, *T_FAD, "“(Ibrahim berdoa): Ya Rabb-ku, berikanlah kepadaku hikmah dan gabungkanlah aku dengan orang-orang yang saleh.”",
              "QS. ASY-SYU‘ARA: 83", INK, ACC, y=880, size=54, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 1000, 6000, seed=881, lfo=0.15, depth=0.5) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.3), (293.7, 0.2))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    # gesekan garu di pasir (desis lembut) selama bacaan
    for i, (st, e, nm) in enumerate(SEQ):
        n = int((e - st) * SR); env = np.sin(np.linspace(0, np.pi, n)) ** 2
        hiss = noise_bed((e - st), 2500, 7000, seed=886 + i, lfo=1.2, depth=0.7)[:n] * env[:, None] * 0.03
        place(s, hiss.astype(np.float32), st, 1.0)
    # gong mangkuk lembut di awal & akhir
    for tt, f in ((1.0, 392), (SEQ[-1][1] + 0.6, 523.3)):
        n = int(5 * SR); uu = np.arange(n) / SR
        bowl = (np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(2 * np.pi * f * 2.7 * uu)) * np.exp(-uu * 0.8) * 0.05
        place(s, np.stack([bowl, bowl], 1).astype(np.float32), tt, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon Hikmah — Rabbi Hab Lii Hukmaa 🪨
Seri Dzikir Harian #88

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"(Ibrahim berdoa): Ya Rabb-ku, berikanlah kepadaku hikmah dan gabungkanlah aku dengan orang-orang yang saleh." (QS. Asy-Syu'ara: 83)

Hikmah adalah ilmu yang benar disertai pemahaman dan amal. Dan orang saleh adalah sebaik-baik teman perjalanan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#rabbihablihukma #doanabiibrahim #asysyuara83 #doahikmah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 88", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Rabbi Hab Lii", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Hukmaa", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("doa memohon hikmah", "hand", 60, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
