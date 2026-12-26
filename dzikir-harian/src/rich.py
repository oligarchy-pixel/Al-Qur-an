"""Format "berisi" untuk seri 171+: Latar → Makna kata → Dzikir → Dalil → Pelajaran."""
from common import *

CH_NAMES = ["Latar", "Makna", "Dzikir", "Dalil", "Pelajaran"]


def plan(n_story, n_words, seq_lens, gap, pre=0.6):
    T = {}
    T["INTRO"] = (0.2, 4.4)
    t = 4.6
    T["STORY"] = [(t + i * 5.0, t + (i + 1) * 5.0 - 0.15) for i in range(n_story)]
    t += 5.0 * n_story
    wd = 2.6 + 1.8 * n_words
    T["WORDS"] = (t, t + wd)
    t += wd + 0.3
    SEQ, t1 = seq(seq_lens, t + pre, gap)
    T["SEQ0"] = t
    T["T1"] = t1
    T["MSG"] = (t1 + 0.1, t1 + 5.2)
    T["FAD"] = (T["MSG"][1] + 0.2, T["MSG"][1] + 13.0)
    T["PTS"] = (T["FAD"][1] + 0.2, T["FAD"][1] + 11.5)
    T["OUT"] = (T["PTS"][1] + 0.1, T["PTS"][1] + 4.8)
    T["DUR"] = T["OUT"][1] + 1.3
    return SEQ, T


def chapter(t, T):
    if t < T["STORY"][0][0] - 0.2 if T["STORY"] else t < T["WORDS"][0]: return -1
    if T["STORY"] and t < T["WORDS"][0]: return 0
    if t < T["SEQ0"]: return 1
    if t < T["FAD"][0]: return 2
    if t < T["PTS"][0]: return 3
    if t < T["OUT"][0]: return 4
    return -1


def chapter_bar(c, t, T, col, acc, y=118):
    if FLAGS["cover"]: return
    k = chapter(t, T)
    a = clamp((t - 4.4) / 0.6) * clamp((T["OUT"][0] + 0.4 - t) / 0.6)
    if a <= 0 or k < 0: return
    f = font("sans", 22, 700)
    items = [(n.upper(), i) for i, n in enumerate(CH_NAMES)]
    ws = [ImageDraw.Draw(c).textlength(n, font=f) + 28 for n, _ in items]
    total = sum(ws) + 14 * (len(ws) - 1)
    x = W / 2 - total / 2
    L = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for (n, i), w in zip(items, ws):
        on = i == k
        done = i < k
        cc = acc if on else col
        al = 255 if on else (150 if done else 80)
        if on: d.rounded_rectangle((x, 18, x + w, 58), 20, outline=acc + (255,), width=2)
        d.text((x + w / 2, 38), n, font=f, fill=tuple(cc[:3]) + (al,), anchor="mm")
        x += w + 14
    paste(c, L, W / 2, y, a)


def scene_story(c, t, T, beats, col, acc, label="LATAR KISAH", y=300):
    if FLAGS["cover"]: return
    for i, (s, e) in enumerate(T["STORY"]):
        a = window(t, s, e, 0.5, 0.5)
        if a <= 0: continue
        l1, l2 = beats[i]
        paste(c, text_img(label, "sans", 26, acc, weight=700, track=8), W / 2, y - 105, a * 0.9)
        im1 = text_img(l1, "serif", 56, col, max_w=940, weight=600, gap=1.12)
        paste(c, im1, W / 2, y, a, 0.98 + 0.02 * ease_out(lin(t, s, s + 1.2)))
        im2 = text_img(l2, "hand", 56, acc, max_w=940, gap=1.1)
        paste(c, im2, W / 2, y + im1.height / 2 + 30 + im2.height / 2, window(t, s + 0.8, e, 0.6, 0.5))


def scene_words(c, t, T, words, col, acc, label="MAKNA KATA DEMI KATA", y0=330, chip=None):
    if FLAGS["cover"]: return
    s, e = T["WORDS"]
    a = window(t, s, e, 0.5, 0.6)
    if a <= 0: return
    paste(c, text_img(label, "sans", 26, acc, weight=700, track=8), W / 2, 200, a)
    n = len(words)
    cols = n if n <= 3 else (2 if n == 4 else 3)
    rows = math.ceil(n / cols)
    cw = 980 / cols; rh = 210 if rows > 1 else 260
    lum = sum(col[:3]) / 3
    chip = chip or ((0, 0, 0, 105) if lum > 128 else (255, 255, 255, 150))
    for i, (ar, mean) in enumerate(words):
        r, k = divmod(i, cols)
        nrow = min(cols, n - r * cols)
        x = W / 2 + (k - (nrow - 1) / 2) * cw
        yy = y0 + r * rh + (0 if rows > 1 else 40)
        st = s + 0.6 + i * 1.8
        p = clamp((t - st) / 0.5)
        if p <= 0: continue
        sc = 0.85 + 0.15 * back_out(p)
        box = Image.new("RGBA", (int(cw - 24), rh - 24), (0, 0, 0, 0))
        ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, box.height - 1), 26, fill=chip)
        paste(c, box, x, yy + 10, a * p, sc)
        paste(c, text_img(ar, "amiri", 66 if cols < 3 else 58, col), x, yy - 22, a * p, sc)
        paste(c, text_img(mean, "sans", 27, acc, max_w=cw - 60, weight=600, gap=1.1), x, yy + 62, a * p, sc)


def scene_points(c, t, T, points, col, acc, panel, label="PELAJARAN & AMALAN"):
    if FLAGS["cover"]: return
    s, e = T["PTS"]
    a = window(t, s, e, 0.6, 0.6)
    dark_panel(c, a, (50, 170, W - 50, 1780), panel[:3], panel[3] if len(panel) > 3 else 246)
    if a <= 0: return
    paste(c, text_img(label, "sans", 28, acc, weight=700, track=8), W / 2, 330, a)
    y = 520
    for i, p in enumerate(points):
        st = s + 0.5 + i * 1.6
        q = clamp((t - st) / 0.6)
        if q <= 0: continue
        im = text_img(p, "serif", 44, col, max_w=720, weight=500, gap=1.2, align="left")
        h = max(im.height, 90)
        d = ImageDraw.Draw(c)
        cx, cy = 150, y + h / 2
        al = int(255 * a * q)
        L = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.ellipse((10, 10, 110, 110), outline=acc + (255,), width=4)
        ld.text((60, 62), str(i + 1), font=font("serif", 54, 700), fill=acc + (255,), anchor="mm")
        paste(c, L, cx, cy, a * q, 0.8 + 0.2 * back_out(q))
        paste(c, im, 230 + im.width / 2 + 20 * (1 - ease_out(q)), cy, a * q)
        y += h + 110


def rich_sfx(s, T, words, points, seed=9000):
    place(s, sfx("whoosh", seed), T["STORY"][0][0] - 0.2 if T["STORY"] else T["WORDS"][0], 0.06)
    for i in range(1, len(T["STORY"])): place(s, sfx("paper", seed + i), T["STORY"][i][0], 0.07)
    for i in range(len(words)): place(s, sfx("pop", seed + 10 + i), T["WORDS"][0] + 0.6 + i * 1.8, 0.08, (-1) ** i * 0.3)
    place(s, sfx("whoosh", seed + 30), T["FAD"][0] - 0.3, 0.08)
    for i in range(len(points)): place(s, sfx("bead", seed + 40 + i), T["PTS"][0] + 0.5 + i * 1.6, 0.09)
    place(s, sfx("sparkle", seed + 50), T["OUT"][0], 0.08)


def make_caption(no, title, emoji, PH, arti_join, dalil, words, points, tags, extra=""):
    ar = "\n".join(p[0] for p in PH)
    la = ", ".join(p[1] for p in PH)
    mk = "\n".join(f"• {w} = {m}" for w, m in words)
    pt = "\n".join(f"{i + 1}. {p}" for i, p in enumerate(points))
    return f"""
{title} {emoji}
Seri Dzikir Harian #{no}

{ar}

{la}.

Artinya: "{arti_join}"

🔤 Makna kata
{mk}

📖 Dalil
{dalil}

💡 Pelajaran & amalan
{pt}
{extra}
💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

{tags} #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def std_layers(c, t, T, SEQ, PH, reps, E, INK, ACC):
    """Semua lapisan teks standar. E: dict no,title,sub,story,words,points,msg(2 baris),dalil,src,says,panel,dot_y,ph_y,dsize,intro_y,out_dy"""
    cov = FLAGS["cover"]
    chapter_bar(c, t, T, INK, ACC)
    card_intro(c, t, E["no"], E["title"], E["sub"], INK, ACC, y=E.get("intro_y", 420))
    scene_story(c, t, T, E["story"], INK, ACC)
    scene_words(c, t, T, E["words"], INK, ACC)
    if not cov:
        show_seq(c, t, SEQ, PH * reps, E.get("ph_y", 330), INK, ACC, T["T1"] + 0.1)
        if SEQ[0][0] - 0.3 < t < T["T1"] + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            if reps > 1: counter_dots(c, (nq - 1) // len(PH), reps, E.get("dot_y", 700), ACC, gap=46, r=9)
            else: counter_dots(c, nq - 1, len(SEQ), E.get("dot_y", 700), ACC, gap=36, r=7)
        a = window(t, *T["MSG"], 0.6, 0.6)
        if a > 0:
            m1, m2 = E["msg"]
            i1 = text_img(m1, "serif", 76, INK, weight=600, max_w=980)
            i2 = text_img(m2, "serif", 64, ACC, weight=700, max_w=980, gap=1.1)
            paste(c, i1, W / 2, 300, a)
            paste(c, i2, W / 2, 300 + i1.height / 2 + 30 + i2.height / 2, a)
    pn = E["panel"]
    dark_panel(c, window(t, *T["FAD"], 0.7, 0.6), (50, 170, W - 50, 1780), pn[:3], pn[3] if len(pn) > 3 else 246)
    card_text(c, t, *T["FAD"], E["dalil"], E["src"], INK, ACC, y=960, size=E.get("dsize", 42), label="DALIL", says=E.get("says", ""))
    scene_points(c, t, T, E["points"], INK, ACC, pn)
    card_outro(c, t, *T["OUT"], INK, ACC, dy=E.get("out_dy", -260))
    watermark(c, col=INK)


def prog(t, SEQ):
    if FLAGS["cover"]: return 1.0
    return sum(clamp((t - s) / (e - s)) for s, e, _ in SEQ) / len(SEQ)


def pad_bed(dur, freqs, gain=0.011, noise=None, seed=0):
    m = int(dur * SR); u = np.arange(m) / SR
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in freqs) * gain * np.clip(u / 5, 0, 1)
    x = np.stack([pad, pad * 0.97], 1)
    if noise:
        lo, hi, g = noise
        x = x + noise_bed(dur, lo, hi, seed=seed, lfo=0.1, depth=0.5) * g
    return x.astype(np.float32)


def finish(x, s, SEQ, rv=(1.5, 0.22)):
    return master(fade_audio(with_voice(reverb(x, *rv), s, [(st, nm) for st, en, nm in SEQ], sfx_gain=0.8)))


def std_cover(im, BG, no, l1, l2, l3, INK, ACC, s1=120, s2=130):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img(f"DZIKIR HARIAN · {no}", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img(l1, "serif", s1, INK, weight=600, max_w=1000), W / 2, 340)
    paste(im, text_img(l2, "serif", s2, ACC, weight=600, max_w=1000), W / 2, 460)
    paste(im, text_img(l3, "hand", 54, INK, max_w=980), W / 2, 590)
