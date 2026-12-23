"""91 · Kalimat takziyah (HR. Bukhari no. 1284, Muslim no. 923). Gaya: kolase kertas sobek — daun gugur kembali ke tanah, tunas baru tumbuh."""
from common import *

NAME = "91_kalimat_takziyah"
BG = (238, 230, 214); INK = (60, 50, 44); ACC = (180, 90, 50)
PH = [("إِنَّ لِلَّهِ مَا أَخَذَ وَلَهُ مَا أَعْطَى", "Inna lillaahi maa akhadza wa lahu maa a‘thaa", "Sungguh milik Allah apa yang Dia ambil dan milik-Nya apa yang Dia beri", 92),
      ("وَكُلُّ شَيْءٍ عِنْدَهُ بِأَجَلٍ مُسَمًّى", "wa kullu syai-in ‘indahu bi-ajalim musammaa", "dan segala sesuatu di sisi-Nya memiliki batas waktu yang telah ditentukan", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GROUND = 1560
LEAF_COLS = [(206, 120, 60), (220, 170, 70), (170, 80, 50), (190, 140, 60), (150, 110, 60)]


def torn(size, seed, col, shape="rect"):
    """bentuk kertas sobek: tepi bergerigi + serat putih di pinggir."""
    w, h = size
    rng = np.random.default_rng(seed)
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    if shape == "leaf":
        pts = []
        for a in np.linspace(0, 2 * math.pi, 40, endpoint=False):
            r = 0.5 * (1 - 0.15 * math.cos(2 * a))
            x = w / 2 + (w * 0.48) * math.cos(a) * (abs(math.sin(a)) ** 0.15 if a < math.pi else 1) * r * 2
            y = h / 2 + (h * 0.24) * math.sin(a) * r * 2
            pts.append((x + rng.normal(0, 1.5), y + rng.normal(0, 1.5)))
        d.polygon(pts, fill=255)
    elif shape == "hill":
        pts = [(x, h - h * 0.95 * math.sin(math.pi * x / w) ** 0.6 + rng.uniform(0, 8)) for x in np.linspace(0, w, 60)]
        pts += [(w, h), (0, h)]
        d.polygon(pts, fill=255)
    else:
        pts = [(rng.uniform(0, 6), rng.uniform(0, 6))]
        for x in np.linspace(0, w, 30): pts.append((x, rng.uniform(0, 10)))
        for y in np.linspace(0, h, 30): pts.append((w - rng.uniform(0, 10), y))
        for x in np.linspace(w, 0, 30): pts.append((x, h - rng.uniform(0, 10)))
        for y in np.linspace(h, 0, 30): pts.append((rng.uniform(0, 10), y))
        d.polygon(pts, fill=255)
    edge = m.filter(ImageFilter.MaxFilter(5))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(Image.new("RGBA", (w, h), (252, 248, 240, 255)), (0, 0), edge)
    tex = value_noise(w, h, 6, 2, seed + 1)
    rgb = np.array(col, np.float32)[None, None] * (0.9 + 0.15 * tex[..., None])
    fill = Image.fromarray(np.dstack([rgb.clip(0, 255), np.asarray(m)]).astype(np.uint8))
    out.alpha_composite(fill)
    if shape == "leaf":
        ImageDraw.Draw(out).line([(w * 0.08, h / 2), (w * 0.92, h / 2)], fill=tuple(int(v * 0.75) for v in col) + (255,), width=3)
    return out


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 3, 2, 911)
    base = np.array(BG, np.float32)[None, None] * (0.95 + 0.07 * n[..., None])
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # lapisan kolase: langit, bukit, tanah
    for i, (box, col) in enumerate((((0, 700, W, 1560), (200, 214, 220)), ((-200, 1120, 760, 1500), (180, 190, 150)), ((360, 1180, W + 200, 1520), (160, 176, 130)), ((-20, GROUND - 40, W + 20, H + 20), (130, 100, 70)))):
        x0, y0, x1, y1 = box
        p = torn((x1 - x0, y1 - y0), 912 + i, col, "hill" if i in (1, 2) else "rect")
        im.alpha_composite(p, (x0, y0))
    # matahari kertas
    sun = Image.new("L", (220, 220), 0); ImageDraw.Draw(sun).ellipse((6, 6, 214, 214), fill=255)
    sp = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); sp.paste(Image.new("RGBA", (220, 220), (246, 210, 140, 255)), (0, 0), sun)
    im.alpha_composite(sp, (720, 780))
    # pohon: batang kertas
    trunk = torn((90, 640), 920, (110, 76, 50))
    im.alpha_composite(trunk, (230, GROUND - 640 + 20))
    br = torn((260, 40), 921, (110, 76, 50)).rotate(28, expand=True)
    im.alpha_composite(br, (250, 980))
    br2 = torn((220, 34), 922, (110, 76, 50)).rotate(-24, expand=True)
    im.alpha_composite(br2, (80, 1040))
    _c["bg"] = im
    _c["leaves"] = [torn((90, 46), 930 + i, LEAF_COLS[i % 5], "leaf") for i in range(14)]
    _c["sprout"] = torn((70, 34), 950, (110, 170, 90), "leaf")
    rng = np.random.default_rng(951)
    _c["spots"] = [(rng.uniform(80, 560), rng.uniform(820, 1080)) for _ in range(14)]
    _c["land"] = [(rng.uniform(80, 1000), GROUND + rng.uniform(10, 120)) for _ in range(14)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.6)) for s, e, _ in SEQ) / 6
    nfall = k * 14
    for i, leaf in enumerate(A["leaves"]):
        sx, sy = A["spots"][i]; lx, ly = A["land"][i]
        f = clamp(nfall - i)
        if f <= 0:
            ang = 10 * math.sin(t * 1.4 + i)
            paste(c, leaf.rotate(ang + i * 25, expand=True), sx, sy, 1)
        elif f < 1:
            x = sx + (lx - sx) * f + 70 * math.sin(f * 7 + i)
            y = sy + (ly - sy) * ease(f)
            paste(c, leaf.rotate(f * 400 + i * 25, expand=True), x, y, 1)
        else:
            paste(c, leaf.rotate(i * 47 % 180, expand=True), lx, ly, 1)
    # tunas baru tumbuh setelah daun kembali ke tanah
    sk = 1.0 if cov else ease(lin(t, SEQ[-1][1] - 0.5, SEQ[-1][1] + 2.5))
    if sk > 0:
        for j, sx in enumerate((620, 760, 900)):
            hh = (90 + 30 * j % 2) * sk
            d = ImageDraw.Draw(c)
            d.line([(sx, GROUND + 10), (sx, GROUND + 10 - hh)], fill=(90, 140, 70), width=8)
            sp = A["sprout"].resize((int(70 * sk) + 1, int(34 * sk) + 1))
            paste(c, sp.rotate(30, expand=True), sx - 26 * sk, GROUND + 10 - hh, 1)
            paste(c, sp.transpose(Image.FLIP_LEFT_RIGHT).rotate(-30, expand=True), sx + 26 * sk, GROUND + 10 - hh, 1)
    card_intro(c, t, 91, "Kalimat Takziyah", "Menghibur keluarga yang berduka", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Semua milik Allah,", "serif", 68, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan akan kembali kepada-Nya", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 730, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bersabarlah", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan harapkan pahala-Nya", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 242, 232), 250)
    card_text(c, t, *T_FAD, "“Sungguh milik Allah apa yang Dia ambil dan milik-Nya apa yang Dia beri. Segala sesuatu di sisi-Nya memiliki batas waktu yang ditentukan. Maka hendaklah ia bersabar dan mengharap pahala.”",
              "HR. BUKHARI NO. 1284 · MUSLIM NO. 923", INK, ACC, y=880, size=48, label="DALIL", says="Pesan Rasulullah kepada putrinya yang berduka:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=BG)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=911, lfo=0.12, depth=0.6) * 0.012  # angin lembut
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (164.8, 0.3), (196, 0.3), (246.9, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("paper", 910 + i), st + 0.4, 0.1, pan=-0.4 + 0.15 * i)  # daun kertas gugur
        place(s, sfx("paper", 920 + i), e - 0.2, 0.06, pan=0.4 - 0.15 * i)
    place(s, sfx("sparkle", 929), SEQ[-1][1] + 1.0, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Kalimat Takziyah — Menghibur yang Berduka 🍂
Seri Dzikir Harian #91

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam mengirim pesan kepada putrinya yang anaknya sedang menghadapi wafat: "Sungguh milik Allah apa yang Dia ambil dan milik-Nya apa yang Dia beri. Segala sesuatu di sisi-Nya memiliki batas waktu yang ditentukan. Maka hendaklah ia bersabar dan mengharap pahala." (HR. Bukhari no. 1284, Muslim no. 923)

Ucapkan kalimat ini saat bertakziyah untuk menguatkan hati keluarga yang ditinggalkan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#takziyah #kalimattakziyah #innalillahimaakhadza #sabar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 91", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Kalimat", "serif", 124, INK, weight=600), W / 2, 335)
    paste(im, text_img("Takziyah", "serif", 124, INK, weight=600), W / 2, 460)
    paste(im, text_img("inna lillaahi maa akhadza wa lahu maa a‘thaa", "hand", 44, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
