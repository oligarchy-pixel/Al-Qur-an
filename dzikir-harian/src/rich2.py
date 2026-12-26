"""Format "lebih berisi" untuk seri 196+: 7 bab
Latar → Makna → Dzikir (+ hadirkan hati) → Dalil → Keutamaan → Waktu & cara → Amalan + Renungan."""
from common import *
from rich import scene_story, scene_words, prog, pad_bed, finish, std_cover

CH2 = ["Latar", "Makna", "Dzikir", "Dalil", "Keutamaan", "Waktu", "Amalan"]


def plan2(n_story, n_words, seq_lens, gap, n_virt=2, n_when=3, n_pts=3, pre=0.6, maxdur=178.5):
    T = {}
    T["INTRO"] = (0.2, 4.4)
    t = 4.6
    T["STORY"] = [(t + i * 5.0, t + (i + 1) * 5.0 - 0.15) for i in range(n_story)]
    t += 5.0 * n_story
    wd = 2.6 + 1.8 * n_words
    T["WORDS"] = (t, t + wd)
    t += wd + 0.3
    SEQ, t1 = seq(seq_lens, t + pre, gap)
    T["SEQ0"] = t; T["T1"] = t1
    T["MSG"] = (t1 + 0.1, t1 + 5.0)
    T["FAD"] = (T["MSG"][1] + 0.2, T["MSG"][1] + 12.6)
    T["VIRT"] = (T["FAD"][1] + 0.2, T["FAD"][1] + 3.2 + 2.8 * n_virt)
    T["WHEN"] = (T["VIRT"][1] + 0.2, T["VIRT"][1] + 3.0 + 2.2 * n_when)
    T["PTS"] = (T["WHEN"][1] + 0.2, T["WHEN"][1] + 3.4 + 2.4 * n_pts)
    T["REF"] = (T["PTS"][1] + 0.2, T["PTS"][1] + 6.0)
    T["OUT"] = (T["REF"][1] + 0.1, T["REF"][1] + 4.6)
    T["DUR"] = T["OUT"][1] + 1.3
    assert T["DUR"] <= maxdur, f"durasi {T['DUR']:.1f}s > {maxdur}"
    return SEQ, T


def chapter2(t, T):
    if t < T["STORY"][0][0] - 0.2: return -1
    if t < T["WORDS"][0]: return 0
    if t < T["SEQ0"]: return 1
    if t < T["FAD"][0]: return 2
    if t < T["VIRT"][0]: return 3
    if t < T["WHEN"][0]: return 4
    if t < T["PTS"][0]: return 5
    if t < T["OUT"][0]: return 6
    return -1


def chapter_bar2(c, t, T, col, acc, y=112):
    if FLAGS["cover"]: return
    k = chapter2(t, T)
    a = clamp((t - 4.4) / 0.6) * clamp((T["OUT"][0] + 0.4 - t) / 0.6)
    if a <= 0 or k < 0: return
    f = font("sans", 20, 700)
    dd = ImageDraw.Draw(c)
    names = [n.upper() for n in CH2]
    ws = [dd.textlength(n, font=f) + 24 for n in names]
    total = sum(ws) + 8 * (len(ws) - 1)
    x = W / 2 - total / 2
    L = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, (n, w) in enumerate(zip(names, ws)):
        on = i == k; done = i < k
        al = 255 if on else (150 if done else 75)
        if on: d.rounded_rectangle((x, 20, x + w, 58), 19, outline=acc + (255,), width=2)
        d.text((x + w / 2, 39), n, font=f, fill=tuple((acc if on else col)[:3]) + (al,), anchor="mm")
        x += w + 8
    # garis progres total di bawah bar
    p = clamp((t - T["STORY"][0][0]) / (T["OUT"][0] - T["STORY"][0][0]))
    x0 = W / 2 - total / 2
    d.line([(x0, 70), (x0 + total, 70)], fill=tuple(col[:3]) + (40,), width=3)
    d.line([(x0, 70), (x0 + total * p, 70)], fill=tuple(acc[:3]) + (200,), width=3)
    paste(c, L, W / 2, y, a)


def _star(r, col, n=8):
    im = Image.new("RGBA", (r * 2 + 4, r * 2 + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = []
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * 0.55
        an = math.pi * i / n - math.pi / 2
        pts.append((r + 2 + rr * math.cos(an), r + 2 + rr * math.sin(an)))
    d.polygon(pts, outline=col + (255,), width=3)
    d.ellipse((r + 2 - r * 0.22, r + 2 - r * 0.22, r + 2 + r * 0.22, r + 2 + r * 0.22), fill=col + (255,))
    return im


def scene_virtues(c, t, T, virt, col, acc):
    """virt: [(teks, sumber)] — keutamaan, kartu bertingkat dengan bintang."""
    if FLAGS["cover"]: return
    s, e = T["VIRT"]
    a = window(t, s, e, 0.6, 0.6)
    if a <= 0: return
    paste(c, text_img("KEUTAMAAN", "sans", 28, acc, weight=700, track=8), W / 2, 300, a)
    paste(c, text_img("Mengapa dzikir ini istimewa?", "hand", 50, col), W / 2, 380, a * 0.9)
    y = 520
    for i, (tx, src) in enumerate(virt):
        q = clamp((t - (s + 0.8 + i * 2.8)) / 0.7)
        if q <= 0: continue
        im = text_img(tx, "serif", 44, col, max_w=720, weight=500, gap=1.2, align="left")
        si = text_img(src, "sans", 24, acc, weight=700, track=3)
        h = im.height + 22 + si.height
        st = _star(46, acc)
        paste(c, st.rotate(-90 * ease_out(q)), 150, y + h / 2, a * q, 0.6 + 0.4 * back_out(q))
        dx = 30 * (1 - ease_out(q))
        paste(c, im, 230 + im.width / 2 + dx, y + im.height / 2, a * q)
        paste(c, si, 230 + si.width / 2 + dx, y + im.height + 22 + si.height / 2, a * q * 0.9)
        y += h + 90


def scene_when(c, t, T, when, col, acc, how=""):
    """when: [(KAPAN, keterangan)] — garis waktu vertikal + cara membaca."""
    if FLAGS["cover"]: return
    s, e = T["WHEN"]
    a = window(t, s, e, 0.6, 0.6)
    if a <= 0: return
    paste(c, text_img("KAPAN & BAGAIMANA", "sans", 28, acc, weight=700, track=8), W / 2, 300, a)
    n = len(when)
    y0 = 500; step = 230 if n <= 3 else 190
    d = ImageDraw.Draw(c)
    lp = clamp((t - s - 0.4) / (2.2 * n))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.line([(170, y0), (170, y0 + step * (n - 1) * lp)], fill=acc + (int(200 * a),), width=4)
    c.alpha_composite(L)
    for i, (k, v) in enumerate(when):
        q = clamp((t - (s + 0.6 + i * 2.2)) / 0.6)
        yy = y0 + i * step
        N = Image.new("RGBA", (90, 90), (0, 0, 0, 0)); nd = ImageDraw.Draw(N)
        nd.ellipse((8, 8, 82, 82), outline=acc + (255,), width=4, fill=(acc + (255,)) if q >= 1 else None)
        nd.text((45, 46), str(i + 1), font=font("serif", 40, 700), fill=(tuple(col) if q < 1 else (255, 255, 255)) + (255,), anchor="mm")
        paste(c, N, 170, yy, a * max(q, 0.35), 0.8 + 0.2 * back_out(q))
        if q <= 0: continue
        ki = text_img(k, "sans", 30, acc, weight=700, track=4)
        vi = text_img(v, "serif", 40, col, max_w=760, weight=500, gap=1.15, align="left")
        dx = 24 * (1 - ease_out(q))
        paste(c, ki, 250 + ki.width / 2 + dx, yy - 26, a * q)
        paste(c, vi, 250 + vi.width / 2 + dx, yy + 18 + vi.height / 2, a * q)
    if how:
        q = clamp((t - (s + 0.6 + n * 2.2)) / 0.7)
        hi = text_img(how, "hand", 50, acc, max_w=900, gap=1.1)
        paste(c, hi, W / 2, min(1640, y0 + step * n + 40 + hi.height / 2), a * q)


def scene_points2(c, t, T, points, col, acc):
    if FLAGS["cover"]: return
    s, e = T["PTS"]
    a = window(t, s, e, 0.6, 0.6)
    if a <= 0: return
    paste(c, text_img("PELAJARAN & AMALAN", "sans", 28, acc, weight=700, track=8), W / 2, 330, a)
    y = 500
    for i, p in enumerate(points):
        q = clamp((t - (s + 0.6 + i * 2.4)) / 0.6)
        if q <= 0: continue
        im = text_img(p, "serif", 44, col, max_w=720, weight=500, gap=1.2, align="left")
        h = max(im.height, 90); cy = y + h / 2
        L = Image.new("RGBA", (120, 120), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.ellipse((10, 10, 110, 110), outline=acc + (255,), width=4)
        ld.text((60, 62), str(i + 1), font=font("serif", 54, 700), fill=acc + (255,), anchor="mm")
        paste(c, L, 150, cy, a * q, 0.8 + 0.2 * back_out(q))
        paste(c, im, 230 + im.width / 2 + 20 * (1 - ease_out(q)), cy, a * q)
        y += h + 100


def scene_reflect(c, t, T, reflect, col, acc):
    if FLAGS["cover"]: return
    s, e = T["REF"]
    a = window(t, s, e, 0.7, 0.6)
    if a <= 0: return
    paste(c, radial_glow(320, acc + (60,), 2), W / 2, 900, a)
    paste(c, text_img("RENUNGAN", "sans", 28, acc, weight=700, track=8), W / 2, 560, a)
    q = text_img(reflect, "hand", 66, col, max_w=900, gap=1.15)
    paste(c, q, W / 2, 900, a, 0.97 + 0.03 * ease_out(lin(t, s, s + 2)))
    paste(c, text_img("Jawablah dalam hati, lalu amalkan hari ini.", "sans", 30, acc, weight=600),
          W / 2, 900 + q.height / 2 + 80, window(t, s + 1.6, e, 0.6, 0.6))


def heart_tip(c, t, SEQ, tips, col, acc, y, reps, nph, chip=None):
    """Pengingat 'hadirkan hati' — berganti tiap pengulangan."""
    if FLAGS["cover"] or not tips: return
    if not (SEQ[0][0] - 0.3 < t < SEQ[-1][1] + 1.0): return
    nq = max(0, sum(t >= s for s, e, _ in SEQ) - 1)
    grp = nq // nph if reps > 1 else nq * len(tips) // len(SEQ)
    i = min(grp, reps - 1 if reps > 1 else len(tips) - 1) % len(tips)
    s0 = SEQ[min(len(SEQ) - 1, (grp * nph) if reps > 1 else nq)][0]
    a = window(t, s0 - 0.2, SEQ[-1][1] + 1.0, 0.6, 0.6)
    lum = sum(col[:3]) / 3
    chip = chip or ((255, 255, 255, 170) if lum < 128 else (20, 20, 30, 150))
    tx = text_img(tips[i], "sans", 28, col, weight=600, max_w=820)
    b = Image.new("RGBA", (tx.width + 110, tx.height + 30), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rounded_rectangle((0, 0, b.width - 1, b.height - 1), min(b.height // 2, 34), fill=chip)
    hx, hy = 44, b.height / 2
    bd.ellipse((hx - 15, hy - 12, hx + 1, hy + 4), fill=acc + (255,)); bd.ellipse((hx - 1, hy - 12, hx + 15, hy + 4), fill=acc + (255,))
    bd.polygon([(hx - 15, hy - 3), (hx + 15, hy - 3), (hx, hy + 14)], fill=acc + (255,))
    b.alpha_composite(tx, (80, 15))
    paste(c, b, W / 2, y, a)


def rich_sfx2(s, T, E, seed=9000):
    place(s, sfx("whoosh", seed), T["STORY"][0][0] - 0.2, 0.06)
    for i in range(1, len(T["STORY"])): place(s, sfx("paper", seed + i), T["STORY"][i][0], 0.07)
    for i in range(len(E["words"])): place(s, sfx("pop", seed + 10 + i), T["WORDS"][0] + 0.6 + i * 1.8, 0.08, (-1) ** i * 0.3)
    place(s, sfx("whoosh", seed + 30), T["FAD"][0] - 0.3, 0.08)
    for i in range(len(E["virt"])): place(s, sfx("sparkle", seed + 35 + i), T["VIRT"][0] + 0.8 + i * 2.8, 0.07)
    for i in range(len(E["when"])): place(s, sfx("tick", seed + 45 + i), T["WHEN"][0] + 0.6 + i * 2.2, 0.08)
    for i in range(len(E["points"])): place(s, sfx("bead", seed + 55 + i), T["PTS"][0] + 0.6 + i * 2.4, 0.09)
    place(s, sfx("sparkle", seed + 60), T["REF"][0] + 0.2, 0.06)
    place(s, sfx("sparkle", seed + 61), T["OUT"][0], 0.08)


def std_layers2(c, t, T, SEQ, PH, reps, E, INK, ACC):
    cov = FLAGS["cover"]
    chapter_bar2(c, t, T, INK, ACC)
    card_intro(c, t, E["no"], E["title"], E["sub"], INK, ACC, y=E.get("intro_y", 420))
    scene_story(c, t, T, E["story"], INK, ACC)
    scene_words(c, t, T, E["words"], INK, ACC)
    if not cov:
        show_seq(c, t, SEQ, PH * reps, E.get("ph_y", 330), INK, ACC, T["T1"] + 0.1)
        if SEQ[0][0] - 0.3 < t < T["T1"] + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            if reps > 1: counter_dots(c, (nq - 1) // len(PH), reps, E.get("dot_y", 700), ACC, gap=46, r=9)
            else: counter_dots(c, nq - 1, len(SEQ), E.get("dot_y", 700), ACC, gap=36, r=7)
        heart_tip(c, t, SEQ, E.get("tips", []), E.get("tip_col", INK), ACC, E.get("tip_y", 1700), reps, len(PH), E.get("tip_chip"))
        a = window(t, *T["MSG"], 0.6, 0.6)
        if a > 0:
            m1, m2 = E["msg"]
            i1 = text_img(m1, "serif", 76, INK, weight=600, max_w=980)
            i2 = text_img(m2, "serif", 64, ACC, weight=700, max_w=980, gap=1.1)
            paste(c, i1, W / 2, 300, a)
            paste(c, i2, W / 2, 300 + i1.height / 2 + 30 + i2.height / 2, a)
    pn = E["panel"]
    dark_panel(c, window(t, T["FAD"][0], T["REF"][1], 0.7, 0.6), (50, 170, W - 50, 1780), pn[:3], pn[3] if len(pn) > 3 else 246)
    card_text(c, t, *T["FAD"], E["dalil"], E["src"], INK, ACC, y=960, size=E.get("dsize", 42), label="DALIL", says=E.get("says", ""))
    scene_virtues(c, t, T, E["virt"], INK, ACC)
    scene_when(c, t, T, E["when"], INK, ACC, E.get("how", ""))
    scene_points2(c, t, T, E["points"], INK, ACC)
    scene_reflect(c, t, T, E["reflect"], INK, ACC)
    card_outro(c, t, *T["OUT"], INK, ACC, dy=E.get("out_dy", -260))
    watermark(c, col=INK)


def make_caption2(E, emoji, PH, arti_join, dalil, tags):
    ar = "\n".join(p[0] for p in PH)
    la = ", ".join(p[1] for p in PH)
    mk = "\n".join(f"• {w} = {m}" for w, m in E["words"])
    vt = "\n".join(f"✨ {v} ({s.title() if s.isupper() else s})" for v, s in E["virt"])
    wh = "\n".join(f"🕰️ {k.capitalize()}: {v}" for k, v in E["when"])
    pt = "\n".join(f"{i + 1}. {p}" for i, p in enumerate(E["points"]))
    tp = "\n".join(f"♡ {x}" for x in E.get("tips", []))
    story = " ".join(f"{a} {b}" for a, b in E["story"])
    how = f"\n{E['how']}" if E.get("how") else ""
    return f"""
{E['title']} {emoji}
Seri Dzikir Harian #{E['no']}

📜 Latar kisah
{story}

{ar}

{la}.

Artinya: "{arti_join}"

🔤 Makna kata
{mk}

📖 Dalil
{dalil}

⭐ Keutamaan
{vt}

🗓️ Kapan & bagaimana
{wh}{how}

♡ Hadirkan hati saat membaca
{tp}

💡 Pelajaran & amalan
{pt}

🤍 Renungan
{E['reflect']}

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

{tags} #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""
