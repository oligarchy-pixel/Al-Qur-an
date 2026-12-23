"""87 · Doa husnul khatimah Nabi Yusuf (QS. Yusuf: 101). Gaya: krayon pastel di kertas bertekstur — jalan setapak berliku menuju cahaya."""
from common import *
from PIL import ImageChops

NAME = "87_doa_husnul_khatimah"
PAPER = (250, 244, 232); INK = (70, 56, 80); ACC = (220, 110, 120)
PH = [("أَنْتَ وَلِيِّي فِي الدُّنْيَا وَالْآخِرَةِ", "Anta waliyyii fid dun-yaa wal aakhirah", "Engkaulah pelindungku di dunia dan di akhirat", 96),
      ("تَوَفَّنِي مُسْلِمًا وَأَلْحِقْنِي بِالصَّالِحِينَ", "tawaffanii muslimaw wa alhiqnii bish shaalihiin", "wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang saleh", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3


def path_pt(u):
    """jalan berliku dari bawah (u=0) ke cakrawala (u=1)."""
    y = 1880 - u * 980
    x = 540 + 260 * math.sin(u * 7.5) * (1 - u) ** 1.2
    w = 260 * (1 - u) ** 1.4 + 10
    return x, y, w


def crayon_stroke(d, pts, col, width, seed, alpha=200):
    rng = np.random.default_rng(seed)
    for k in range(3):
        jit = [(x + rng.normal(0, width * 0.08), y + rng.normal(0, width * 0.08)) for x, y in pts]
        d.line(jit, fill=col + (int(alpha * (0.5 + 0.2 * k)),), width=max(1, int(width * (0.7 + 0.15 * k))), joint="curve")


def grain(im, amount, seed):
    """tekstur krayon: hapus sebagian piksel mengikuti serat kertas."""
    n = value_noise(W, H, 3, 2, seed)
    a = np.asarray(im.getchannel("A")).astype(np.float32)
    a *= np.clip((n - amount) * 4 + 0.6, 0, 1)
    im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return im


_c = {}
def assets():
    if _c: return _c
    paper = value_noise(W, H, 2, 2, 871)
    base = np.array(PAPER, np.float32)[None, None] * (0.93 + 0.09 * paper[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # langit gores-gores pastel
    rng = np.random.default_rng(872)
    for y in range(0, 900, 16):
        col = mix((180, 200, 240), (255, 210, 190), y / 900)
        d.line([(rng.uniform(-60, 40), y + rng.uniform(-4, 4)), (W + rng.uniform(-40, 60), y + rng.uniform(-6, 6))], fill=col + (150,), width=22)
    # bukit-bukit
    for k, (yb, col) in enumerate(((930, (190, 210, 170)), (1080, (160, 200, 150)), (1260, (140, 190, 140)))):
        pts = [(x, yb - 70 * math.sin(x * 0.006 + k * 1.3) - 30 * math.sin(x * 0.017)) for x in range(-20, W + 40, 20)]
        d.polygon(pts + [(W, H), (0, H)], fill=col + (210,))
        crayon_stroke(d, pts, tuple(int(v * 0.8) for v in col), 6, 873 + k)
    # bunga-bunga di sisi jalan
    for j in range(70):
        u = rng.uniform(0, 0.75); x, y, w = path_pt(u)
        side = 1 if rng.random() < 0.5 else -1
        fx = x + side * (w + rng.uniform(20, 160) * (1 - u)); fy = y + rng.uniform(-20, 20)
        r = 14 * (1 - u) + 3
        col = [(250, 170, 190), (255, 230, 140), (200, 170, 240), (255, 255, 255)][rng.integers(4)]
        d.ellipse((fx - r, fy - r, fx + r, fy + r), fill=col + (230,))
    _c["bg"] = grain(lay, 0.35, 874)
    im.alpha_composite(_c["bg"])
    _c["bg"] = im
    # jalan (seluruhnya) untuk di-reveal
    pl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
    for i in range(160):
        u0, u1 = i / 160, (i + 1) / 160
        x0, y0, w0 = path_pt(u0); x1, y1, w1 = path_pt(u1)
        dp.polygon([(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)], fill=(240, 214, 170, 235))
    left = [(path_pt(u)[0] - path_pt(u)[2], path_pt(u)[1]) for u in np.linspace(0, 1, 80)]
    right = [(path_pt(u)[0] + path_pt(u)[2], path_pt(u)[1]) for u in np.linspace(0, 1, 80)]
    crayon_stroke(dp, left, (190, 150, 110), 7, 875); crayon_stroke(dp, right, (190, 150, 110), 7, 876)
    _c["path"] = grain(pl, 0.3, 877)
    return _c


def prog(t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.3)) for s, e, _ in SEQ) / 6


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = prog(t)
    # cahaya di ujung jalan makin terang
    paste(c, radial_glow(420, (255, 236, 180, int(80 + 150 * k)), 1.6), 540, 900, 1)
    d = ImageDraw.Draw(c, "RGBA")
    for j in range(14):
        a = math.pi + j * math.pi / 13
        L = 200 + 160 * k + 20 * math.sin(t * 2 + j)
        d.line([(540, 900), (540 + L * math.cos(a), 900 + L * math.sin(a) * 0.8)], fill=(255, 220, 150, int(60 + 80 * k)), width=8)
    # jalan tergambar sedikit demi sedikit dari bawah
    reveal = 0.08 + 0.92 * k
    yr = 1880 - reveal * 990
    col_ = np.clip((np.arange(H, dtype=np.float32) - yr) / 70 + 0.5, 0, 1) * 255
    m = Image.fromarray(np.repeat(col_[:, None], W, 1).astype(np.uint8))
    pth = A["path"].copy(); pth.putalpha(ImageChops.multiply(pth.getchannel("A"), m))
    c.alpha_composite(pth)
    # jejak langkah di jalan
    nsteps = int(reveal * 26)
    for i in range(nsteps):
        u = i / 26; x, y, w = path_pt(u)
        off = (w * 0.25) * (1 if i % 2 else -1)
        r = 16 * (1 - u) + 3
        d.ellipse((x + off - r * 0.6, y - r, x + off + r * 0.6, y + r), fill=(170, 130, 100, 150))
    # kupu-kupu kecil mengikuti ujung jalan
    bx, by, _ = path_pt(min(0.98, reveal))
    bx += 30 * math.sin(t * 1.3); by -= 60 + 14 * math.sin(t * 2.2)
    fl = abs(math.sin(t * 9))
    for s in (-1, 1):
        d.ellipse((bx + s * 4 - (s < 0) * 30 * fl, by - 18, bx + s * 4 + (s > 0) * 30 * fl, by + 4), fill=ACC + (230,))
    d.line([(bx, by - 14), (bx, by + 10)], fill=INK + (255,), width=4)
    card_intro(c, t, 87, "Doa Husnul Khatimah", "Doa Nabi Yusuf ‘alaihissalam", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di puncak kejayaannya,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("yang beliau minta: akhir yang baik", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 730, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Amal itu tergantung", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("pada penutupnya", "serif", 76, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 246, 236), 250)
    card_text(c, t, *T_FAD, "“...Engkaulah pelindungku di dunia dan di akhirat, wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang yang saleh.”",
              "QS. YUSUF: 101", INK, ACC, y=880, size=52, label="DALIL", says="Allah ta‘ala berfirman (tentang doa Nabi Yusuf):")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 400, 4000, seed=871, lfo=0.1, depth=0.4) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.35), (293.7, 0.3), (392, 0.12))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("pen", 870 + i), st + 0.1, 0.1, pan=-0.3 + 0.12 * i)  # goresan krayon
        place(s, sfx("pen", 880 + i), st + 0.9, 0.07, pan=0.3 - 0.12 * i)
    place(s, sfx("sparkle", 889), SEQ[-1][1] + 0.5, 0.22)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Husnul Khatimah — Doa Nabi Yusuf 🌼
Seri Dzikir Harian #87

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
"Ya Rabb-ku, sungguh Engkau telah menganugerahkan kepadaku sebagian kekuasaan dan telah mengajarkan kepadaku sebagian takwil mimpi. (Wahai) Pencipta langit dan bumi, Engkaulah pelindungku di dunia dan di akhirat, wafatkanlah aku dalam keadaan muslim dan gabungkanlah aku dengan orang-orang yang saleh." (QS. Yusuf: 101)

Di puncak nikmat, Nabi Yusuf justru memohon akhir hidup yang baik. Semoga kita semua husnul khatimah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#husnulkhatimah #doanabiyusuf #tawaffanimuslima #yusuf101 #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 87", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Husnul", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Khatimah", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("tawaffanii muslimaw wa alhiqnii bish shaalihiin", "hand", 42, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
