"""170 · Doa ketika melihat bulan "A'uudzu billaahi min syarri haadzal ghaasiq" (HR. At-Tirmidzi no. 3366). Gaya: foto pelat kaca kuno hasil teleskop — citra bulan perlahan "tercetak" di pelat perak bernuansa sepia, lengkap dengan butiran, goresan, debu, dan bingkai kuningan."""
from common import *

NAME = "170_doa_melihat_bulan_auudzu_billaahi_min_syarri_haadzal_ghaasiq"
INK = (246, 236, 216); ACC = (220, 180, 120); BG = (20, 16, 12)
PH = [("أَعُوذُ بِاللَّهِ مِنْ شَرِّ هَٰذَا الْغَاسِقِ", "A‘uudzu billaahi min syarri haadzal ghaasiq", "Aku berlindung kepada Allah dari kejahatan (malam yang gelap) ini", 100)]
REPS = 6
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=3.6)] * REPS, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
PX0, PY0, PX1, PY1 = 110, 800, 970, 1700
MC, MR = (540, 1230), 330


_c = {}
def assets():
    if _c: return _c
    w, h = PX1 - PX0, PY1 - PY0
    rng = np.random.default_rng(170)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = MC[0] - PX0, MC[1] - PY0
    r = np.hypot(xx - cx, yy - cy) / MR
    disc = np.clip((1 - r) * 60, 0, 1)
    n1 = value_noise(w // 3, h // 3, 12, 5, 1701)
    n1 = np.asarray(Image.fromarray((n1 * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    n2 = value_noise(w // 2, h // 2, 40, 3, 1702)
    n2 = np.asarray(Image.fromarray((n2 * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    alb = 0.75 + 0.25 * n2 - 0.35 * np.clip((n1 - 0.55) * 3, 0, 1)
    # kawah
    cr = np.zeros((h, w), np.float32)
    for k in range(70):
        a, rr = rng.uniform(0, 2 * math.pi), MR * math.sqrt(rng.uniform(0, 0.95))
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        s = rng.uniform(6, 40) if k > 5 else rng.uniform(40, 70)
        dd = np.hypot(xx - x, yy - y) / s
        cr += np.where(dd < 1, -0.25 * (1 - dd), 0) + np.exp(-((dd - 1) ** 2) * 30) * 0.18 * (np.sign(xx - x + 1e-3) * 0.5 + 0.5)
    alb = alb + cr
    limb = np.sqrt(np.clip(1 - r ** 2, 0, 1)) ** 0.5
    # fase: terminator lembut
    term = np.clip(((xx - cx) / MR + 0.35) * 2.5, 0, 1)
    moon = np.clip(alb * limb * disc * (0.15 + 0.85 * term), 0, 1.2)
    _c["moon"] = moon
    _c["halo"] = np.exp(-np.clip(r - 1, 0, None) * 4) * (r > 1) * 0.12
    grain = rng.normal(0, 1, (h // 2, w // 2)).astype(np.float32)
    _c["grain"] = np.asarray(Image.fromarray(((grain * 30) + 128).clip(0, 255).astype(np.uint8)).resize((w, h))).astype(np.float32) / 255 - 0.5
    vig = np.clip(1 - (np.hypot((xx - w / 2) / w, (yy - h / 2) / h) * 1.6) ** 2.2, 0, 1)
    _c["vig"] = vig
    # goresan & debu
    D = Image.new("L", (w, h), 0); dd = ImageDraw.Draw(D)
    for k in range(18):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h)
        dd.line([(x0, y0), (x0 + rng.uniform(-80, 80), y0 + rng.uniform(60, 300))], fill=int(rng.uniform(60, 140)), width=1)
    for k in range(120):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h); s = rng.uniform(1, 3)
        dd.ellipse((x0 - s, y0 - s, x0 + s, y0 + s), fill=int(rng.uniform(80, 200)))
    _c["dust"] = np.asarray(D).astype(np.float32) / 255
    bg = vgrad(W, H, [(0, (34, 26, 20)), (1, (16, 12, 10))])
    d = ImageDraw.Draw(bg)
    d.rectangle((PX0 - 34, PY0 - 34, PX1 + 34, PY1 + 34), fill=(120, 90, 50))
    d.rectangle((PX0 - 20, PY0 - 20, PX1 + 20, PY1 + 20), fill=(60, 44, 30))
    for (x, y) in ((PX0 - 34, PY0 - 34), (PX1 + 34, PY0 - 34), (PX0 - 34, PY1 + 34), (PX1 + 34, PY1 + 34)):
        d.polygon([(x, y), (x + (60 if x < W / 2 else -60), y), (x, y + (60 if y < H / 2 else -60))], fill=(190, 150, 80))
    d.text((W / 2, PY1 + 70), "Bulan · pelat kaca no. 170", font=font("hand", 44), fill=(200, 170, 120), anchor="mm")
    _c["bg"] = bg
    return _c


def expo(t):
    if FLAGS["cover"]: return 1.0
    return sum(clamp((t - s) / (e - s + 0.6)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    E = expo(t)
    base = A["moon"] * (0.08 + 0.92 * ease(E)) + A["halo"] * E
    fl = 0 if cov else 0.03 * math.sin(t * 13) * math.sin(t * 5.1)
    v = base + 0.06 + A["grain"] * (0.12 - 0.05 * E) + fl
    v = v * (0.55 + 0.45 * A["vig"]) + A["dust"] * 0.35
    v = np.clip(v, 0, 1)
    # tonalitas perak-sepia
    dark = np.array((30, 22, 16)); mid = np.array((150, 120, 86)); lite = np.array((246, 232, 204))
    vv = v[..., None]
    img = np.where(vv < 0.5, dark + (mid - dark) * (vv * 2), mid + (lite - mid) * ((vv - 0.5) * 2))
    P = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
    c.alpha_composite(P, (PX0, PY0))
    d = ImageDraw.Draw(c)
    # benang silang teleskop
    rc = (200, 170, 120)
    d.line([(MC[0], PY0 + 20), (MC[0], PY0 + 120)], fill=rc, width=1); d.line([(MC[0], PY1 - 120), (MC[0], PY1 - 20)], fill=rc, width=1)
    d.line([(PX0 + 20, MC[1]), (PX0 + 120, MC[1])], fill=rc, width=1); d.line([(PX1 - 120, MC[1]), (PX1 - 20, MC[1])], fill=rc, width=1)
    d.text((PX0 + 26, PY0 + 22), f"PAJANAN {int(E * 100):3d}%", font=font("mono", 24), fill=rc)
    card_intro(c, t, 170, "Ketika Melihat Bulan", "Doa berlindung dari malam gelap · HR. At-Tirmidzi", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Rasulullah menatap bulan bersama ‘Aisyah,", "serif", 52, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("lalu mengajarkan sebuah doa…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, REPS, 690, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Indahnya malam,", "serif", 82, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tetap berlindung kepada Allah", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (22, 18, 14), 246)
    card_text(c, t, *T_FAD, "Dari ‘Aisyah radhiyallahu ‘anha, Nabi shallallahu ‘alaihi wa sallam memandang bulan, lalu bersabda: “Wahai ‘Aisyah, berlindunglah kepada Allah dari kejahatan ini, karena inilah al-ghaasiq (malam yang gelap) apabila telah datang.”",
              "HR. AT-TIRMIDZI NO. 3366 · QS. AL-FALAQ: 3", INK, ACC, y=920, size=46, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 50, 400, seed=1703, lfo=0.04, depth=0.4) * 0.008
    crick = np.sin(2 * np.pi * 4600 * u) * (np.sin(2 * np.pi * 26 * u) > 0.55) * (np.sin(2 * np.pi * 0.33 * u) > 0.3) * 0.0012
    crack = np.zeros(m); rng = np.random.default_rng(1704)
    for k in range(int(DUR * 6)):
        a = int(rng.uniform(0, DUR - 0.01) * SR); crack[a] += rng.uniform(-1, 1) * 0.03
    crack = np.convolve(crack, np.exp(-np.arange(60) / 8), mode="same") * 0.2
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((73.4, 0.45), (110, 0.3), (138.6, 0.2), (220, 0.06))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([crick + crack + pad, crick * 0.7 + crack + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("tick", 1705 + i), st, 0.12)
        place(s, sfx("sparkle", 1715 + i), st + 0.5, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Melihat Bulan di Malam Hari 🌕
Seri Dzikir Harian #170

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Dari 'Aisyah radhiyallahu 'anha, Nabi shallallahu 'alaihi wa sallam memandang bulan lalu bersabda: "Wahai 'Aisyah, berlindunglah kepada Allah dari kejahatan ini, karena inilah al-ghaasiq apabila telah datang." (HR. At-Tirmidzi no. 3366). Lafaz ini juga terdapat dalam QS. Al-Falaq ayat 3.

Malam itu indah, namun banyak keburukan yang bergerak di dalamnya. Jangan lupa berlindung kepada Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamelihatbulan #alfalaq #doamalam #perlindungan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 170", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Ketika Melihat", "serif", 118, INK, weight=600), W / 2, 340)
    paste(im, text_img("Bulan", "serif", 132, ACC, weight=600), W / 2, 460)
    paste(im, text_img("a‘uudzu billaahi min syarri haadzal ghaasiq", "hand", 46, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
