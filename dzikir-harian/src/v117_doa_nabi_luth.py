"""117 · Doa Nabi Luth: "Rabbi najjinii wa ahlii mimmaa ya'maluun" (QS. Asy-Syu'ara: 169). Gaya: stensil cat semprot di dinding beton — lapisan demi lapisan disemprot."""
from common import *
from common import _fft_filter

NAME = "117_doa_nabi_luth_selamatkan_keluarga"
WALL = (196, 192, 186); INK = (28, 28, 32); ACC = (196, 64, 36)
PH = [("رَبِّ نَجِّنِي وَأَهْلِي", "Rabbi najjinii wa ahlii", "Ya Rabbku, selamatkanlah aku dan keluargaku", 108),
      ("مِمَّا يَعْمَلُونَ", "mimmaa ya‘maluun", "dari (akibat) perbuatan yang mereka kerjakan", 118)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
COLS = [(40, 40, 46), (230, 90, 60), (60, 140, 180), (245, 200, 70), (40, 40, 46), (250, 250, 245)]


def stencils():
    L = []
    def new(): m = Image.new("L", (W, H), 0); return m, ImageDraw.Draw(m)
    # 1. rumah
    m, d = new()
    d.polygon([(300, 1330), (540, 1130), (780, 1330)], fill=255)
    d.rectangle((340, 1330, 740, 1600), fill=255)
    d.rectangle((490, 1440, 590, 1600), fill=0); d.rectangle((380, 1380, 450, 1440), fill=0); d.rectangle((630, 1380, 700, 1440), fill=0)
    L.append(m)
    # 2. perisai lengkung pelindung
    m, d = new()
    d.arc((200, 980, 880, 1660), 190, 350, fill=255, width=46)
    L.append(m)
    # 3. jalan keluar menuju fajar
    m, d = new()
    d.polygon([(470, 1600), (610, 1600), (900, 1760), (180, 1760)], fill=255)
    for k in range(4): d.rectangle((530, 1620 + k * 36, 550, 1640 + k * 36), fill=0)
    L.append(m)
    # 4. matahari terbit (fajar keselamatan)
    m, d = new()
    d.pieslice((760, 880, 1000, 1120), 180, 360, fill=255)
    for k in range(7):
        a = math.pi + (k + 0.5) * math.pi / 7
        d.line([(880 + 140 * math.cos(a), 1000 + 140 * math.sin(a)), (880 + 190 * math.cos(a), 1000 + 190 * math.sin(a))], fill=255, width=14)
    L.append(m)
    # 5. keluarga (siluet sederhana tanpa wajah) bergandengan
    m, d = new()
    for k, (x, h) in enumerate(((150, 200), (225, 160), (285, 120), (920, 190))):
        if k == 3: continue
        d.ellipse((x - 22, 1600 - h - 48, x + 22, 1600 - h - 4), fill=255)
        d.rounded_rectangle((x - 30, 1600 - h, x + 30, 1600), 20, fill=255)
    L.append(m)
    # 6. tulisan stensil
    m, d = new()
    f = font("sans", 76, 800)
    d.text((540, 900), "SELAMATKAN KAMI", font=f, fill=255, anchor="mm")
    for x in range(160, 940, 52): d.rectangle((x, 870, x + 6, 930), fill=0)   # jembatan stensil
    L.append(m)
    return L


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1171)
    n = value_noise(W // 3, H // 3, 18, 4, 1171)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    wall = np.array(WALL, np.float32)[None, None, :] * (0.9 + 0.16 * n[..., None]) + rng.normal(0, 7, (H, W, 1))
    for y in range(760, H, 260): wall[y:y + 4] *= 0.75   # sambungan panel beton
    for k in range(40):   # lubang-lubang kecil beton
        x, y = int(rng.uniform(20, W - 20)), int(rng.uniform(760, H - 20))
        wall[y - 3:y + 3, x - 3:x + 3] *= 0.6
    _c["wall"] = np.clip(wall, 0, 255)
    _c["st"] = [np.asarray(m).astype(np.float32) / 255 for m in stencils()]
    _c["spray"] = [rng.random((H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    # tetesan cat di bawah beberapa lapisan
    _c["drip"] = [(rng.uniform(340, 740), rng.uniform(40, 120)) for _ in range(5)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    img = A["wall"].copy()
    for k in range(6):
        s, e, _ = SEQ[k]
        p = 1.0 if cov else ease(lin(t, s, e + 0.3))
        if p <= 0: continue
        sp = np.asarray(Image.fromarray((A["spray"][k] * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255
        m = A["st"][k]
        cov_k = np.clip((p * 1.25 - sp * 0.4) * 1.6, 0, 1) * m
        # semburan (overspray) lembut di tepi stensil
        over = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32) / 255
        over = np.clip(over - m, 0, 1) * 0.35 * p * (sp > 0.6)
        a = np.clip(cov_k * 0.95 + over, 0, 1)[..., None]
        img = img * (1 - a) + np.array(COLS[k], np.float32)[None, None, :] * a
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c, "RGBA")
    # tetesan cat dari rumah
    p0 = 1.0 if cov else ease(lin(t, SEQ[0][1], SEQ[0][1] + 4))
    for x, L in (A["drip"] if p0 > 0 else []):
        d.line([(x, 1600), (x, 1600 + L * p0)], fill=COLS[0], width=6)
        d.ellipse((x - 5, 1600 + L * p0 - 5, x + 5, 1600 + L * p0 + 5), fill=COLS[0])
    # kaleng semprot mengikuti lapisan aktif
    if not cov:
        act = [k for k in range(6) if SEQ[k][0] <= t < SEQ[k][1] + 0.3]
        if act:
            k = act[0]; ys, xs = np.nonzero(A["st"][k][::16, ::16])
            if len(xs):
                j = int((t * 7) % len(xs)); cx, cy = xs[j] * 16 + 60, ys[j] * 16 - 120
                d.rounded_rectangle((cx, cy, cx + 70, cy + 170), 14, fill=(60, 60, 66))
                d.rectangle((cx, cy + 40, cx + 70, cy + 110), fill=COLS[k])
                d.rectangle((cx + 22, cy - 26, cx + 48, cy), fill=(30, 30, 34))
                for q in range(10):
                    a = (q * 1.3 + t * 30) % 1
                    d.ellipse((cx - 14 - 60 * a, cy + 120 + 40 * (a - 0.5) * math.sin(q), cx - 8 - 60 * a, cy + 126 + 40 * (a - 0.5) * math.sin(q)), fill=COLS[k] + (140,))
    card_intro(c, t, 117, "Doa Nabi Luth", "Selamatkan aku & keluargaku", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di tengah lingkungan yang rusak,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lindungi keluarga dengan doa…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Allah menyelamatkan", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Luth & keluarganya di waktu fajar", "serif", 60, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (240, 238, 232), 248)
    card_text(c, t, *T_FAD, "(Luth berdoa): “Ya Rabbku, selamatkanlah aku dan keluargaku dari (akibat) perbuatan yang mereka kerjakan.” Lalu Kami selamatkan ia bersama keluarganya semuanya, kecuali seorang perempuan tua (istrinya) yang termasuk orang yang tinggal.",
              "QS. ASY-SYU‘ARA: 169–171", INK, ACC, y=900, size=46, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 800, seed=1171, lfo=0.05, depth=0.4) * 0.008   # suasana kota
    beat = np.zeros(m)
    for k in range(int(DUR / 0.75)):   # ketukan lo-fi lembut
        st = k * 0.75; a = int(st * SR); n = int(0.3 * SR); b = min(m, a + n)
        uu = np.arange(b - a) / SR
        if k % 2 == 0: beat[a:b] += np.sin(2 * np.pi * 60 * uu) * np.exp(-uu * 18) * 0.03
    beat *= np.clip((u - 6) / 3, 0, 1) * np.clip((T_FAD[1] - u) / 3, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (130.8, 0.3), (164.8, 0.25), (196, 0.12))) * 0.014 * np.clip(u / 5, 0, 1)
    x += np.stack([beat + pad, beat + pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1172)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("tick", 1173 + i), st - 0.35, 0.08); place(s, sfx("tick", 1180 + i), st - 0.2, 0.08)   # kocokan kaleng
        n = int((e - st + 0.3) * SR); uu = np.arange(n) / SR
        hiss = _fft_filter(rng.standard_normal(n), 2500, 11000) * np.clip(uu / 0.05, 0, 1) * np.clip((uu[-1] - uu) / 0.1, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * uu)) * 0.006
        place(s, np.stack([hiss, hiss * 0.8], 1).astype(np.float32), st, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Luth: Selamatkan Aku & Keluargaku 🎨
Seri Dzikir Harian #117

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}."

📖 Dalil
Allah Ta'ala berfirman, menceritakan doa Nabi Luth 'alaihissalam: "Ya Rabbku, selamatkanlah aku dan keluargaku dari (akibat) perbuatan yang mereka kerjakan." Lalu Kami selamatkan ia bersama keluarganya semuanya, kecuali seorang perempuan tua (istrinya) yang termasuk orang yang tinggal. (QS. Asy-Syu'ara: 169–171)

Ketika lingkungan dipenuhi kemungkaran, jangan lupa mendoakan keselamatan diri dan keluarga 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiluth #doakeluarga #doaquran #perlindungan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 117", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Nabi Luth", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Selamatkan Keluargaku", "serif", 90, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbi najjinii wa ahlii mimmaa ya‘maluun", "hand", 50, INK), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
