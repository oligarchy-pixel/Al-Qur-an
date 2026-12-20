"""13 · Tasbih Juwairiyah 3× (HR. Muslim 2726). Gaya: seni marmer air (ebru): tiap kalimat meneteskan tinta, tiap putaran menyisir pola."""
from common import *

NAME = "13_tasbih_juwairiyah"
INK = (28, 40, 70); CREAM = (246, 238, 220); RED = (168, 44, 52); OCHRE = (206, 146, 48)
PH = [
    ("سُبْحَانَ اللهِ وَبِحَمْدِهِ، عَدَدَ خَلْقِهِ", "Subhaanallaahi wa bihamdihi, ‘adada khalqih", "Mahasuci Allah dan segala puji bagi-Nya, sebanyak jumlah makhluk-Nya"),
    ("وَرِضَا نَفْسِهِ", "Wa ridhaa nafsih", "sebanyak keridhaan diri-Nya"),
    ("وَزِنَةَ عَرْشِهِ", "Wa zinata ‘arsyih", "seberat timbangan ‘Arsy-Nya"),
    ("وَمِدَادَ كَلِمَاتِهِ", "Wa midaada kalimaatih", "sebanyak tinta untuk menulis kalimat-Nya"),
]
CLIPS = ["juw1", "juw2", "juw3", "juw4"]
GAP, COMB = 1.7, 3.2
SEQ = []                        # (mulai, selesai, putaran, kalimat)
t = 4.6
COMBS = []
for r in range(3):
    for k in range(4):
        L = voice_len(CLIPS[k]); SEQ.append((t, t + L, r, k)); t += L + GAP
    COMBS.append((t - 0.6, t - 0.6 + COMB)); t += COMB - 0.2
TE = t
T_FAD = (TE + 0.2, TE + 10.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3

TS = 900                      # ukuran baki (piksel layar)
RS = 600                      # resolusi hitung
TY = 1010                     # tengah baki
BGC = np.array([238, 228, 206], np.float32)
COLS = [np.array(c, np.float32) for c in [(30, 52, 112), (170, 42, 52), (214, 156, 54), (28, 112, 112), (238, 226, 204), (60, 36, 80)]]

rng = np.random.default_rng(13)
DROPS = []                    # (t, x, y, r, col)
for i, (s, e, r, k) in enumerate(SEQ):
    cx, cy = rng.uniform(0.28, 0.72) * 450, rng.uniform(0.28, 0.72) * 450
    DROPS.append((s + 0.15, cx, cy, rng.uniform(46, 62), COLS[(i * 2 + r) % 4]))
    for j in range(3):
        a = rng.random() * 6.28
        DROPS.append((s + 0.5 + j * 0.25, cx + math.cos(a) * 100, cy + math.sin(a) * 100, rng.uniform(14, 24), COLS[(i + j + 1) % 6]))
OPS = sorted([("drop", d[0], d) for d in DROPS] + [("comb", COMBS[r][0], r) for r in range(3)], key=lambda o: o[1])

yy, xx = (np.mgrid[0:RS, 0:RS].astype(np.float32) + 0.5) * (450 / RS)


def marble(t):
    if FLAGS["cover"]: t = TE
    X, Y = xx.copy(), yy.copy()
    out = np.repeat(BGC[None, None, :], RS, 0).repeat(RS, 1).copy()
    done = np.zeros((RS, RS), bool)
    for kind, t0, p in reversed(OPS):
        if t < t0: continue
        if kind == "drop":
            _, cx, cy, r, col = p
            r = r * ease_out(lin(t, t0, t0 + 1.4))
            if r < 0.5: continue
            dx, dy = X - cx, Y - cy
            d2 = dx * dx + dy * dy + 1e-6
            ins = (d2 <= r * r) & ~done
            out[ins] = col; done |= ins
            k = np.sqrt(np.clip(1 - r * r / d2, 0, 1))
            X = np.where(done, X, cx + dx * k); Y = np.where(done, Y, cy + dy * k)
        else:
            u = ease(lin(t, t0, t0 + COMB))
            if p == 0:     # gelombang mendatar
                Y = Y - 42 * u * np.sin(2 * math.pi * X / 150)
            elif p == 1:   # sisir tegak berselang
                Y = Y - 60 * u * np.tanh(3 * np.cos(math.pi * X / 56))
            else:          # pusaran bunga
                dx, dy = X - 225, Y - 225
                rr = np.sqrt(dx * dx + dy * dy)
                th = -2.6 * u * np.exp(-rr / 120)
                cs, sn = np.cos(th), np.sin(th)
                X = 225 + dx * cs - dy * sn; Y = 225 + dx * sn + dy * cs
    return out


_c = {}
def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (24, 30, 46)), (1, (12, 16, 26))])
    d = ImageDraw.Draw(bg)
    x0, y0 = (W - TS) / 2, TY - TS / 2
    d.rounded_rectangle((x0 - 26, y0 - 26, x0 + TS + 26, y0 + TS + 26), 18, fill=(92, 62, 40))
    d.rounded_rectangle((x0 - 12, y0 - 12, x0 + TS + 12, y0 + TS + 12), 10, fill=(60, 40, 26))
    _c["bg"] = bg
    n = value_noise(TS, TS, 30, 3, seed=7)
    _c["paper"] = (0.94 + 0.08 * n)[..., None].astype(np.float32)
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    m = marble(t)
    im = Image.fromarray(m.clip(0, 255).astype(np.uint8)).resize((TS, TS), Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.8))
    arr = np.asarray(im, np.float32) * A["paper"]
    sh = 4 * math.sin(t * 0.7)
    c.paste(Image.fromarray(arr.clip(0, 255).astype(np.uint8)), (int((W - TS) / 2), int(TY - TS / 2)))
    # kilau air tipis
    gl = Image.new("RGBA", (TS, TS), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((TS * 0.15 + sh * 10, -TS * 0.3, TS * 1.1, TS * 0.35), fill=(255, 255, 255, 18))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)), (int((W - TS) / 2), int(TY - TS / 2)))

    card_intro(c, t, 13, "Tasbih Juwairiyah", "Empat kalimat, lebih berat dari dzikir berjam-jam", CREAM, OCHRE, y=330)
    if not FLAGS["cover"]:
        for i, (s, e, r, k) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else TE
            if k == 3: nxt = min(nxt, COMBS[r][1] - 0.2)
            a = window(t, s - 0.25, nxt - 0.1, 0.35, 0.35)
            if a <= 0: continue
            ar, la, me = PH[k]
            paste(c, text_img(ar, "amiri_b", 84 if k else 70, CREAM, max_w=1000, gap=1.4, shadow=4), W / 2, 220, a)
            paste(c, text_img(la, "serif", 40, OCHRE, max_w=980, weight=700), W / 2, 350, a)
            paste(c, text_img(me, "sans", 30, CREAM, max_w=900, weight=400), W / 2, 420, a * 0.88)
        ha = window(t, SEQ[0][0] - 0.3, TE + 0.2, 0.4, 0.4)
        if ha > 0:
            cur = max([i for i, s in enumerate(SEQ) if t >= s[0] - 0.25] + [0])
            r, k = SEQ[cur][2], SEQ[cur][3]
            paste(c, text_img(f"PUTARAN  {r + 1} / 3", "sans", 30, OCHRE, weight=600, track=5), W / 2, TY + TS / 2 + 110, ha)
            d = ImageDraw.Draw(c)
            for j in range(4):
                x = W / 2 + (j - 1.5) * 54; y = TY + TS / 2 + 170
                on = j <= k
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=tuple(int(v) for v in COLS[j]) if on else None, outline=CREAM, width=2)
            for rr, (c0, c1) in enumerate(COMBS):
                ca = window(t, c0, c1, 0.4, 0.5)
                if ca > 0:
                    paste(c, text_img(["menyisir gelombang", "menyisir garis", "memutar bunga"][rr], "hand", 50, CREAM, weight=500), W / 2, TY + TS / 2 + 245, ca * 0.9)
    pa = window(t, *T_FAD, 0.7, 0.6)
    if pa > 0:
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(pnl).rounded_rectangle((70, 560, W - 70, 1470), 36, fill=(16, 20, 32, int(215 * pa)))
        c.alpha_composite(pnl)
    card_text(c, t, *T_FAD, "“Sungguh aku telah mengucapkan setelahmu empat kalimat sebanyak tiga kali. Seandainya ditimbang dengan apa yang engkau ucapkan sejak pagi tadi, niscaya kalimat-kalimat itu lebih berat.”",
              "HR. MUSLIM NO. 2726", CREAM, OCHRE, y=1040, size=46)
    card_outro(c, t, *T_OUT, CREAM, OCHRE, dy=-530)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 200, 1500, seed=131, lfo=0.1, depth=0.4) * 0.04 + noise_bed(DUR, 60, 250, seed=132) * 0.04
    s = np.zeros_like(x)
    for d in DROPS:
        place(s, sfx("drop", int(d[0] * 10)), d[0], 0.35 if d[3] > 30 else 0.12, pan=(d[1] / 450 - 0.5) * 0.6)
    for c0, c1 in COMBS:
        place(s, sfx("whoosh", int(c0)), c0, 0.2)
    place(s, sfx("whoosh", 7), T_FAD[0] - 0.3, 0.12)
    ev = [(s0, CLIPS[k]) for s0, e, r, k in SEQ]
    return master(fade_audio(with_voice(reverb(x + s * 0.5, 1.8, 0.25), np.zeros_like(x), ev)))


AR_ALL = "سُبْحَانَ اللهِ وَبِحَمْدِهِ، عَدَدَ خَلْقِهِ، وَرِضَا نَفْسِهِ، وَزِنَةَ عَرْشِهِ، وَمِدَادَ كَلِمَاتِهِ"
CAPTION = f"""
Tasbih Juwairiyah — 4 Kalimat yang Lebih Berat 🎨
Seri Dzikir Harian #13

{AR_ALL} (3×)
Subhaanallaahi wa bihamdihi, ‘adada khalqihi, wa ridhaa nafsihi, wa zinata ‘arsyihi, wa midaada kalimaatih.
Artinya: "Mahasuci Allah dan segala puji bagi-Nya, sebanyak jumlah makhluk-Nya, sebanyak keridhaan diri-Nya, seberat timbangan ‘Arsy-Nya, dan sebanyak tinta kalimat-Nya."

✨ Keutamaan
Rasulullah shallallahu 'alaihi wa sallam keluar dari rumah Juwairiyah radhiyallahu 'anha selepas Subuh, sementara ia berdzikir di tempat shalatnya. Beliau kembali di waktu dhuha dan ia masih duduk di sana. Beliau shallallahu 'alaihi wa sallam bersabda: "Sungguh aku telah mengucapkan setelahmu empat kalimat sebanyak tiga kali. Seandainya ditimbang dengan apa yang engkau ucapkan sejak pagi tadi, niscaya kalimat-kalimat itu lebih berat." (HR. Muslim no. 2726)

Cocok dibaca 3× selepas Subuh atau kapan saja 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tasbihjuwairiyah #dzikirpagi #subhanallahiwabihamdihi #dzikir #dzikirharian #amalanharian #ebru #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    a = np.zeros((620, W, 4), np.uint8); a[..., :3] = (20, 26, 40)
    a[..., 3] = np.linspace(250, 0, 620)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a))
    paste(im, text_img("DZIKIR HARIAN · 13", "sans", 32, OCHRE, weight=700, track=7), W / 2, 120)
    paste(im, text_img("Tasbih Juwairiyah", "serif", 108, CREAM, weight=600, shadow=6), W / 2, 240)
    paste(im, text_img("4 kalimat × 3 · lebih berat dari dzikir berjam-jam", "sans", 34, OCHRE, weight=500, max_w=1000), W / 2, 350)
    b = Image.new("RGBA", (W, 300), (20, 26, 40, 235))
    im.alpha_composite(b, (0, H - 300))
    paste(im, text_img("سُبْحَانَ اللهِ وَبِحَمْدِهِ عَدَدَ خَلْقِهِ", "amiri_b", 70, CREAM, shadow=4), W / 2, H - 175)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, TE, cover, DUR)
