"""168 · Doa ketika melunasi utang "Baarakallaahu laka fii ahlika wa maalika, innamaa jazaa-us salafil hamdu wal adaa'" (HR. An-Nasa'i 4683, Ibnu Majah 2424). Gaya: ukiran guilloché uang kertas — roset dan pita garis halus berlapis digambar mesin ukir, ditutup stempel LUNAS."""
from common import *

NAME = "168_doa_melunasi_utang_baarakallaahu_laka"
INK = (24, 60, 50); ACC = (150, 100, 30); BG = (236, 238, 222)
PH = [("بَارَكَ اللَّهُ لَكَ فِي أَهْلِكَ وَمَالِكَ", "Baarakallaahu laka fii ahlika wa maalika", "Semoga Allah memberkahimu pada keluarga dan hartamu", 96),
      ("إِنَّمَا جَزَاءُ السَّلَفِ الْحَمْدُ وَالْأَدَاءُ", "innamaa jazaa-us salafil hamdu wal adaa’", "Sesungguhnya balasan pinjaman adalah pujian (terima kasih) dan pelunasan", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 3, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
NX0, NY0, NX1, NY1 = 70, 800, W - 70, 1760
RC = (540, 1300)


def rosette(R, a, n, lines, ph0=0, m=1400):
    out = []
    th = np.linspace(0, 2 * math.pi, m)
    for k in range(lines):
        ph = ph0 + k / lines * 2 * math.pi
        r = R + a * np.sin(n * th + ph) 
        out.append(np.stack([RC[0] + r * np.cos(th), RC[1] + r * np.sin(th)], 1))
    return out


def band(y, x0, x1, amp, per, lines, m=900):
    out = []
    xs = np.linspace(x0, x1, m)
    for k in range(lines):
        ph = k / lines * 2 * math.pi
        out.append(np.stack([xs, y + amp * np.sin(xs / per * 2 * math.pi + ph) * np.cos(xs / (per * 3.1) + ph * 0.5)], 1))
    return out


_c = {}
def assets():
    if _c: return _c
    layers = [
        (rosette(275, 55, 12, 14), (30, 100, 80)),
        (band(NY0 + 60, NX0 + 30, NX1 - 30, 20, 90, 22) + band(NY1 - 60, NX0 + 30, NX1 - 30, 20, 90, 22), (40, 90, 120)),
        (rosette(195, 45, 9, 12, 0.3), (120, 80, 40)),
        (rosette(338, 14, 30, 6, 0.7), (30, 100, 80)),
        (rosette(115, 40, 7, 10, 1.1), (110, 40, 70)),
        (rosette(50, 24, 5, 8, 0.2), (40, 90, 120)),
    ]
    _c["layers"] = layers
    n = value_noise(W // 2, H // 2, 80, 3, 1681)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
    bg = vgrad(W, H, [(0, (232, 230, 216)), (1, (204, 206, 190))])
    d = ImageDraw.Draw(bg)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((NX0 + 10, NY0 + 18, NX1 + 10, NY1 + 18), 20, fill=(60, 50, 30, 70))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    paper = np.array(BG, np.float32) * (0.96 + 0.06 * n[..., None])
    P = Image.fromarray(paper.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((NX0, NY0, NX1, NY1), 20, fill=255)
    bg.paste(P, (0, 0), m)
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((NX0 + 14, NY0 + 14, NX1 - 14, NY1 - 14), 14, outline=(60, 100, 90), width=2)
    d.text((NX0 + 40, NY0 + 100), "SURAT PELUNASAN", font=font("serif", 34, 700), fill=INK)
    d.text((NX1 - 40, NY0 + 100), "No. 168", font=font("mono", 28), fill=INK, anchor="ra")
    d.text((NX0 + 40, NY1 - 150), "HUTANG DIBAYAR · TERIMA KASIH DIUCAPKAN", font=font("sans", 22, 700), fill=(80, 110, 100))
    _c["bg"] = bg
    return _c


def lprog(k, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[k]
    return clamp((t - s) / (e - s + 0.4))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    head = None
    for k, (lines, col) in enumerate(A["layers"]):
        p = lprog(k, t)
        if p <= 0: continue
        for j, pts in enumerate(lines):
            n = int(len(pts) * clamp(p * 1.3 - j / len(lines) * 0.3))
            if n < 2: continue
            d.line([tuple(q) for q in pts[:n]], fill=col + (190,), width=2)
            if 0 < p < 1 and j == len(lines) // 2: head = pts[n - 1]
    c.alpha_composite(L)
    if head is not None and not cov:
        paste(c, radial_glow(30, (255, 240, 200, 180), 2.0), head[0], head[1])
    # stempel LUNAS
    sp = 1.0 if cov else clamp((t - SEQ[-1][1] - 0.2) / 0.35)
    if sp > 0:
        S = Image.new("RGBA", (520, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
        red = (190, 40, 40, 220)
        sd.rounded_rectangle((10, 10, 510, 250), 26, outline=red, width=10)
        sd.rounded_rectangle((30, 30, 490, 230), 18, outline=red, width=3)
        sd.text((260, 110), "LUNAS", font=font("serif", 110, 700), fill=red, anchor="mm")
        sd.text((260, 196), "JAZAAKALLAAHU KHAIRAN", font=font("sans", 26, 800), fill=red, anchor="mm")
        sc = 1.6 - 0.6 * ease(sp)
        S = S.resize((int(520 * sc), int(260 * sc))).rotate(-12, expand=True, resample=Image.BICUBIC)
        paste(c, S, RC[0] + 60, RC[1] + 250, min(1, sp * 1.5))
    card_intro(c, t, 168, "Saat Melunasi Utang", "Doa untuk pemberi pinjaman · HR. An-Nasa’i", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Utang dibayar lunas,", "serif", 70, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("kebaikannya dibalas dengan doa…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 700, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Bayar tepat waktu,", "serif", 80, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("ucapkan terima kasih & doa", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (238, 240, 228), 250)
    card_text(c, t, *T_FAD, "Dari ‘Abdullah bin Abi Rabi‘ah radhiyallahu ‘anhu: Nabi shallallahu ‘alaihi wa sallam pernah meminjam darinya empat puluh ribu (dirham). Ketika harta datang, beliau melunasinya dan bersabda: “Baarakallaahu laka fii ahlika wa maalika, innamaa jazaa-us salafil hamdu wal adaa’.”",
              "HR. AN-NASA’I NO. 4683, IBNU MAJAH NO. 2424", INK, ACC, y=920, size=44, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1682, lfo=0.05, depth=0.3) * 0.005
    act = np.zeros(m)
    for k in range(len(SEQ)):
        s, e, _ = SEQ[k]; act[int(s * SR):int(min(DUR, e + 0.4) * SR)] = 1
    eng = (np.sin(2 * np.pi * 180 * u) * 0.5 + np.sin(2 * np.pi * 360 * u) * 0.3) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * u)) * 0.003 * act
    eng += noise_bed(DUR, 3000, 8000, seed=1683, lfo=4, depth=0.8)[:, 0] * 0.002 * act
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([eng + pad, eng * 0.9 + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1684 + i), st, 0.1)
    place(s, sfx("thump", 1695), SEQ[-1][1] + 0.5, 0.25)
    place(s, sfx("sparkle", 1696), SEQ[-1][1] + 0.7, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Melunasi Utang 🤝
Seri Dzikir Harian #168

{PH[0][0]}
{PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}."

📖 Dalil
Nabi shallallahu 'alaihi wa sallam pernah meminjam dari 'Abdullah bin Abi Rabi'ah radhiyallahu 'anhu. Ketika melunasinya, beliau mendoakannya dengan doa ini. (HR. An-Nasa'i no. 4683, Ibnu Majah no. 2424)

Balasan bagi orang yang meminjamkan: dilunasi tepat waktu, diucapkan terima kasih, dan didoakan keberkahan 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doautang #melunasiutang #adabberutang #terimakasih #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 168", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Melunasi", "serif", 118, INK, weight=600), W / 2, 340)
    paste(im, text_img("Utang", "serif", 130, ACC, weight=600), W / 2, 460)
    paste(im, text_img("baarakallaahu laka fii ahlika wa maalika", "hand", 48, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
